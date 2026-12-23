"""Access register and optional GSC file import."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from seo_engine.envelope import empty_coverage, make_envelope, tool_identity, unavailable, utc_now
from seo_engine.io_util import write_json
from seo_engine.providers.gsc_export import load_gsc_export
from seo_engine.providers.paid_stub import collect_paid_backlinks, collect_paid_rank
from seo_engine.schema_validate import validate_instance

SOURCE_SPECS = [
    ("google_search_console", "first_party", "GSC OAuth unused. File import only when an export path is supplied."),
    ("ga4", "first_party", "Analytics attribution unused."),
    ("google_business_profile", "first_party", "Live GBP state unused. Manual checklist only."),
    ("bing_webmaster", "first_party", "Bing rows unused."),
    ("paid_rank", "paid", "No rank rows. Gap report leaves provider_rank_or_volume absent."),
    ("paid_backlinks", "paid", "No third-party backlink index."),
    ("crux_field_cwv", "hosted", "Field CWV unused. Lab Lighthouse remains the default when fixture JSON exists."),
    ("schema_validator", "hosted", "Hosted schema validation unused. Extraction is not validation."),
    ("geo_collector", "hosted", "Automated GEO collector unused. Fixture or manual logs only."),
    ("manual_local_listing_checklist", "manual", "Operator may complete a manual listing checklist later."),
    ("manual_brand_mentions", "manual", "Brand mentions stay operator notes."),
]


def build_access_register(
    *,
    out_dir: Path,
    run_id: str,
    execution_mode: str,
    gsc_export: Path | None,
    approve_paid: bool = False,
    target: str | None = None,
) -> dict[str, Any]:
    gsc = load_gsc_export(gsc_export, fixture=execution_mode == "fixture")
    paid_rank = collect_paid_rank(approve_paid=approve_paid)
    paid_links = collect_paid_backlinks(approve_paid=approve_paid)
    gsc_rows = gsc.get("rows") or []
    gsc_links = ((gsc.get("unknown_fields") or {}).get("links")) or []
    collected = utc_now() if gsc_rows else None
    # Fixture imports cannot establish live authorization or live evidence.
    effective_mode = "fixture" if gsc.get("execution_mode") == "fixture" else execution_mode

    sources = []
    for name, klass, without in SOURCE_SPECS:
        state = "unavailable"
        last = None
        if name == "google_search_console" and gsc_rows:
            state = "authorized" if effective_mode != "fixture" else "unavailable"
            # Fixture rows are labeled fixture; authorization stays unavailable without credentials.
            if effective_mode == "fixture":
                state = "unavailable"
                last = collected
            else:
                last = collected
        if name == "manual_local_listing_checklist":
            state = "unavailable"
        sources.append(
            {
                "source_name": name,
                "class": klass,
                "authorization_state": state,
                "last_successful_collection": last,
                "mvp_without_it": without,
            }
        )

    unavailable_fields = [
        unavailable("paid_rank", "paid_provider_absent", paid_rank.get("error")),
        unavailable("paid_backlinks", "paid_provider_absent", paid_links.get("error")),
        unavailable("geo_collector", "deferred", "No automated GEO collector"),
        unavailable("field_cwv", "paid_provider_absent", "CrUX unused"),
    ]
    if not gsc_rows:
        unavailable_fields.append(unavailable("gsc_query_row", "credential_absent", "GSC export absent"))

    artifact = make_envelope(
        artifact_type="access_register",
        run_id=run_id,
        execution_mode=effective_mode,
        tools=[
            tool_identity("seo_engine.access", "access", version="0.1.0"),
            tool_identity("gsc-file-import", "gsc", version="0.1.0", invoked_as="manual" if gsc_export else "not_run"),
            tool_identity("paid-stub", "paid_rank", invoked_as="not_run"),
        ],
        coverage=empty_coverage(["Access register lists optional sources. Missing sources stay unavailable."]),
        unavailable_fields=unavailable_fields,
        limitations=[
            "Paid stubs return refused/unavailable and zero rows.",
            "Missing ranks are null, not zero.",
            "GSC login is not implemented.",
        ],
        target=target,
        evidence_tag="fixture" if effective_mode == "fixture" else "unavailable",
    )
    artifact["sources"] = sources
    artifact["gsc_query_rows"] = gsc_rows
    artifact["gsc_link_rows"] = gsc_links
    validate_instance(artifact, "access-register.schema.json")
    write_json(out_dir / "access-register.json", artifact)
    artifact["_paid_rank"] = paid_rank
    artifact["_paid_backlinks"] = paid_links
    return artifact
