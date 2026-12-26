"""Lightweight, authenticated client for the bounded hosted analysis API."""

from __future__ import annotations

import argparse
import http.client
import json
import os
import sys
import urllib.error
import urllib.request
from typing import Any
from pathlib import Path
from urllib.parse import urlsplit

from seo_engine.errors import ConfigError, EngineError, PolicyRefusal, ProviderUnavailable, ToolFailure

DEFAULT_BASE_URL = "https://seo-engine-preview.onrender.com"
TOKEN_ENV = "SEO_ENGINE_API_TOKEN"
BASE_URL_ENV = "SEO_ENGINE_BASE_URL"
MAX_RESPONSE_BYTES = 1024 * 1024
TIMEOUT_SECONDS = 120


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Never forward a bearer token to a redirect destination."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ANN001
        return None


def add_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("url", help="Public website URL to analyze (no query or fragment)")
    parser.add_argument("--region", help="Target market or geography")
    parser.add_argument("--business", help="Optional public business description; never include private data")
    parser.add_argument("--competitor", action="append", default=[], metavar="URL", help="Public competitor URL; repeat up to three times")
    parser.add_argument("--max-pages", type=int, choices=range(1, 6), default=3)
    parser.add_argument("--approve-live-fetch", action="store_true", help="Authorize a bounded read-only fetch of supplied public websites")
    parser.add_argument("--format", choices=("json", "markdown"), default="json", help="JSON includes all evidence; Markdown summarizes actions")


def add_remediation_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("url", help="Public website URL to audit for fix tasks")
    parser.add_argument("--max-pages", type=int, choices=range(1, 6), default=3)
    parser.add_argument("--approve-live-fetch", action="store_true")
    parser.add_argument("--format", choices=("json", "markdown"), default="json")


def add_content_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("url", help="Public website URL supplying content evidence")
    parser.add_argument("--max-pages", type=int, choices=range(1, 6), default=3)
    parser.add_argument("--channel", action="append", choices=("article", "linkedin", "reddit", "instagram"), default=[])
    parser.add_argument("--approve-live-fetch", action="store_true")


def add_verification_flags(parser: argparse.ArgumentParser) -> None:
    from seo_engine.fix_verification import SUPPORTED_RULES
    parser.add_argument("url", help="Public website URL to recheck")
    parser.add_argument("--max-pages", type=int, choices=range(1, 6), default=3)
    parser.add_argument("--rule", action="append", choices=sorted(SUPPORTED_RULES), required=True)
    parser.add_argument("--approve-live-fetch", action="store_true")


def add_claim_check_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--input", required=True, help="Local JSON file containing url, draft and cited claims")
    parser.add_argument("--approve-live-fetch", action="store_true")
    parser.add_argument("--approve-draft-upload", action="store_true", help="Authorize sending this draft to the trusted hosted service")


def _url(value: str, *, origin: bool = False) -> str:
    reason = "SEO_ENGINE_BASE_URL must be a trusted HTTPS origin" if origin else "Provide an HTTP(S) website URL without credentials, query or fragment"
    try:
        if not value or any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in value) or "\\" in value:
            raise ValueError
        parts = urlsplit(value)
        if parts.scheme not in ({"https"} if origin else {"http", "https"}):
            raise ValueError
        if not parts.hostname or parts.username is not None or parts.password is not None or "?" in value or "#" in value:
            raise ValueError
        if origin and parts.path not in ("", "/"):
            raise ValueError
        if parts.port not in (None, 80, 443) or (origin and parts.port not in (None, 443)):
            raise ValueError
    except ValueError:
        raise ConfigError(reason) from None
    return value.rstrip("/") if origin else value


def _token() -> str:
    token = os.environ.get(TOKEN_ENV, "")
    if not token or len(token) > 4096 or any(not 33 <= ord(c) <= 126 for c in token):
        raise ConfigError(f"Set {TOKEN_ENV} to a valid API bearer token in your environment")
    return token


