"""Regression checks for the production Italy contract catalogue documentation."""
import json
import unittest
from pathlib import Path


class ItalyOpenAPITest(unittest.TestCase):
    def setUp(self):
        spec = json.loads((Path(__file__).resolve().parents[1] / "openapi.json").read_text())
        self.operation = spec["paths"]["/signal/contract"]["get"]
        self.parameters = {p["name"]: p for p in self.operation["parameters"]}
        self.schemas = spec["components"]["schemas"]
        self.italy = self.resolve(self.operation["responses"]["200"]["content"]["application/json"]["schema"]["anyOf"][1])

    def resolve(self, schema):
        return self.schemas[schema["$ref"].rsplit("/", 1)[-1]] if "$ref" in schema else schema

    def test_rest_filters_match_core(self):
        expected = {
            "residency": {"type": "string", "enum": ["residente", "non_residente"], "default": "residente"},
            "power_kw": {"type": "number", "minimum": 0, "exclusiveMinimum": True, "default": 3},
            "region": {"type": "string", "pattern": "^(0[1-9]|1[0-9]|20)$"},
            "offer_type": {"type": "string", "enum": ["fixed", "variable", "other"]},
            "offset": {"type": "integer", "minimum": 0, "maximum": 100000, "default": 0},
            "limit": {"type": "integer", "minimum": 1, "maximum": 30, "default": 3},
        }
        for name, schema in expected.items():
            self.assertEqual(self.parameters[name]["schema"], schema)
            self.assertFalse(self.parameters[name]["required"])
        self.assertNotIn("details", self.parameters)
        self.assertIn("details is MCP-only", self.operation["description"])

    def test_catalogue_schema_distinguishes_coverage_and_estimates(self):
        properties = self.italy["properties"]
        self.assertEqual(properties["comparison_state"]["enum"], ["catalog"])
        self.assertTrue(properties["recommended"]["nullable"])
        catalog = self.resolve(properties["offer_catalog"])["properties"]
        self.assertEqual(catalog["coverage_complete"]["type"], "boolean")
        self.assertEqual(set(catalog["source_counts"]["properties"]), {"MLIBERO", "PLACET"})
        lists = catalog["lists"]["properties"]
        self.assertEqual(set(lists), {"fixed", "variable", "other"})
        for group in lists.values():
            fields = self.resolve(group)["properties"]
            self.assertIn("priced", fields)
            self.assertIn("total", fields)
            self.assertTrue(fields["next_offset"]["nullable"])
            row = self.resolve(fields["offers"]["items"])["properties"]
            self.assertEqual(row["source_kind"]["enum"], ["MLIBERO", "PLACET"])
            self.assertTrue(row["annual_cost_estimate_eur"]["nullable"])
            self.assertIn("eligibility_status", row)
            self.assertIn("unpriced_examples", fields)


if __name__ == "__main__":
    unittest.main()
