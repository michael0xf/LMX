import copy
import unittest

from argument_help import FORMAT, enrich_argument_meanings


class ArgumentHelpTests(unittest.TestCase):
    def setUp(self):
        self.records = {"x": {"id": "x", "component": "science:erfa", "symbol": "eraEpb2jd",
                              "signature": "void eraEpb2jd(double epb)",
                              "arguments": [{"c_name": "epb", "c_type": "double", "type": "double",
                                             "description": ""}], "sources": []}}
        self.document = {"format": FORMAT,
                         "sources": {"s": {"path": "erfa/epb2jd.c", "line": 12,
                                            "sha256": "0" * 64, "url": "https://example.org/source#L12",
                                            "role": "argument_documentation"}},
                         "entries": {"x": {"component": "science:erfa", "symbol": "eraEpb2jd",
                                           "signature": "void eraEpb2jd(double epb)",
                                           "arguments": {"epb": {"c_type": "double",
                                                                  "description": "Besselian epoch.",
                                                                  "description_ru": "Besselian epoch.",
                                                                  "sources": ["s"]}}}}}

    def test_exact_contract_and_idempotence(self):
        before = copy.deepcopy(self.records)
        result = enrich_argument_meanings(self.records, self.document)
        self.assertEqual(result["x"]["arguments"][0]["description"], "Besselian epoch.")
        self.assertEqual(result["x"]["arguments"][0]["type"], "double")
        self.assertEqual(result, enrich_argument_meanings(result, self.document))
        self.assertEqual(self.records, before)
        self.assertEqual(len(result["x"]["sources"]), 1)

    def test_rejects_stale_signature_and_parameter(self):
        for key in ("component", "symbol", "signature"):
            with self.subTest(key=key):
                document = copy.deepcopy(self.document)
                document["entries"]["x"][key] += " changed"
                with self.assertRaises(ValueError):
                    enrich_argument_meanings(self.records, document)
        self.document["entries"]["x"]["arguments"]["epb"]["c_type"] = "float"
        with self.assertRaises(ValueError):
            enrich_argument_meanings(self.records, self.document)

    def test_requires_bilingual_evidence(self):
        for key in ("description_ru", "sources"):
            with self.subTest(key=key):
                document = copy.deepcopy(self.document)
                del document["entries"]["x"]["arguments"]["epb"][key]
                with self.assertRaises(ValueError):
                    enrich_argument_meanings(self.records, document)

    def test_preserves_newer_upstream_description(self):
        self.records["x"]["arguments"][0]["description"] = "A newer source describes this epoch."
        result = enrich_argument_meanings(self.records, self.document)
        self.assertEqual(result, self.records)


if __name__ == "__main__":
    unittest.main()
