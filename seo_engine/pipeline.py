"""Ordered fixture pipeline."""

from __future__ import annotations

from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from seo_engine.access import build_access_register
from seo_engine.audit_html import audit_site
from seo_engine.config import resolve_path
from seo_engine.errors import ConfigError, PolicyRefusal
from seo_engine.extract import extract_pages
from seo_engine.gap import build_gap_report
from seo_engine.geo import build_geo_log
from seo_engine.io_util import read_url_list
from seo_engine.opportunities import build_opportunity_report
from seo_engine.paths import DEFAULT_FIXTURE_DIR, REPO_ROOT
from seo_engine.telemetry import operation_span

FIXTURE_HOST_MARKERS = (
    "own.example.test",
    "competitor.example.test",
    "bench.example.test",
)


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
    own_urls: list[str] | None = None,
    competitor_urls: list[str] | None = None,
) -> dict[str, Any]:
    with operation_span(
        operation="run",
        task_id=run_id,
        input_value={"mode": mode, "own_urls": own_urls or [], "competitor_urls": competitor_urls or []},
        provider_version="0.1.0",
    ) as span:
        result = _run_pipeline(
            mode=mode,
            out_dir=out_dir,
            run_id=run_id,
            config=config,
            fixture_root=fixture_root,
            approve_live_fetch=approve_live_fetch,
            no_cache=no_cache,
            geo_mode=geo_mode,
            own_urls=own_urls,
            competitor_urls=competitor_urls,
        )
        span["output_value"] = {
            "audit_partial": bool((result.get("audit") or {}).get("_partial")),
            "own_pages": len((result.get("extract_own") or {}).get("pages") or []),
        }
        if (result.get("audit") or {}).get("_partial"):
            span["status"] = "partial"
        return result


