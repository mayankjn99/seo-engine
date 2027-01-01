"""Turn observed Jev page findings into code-agent fix and verification tasks."""
from __future__ import annotations

import hashlib
import json

from seo_engine.jev_audit import run_jev_audit


RULE_GUIDANCE = {
    "canonical_missing": ("Find route metadata, canonical helpers and URL normalization.",
                          "Fetch each affected URL and check its intended canonical in the initial HTML."),
    "canonical_elsewhere": ("Find canonical routing and redirects; establish whether consolidation is intentional.",
                            "Compare the emitted canonical with the intended indexable URL and redirect chain."),
    "title_duplicate": ("Find shared title templates and route-specific metadata.",
                        "Fetch every affected route and confirm its title accurately distinguishes the page."),
    "meta_duplicate": ("Find shared description templates and route-specific metadata.",
                       "Fetch every affected route and confirm its description accurately describes that page."),
    "h1_missing": ("Find the route's rendered heading component and semantic page structure.",
                   "Check the initial HTML and rendered DOM for a visible, accurate primary heading."),
    "images_dimensions": ("Find image components and asset dimensions for the affected route.",
                          "Check responsive layout and layout shift after adding appropriate dimensions."),
    "thin_content": ("Review the route's real customer purpose and verified business facts before editing copy.",
                     "Have a human verify usefulness and factual accuracy; word count alone is not success."),
    "hsts_missing": ("Inspect HTTPS redirects and edge or server header configuration.",
                     "Confirm HTTPS works across relevant hosts before enabling HSTS; inspect response headers."),
    "security_headers": ("Inspect edge or server response-header configuration.",
                         "Verify the selected header policy on the deployed route without breaking site behavior."),
}


def build_fix_plan(audit: dict) -> dict:
    """Build a reviewable task list; repository paths and successful fixes stay unknown."""
    observed = {p["url"]: p for p in audit["pages"]}
    tasks = []
    for finding in audit["findings"]:
        urls = [url for url in finding["urls"] if url in observed]
        if not urls:
            continue
        hint, validation = RULE_GUIDANCE.get(
            finding["id"],
            ("Inspect the affected route and its implementation before changing it.",
             "Repeat the page audit and verify the affected behavior in the browser."),
        )
        fingerprint = hashlib.sha256(json.dumps([finding["id"], sorted(urls)], separators=(",", ":")).encode()).hexdigest()[:12]
        tasks.append({"task_id": f"fix-{fingerprint}", "rule_id": finding["id"],
                      "title": finding["title"], "priority": finding["severity"],
                      "heuristic": finding["heuristic"], "affected_urls": urls,
                      "evidence": [{"url": url, "observed_at": observed[url]["fetched_at"],
                                    "rule_evidence": finding["evidence"], "source": finding["source"]}
                                   for url in urls],
                      "proposed_fix": finding["fix"], "code_search_hint": hint,
                      "validation": validation, "source_paths": [],
                      "status": "needs_local_code_review"})
    order = {"critical": 0, "high": 1, "medium": 2, "low": 3, "info": 4}
    tasks.sort(key=lambda t: (order.get(t["priority"], 5), t["rule_id"]))
    return {"operation": "seo_remediation", "status": audit["status"],
            "status_meaning": "Audit sample processed; no website fixes have been applied.",
            "fix_status": "not_applied", "audit_status": audit["status"],
            "target": audit["target"], "collected_at": audit["collected_at"],
            "audit_coverage": audit["coverage"], "page_evidence": audit["pages"], "tasks": tasks,
            "audit_unavailable": audit["unavailable"],
            "limitations": ["The server reads public pages only; source paths and patches require a coding agent in the authorized local repository.",
                            "A finding is not proof that a code change is needed; compare raw and rendered output and inspect existing code.",
                            "Tasks are proposals. No site code was edited, tested or deployed by this operation."]}


def run_fix_plan(inputs: dict) -> dict:
    return build_fix_plan(run_jev_audit(inputs))