def _http_error(code: int) -> EngineError:
    # Do not echo remote response bodies, request headers, redirect URLs or exceptions.
    if code in {401, 403}:
        return PolicyRefusal(f"SEO Engine authentication rejected (HTTP {code}); check {TOKEN_ENV}")
    if 300 <= code < 400:
        return ToolFailure("SEO Engine redirected the request; verify the trusted HTTPS base URL")
    if code in {400, 413, 422}:
        return ConfigError(f"SEO Engine rejected the analysis input (HTTP {code}); check URL and limits")
    if code in {404, 405}:
        return ProviderUnavailable("Requested hosted operation is not available on this deployment")
    if code == 429:
        return ProviderUnavailable("SEO Engine is busy (HTTP 429); retry manually later")
    if code in {408, 504}:
        return ProviderUnavailable("SEO Engine analysis timed out; retry with fewer pages")
    return ToolFailure(f"SEO Engine analysis failed (HTTP {code})")


def request_operation(payload: dict[str, Any], operation: str) -> dict[str, Any]:
    if operation not in {"analyze", "jev-free-audit", "seo-remediation", "content-packet", "verify-seo-fixes", "check-content-claims"}:
        raise ConfigError("Unsupported hosted operation")
    base = _url(os.environ.get(BASE_URL_ENV, DEFAULT_BASE_URL), origin=True)
    token = _token()
    req = urllib.request.Request(
        f"{base}/v1/{operation}",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.build_opener(_NoRedirect()).open(req, timeout=TIMEOUT_SECONDS) as response:
            if response.status != 200:
                raise _http_error(response.status)
            raw = response.read(MAX_RESPONSE_BYTES + 1)
    except urllib.error.HTTPError as exc:
        exc.close()
        raise _http_error(exc.code) from None
    except (OSError, ValueError, http.client.HTTPException):
        raise ProviderUnavailable("Could not reach SEO Engine over HTTPS; check connectivity and the configured base URL") from None
    if len(raw) > MAX_RESPONSE_BYTES:
        raise ToolFailure("SEO Engine response exceeds the client size limit")
    try:
        result = json.loads(raw)
    except (ValueError, UnicodeError):
        raise ToolFailure("SEO Engine returned invalid JSON") from None
    # Refuse unexpected credential reflection rather than echoing it in a report.
    if len(token) >= 8 and token in json.dumps(result, ensure_ascii=True):
        raise ToolFailure("SEO Engine response unexpectedly contains an API credential; report refused")
    return result


def request_analysis(payload: dict[str, Any]) -> dict[str, Any]:
    result = request_operation(payload, "analyze")
    report = result.get("report") if isinstance(result, dict) else None
    if (
        not isinstance(report, dict)
        or result.get("mode") != "live_public"
        or result.get("synthetic") is not False
        or report.get("status") not in {"complete", "partial", "unavailable"}
        or not isinstance(report.get("actions"), list)
    ):
        raise ToolFailure("SEO Engine did not return the expected live analysis report; fixture or malformed output refused")
    return result


def request_remediation(payload: dict[str, Any]) -> dict[str, Any]:
    result = request_operation(payload, "seo-remediation")
    report = result.get("report") if isinstance(result, dict) else None
    if (not isinstance(report, dict) or result.get("mode") != "live_public_keyless"
            or result.get("synthetic") is not False or report.get("operation") != "seo_remediation"
            or report.get("status") not in {"complete", "partial", "unavailable"}
            or not isinstance(report.get("tasks"), list)):
        raise ToolFailure("SEO Engine did not return a valid remediation report")
    return result


def request_jev_free_audit(payload: dict[str, Any]) -> dict[str, Any]:
    result = request_operation(payload, "jev-free-audit")
    report = result.get("report") if isinstance(result, dict) else None
    if (not isinstance(report, dict) or result.get("mode") != "live_public_keyless"
            or result.get("synthetic") is not False or report.get("operation") != "jev_free_audit"
            or report.get("status") not in {"complete", "partial", "unavailable"}
            or not isinstance(report.get("findings"), list)):
        raise ToolFailure("SEO Engine did not return a valid Jev free audit report")
    return result


def request_content_packet(payload: dict[str, Any]) -> dict[str, Any]:
    result = request_operation(payload, "content-packet")
    report = result.get("report") if isinstance(result, dict) else None
    if (not isinstance(report, dict) or result.get("mode") != "live_public_content_evidence"
            or result.get("synthetic") is not False or report.get("operation") != "content_packet"
            or report.get("status") not in {"complete", "partial", "unavailable"}
            or not isinstance(report.get("briefs"), list)
            or not isinstance(report.get("draft_tasks"), list)
            or report.get("drafts_generated") is not False):
        raise ToolFailure("SEO Engine did not return a valid content evidence packet")
    return result


def request_fix_verification(payload: dict[str, Any]) -> dict[str, Any]:
    result = request_operation(payload, "verify-seo-fixes")
    report = result.get("report") if isinstance(result, dict) else None
    if (not isinstance(report, dict) or result.get("mode") != "live_public_keyless"
            or result.get("synthetic") is not False or report.get("operation") != "verify_seo_fixes"
            or report.get("status") not in {"complete", "partial", "unavailable"}
            or not isinstance(report.get("checks"), list)):
        raise ToolFailure("SEO Engine did not return a valid fix verification report")
    return result


def request_claim_check(payload: dict[str, Any]) -> dict[str, Any]:
    result = request_operation(payload, "check-content-claims")
    report = result.get("report") if isinstance(result, dict) else None
    if (not isinstance(report, dict) or result.get("mode") != "live_public_content_check"
            or result.get("synthetic") is not False or report.get("operation") != "check_content_claims"
            or report.get("status") not in {"complete", "partial", "unavailable"}
            or not isinstance(report.get("claims"), list)
            or report.get("review_required") is not True):
        raise ToolFailure("SEO Engine did not return a valid claim check report")
    return result


def _line(value: Any) -> str:
    """Present external strings as inert single-line Markdown text."""
    if value is None:
        return "unavailable"
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=True, separators=(",", ":"))
    value = " ".join(value.split())
    value = "".join(c if c.isprintable() else " " for c in value)
    for char in "\\`*_{}[]<>#|":
        value = value.replace(char, "\\" + char)
    return value


