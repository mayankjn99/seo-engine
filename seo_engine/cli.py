"""Argparse CLI for the SEO engine."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from seo_engine.access import build_access_register
from seo_engine.audit_html import audit_site
from seo_engine.config import load_config, resolve_path
from seo_engine.errors import ConfigError, EngineError, PolicyRefusal
from seo_engine.extract import extract_pages
from seo_engine.fetch import fetch_urls
from seo_engine.gap import build_gap_report, load_extraction
from seo_engine.geo import build_geo_log
from seo_engine.io_util import read_json, read_url_list
from seo_engine.opportunities import build_opportunity_report
from seo_engine.paths import DEFAULT_CONFIG, DEFAULT_FIXTURE_DIR, default_run_dir
from seo_engine.pipeline import (
    LIVE_FIXTURE_REFUSAL,
    assert_live_target,
    assert_live_urls,
    is_fixture_host,
    resolve_live_run_urls,
    run_pipeline,
)
from seo_engine.policy import require_paid_approval
from seo_engine.providers.paid_stub import collect_paid_backlinks, collect_paid_rank
from seo_engine.telemetry import approval_category, operation_span, session_scope
from seo_engine.validate import validate_fixtures

COMMANDS = [
    "init", "analyze", "remote", "remediation", "content", "verify-fixes", "check-claims", "capabilities", "doctor",
    "inference",
    "discover",
    "fetch",
    "extract",
    "audit",
    "gap",
    "opportunities",
    "access",
    "geo",
    "validate",
    "run",
]


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "command", None):
        parser.print_help()
        return 2
    try:
        return _dispatch(args)
    except EngineError as exc:
        print(str(exc), file=sys.stderr)
        return exc.exit_code
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        print("Invalid JSON input", file=sys.stderr)
        return 2
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 2


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="seo-engine",
        description="Fixture-first SEO/GEO engine. Live fetch requires --approve-live-fetch.",
    )
    sub = parser.add_subparsers(dest="command")
    for name in COMMANDS:
        command = sub.add_parser(name, help=f"{name} command")
        if name == "remote":
            from seo_engine.remote import add_flags
            add_flags(command)
            continue
        if name == "remediation":
            from seo_engine.remote import add_remediation_flags
            add_remediation_flags(command)
            continue
        if name == "content":
            from seo_engine.remote import add_content_flags
            add_content_flags(command)
            continue
        if name == "verify-fixes":
            from seo_engine.remote import add_verification_flags
            add_verification_flags(command)
            continue
        if name == "check-claims":
            from seo_engine.remote import add_claim_check_flags
            add_claim_check_flags(command)
            continue
        _add_global_flags(command)
        _add_command_flags(name, command)
    return parser


def _add_global_flags(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--config", default=str(DEFAULT_CONFIG))
    parser.add_argument("--mode", choices=["fixture", "live_public", "live_credentialed"], default=None)
    parser.add_argument("--out", default=None)
    parser.add_argument("--fixture-dir", default=None)
    parser.add_argument("--approve-live-fetch", action="store_true")
    parser.add_argument("--approve-credentials", action="store_true")
    parser.add_argument("--approve-paid", action="store_true")
    parser.add_argument("--no-cache", action="store_true")
    parser.add_argument("--run-id", default=None)


def _add_command_flags(name: str, parser: argparse.ArgumentParser) -> None:
    if name == "init":
        parser.add_argument("--site", required=True)
        parser.add_argument("--region", default=None)
    if name == "analyze":
        parser.add_argument("--resume", metavar="RESULT_JSON")
        parser.add_argument("--discovery-input")
        parser.add_argument("--authority-input")
        parser.add_argument("--inference-task")
    if name == "inference":
        parser.add_argument("action", choices=["fallback", "packet", "resume", "mock-byok"])
        parser.add_argument("--input", required=True, help="Task JSON, or result JSON for resume")
        parser.add_argument("--mock-response", help="Local mock response JSON")
        parser.add_argument("--key-env", help="Environment variable containing mock credential")
        parser.add_argument("--approve-mock", action="store_true", help="Explicitly authorize the mock test")
        parser.add_argument("--packet-dir", help="Local packet directory (required for packet and resume)")
    if name == "discover":
        parser.add_argument("--input", required=True, help="JSON fixture/import/local-agent packet")
        parser.add_argument("--own-url", required=True)
    if name in {"fetch", "extract", "audit", "run"}:
        parser.add_argument("--urls", default=None)
    if name == "run":
        parser.add_argument("--competitor-urls", default=None)
    if name == "extract":
        parser.add_argument("--set-source", default=None, choices=["operator_list", "own_site", "fixture"])
    if name == "gap":
        parser.add_argument("--own", required=False)
        parser.add_argument("--competitors", required=False)
        parser.add_argument("--seeds", default=None)
        parser.add_argument("--gsc", default=None)
    if name == "opportunities":
        parser.add_argument("--audit", default=None)
        parser.add_argument("--gap", default=None)
        parser.add_argument("--facts", default=None)
    if name == "access":
        parser.add_argument("--gsc-export", default=None)
    if name == "geo":
        parser.add_argument("--geo-mode", choices=["fixture", "manual", "authorized_provider"], default="fixture")
        parser.add_argument("--prompts", default=None)
        parser.add_argument("--observations", default=None)
        parser.add_argument("--estimates", default=None)
        parser.add_argument("--audit", default=None)
        parser.add_argument("--facts", default=None)
        parser.add_argument("--extract", default=None)
    if name == "run":
        parser.add_argument("--geo-mode", choices=["fixture", "manual", "authorized_provider"], default="fixture")


def _dispatch(args: argparse.Namespace) -> int:
    if args.command == "remote":
        from seo_engine.remote import dispatch
        return dispatch(args)
    if args.command == "remediation":
        from seo_engine.remote import dispatch_remediation
        return dispatch_remediation(args)
    if args.command == "content":
        from seo_engine.remote import dispatch_content
        return dispatch_content(args)
    if args.command == "verify-fixes":
        from seo_engine.remote import dispatch_verification
        return dispatch_verification(args)
    if args.command == "check-claims":
        from seo_engine.remote import dispatch_claim_check
        return dispatch_claim_check(args)
    if args.command in {"capabilities", "doctor"}:
        print(json.dumps({"fixture_pipeline": "available", "live_analyze": "unavailable", "resume": "local packet results", "discovery": "fixture import", "authority": "fixture import", "inference": "local packet and deterministic fallback"}))
        return 0
    if args.command == "init":
        from seo_engine.io_util import write_json
        from seo_engine.config import DEFAULTS
        if not args.out:
            raise ConfigError("init requires --out")
        config = dict(DEFAULTS)
        config["site"] = {"origin": args.site, "label": args.region}
        write_json(Path(args.out), config)
        print(args.out)
        return 0
    if args.command == "analyze":
        from seo_engine.analyze import analyze
        if args.resume:
            from seo_engine.inference import resume_packet
            if not args.out:
                raise ConfigError("analyze --resume requires --out")
            result = resume_packet(Path(args.out) / "inference", read_json(Path(args.resume)))
            from seo_engine.analyze import record_resume
            record_resume(Path(args.out), result)
            print(Path(args.out) / "inference" / "result.json")
            return 0
        config = load_config(args.config)
        mode = args.mode or config.get("execution_mode")
        if mode != "fixture":
            raise PolicyRefusal("Analyze currently supports fixture mode only")
        if not args.out:
            raise ConfigError("analyze requires --out")
        out = Path(args.out).resolve()
        fixture = Path(args.fixture_dir).resolve() if args.fixture_dir else (resolve_path(config, config.get("fixture_dir")) or DEFAULT_FIXTURE_DIR)
        analyze(config=config, fixture_dir=fixture, out_dir=out, run_id=args.run_id or out.name, discovery_input=args.discovery_input or config.get("discovery_input"), authority_input=args.authority_input or config.get("authority_input"), inference_task=args.inference_task or config.get("inference_task"))
        print(out / "report.md")
        return 4
    if args.command == "inference":
        from seo_engine.inference import deterministic_fallback, write_packet, resume_packet
        if args.action in {"packet", "resume"} and not args.packet_dir:
            raise ConfigError("--packet-dir is required for packet and resume")
        value = read_json(Path(args.input))
        if args.action == "fallback":
            print(json.dumps(deterministic_fallback(value), sort_keys=True))
            return 4
        if args.action == "mock-byok":
            from seo_engine.providers.inference_byok import infer_mock
            if not args.mock_response or not args.key_env or not args.approve_mock:
                raise ConfigError("mock-byok requires --mock-response, --key-env and --approve-mock")
            response = Path(args.mock_response).read_text(encoding="utf-8")
            def transport(_task: str, **_kwargs: Any) -> str:
                return response
            transport.mock_only = True
            try:
                result = infer_mock(value, transport=transport, key_env=args.key_env,
                                    scope_approved=True, cost_approved=True, sharing_approved=True,
                                    max_calls=1, max_tokens=1024, max_cost_usd=1, timeout_seconds=30)
            except ValueError as exc:
                raise ConfigError(str(exc)) from exc
            print(json.dumps(result, sort_keys=True))
            return 0
        if args.action == "packet":
            print(write_packet(args.packet_dir, value))
            return 0
        print(json.dumps(resume_packet(args.packet_dir, value), sort_keys=True))
        return 0
    config = load_config(args.config)
    mode = args.mode or config.get("execution_mode") or "fixture"
    if args.mode and config.get("execution_mode") and args.mode != config.get("execution_mode"):
        if args.mode != "fixture" and config.get("execution_mode") == "fixture":
            # CLI --mode wins, but live execution still cannot inherit fixture defaults.
            pass
        elif args.mode == "fixture" and config.get("execution_mode") != "fixture":
            raise PolicyRefusal("Mode mismatch: --mode fixture cannot run a live execution_mode config")
    if args.approve_credentials:
        config.setdefault("approvals", {})["credentialed_access"] = True
    if args.approve_paid:
        config.setdefault("approvals", {})["paid_api"] = True
    fixture_dir = Path(args.fixture_dir).resolve() if args.fixture_dir else resolve_path(config, config.get("fixture_dir"))
    if fixture_dir is None:
        fixture_dir = DEFAULT_FIXTURE_DIR
    run_id = args.run_id or (Path(args.out).name if args.out else "run")
    out_dir = Path(args.out).resolve() if args.out else default_run_dir(run_id)
    out_dir.mkdir(parents=True, exist_ok=True)
    approval = approval_category(
        mode=mode,
        approve_live_fetch=args.approve_live_fetch,
        approve_credentials=args.approve_credentials,
        approve_paid=args.approve_paid,
    )

    with session_scope(out_dir=out_dir, run_id=run_id, mode=mode, approval=approval):
        with operation_span(
            operation=f"cli.{args.command}",
            task_id=run_id,
            input_value={"command": args.command, "mode": mode, "config": str(args.config)},
            provider_version="0.1.0",
        ) as span:
            code = _dispatch_command(args, config, mode, fixture_dir, run_id, out_dir)
            span["output_value"] = {"exit_code": code}
            if code == 4:
                span["status"] = "partial"
            elif code != 0:
                span["status"] = "error"
                span["error"] = f"exit_{code}"
            return code


def _dispatch_command(
    args: argparse.Namespace,
    config: dict[str, Any],
    mode: str,
    fixture_dir: Path,
    run_id: str,
    out_dir: Path,
) -> int:
    if args.command == "discover":
        from seo_engine.discovery import discover
        from seo_engine.io_util import write_json
        result = discover(read_json(Path(args.input)), args.own_url)
        write_json(out_dir / "discovery.json", result)
        print(out_dir / "discovery.json")
        return 4 if result["status"] != "ok" else 0

    if args.approve_paid and args.command in {"access", "run", "gap"}:
        collect_paid_rank(approve_paid=True)
        collect_paid_backlinks(approve_paid=True)
        require_paid_approval(True, config)

    target = (config.get("site") or {}).get("origin")
    if mode != "fixture" and args.command in {"fetch", "extract", "audit", "run"}:
        assert_live_target(target)

    if args.command == "fetch":
        urls = _command_urls(args, fixture_dir, config, default_pack="own-site", mode=mode)
        with operation_span(
            operation="fetch",
            task_id=f"{run_id}-fetch",
            input_value={"url_count": len(urls), "mode": mode},
            provider_version="0.1.0",
            count=len(urls),
        ) as fetch_span:
            fetch_record = fetch_urls(
                urls,
                mode=mode,
                out_dir=out_dir,
                run_id=run_id,
                config=config,
                fixture_dir=_pack_dir(fixture_dir, args, default_pack="own-site"),
                approve_live_fetch=args.approve_live_fetch,
                no_cache=args.no_cache,
                target=target,
            )
            coverage = fetch_record.get("coverage") or {}
            fetch_span["count"] = int(coverage.get("urls_fetched") or 0)
            fetch_span["bytes"] = sum(int(item.get("bytes") or 0) for item in fetch_record.get("fetches") or [])
            fetch_span["cache_hit"] = any(bool(item.get("cache_hit")) for item in fetch_record.get("fetches") or [])
            fetch_span["output_value"] = {
                "urls_fetched": coverage.get("urls_fetched"),
                "urls_failed": coverage.get("urls_failed"),
            }
            if int(coverage.get("urls_failed") or 0) or int(coverage.get("urls_skipped_robots") or 0):
                fetch_span["status"] = "partial"
        print(out_dir / "fetch-record.json")
        return 0

    if args.command == "extract":
        pack = _pack_dir(fixture_dir, args, default_pack="competitors")
        urls = _command_urls(args, fixture_dir, config, default_pack=pack.name, mode=mode)
        source = args.set_source or ("fixture" if mode == "fixture" else "operator_list")
        if mode != "fixture" and source == "fixture":
            raise PolicyRefusal("Live extract cannot use competitor_set_source fixture")
        extract_pages(
            urls,
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_dir=pack if mode == "fixture" else None,
            competitor_set_source=source,
            approve_live_fetch=args.approve_live_fetch,
            no_cache=args.no_cache,
            target=target,
        )
        print(out_dir / "extraction-record.json")
        return 0

    if args.command == "audit":
        pack = _pack_dir(fixture_dir, args, default_pack="own-site")
        urls = _command_urls(args, fixture_dir, config, default_pack="own-site", mode=mode)
        report = audit_site(
            urls,
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_dir=pack if mode == "fixture" else None,
            approve_live_fetch=args.approve_live_fetch,
            no_cache=args.no_cache,
            target=target,
        )
        print(out_dir / "audit-report.json")
        if report.get("_partial"):
            return 4
        lab_unavailable = any(item.get("field") == "lab_metrics" for item in report.get("unavailable") or [])
        if lab_unavailable and mode != "fixture":
            return 4
        return 0

    if args.command == "gap":
        own_path = Path(args.own) if args.own else out_dir / "extraction-own.json"
        comp_path = Path(args.competitors) if args.competitors else out_dir / "extraction-competitors.json"
        seeds = Path(args.seeds) if args.seeds else resolve_path(config, config.get("seed_queries_file"))
        gsc_rows = []
        if args.gsc:
            from seo_engine.providers.gsc_export import parse_gsc_export
            payload = read_json(Path(args.gsc))
            if isinstance(payload, dict) and "gsc_query_rows" in payload:
                if "fixture" in payload and not isinstance(payload["fixture"], bool):
                    raise ConfigError("GSC fixture flag must be boolean")
                payload = {"rows": payload["gsc_query_rows"], "links": payload.get("gsc_link_rows", []),
                           "fixture": payload.get("fixture", False) or payload.get("execution_mode") == "fixture"}
            gsc_rows = parse_gsc_export(payload, fixture=mode == "fixture")["rows"]
        build_gap_report(
            own=load_extraction(own_path),
            competitors=load_extraction(comp_path),
            seeds_path=seeds,
            gsc_rows=gsc_rows,
            out_dir=out_dir,
            run_id=run_id,
            execution_mode=mode,
        )
        print(out_dir / "gap-report.json")
        return 0

    if args.command == "opportunities":
        audit = read_json(Path(args.audit))
        gap = read_json(Path(args.gap))
        facts = Path(args.facts) if args.facts else resolve_path(config, config.get("facts_file"))
        build_opportunity_report(
            audit=audit,
            gap=gap,
            facts_path=facts,
            out_dir=out_dir,
            run_id=run_id,
            execution_mode=mode,
        )
        print(out_dir / "opportunity-report.json")
        return 0

    if args.command == "access":
        gsc = Path(args.gsc_export) if args.gsc_export else resolve_path(config, config.get("gsc_export_file"))
        if mode == "fixture" and gsc is None:
            candidate = fixture_dir / "gsc-export.json"
            gsc = candidate if candidate.is_file() else None
        with operation_span(
            operation="access",
            task_id=f"{run_id}-access",
            input_value={"mode": mode, "has_gsc": bool(gsc)},
            provider_version="0.1.0",
        ) as access_span:
            access = build_access_register(
                out_dir=out_dir,
                run_id=run_id,
                execution_mode=mode,
                gsc_export=gsc,
                approve_paid=args.approve_paid,
                target=target,
            )
            access_span["output_value"] = {
                "source_count": len(access.get("sources") or []),
                "evidence_tag": access.get("evidence_tag"),
            }
            access_span["count"] = len(access.get("sources") or [])
        print(out_dir / "access-register.json")
        return 0

    if args.command == "geo":
        prompts, observations, estimates = _geo_paths(args, fixture_dir, config, mode)
        audit_path = Path(args.audit) if args.audit else None
        audit = read_json(audit_path) if audit_path else None
        extract = read_json(Path(args.extract)) if args.extract else None
        facts = Path(args.facts) if args.facts else resolve_path(config, config.get("facts_file"))
        html_dir = (audit_path.parent / "html") if audit_path else None
        build_geo_log(
            geo_mode=args.geo_mode if mode == "fixture" else ("manual" if args.geo_mode == "fixture" else args.geo_mode),
            prompts_path=prompts,
            observations_path=observations,
            estimates_path=estimates,
            audit=audit,
            facts_path=facts,
            out_dir=out_dir,
            run_id=run_id,
            execution_mode=mode,
            approve_credentials=args.approve_credentials,
            extract=extract,
            html_dir=html_dir,
        )
        print(out_dir / "geo-prompt-log.json")
        return 0

    if args.command == "validate":
        with operation_span(
            operation="validate",
            task_id=f"{run_id}-validate",
            input_value={"fixture_root": str(fixture_dir)},
            provider_version="0.1.0",
        ) as validate_span:
            record = validate_fixtures(
                fixture_root=fixture_dir,
                out_dir=out_dir,
                config=config,
                run_id=run_id,
            )
            validate_span["output_value"] = {
                "match": bool(record.get("_match")),
                "failed": bool(record.get("_failed")),
            }
        print(out_dir / "validation-record.json")
        return 0 if record.get("_match") and not record.get("_failed") else 2

    if args.command == "run":
        if args.geo_mode == "authorized_provider":
            raise PolicyRefusal("GEO authorized_provider mode is refused until a real adapter exists")
        own_urls = None
        competitor_urls = None
        if mode != "fixture":
            if args.urls:
                own_urls = read_url_list(Path(args.urls))
            if getattr(args, "competitor_urls", None):
                competitor_urls = read_url_list(Path(args.competitor_urls))
            own_urls, competitor_urls = resolve_live_run_urls(
                config=config,
                fixture_root=fixture_dir,
                own_urls=own_urls,
                competitor_urls=competitor_urls,
            )
        result = run_pipeline(
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_root=fixture_dir,
            approve_live_fetch=args.approve_live_fetch,
            no_cache=args.no_cache,
            geo_mode=args.geo_mode,
            own_urls=own_urls,
            competitor_urls=competitor_urls,
        )
        if mode == "fixture":
            with operation_span(
                operation="validate",
                task_id=f"{run_id}-validate",
                input_value={"fixture_root": str(fixture_dir)},
                provider_version="0.1.0",
            ) as validate_span:
                record = validate_fixtures(
                    fixture_root=fixture_dir,
                    out_dir=out_dir,
                    config=config,
                    run_id=f"{run_id}-validate",
                )
                validate_span["output_value"] = {
                    "match": bool(record.get("_match")),
                    "failed": bool(record.get("_failed")),
                }
            print(out_dir / "validation-record.json")
            if not record.get("_match") or record.get("_failed"):
                return 2
        print(out_dir)
        if mode != "fixture" and (result.get("audit") or {}).get("_partial"):
            return 4
        return 0

    return 2


def _pack_dir(fixture_dir: Path, args: argparse.Namespace, default_pack: str) -> Path:
    if (fixture_dir / "manifest.json").is_file():
        return fixture_dir
    candidate = fixture_dir / default_pack
    if candidate.is_dir():
        return candidate
    return fixture_dir


def _command_urls(
    args: argparse.Namespace,
    fixture_dir: Path,
    config: dict[str, Any],
    default_pack: str,
    mode: str,
) -> list[str]:
    if args.urls:
        urls = read_url_list(Path(args.urls))
        if mode != "fixture":
            assert_live_urls(urls, fixture_root=fixture_dir)
            _assert_url_file_not_malicious(Path(args.urls), fixture_dir)
        return urls
    if mode != "fixture":
        raise PolicyRefusal("Live commands refuse fixture URL lists. Supply explicit real --urls.")
    pack = _pack_dir(fixture_dir, args, default_pack)
    urls_file = pack / "urls.txt"
    if urls_file.is_file():
        return read_url_list(urls_file)
    competitor_file = resolve_path(config, config.get("competitor_urls_file"))
    if competitor_file and competitor_file.is_file() and default_pack == "competitors":
        return read_url_list(competitor_file)
    raise FileNotFoundError(f"No URL list found for {default_pack}")


def _assert_url_file_not_malicious(path: Path, fixture_dir: Path) -> None:
    try:
        resolved = path.resolve()
    except OSError as exc:
        raise PolicyRefusal(f"Unreadable URL file: {path}") from exc
    text = str(resolved)
    if ".." in path.parts:
        # Traversal is allowed only after resolving; fixture hosts are still refused later.
        pass
    lowered = text.lower()
    if resolved.is_symlink():
        raise PolicyRefusal(f"Live URL file must not be a symlink: {path}")
    if not resolved.is_file():
        raise FileNotFoundError(f"URL list not found: {path}")
    urls = read_url_list(resolved)
    if any(is_fixture_host(url) for url in urls):
        raise PolicyRefusal(LIVE_FIXTURE_REFUSAL)
    _ = lowered
    _ = fixture_dir


def _geo_paths(
    args: argparse.Namespace,
    fixture_dir: Path,
    config: dict[str, Any],
    mode: str,
) -> tuple[Path | None, Path | None, Path | None]:
    if mode == "fixture":
        prompts = Path(args.prompts) if args.prompts else (fixture_dir / "geo" / "prompts.json")
        observations = Path(args.observations) if args.observations else (fixture_dir / "geo" / "observations.json")
        estimates = Path(args.estimates) if args.estimates else (fixture_dir / "geo" / "estimates.json")
        return prompts, observations, estimates if estimates.is_file() else None
    prompts = Path(args.prompts) if args.prompts else resolve_path(config, config.get("geo_prompts_file"))
    observations = Path(args.observations) if args.observations else resolve_path(
        config, config.get("geo_observations_file")
    )
    estimates = Path(args.estimates) if args.estimates else None
    return prompts, observations, estimates