def _run_pipeline(
    *,
    mode: str,
    out_dir: Path,
    run_id: str,
    config: dict[str, Any],
    fixture_root: Path | None,
    approve_live_fetch: bool = False,
    no_cache: bool = False,
    geo_mode: str = "fixture",
    own_urls: list[str] | None = None,
    competitor_urls: list[str] | None = None,
) -> dict[str, Any]:
    fixture_root = fixture_root or DEFAULT_FIXTURE_DIR
    own_dir = fixture_root / "own-site" if (fixture_root / "own-site").is_dir() else fixture_root
    competitor_dir = fixture_root / "competitors" if (fixture_root / "competitors").is_dir() else fixture_root
    if mode == "fixture":
        own_urls = own_urls or _urls(own_dir / "urls.txt")
        competitor_urls = competitor_urls or (_urls(competitor_dir / "urls.txt") if competitor_dir != own_dir and (competitor_dir / "urls.txt").is_file() else [])
    else:
        own_urls, competitor_urls = resolve_live_run_urls(
            config=config,
            fixture_root=fixture_root,
            own_urls=own_urls,
            competitor_urls=competitor_urls,
        )
    seeds = resolve_path(config, config.get("seed_queries_file")) or (fixture_root / "seeds.txt" if mode == "fixture" else None)
    facts = resolve_path(config, config.get("facts_file")) or (fixture_root / "facts.json" if mode == "fixture" else None)
    gsc = resolve_path(config, config.get("gsc_export_file")) or (fixture_root / "gsc-export.json" if mode == "fixture" else None)
    if mode == "fixture":
        prompts = resolve_path(config, config.get("geo_prompts_file")) or (fixture_root / "geo" / "prompts.json")
        observations = resolve_path(config, config.get("geo_observations_file")) or (
            fixture_root / "geo" / "observations.json"
        )
        estimates = fixture_root / "geo" / "estimates.json"
    else:
        prompts = resolve_path(config, config.get("geo_prompts_file"))
        observations = resolve_path(config, config.get("geo_observations_file"))
        estimates = None
    target = (config.get("site") or {}).get("origin")
    if mode != "fixture":
        assert_live_target(target)

    access_dir = out_dir / "access"
    audit_dir = out_dir / "audit"
    extract_dir = out_dir / "extract"
    gap_dir = out_dir / "gap"
    opp_dir = out_dir / "opportunities"
    geo_dir = out_dir / "geo"
    for path in (access_dir, audit_dir, extract_dir, gap_dir, opp_dir, geo_dir):
        path.mkdir(parents=True, exist_ok=True)

    with operation_span(
        operation="access",
        task_id=f"{run_id}-access",
        input_value={"mode": mode, "has_gsc": bool(gsc and Path(gsc).is_file())},
        provider_version="0.1.0",
    ) as access_span:
        access = build_access_register(
            out_dir=access_dir,
            run_id=run_id,
            execution_mode=mode,
            gsc_export=gsc if gsc and Path(gsc).is_file() else None,
            target=target,
        )
        access_span["output_value"] = {
            "source_count": len(access.get("sources") or []),
            "gsc_rows": len(access.get("gsc_query_rows") or []),
            "evidence_tag": access.get("evidence_tag"),
        }
        access_span["count"] = len(access.get("sources") or [])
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
    geo = None
    if prompts and Path(prompts).is_file() and observations and Path(observations).is_file():
        geo = build_geo_log(
            geo_mode=geo_mode if mode == "fixture" else ("manual" if geo_mode == "fixture" else geo_mode),
            prompts_path=Path(prompts) if prompts else None,
            observations_path=Path(observations) if observations else None,
            estimates_path=estimates if estimates and Path(estimates).is_file() else None,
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


def is_fixture_host(url: str | None) -> bool:
    if not url:
        return False
    host = (urlparse(url).hostname or "").lower()
    if not host:
        return False
    if host.endswith(".example.test") or host == "example.test":
        return True
    return any(marker == host or host.endswith("." + marker) for marker in FIXTURE_HOST_MARKERS)


LIVE_FIXTURE_REFUSAL = (
    "Live execution refuses fixture targets and fixture URL lists. "
    "Supply explicit real URLs with non-fixture hosts."
)


def assert_live_target(target: str | None) -> None:
    if target and is_fixture_host(target):
        raise PolicyRefusal(LIVE_FIXTURE_REFUSAL)


def assert_live_urls(urls: list[str], *, fixture_root: Path | None = None) -> None:
    if not urls:
        raise ConfigError("Live run requires explicit real --urls or a live URL file")
    for url in urls:
        if is_fixture_host(url):
            raise PolicyRefusal(LIVE_FIXTURE_REFUSAL)
        lowered = url.lower()
        if "own.example.test" in lowered or "competitor.example.test" in lowered:
            raise PolicyRefusal(LIVE_FIXTURE_REFUSAL)


def resolve_live_run_urls(
    *,
    config: dict[str, Any],
    fixture_root: Path | None,
    own_urls: list[str] | None,
    competitor_urls: list[str] | None,
) -> tuple[list[str], list[str]]:
    resolved_own = list(own_urls or [])
    resolved_competitors = list(competitor_urls or [])
    if not resolved_own:
        raise ConfigError(
            "Live run refuses fixture URL lists. Supply explicit real --urls or a live URL file with non-fixture hosts."
        )
    if not resolved_competitors:
        competitor_file = resolve_path(config, config.get("competitor_urls_file"))
        if competitor_file and competitor_file.is_file():
            candidate = read_url_list(competitor_file)
            if any(is_fixture_host(url) for url in candidate) or _path_inside_fixtures(competitor_file, fixture_root):
                raise PolicyRefusal(
                    "Live run refuses fixture competitor URL files. Supply explicit real competitor URLs."
                )
            resolved_competitors = candidate
    assert_live_urls(resolved_own, fixture_root=fixture_root)
    if resolved_competitors:
        assert_live_urls(resolved_competitors, fixture_root=fixture_root)
    return resolved_own, resolved_competitors


def _path_inside_fixtures(path: Path, fixture_root: Path | None) -> bool:
    try:
        resolved = path.resolve()
    except OSError:
        return True
    roots = []
    if fixture_root is not None:
        roots.append(fixture_root.resolve())
    roots.append(DEFAULT_FIXTURE_DIR.resolve())
    for root in roots:
        try:
            resolved.relative_to(root)
            return True
        except ValueError:
            continue
    return False