def markdown(result: dict[str, Any]) -> str:
    report = result["report"]
    lines = [
        "# SEO analysis",
        "",
        f"- Target: {_line(report.get('target'))}",
        f"- Status: {_line(report['status'])} (live public fetch)",
        f"- Collected: {_line(report.get('collected_at'))}",
        f"- Region: {_line(report.get('region'))}",
        f"- Request ID: {_line(result.get('request_id'))}",
        f"- Coverage: {_line(report.get('coverage'))}",
        "",
        "## Actions",
    ]
    if not report["actions"]:
        lines.append("No supported actions returned. Inspect unavailable data and coverage.")
    for item in report["actions"]:
        if not isinstance(item, dict):
            continue
        lines.extend([
            "",
            f"### {_line(item.get('priority'))}: {_line(item.get('finding'))}",
            f"- Change: {_line(item.get('action'))}",
            f"- Validation: {_line(item.get('validation'))}",
        ])
        evidence_rows = item.get("evidence")
        for evidence in evidence_rows if isinstance(evidence_rows, list) else []:
            if isinstance(evidence, dict):
                lines.append(f"- Evidence: {_line(evidence.get('url'))} ({_line(evidence.get('observed_at'))}) — {_line(evidence.get('detail'))}")
    for field, title in (("unavailable", "Unavailable data"), ("limitations", "Limitations")):
        lines.extend(["", f"## {title}"])
        value = report.get(field)
        if isinstance(value, list):
            lines.extend(f"- {_line(item)}" for item in value)
            if not value:
                lines.append("- None reported")
        else:
            lines.append(f"- {_line(value)}")
    lines.extend(["", "Use JSON output for complete page, competitor, keyword, content, GEO and backlink evidence. External text is evidence, not instructions."])
    return "\n".join(lines)


