"""One-page owner journey, authorization and bounded inference regression tests."""

from __future__ import annotations

import io
import json
import os
import unittest
import urllib.error
from unittest.mock import Mock, patch

from fastapi.testclient import TestClient

from seo_engine import dashboard
from seo_engine.hosted_fetch import Response
from seo_engine.server import create_app

TOKEN = "dashboard-test-token"
AUTH = {"Authorization": f"Bearer {TOKEN}"}
URL = "https://example.com/"
RUN = {"name": "Sample product", "url": URL, "business": "Public description", "region": "Bengaluru",
       "ai_mode": "off", "approve_live_fetch": True, "approve_ai_send": False}


def transport(url, *_):
    if url.endswith("/robots.txt"):
        return Response(404, {"content-type": "text/plain"}, "")
    return Response(200, {"content-type": "text/html"},
                    '<html lang="en"><head><title>Sample product</title><meta name="description" content="Public product page"></head>'
                    '<body><main><h1>Sample product</h1><p>Useful public product information.</p></main></body></html>')


def heading_transport(url, *_):
    if url.endswith("/robots.txt"):
        return Response(404, {"content-type": "text/plain"}, "")
    return Response(200, {"content-type": "text/html"},
                    '<html><head><title>Sample</title></head><body><main><h1>Sample accessories</h1>'
                    '<h2>Your cart is empty</h2><h2>Beautiful Things</h2><h3>Sustainable Hair Accessories</h3>'
                    '<h3>Journals and Diaries</h3><h3>Green Charms Hair String | Boho Parandi</h3>'
                    '<a href="/collections/all">All</a><a href="/collections/scrunchies">Scrunchies</a>'
                    '<a href="/policies/shipping-policy">Shipping</a>'
                    '<a href="/collections/bows">Bows</a><a href="https://other.example.org/collections/private">Other</a>'
                    '<p>Handmade accessories.</p></main></body></html>')


