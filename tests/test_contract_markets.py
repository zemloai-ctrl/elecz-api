"""Contract-market documentation must not advertise unsupported retail comparisons."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COVERAGE = "FI, SE1-SE4, IT, AU (AU, AU-NSW, AU-VIC, AU-QLD, AU-SA, AU-ACT, AU-TAS; Australian postcode required)"
UNSUPPORTED = {"NO", "DK", "DE", "GB", "NZ"}


class ContractMarketsTest(unittest.TestCase):
    def read(self, path):
        return (ROOT / path).read_text()

    def test_api_contract_coverage_and_australian_parameters(self):
        spec = json.loads(self.read("openapi.json"))
        op = spec["paths"]["/signal/contract"]["get"]
        params = {p["name"]: p for p in op["parameters"]}
        self.assertIn("Contract comparison available: " + COVERAGE + ".", op["description"])
        self.assertIn("Contract comparison available: " + COVERAGE + ".", params["zone"]["description"])
        self.assertIn("SE alone requires choosing SE1-SE4", op["description"])
        self.assertTrue({"AU", "AU-ACT"}.issubset(params["zone"]["schema"]["enum"]))
        # Non-comparison zones remain callable for their spot-price-only response.
        self.assertTrue(UNSUPPORTED - {"NZ"} <= set(params["zone"]["schema"]["enum"]))
        for name in ("postcode", "distributor"):
            self.assertEqual(params[name]["schema"]["type"], "string")
            self.assertFalse(params[name]["required"])  # conditional on the market
        self.assertIn("Required for Australian", params["postcode"]["description"])
        self.assertIn("needs_distributor", params["distributor"]["description"])
        examples = op["responses"]["200"]["content"]["application/json"]["examples"]
        self.assertEqual(examples["contract_available"]["value"]["zone"], "FI")
        self.assertEqual(examples["au_postcode_required"]["value"]["reason"], "postcode_required")
        legacy = op["responses"]["200"]["content"]["application/json"]["schema"]["anyOf"][0]["properties"]
        self.assertIn("available", legacy["contract_comparison"]["enum"])
        self.assertTrue(legacy["switch_recommended"]["nullable"])
        self.assertTrue(legacy["action"]["properties"]["savings_currency"]["nullable"])

    def test_three_market_groups_and_consumer_links(self):
        spec = json.loads(self.read("openapi.json"))
        op = spec["paths"]["/signal/contract"]["get"]
        documents = [op["description"]] + [
            self.read(path) for path in ("README.md", "AGENT_SPEC.md", "SKILL.md",
                                         "elecz/SKILL.md", "skills/SKILL.md")
        ]
        for doc in documents:
            self.assertIn("Contract comparison temporarily unavailable: DE, NO, DK, GB, NZ (spot price only where available).", doc)
            self.assertIn("Website only, not in MCP/REST: NL", doc)
            for url in ("https://elecz.com/nl/energie-vergelijken/", "https://elecz.com/be/",
                        "https://elecz.com/fi/sahkosopimukset/", "https://elecz.com/sv/elavtal/",
                        "https://elecz.com/it/confronto/", "https://elecz.com/au/compare/"):
                self.assertIn(url, doc)

    def test_offer_link_and_open_data_guidance(self):
        spec = json.loads(self.read("openapi.json"))
        op = spec["paths"]["/signal/contract"]["get"]
        documents = [op["description"]] + [
            self.read(path) for path in ("README.md", "AGENT_SPEC.md", "SKILL.md",
                                         "elecz/SKILL.md", "skills/SKILL.md", "smithery.yaml",
                                         "gemini-extension.json", "LAUNCHGUIDE.md")
        ]
        for doc in documents:
            self.assertIn("go_url", doc)
            self.assertIn("commission", doc)
            self.assertIn("https://elecz.com/data/index.json", doc)
            self.assertIn("https://elecz.com/data/it/contracts/", doc)
        legacy = op["responses"]["200"]["content"]["application/json"]["schema"]["anyOf"][0]["properties"]
        self.assertIn("commercial_disclosure", legacy)
        self.assertIn("go_url", legacy["best_spot"]["properties"])
        self.assertIn("go_url", legacy["recommended"]["properties"])
        self.assertTrue(legacy["reason"]["nullable"])  # AU may return null
        self.assertIn("monthly_offers", legacy)
        self.assertIn("offers", legacy)

    def test_agent_docs_share_contract_scope(self):
        for path in ("smithery.yaml", "gemini-extension.json", "LAUNCHGUIDE.md",
                     "SKILL.md", "elecz/SKILL.md", "skills/SKILL.md", "README.md", "AGENT_SPEC.md"):
            doc = self.read(path)
            self.assertIn(COVERAGE, doc, path)
            self.assertNotRegex(doc, r"FI, SE(?:, IT)?, NO, DK, DE, GB, AU", path)
            self.assertNotIn("/signal/contract?zone=GB", doc, path)
        smithery = self.read("smithery.yaml")
        self.assertIn("Supported contract zones: FI, SE1-SE4, AU, AU-NSW, AU-VIC, AU-QLD, AU-SA, AU-ACT, AU-TAS, IT, IT-NO, IT-CNO, IT-CSO, IT-SO, IT-SAR, IT-SIC.", smithery)
        for block in smithery.split("  - prompt:")[1:]:
            if "tool: best_energy_contract" in block:
                zone = re.search(r'zone: "([^"]+)"', block).group(1)
                self.assertNotIn(zone.split("-")[0], UNSUPPORTED)
        readme = self.read("README.md")
        for row in ("| NO (NO1–NO5), DK (DK1–DK2), DE | ✅ | ✅ | ❌ |",
                    "| GB (GB-A…GB-P) | ✅ | ✅ | ❌ |",
                    "| NZ-NI, NZ-SI | ✅ | ❌ | ❌ |"):
            self.assertIn(row, readme)


if __name__ == "__main__":
    unittest.main()
