import unittest

from seo_engine.terms import extract_terms


class TermsFixtureTests(unittest.TestCase):
    def test_stub_terms_are_extracted_page_terms(self) -> None:
        terms, info = extract_terms(
            title="Clothes donation guide",
            headings=[{"level": 1, "text": "Clothes donation guide"}],
            main_text="Clothes donation pickup preparation and textile recycling notes.",
            mode="fixture",
            config={"term_extraction": {"enabled": True, "fixture_stub_embeddings": True}},
        )
        self.assertTrue(info["stub"])
        self.assertTrue(terms)
        stubbed = [term for term in terms if term["source"] == "keybert"]
        self.assertTrue(stubbed)
        for term in terms:
            self.assertEqual(term["data_class"], "extracted_page_term")
            self.assertNotIn("difficulty", term)
            self.assertNotIn("rank", term)
            if term["source"] == "keybert":
                self.assertEqual(term["model_name"], "fixture-stub")
                self.assertIsInstance(term["score"], float)


if __name__ == "__main__":
    unittest.main()