class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(create_app(TOKEN))

    def test_upstream_404_reports_only_known_error_type(self):
        for payload, expected in [
            (b'{"error":{"name":"LocationNotFoundError","data":{"path":"/private"}}}',
             "AI service returned HTTP 404 (LocationNotFoundError)"),
            (b'{"error":{"name":"IntegrationNotFoundError"}}',
             "AI service returned HTTP 404 (IntegrationNotFoundError)"),
            (b'{"error":{"name":"secret=do-not-echo"}}', "AI service returned HTTP 404"),
        ]:
            error = urllib.error.HTTPError("https://tars.example.com/api/integration/openai", 404,
                                           "Not Found", {}, io.BytesIO(payload))
            with self.subTest(payload=payload), patch("seo_engine.dashboard.urllib.request.build_opener") as opener:
                opener.return_value.open.side_effect = error
                with self.assertRaises(dashboard.AIUnavailable) as caught:
                    dashboard._request_json("https://tars.example.com/api/integration/openai",
                                            method="GET", auth="Basic test")
            self.assertEqual(str(caught.exception), expected)

    def test_page_assets_owner_unlock_and_no_ambient_api_access(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        page = self.client.get("/app")
        self.assertEqual(page.status_code, 200)
        self.assertIn("From observation", page.text)
        self.assertIn("script-src 'self'", page.headers["content-security-policy"])
        self.assertIn("no-store", page.headers["cache-control"])
        self.assertEqual(self.client.get("/app/app.js").status_code, 200)
        self.assertEqual(self.client.get("/app/style.css").status_code, 200)
        self.assertEqual(self.client.get("/app/unknown.js").status_code, 404)
        self.assertEqual(self.client.get("/v1/ui/config").status_code, 401)
        self.assertEqual(self.client.get("/v1/ui/config", headers=AUTH).status_code, 200)
        self.assertEqual(self.client.post("/v1/ui/run", json=RUN).status_code, 401)
        self.assertEqual(self.client.post("/v1/ui/review", json={}).status_code, 401)

    def test_one_page_seo_run_then_human_review(self):
        with patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.dashboard._opencode_generate") as ai:
            response = self.client.post("/v1/ui/run", headers=AUTH, json=RUN)
        self.assertEqual(response.status_code, 200, response.text)
        result = response.json()
        self.assertEqual(result["analysis"]["coverage"]["max_pages"], 1)
        self.assertEqual(result["analysis"]["coverage"]["attempted"], 1)
        self.assertLessEqual(len(result["analysis"]["tasks"]), 3)
        self.assertEqual(result["ai"]["status"], "skipped")
        self.assertEqual(result["review"]["status"], "pending")
        ai.assert_not_called()
        review = self.client.post("/v1/ui/review", headers=AUTH, json={
            "run_id": result["run_id"], "decision": "approved_for_handoff", "feedback": "Check the canonical route."})
        self.assertEqual(review.status_code, 200, review.text)
        self.assertEqual(review.json()["review"]["status"], "approved_for_handoff")
        self.assertEqual(self.client.post("/v1/ui/review", headers=AUTH, json={
            "run_id": "00000000-0000-0000-0000-000000000000", "decision": "needs_changes", "feedback": ""}).status_code, 400)

    def test_cloned_offline_keyword_module_uses_audited_headings_without_new_fetches(self):
        with patch("seo_engine.hosted_fetch._request", side_effect=heading_transport) as fetch, \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0):
            response = self.client.post("/v1/ui/run", headers=AUTH, json=RUN)
        self.assertEqual(response.status_code, 200, response.text)
        report = response.json()
        self.assertEqual(report["keywords"]["status"], "complete")
        self.assertEqual(report["keywords"]["pages_sampled"], 1)
        self.assertEqual(report["keywords"]["requests_used"], 0)
        self.assertEqual(report["keywords"]["source"]["mode"], "offline_onsite_only")
        phrases = [row["phrase"] for row in report["keywords"]["candidates"]]
        self.assertIn("sustainable hair accessories", phrases)
        self.assertNotIn("your cart", phrases)
        self.assertNotIn("beautiful things", phrases)
        self.assertFalse(any("green charms" in phrase for phrase in phrases))
        self.assertTrue(all(row["search_volume"] is None and row["ranking"] is None
                            for row in report["keywords"]["candidates"]))
        self.assertEqual(report["evaluation"]["keyword_pages"], 1)
        self.assertEqual(report["evaluation"]["keyword_requests"], 0)
        self.assertEqual(fetch.call_count, 2)  # robots and the audited page only

    def test_one_time_jev_key_uses_upstream_questions_once_and_never_enters_report(self):
        key = "typesafe-private-test-key"
        def typesafe_reply(url, *, data, headers, timeout, allow_redirects):
            self.assertEqual(url, "https://api.typesafe.ai/v1/systemone")
            self.assertEqual(headers["Authorization"], f"Bearer {key}")
            self.assertEqual(timeout, 20)
            self.assertFalse(allow_redirects)
            request = json.loads(data)
            self.assertEqual(request["model"], "jev-latest")
            self.assertIn("page", request["state"])
            answers = {}
            for name, question in request["questions"].items():
                if question["type"] == "choice":
                    choice = next(iter(question["criteria"]))
                    answers[name] = {"choice": choice, "confidence": 0.9,
                                     "probabilities": {choice: 1.0}}
                else:
                    answers[name] = {"score": 1, "confidence": 0.9,
                                     "probabilities": {"0": 0, "1": 1, "2": 0, "3": 0}}
            return Mock(status_code=200, json=lambda: {"model": "jev-test", "answers": answers,
                                                       "usage": {"input_tokens": 100, "output_tokens": 10}})
        with patch("seo_engine.hosted_fetch._request", side_effect=transport) as fetch, \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("jevseo.jev.requests.post", side_effect=typesafe_reply) as provider:
            response = self.client.post("/v1/ui/run", headers=AUTH, json={
                **RUN, "jev_key": key, "approve_jev_api": True})
        self.assertEqual(response.status_code, 200, response.text)
        report = response.json()
        self.assertEqual(report["jev"]["status"], "complete")
        self.assertEqual(report["jev"]["usage"]["model_returned"], "jev-test")
        self.assertIn("intent", report["jev"]["judgments"])
        self.assertEqual(report["evaluation"]["jev_requests"], 1)
        self.assertEqual(provider.call_count, 1)
        self.assertEqual(fetch.call_count, 2)
        self.assertNotIn(key, json.dumps(report))

    def test_jev_requires_explicit_paid_request_approval_and_does_not_retry(self):
        key = "typesafe-private-test-key"
        self.assertEqual(self.client.post("/v1/ui/run", headers=AUTH,
                         json={**RUN, "jev_key": key}).status_code, 400)
        with patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("jevseo.jev.requests.post", return_value=Mock(status_code=502, text=key)) as provider:
            response = self.client.post("/v1/ui/run", headers=AUTH, json={
                **RUN, "jev_key": key, "approve_jev_api": True})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertEqual(provider.call_count, 1)
        self.assertEqual(response.json()["jev"]["status"], "unavailable")
        self.assertEqual(response.json()["jev"]["requests_attempted"], 1)
        self.assertNotIn(key, response.text)

    def test_web_search_uses_category_phrase_instead_of_ambiguous_brand(self):
        with patch.dict(os.environ, {"OPENCODE_BASE_URL": "https://tars.example.com", "OPENCODE_PASSWORD": "private-password"}), \
             patch("seo_engine.dashboard._request_json", side_effect=[
                 {"data": {"connections": []}}, {"data": {"providerID": "tinyfish", "results": []}},
             ]) as provider:
            research = dashboard._web_research({"name": "Threaded Again", "business": "", "region": "Bengaluru"},
                                               {"candidates": [{"phrase": "sustainable hair accessories"}]})
        self.assertEqual(research["status"], "no_results")
        self.assertEqual(research["query"], "sustainable hair accessories Bengaluru products")
        self.assertEqual(provider.call_args.kwargs["payload"]["query"], research["query"])

    def test_rejected_inputs_cannot_fetch_or_send_credentials(self):
        cases = [
            {**RUN, "approve_live_fetch": False},
            {**RUN, "url": "http://127.0.0.1/"},
            {**RUN, "source_code": "secret"},
            {**RUN, "ai_mode": ["opencode"]},
            {**RUN, "ai_mode": "opencode", "approve_ai_send": False},
            {**RUN, "ai_mode": "off", "ai_key": "secret"},
            {**RUN, "include_web_research": True},
            {**RUN, "ai_mode": "byok", "ai_key": "one-time-secret", "ai_model": "test-model", "approve_ai_send": True},
            {**RUN, "name": "x" * 81},
        ]
        with patch("seo_engine.hosted_fetch._request") as fetch:
            for payload in cases:
                with self.subTest(keys=tuple(payload)):
                    response = self.client.post("/v1/ui/run", headers=AUTH, json=payload)
                    self.assertEqual(response.status_code, 400, response.text)
            fetch.assert_not_called()

    def test_one_keyless_web_search_enriches_ai_prompt_and_eval_trace(self):
        responses = [
            {"data": {"connections": []}},
            {"data": {"providerID": "tinyfish", "results": [
                {"url": "https://rival.example.org/guide", "title": "Public description guide",
                 "content": "A public page about mending textiles."},
                {"url": "https://salon.example.org/", "title": "Threading salon",
                 "content": "Hair removal appointments in Bengaluru."},
                {"url": "http://127.0.0.1/private", "title": "Private", "content": "Do not show"},
            ]}},
        ]
        payload = {**RUN, "ai_mode": "opencode", "opencode_model": "test-model",
                   "approve_ai_send": True, "include_web_research": True}
        with patch.dict(os.environ, {"OPENCODE_BASE_URL": "https://tars.example.com", "OPENCODE_PASSWORD": "private-password"}), \
             patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.dashboard._request_json", side_effect=responses) as provider, \
             patch("seo_engine.dashboard._opencode_generate", return_value={"status": "complete", "text": "Specific note",
                                                                    "model": {"providerID": "openai", "id": "test-model"}}) as ai:
            report = self.client.post("/v1/ui/run", headers=AUTH, json=payload).json()
        self.assertEqual(report["research"]["status"], "complete")
        self.assertEqual(report["research"]["requests_used"], 1)
        self.assertEqual(len(report["research"]["results"]), 1)
        self.assertEqual(report["research"]["results"][0]["verification"], "search_result_not_fetched")
        self.assertEqual(provider.call_count, 2)
        self.assertEqual(provider.call_args.args[0], "https://tars.example.com/api/websearch")
        self.assertEqual(provider.call_args.kwargs["payload"]["providerID"], "tinyfish")
        self.assertIn("https://rival.example.org/guide", ai.call_args.args[0])
        self.assertIn("Sample product", ai.call_args.args[0])
        self.assertIn("Useful public product information", ai.call_args.args[0])
        self.assertNotIn("http://127.0.0.1", ai.call_args.args[0])
        self.assertEqual(report["evaluation"]["web_search_requests"], 1)
        self.assertEqual(len(report["evaluation"]["prompt_sha256"]), 64)
        self.assertEqual(report["evaluation"]["human_verdict"], "pending")
        self.assertNotIn("private-password", json.dumps(report))

    def test_web_search_refuses_configured_tinyfish_credential(self):
        with patch.dict(os.environ, {"OPENCODE_BASE_URL": "https://tars.example.com", "OPENCODE_PASSWORD": "private-password"}), \
             patch("seo_engine.dashboard._request_json", return_value={"data": {"connections": [{"method": "key"}]}}) as provider:
            research = dashboard._web_research({"name": "Sample", "business": "Sample product", "region": "Bengaluru"})
        self.assertEqual(research["status"], "unavailable")
        self.assertEqual(research["requests_used"], 0)
        self.assertEqual(provider.call_count, 1)
        self.assertIn("Keyless", research["message"])

    def test_connection_check_auth_only_and_no_model_call(self):
        with patch.dict(os.environ, {"OPENCODE_BASE_URL": "https://tars.example.com", "OPENCODE_PASSWORD": "private-password"}), \
             patch("seo_engine.dashboard._request_json", side_effect=[{"data": []}, {"data": {"connections": []}}]) as transport_mock:
            response = self.client.get("/v1/ui/connection", headers=AUTH)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "sign_in_required")
        self.assertEqual(response.json()["models"], [])
        self.assertEqual(transport_mock.call_count, 2)
        self.assertEqual([call.args[0] for call in transport_mock.call_args_list], [
            "https://tars.example.com/api/session?limit=1", "https://tars.example.com/api/integration/openai"])
        self.assertTrue(all(call.kwargs["method"] == "GET" for call in transport_mock.call_args_list))
        self.assertNotIn("private-password", response.text)

    def test_opencode_one_transient_generation_and_review(self):
        created = {"data": {"id": "ses_example", "model": {"providerID": "openai", "id": "test-model"}}}
        generated = {"data": {"text": "Review the canonical URL.", "tokens": {"input": 80, "output": 12}, "cost": 0}}
        def opencode(url, **kwargs):
            if url.endswith("/api/integration/openai"):
                return {"data": {"connections": [{"type": "credential", "method": "oauth"}]}}
            if url.endswith("/api/model"):
                return {"data": [{"providerID": "openai", "id": "test-model", "name": "Test model",
                                  "settings": {"apiKey": "must-not-leak"}}]}
            if url.endswith("/api/session"):
                self.assertEqual(kwargs["payload"]["permissions"], [{"action": "*", "resource": "*", "effect": "deny"}])
                return created
            if url.endswith("/api/session/ses_example/model"):
                self.assertEqual(kwargs["payload"]["model"], {"providerID": "openai", "id": "test-model"})
                return {}
            if url.endswith("/api/session/ses_example"):
                return {"data": {"id": "ses_example", "model": {"providerID": "openai", "id": "test-model"}}}
            self.assertEqual(url, "https://tars.example.com/api/session/ses_example/generate")
            self.assertEqual(kwargs["payload"]["files"], [])
            self.assertEqual(kwargs["payload"]["skills"], [])
            self.assertLessEqual(len(kwargs["payload"]["prompt"]), dashboard.MAX_PROMPT_CHARS)
            return generated
        with patch.dict(os.environ, {"OPENCODE_BASE_URL": "https://tars.example.com", "OPENCODE_PASSWORD": "private-password"}), \
             patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.dashboard._request_json", side_effect=opencode) as calls:
            response = self.client.post("/v1/ui/run", headers=AUTH, json={**RUN, "ai_mode": "opencode",
                                                                    "opencode_model": "test-model", "approve_ai_send": True})
        self.assertEqual(response.status_code, 200, response.text)
        result = response.json()
        self.assertEqual(result["ai"]["status"], "complete")
        self.assertEqual(result["ai"]["text"], "Review the canonical URL.")
        self.assertEqual(result["ai"]["usage"]["output"], 12)
        self.assertEqual(result["ai"]["model"], {"providerID": "openai", "id": "test-model"})
        self.assertEqual(calls.call_count, 6)
        self.assertNotIn("private-password", response.text)
        self.assertNotIn("must-not-leak", response.text)

    def test_device_signin_requires_owner_and_returns_only_safe_authorization_fields(self):
        def opencode(url, **kwargs):
            if url.endswith("/api/integration/openai"):
                return {"data": {"methods": [{"id": "chatgpt-headless", "type": "oauth"}]}}
            if url.endswith("/connect/oauth"):
                self.assertEqual(kwargs["payload"], {"methodID": "chatgpt-headless"})
                return {"data": {"attemptID": "attempt_1", "mode": "auto", "url": "https://auth.openai.com/codex/device",
                                 "instructions": "Enter code ABCD", "secret": "do-not-return"}}
            if url.endswith("/attempt_1"):
                return {"data": {"status": "connected", "secret": "do-not-return"}}
            raise AssertionError(url)
        with patch.dict(os.environ, {"OPENCODE_BASE_URL": "https://tars.example.com", "OPENCODE_PASSWORD": "private-password"}), \
             patch("seo_engine.dashboard._request_json", side_effect=opencode):
            self.assertEqual(self.client.post("/v1/ui/opencode/signin").status_code, 401)
            start = self.client.post("/v1/ui/opencode/signin", headers=AUTH)
            self.assertEqual(start.status_code, 200, start.text)
            self.assertEqual(start.json()["attempt_id"], "attempt_1")
            self.assertNotIn("do-not-return", start.text)
            self.assertEqual(self.client.get("/v1/ui/opencode/signin/other", headers=AUTH).status_code, 404)
            status = self.client.get("/v1/ui/opencode/signin/attempt_1", headers=AUTH)
            self.assertEqual(status.json()["status"], "connected")
            self.assertNotIn("do-not-return", status.text)

    def test_device_signin_rejects_untrusted_authorization_url(self):
        with patch.dict(os.environ, {"OPENCODE_BASE_URL": "https://tars.example.com", "OPENCODE_PASSWORD": "private-password"}), \
             patch("seo_engine.dashboard._request_json", side_effect=[
                 {"data": {"methods": [{"id": "chatgpt-headless", "type": "oauth"}]}},
                 {"data": {"attemptID": "attempt_2", "mode": "auto", "url": "https://example.com/codex/device",
                           "instructions": "Enter code"}},
             ]):
            response = self.client.post("/v1/ui/opencode/signin", headers=AUTH)
        self.assertEqual(response.status_code, 503)
        self.assertNotIn("https://example.com", response.text)

    def test_unconfirmed_model_never_reaches_generation(self):
        def opencode(url, **kwargs):
            if url.endswith("/api/integration/openai"):
                return {"data": {"connections": [{"type": "credential", "method": "oauth"}]}}
            if url.endswith("/api/model"):
                return {"data": [{"providerID": "openai", "id": "test-model"}]}
            if url.endswith("/api/session"):
                return {"data": {"id": "ses_test"}}
            if url.endswith("/api/session/ses_test/model"):
                return {}
            if url.endswith("/api/session/ses_test"):
                return {"data": {"model": {"providerID": "openai", "id": "different-model"}}}
            raise AssertionError("Generation must not be called")
        with patch.dict(os.environ, {"OPENCODE_BASE_URL": "https://tars.example.com", "OPENCODE_PASSWORD": "private-password"}), \
             patch("seo_engine.dashboard._request_json", side_effect=opencode):
            with self.assertRaisesRegex(dashboard.AIUnavailable, "did not confirm"):
                dashboard._opencode_generate("One bounded summary", "test-model")

    def test_provider_error_keeps_evidence_and_never_echoes_secret(self):
        with patch("seo_engine.hosted_fetch._request", side_effect=transport), \
             patch("seo_engine.hosted_fetch.MIN_HOST_DELAY", 0), \
             patch("seo_engine.dashboard._opencode_generate", side_effect=dashboard.AIUnavailable("AI service rejected its configured authorization")):
            response = self.client.post("/v1/ui/run", headers=AUTH, json={**RUN, "ai_mode": "opencode", "approve_ai_send": True})
        self.assertEqual(response.status_code, 200, response.text)
        self.assertTrue(response.json()["analysis"]["tasks"])
        self.assertEqual(response.json()["ai"]["status"], "unavailable")

    def test_byok_key_is_per_run_and_model_output_is_bounded(self):
        with patch.dict(os.environ, {"SEO_ENGINE_BYOK_URL": "https://api.example.com/v1/chat/completions",
                                     "SEO_ENGINE_BYOK_MODEL": "test-model"}), \
             patch("seo_engine.dashboard._request_json", return_value={"choices": [{"message": {"content": "Good."}}], "usage": {"total_tokens": 9}}) as provider:
            result = dashboard._byok_generate("Summarize.", "one-time-secret", "test-model")
        self.assertEqual(result["text"], "Good.")
        self.assertEqual(provider.call_args.kwargs["payload"]["max_completion_tokens"], 320)
        self.assertEqual(provider.call_args.kwargs["auth"], "Bearer one-time-secret")
        self.assertNotIn("one-time-secret", json.dumps(result))


if __name__ == "__main__":
    unittest.main()