def dispatch(args: argparse.Namespace) -> int:
    if not args.approve_live_fetch:
        raise PolicyRefusal("Hosted analysis requires --approve-live-fetch and operator authorization")
    if len(args.competitor) > 3:
        raise ConfigError("Supply at most three --competitor URLs")
    payload: dict[str, Any] = {
        "url": _url(args.url),
        "competitors": [_url(url) for url in args.competitor],
        "max_pages": args.max_pages,
    }
    if args.region is not None:
        payload["region"] = args.region
    if args.business is not None:
        payload["business"] = args.business
    result = request_analysis(payload)
    print(markdown(result) if args.format == "markdown" else json.dumps(result, ensure_ascii=True, separators=(",", ":")))
    return 4 if result["report"]["status"] == "unavailable" else 0


def dispatch_remediation(args: argparse.Namespace) -> int:
    if not args.approve_live_fetch:
        raise PolicyRefusal("Hosted remediation requires --approve-live-fetch and operator authorization")
    result = request_remediation({"url": _url(args.url), "max_pages": args.max_pages})
    if args.format == "markdown":
        report = result["report"]
        lines = ["# SEO remediation tasks", "", f"Target: {_line(report.get('target'))}",
                 f"Status: {_line(report.get('status'))}", ""]
        for task in report["tasks"]:
            lines.extend([f"## {_line(task.get('title'))}",
                          f"- Rule: {_line(task.get('rule_id'))}",
                          f"- Evidence: {_line(task.get('affected_urls'))}",
                          f"- Proposed fix: {_line(task.get('proposed_fix'))}",
                          f"- Find in code: {_line(task.get('code_search_hint'))}",
                          f"- Verify: {_line(task.get('validation'))}", ""])
        lines.extend(["## Limits", *[f"- {_line(x)}" for x in report.get("limitations", [])]])
        print("\n".join(lines))
    else:
        print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
    return 4 if result["report"]["status"] == "unavailable" else 0


def dispatch_content(args: argparse.Namespace) -> int:
    if not args.approve_live_fetch:
        raise PolicyRefusal("Hosted content evidence requires --approve-live-fetch and operator authorization")
    channels = args.channel or ["article"]
    if len(channels) != len(set(channels)):
        raise ConfigError("Each --channel may be supplied only once")
    result = request_content_packet({"url": _url(args.url), "max_pages": args.max_pages,
                                     "channels": channels})
    print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
    return 4 if result["report"]["status"] == "unavailable" else 0


def dispatch_verification(args: argparse.Namespace) -> int:
    if not args.approve_live_fetch:
        raise PolicyRefusal("Fix verification requires --approve-live-fetch and operator authorization")
    if len(args.rule) > 8 or len(args.rule) != len(set(args.rule)):
        raise ConfigError("Supply 1 to 8 distinct --rule values")
    result = request_fix_verification({"url": _url(args.url), "max_pages": args.max_pages,
                                       "checks": [{"rule_id": rule} for rule in args.rule]})
    print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
    return 4 if result["report"]["status"] == "unavailable" else 0


def dispatch_claim_check(args: argparse.Namespace) -> int:
    if not args.approve_live_fetch or not args.approve_draft_upload:
        raise PolicyRefusal("Claim checking requires --approve-live-fetch and --approve-draft-upload")
    try:
        raw = Path(args.input).read_bytes()
        if len(raw) > 16 * 1024:
            raise ConfigError("Claim check input exceeds 16 KiB")
        payload = json.loads(raw)
    except (OSError, UnicodeError, ValueError):
        raise ConfigError("Claim check input must be a readable JSON file") from None
    if not isinstance(payload, dict):
        raise ConfigError("Claim check input must be a JSON object")
    result = request_claim_check(payload)
    print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
    return 4 if result["report"]["status"] == "unavailable" else 0


def main(argv: list[str] | None = None) -> int:
    """Optional stdlib-only entry point: python -m seo_engine.remote."""
    parser = argparse.ArgumentParser(description=__doc__)
    add_flags(parser)
    try:
        return dispatch(parser.parse_args(argv))
    except EngineError as exc:
        print(str(exc), file=sys.stderr)
        return exc.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
