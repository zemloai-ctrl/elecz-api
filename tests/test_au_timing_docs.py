"""Keep documented Australian contract free hours distinct from spot forecasts."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class AustralianTimingDocs(unittest.TestCase):
    def test_api_timing_schema(self):
        op = json.loads((ROOT / "openapi.json").read_text())["paths"]["/signal/cheapest-hours"]["get"]
        zone = next(p for p in op["parameters"] if p["name"] == "zone")
        self.assertTrue({"AU", "AU-ACT", "AU-NSW", "AU-VIC", "AU-TAS", "AU-SA", "AU-QLD"} <= set(zone["schema"]["enum"]))
        schema = op["responses"]["200"]["content"]["application/json"]["schema"]["anyOf"][1]
        self.assertEqual(schema["properties"]["signal_type"]["enum"], ["contract_free_hours"])
        self.assertEqual(set(schema["properties"]["state"]["enum"]), {"available", "no_verified_offers", "unavailable"})
        self.assertIn("503", op["responses"])
        self.assertNotIn("NOT available (returns available: false): AU", op["description"])

    def test_agent_docs(self):
        files = ["README.md", "AGENT_SPEC.md", "SKILL.md", "elecz/SKILL.md",
                 "skills/SKILL.md", "LAUNCHGUIDE.md", "smithery.yaml", "gemini-extension.json"]
        files += [str(p.relative_to(ROOT)) for p in (ROOT / "overrides").iterdir() if p.is_file()]
        for path in files:
            text = (ROOT / path).read_text()
            self.assertIn("contract_free_hours", text, path)
            self.assertIn("not spot forecasts", text, path)
            self.assertNotRegex(text, r"AU, NZ, KR[^\n]*return(?:s)? `?available: false", path)

if __name__ == "__main__":
    unittest.main()
