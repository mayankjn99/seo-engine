"""Ordered fixture pipeline."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.access import build_access_register
from seo_engine.audit_html import audit_site
from seo_engine.config import resolve_path
from seo_engine.errors import ConfigError
from seo_engine.extract import extract_pages
from seo_engine.gap import build_gap_report
from seo_engine.geo import build_geo_log
from seo_engine.io_util import read_url_list
from seo_engine.opportunities import build_opportunity_report
from seo_engine.paths import DEFAULT_FIXTURE_DIR, REPO_ROOT


def run_pipeline(
    *,
    mode: str,
    out_dir: Path,
    run_id: str,
    config: dict[str, Any],
    fixture_root: Path | None,
    approve_live_fetch: bool = False,
    no_cache: bool = False,
    geo_mode: str = "fixture",
) -> dict[str, Any]:
    fixture_root = fixture_root or DEFAULT_FIXTURE_DIR
    own_dir = fixture_root / "own-site" if (fixture_root / "own-site").is_dir() else fixture_root
    competitor_dir = fixture_root / "competitors" if (fixture_root / "competitors").is_dir() else fixture_root
    own_urls = _urls(own_dir / "urls.txt")
    competitor_urls = _urls(competitor_dir / "urls.txt")
    seeds = resolve_path(config, config.get("seed_queries_file")) or (fixture_root / "seeds.txt")
    facts = resolve_path(config, config.get("facts_file")) or (fixture_root / "facts.json")
    gsc = resolve_path(config, config.get("gsc_export_file")) or (fixture_root / "gsc-export.json")
    prompts = resolve_path(config, config.get("geo_prompts_file")) or (fixture_root / "geo" / "prompts.json")
    observations = resolve_path(config, config.get("geo_observations_file")) or (
        fixture_root / "geo" / "observations.json"
    )
    estimates = fixture_root / "geo" / "estimates.json"
    target = (config.get("site") or {}).get("origin")

    access_dir = out_dir / "access"
    audit_dir = out_dir / "audit"
    extract_dir = out_dir / "extract"
    gap_dir = out_dir / "gap"
    opp_dir = out_dir / "opportunities"
    geo_dir = out_dir / "geo"
    for path in (access_dir, audit_dir, extract_dir, gap_dir, opp_dir, geo_dir):
        path.mkdir(parents=True, exist_ok=True)

    access = build_access_register(
        out_dir=access_dir,
        run_id=run_id,
        execution_mode=mode,
        gsc_export=gsc if gsc and Path(gsc).is_file() else None,
        target=target,
    )
    audit = audit_site(
        own_urls,
        mode=mode,
        out_dir=audit_dir,
        run_id=run_id,
        config=config,
        fixture_dir=own_dir if mode == "fixture" else None,
        approve_live_fetch=approve_live_fetch,
        no_cache=no_cache,
        target=target,
    )
    own_extract = extract_pages(
        own_urls,
        mode=mode,
        out_dir=extract_dir,
        run_id=run_id,
        config=config,
        fixture_dir=own_dir if mode == "fixture" else None,
        competitor_set_source="own_site" if mode != "fixture" else "fixture",
        approve_live_fetch=approve_live_fetch,
        no_cache=no_cache,
        artifact_name="extraction-own.json",
        target=target,
    )
    competitor_extract = extract_pages(
        competitor_urls,
        mode=mode,
        out_dir=extract_dir,
        run_id=run_id,
        config=config,
        fixture_dir=competitor_dir if mode == "fixture" else None,
        competitor_set_source="fixture" if mode == "fixture" else "operator_list",
        approve_live_fetch=approve_live_fetch,
        no_cache=no_cache,
        artifact_name="extraction-competitors.json",
        target=target,
    )
    gap = build_gap_report(
        own=own_extract,
        competitors=competitor_extract,
        seeds_path=Path(seeds) if seeds else None,
        gsc_rows=access.get("gsc_query_rows") or [],
        out_dir=gap_dir,
        run_id=run_id,
        execution_mode=mode,
        fetched_urls=own_extract.get("urls") or [],
    )
    opportunities = build_opportunity_report(
        audit=audit,
        gap=gap,
        facts_path=Path(facts) if facts else None,
        out_dir=opp_dir,
        run_id=run_id,
        execution_mode=mode,
    )
    geo = build_geo_log(
        geo_mode=geo_mode,
        prompts_path=Path(prompts) if prompts else None,
        observations_path=Path(observations) if observations else None,
        estimates_path=estimates if estimates.is_file() else None,
        audit=audit,
        facts_path=Path(facts) if facts else None,
        out_dir=geo_dir,
        run_id=run_id,
        execution_mode=mode,
        extract=own_extract,
        html_dir=audit_dir / "html",
    )
    return {
        "access": access,
        "audit": audit,
        "extract_own": own_extract,
        "extract_competitors": competitor_extract,
        "gap": gap,
        "opportunities": opportunities,
        "geo": geo,
        "repo_root": str(REPO_ROOT),
    }


def _urls(path: Path) -> list[str]:
    if not path.is_file():
        raise ConfigError(f"Missing URL list: {path}")
    return read_url_list(path)
