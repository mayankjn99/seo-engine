"""Argparse CLI for the SEO engine."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

from seo_engine.access import build_access_register
from seo_engine.audit_html import audit_site
from seo_engine.config import load_config, resolve_path
from seo_engine.errors import EngineError
from seo_engine.extract import extract_pages
from seo_engine.fetch import fetch_urls
from seo_engine.gap import build_gap_report, load_extraction
from seo_engine.geo import build_geo_log
from seo_engine.io_util import read_json, read_url_list
from seo_engine.opportunities import build_opportunity_report
from seo_engine.paths import DEFAULT_CONFIG, DEFAULT_FIXTURE_DIR, REPO_ROOT
from seo_engine.pipeline import run_pipeline
from seo_engine.policy import require_paid_approval
from seo_engine.providers.paid_stub import collect_paid_backlinks, collect_paid_rank
from seo_engine.validate import validate_fixtures

COMMANDS = [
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
    if name in {"fetch", "extract", "audit"}:
        parser.add_argument("--urls", default=None)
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
    config = load_config(args.config)
    mode = args.mode or config.get("execution_mode") or "fixture"
    if args.approve_credentials:
        config.setdefault("approvals", {})["credentialed_access"] = True
    if args.approve_paid:
        config.setdefault("approvals", {})["paid_api"] = True
    fixture_dir = Path(args.fixture_dir).resolve() if args.fixture_dir else resolve_path(config, config.get("fixture_dir"))
    if fixture_dir is None:
        fixture_dir = DEFAULT_FIXTURE_DIR
    run_id = args.run_id or (Path(args.out).name if args.out else "run")
    out_dir = Path(args.out).resolve() if args.out else (REPO_ROOT / "artifacts" / "runs" / run_id)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.approve_paid and args.command in {"access", "run", "gap"}:
        # Paid adapters still refuse after the approval flag; they never invent rows.
        collect_paid_rank(approve_paid=True)
        collect_paid_backlinks(approve_paid=True)
        require_paid_approval(True, config)

    if args.command == "fetch":
        urls = _command_urls(args, fixture_dir, config, default_pack="own-site")
        fetch_urls(
            urls,
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_dir=_pack_dir(fixture_dir, args, default_pack="own-site"),
            approve_live_fetch=args.approve_live_fetch,
            no_cache=args.no_cache,
            target=(config.get("site") or {}).get("origin"),
        )
        print(out_dir / "fetch-record.json")
        return 0

    if args.command == "extract":
        pack = _pack_dir(fixture_dir, args, default_pack="competitors")
        urls = _command_urls(args, fixture_dir, config, default_pack=pack.name)
        source = args.set_source or ("fixture" if mode == "fixture" else "operator_list")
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
            target=(config.get("site") or {}).get("origin"),
        )
        print(out_dir / "extraction-record.json")
        return 0

    if args.command == "audit":
        pack = _pack_dir(fixture_dir, args, default_pack="own-site")
        urls = _command_urls(args, fixture_dir, config, default_pack="own-site")
        report = audit_site(
            urls,
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_dir=pack if mode == "fixture" else None,
            approve_live_fetch=args.approve_live_fetch,
            no_cache=args.no_cache,
            target=(config.get("site") or {}).get("origin"),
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
            payload = read_json(Path(args.gsc))
            gsc_rows = payload.get("rows") or payload.get("gsc_query_rows") or []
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
        build_access_register(
            out_dir=out_dir,
            run_id=run_id,
            execution_mode=mode,
            gsc_export=gsc,
            approve_paid=args.approve_paid,
            target=(config.get("site") or {}).get("origin"),
        )
        print(out_dir / "access-register.json")
        return 0

    if args.command == "geo":
        prompts = Path(args.prompts) if args.prompts else (fixture_dir / "geo" / "prompts.json")
        observations = Path(args.observations) if args.observations else (fixture_dir / "geo" / "observations.json")
        estimates = Path(args.estimates) if args.estimates else (fixture_dir / "geo" / "estimates.json")
        audit_path = Path(args.audit) if args.audit else None
        audit = read_json(audit_path) if audit_path else None
        extract = read_json(Path(args.extract)) if args.extract else None
        facts = Path(args.facts) if args.facts else resolve_path(config, config.get("facts_file"))
        html_dir = (audit_path.parent / "html") if audit_path else None
        build_geo_log(
            geo_mode=args.geo_mode,
            prompts_path=prompts,
            observations_path=observations,
            estimates_path=estimates if estimates.is_file() else None,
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
        record = validate_fixtures(
            fixture_root=fixture_dir,
            out_dir=out_dir,
            config=config,
            run_id=run_id,
        )
        print(out_dir / "validation-record.json")
        return 0 if record.get("_match") and not record.get("_failed") else 2

    if args.command == "run":
        if args.geo_mode == "authorized_provider":
            from seo_engine.errors import PolicyRefusal

            raise PolicyRefusal("GEO authorized_provider mode is refused until a real adapter exists")
        run_pipeline(
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_root=fixture_dir,
            approve_live_fetch=args.approve_live_fetch,
            no_cache=args.no_cache,
            geo_mode=args.geo_mode,
        )
        if mode == "fixture":
            record = validate_fixtures(
                fixture_root=fixture_dir,
                out_dir=out_dir,
                config=config,
                run_id=f"{run_id}-validate",
            )
            print(out_dir / "validation-record.json")
            if not record.get("_match") or record.get("_failed"):
                return 2
        print(out_dir)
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
) -> list[str]:
    if args.urls:
        return read_url_list(Path(args.urls))
    pack = _pack_dir(fixture_dir, args, default_pack)
    urls_file = pack / "urls.txt"
    if urls_file.is_file():
        return read_url_list(urls_file)
    competitor_file = resolve_path(config, config.get("competitor_urls_file"))
    if competitor_file and competitor_file.is_file() and default_pack == "competitors":
        return read_url_list(competitor_file)
    raise FileNotFoundError(f"No URL list found for {default_pack}")
