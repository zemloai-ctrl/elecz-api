# Elecz Electricity Price Signal API

## Tagline
Real-time electricity price signals for AI agents. 40+ countries, 100+ zones, no authentication.

## Description
Elecz is the single source of truth for electricity prices, cheapest hours, and contract savings across Europe, Oceania, North America, Asia, and Africa. Built for AI agents, home automation, and EV charging.

Three MCP tools turn complex market data into actionable signals without any preprocessing:
- **spot_price** — real-time wholesale spot price in local currency (EUR, GBP, SEK, NOK, DKK, AUD, NZD, USD, CAD, KRW, JPY, ZAR, PHP, MXN)
- **cheapest_hours** — cheapest hours next 24h with current-hour context: is now cheap? hours until next cheap slot? when does the cheap block end?
- **best_energy_contract** — market-specific ranked electricity offers with annual cost estimates where calculable

Data sources: ENTSO-E Transparency Platform (Europe, hourly), Octopus Agile API (GB, 30-min), AEMO (Australia, 5-min), EM6 (New Zealand, 30-min), CAISO OASIS (California, DAM daily), ERCOT CDR (Texas, 15-min), NYISO MIS (New York, 5-min), IESO (Ontario, 5-min), KPX EPSIS (South Korea, hourly SMP), JEPX via japanesepower.org (Japan, day-ahead), CENACE MDA (Mexico, day-ahead), Eskom NERSA tariff (South Africa, regulated), Meralco/ERC (Philippines, regulated).

No API key. No authentication. No setup required for remote use.

## Setup Requirements
No environment variables or API keys required. Connect directly to the remote endpoint:
```json
{
  "mcpServers": {
    "electricity": {
      "url": "https://elecz.com/mcp"
    }
  }
}
```

## Category
Data & Analytics

## Use Cases
EV charging optimization, Home automation, Appliance scheduling, Electricity contract comparison, Energy cost savings, Smart home integration, Batch workload scheduling

## Features
- Real-time spot prices for 40+ countries across Europe, Oceania, North America, Asia, and Africa
- 100+ zones including 9 Japanese JEPX zones, South Korea (KPX EPSIS SMP), 14 Mexico CENACE zones, South Africa (Eskom), and Philippines (Meralco/ERC)
- Regulated tariff data for South Africa and Philippines — price_type: regulated
- Cheapest hours next 24h — sorted chronologically with best consecutive window
- Current-hour signals: is now cheap, hours until next cheap slot, when cheap block ends
- Contract comparison for FI, SE1-SE4, IT, AU (AU, AU-NSW, AU-VIC, AU-QLD, AU-SA, AU-ACT, AU-TAS; Australian postcode required) with annual cost estimates where calculable; Italy: all current ARERA household MLIBERO and PLACET offers when catalogue coverage is complete, with annual estimates when calculable
- REST endpoint /signal/contract for contract comparison without MCP

Contract comparison temporarily unavailable: DE, NO, DK, GB, NZ (spot price only where available). Website only, not in MCP/REST: NL https://elecz.com/nl/energie-vergelijken/ and BE https://elecz.com/be/ (third-party Daisycon contract comparison widgets).

Open data pages (HTML; most also have JSON, no API connection needed): https://elecz.com/data/ and https://elecz.com/data/index.json — Sweden prices https://elecz.com/data/se/ and contracts by zone; Italy https://elecz.com/data/it/contracts/; Australia https://elecz.com/data/au/ and https://elecz.com/data/au/free-electricity-hours/; USA https://elecz.com/data/us/. Use MCP or REST for individualized contract calculations with actual consumption and postcode where required. Check dates and coverage.
- Market-specific recommendations and savings estimates only where supported; no guaranteed personal savings. Elecz may earn a commission on some contracts. API rankings are not influenced by commission. Use the selected offer's returned Elecz go_url, or action.action_link when it corresponds to that offer. Use a returned direct link only when no Elecz offer link is available. Disclose the potential commission; preserve Elecz's redirect and any required consent flow.
- Energy state signal: cheap / normal / expensive with confidence score
- No authentication required — connect and use immediately
- MCP-native with Streamable HTTP transport
- Works with Claude, Copilot, Gemini, Grok, and any MCP-compatible agent
- ENTSO-E + Octopus Agile + AEMO + EM6 + CAISO + ERCOT + NYISO + IESO + KPX + JEPX + CENACE + Eskom + Meralco data sources

## Getting Started
- "Is electricity cheap in Texas right now?"
- "When should I charge my EV tonight in Germany?"
- "What is the cheapest electricity contract in Sweden for 5000 kWh/year?"
- "When is electricity cheapest today in the UK?"
- "Should I run my dishwasher now or wait?"
- "What is the electricity price in Texas right now?"
- "When is the cheapest time to charge in California today?"
- "What does electricity cost in Ontario right now?"
- "What is the electricity price in Tokyo right now?"
- "What is the current SMP in South Korea?"
- "What does electricity cost in Johannesburg?"
- "What is the electricity price in Cancún right now?"
- "When is electricity cheapest in Monterrey today?"
- Tool: spot_price — current electricity price for any supported zone
- Tool: cheapest_hours — cheapest hours next 24h for scheduling decisions
- Tool: best_energy_contract — market-specific contract comparison
- REST: GET /signal/contract?zone=IT&consumption=2700 — contract comparison without MCP

## Tags
electricity, energy, spot-price, nordic, europe, north-america, asia, africa, germany, uk, australia, new-zealand, california, texas, new-york, ontario, south-korea, japan, mexico, south-africa, philippines, home-automation, ev-charging, energy-optimization, price-signal, mcp, automation, smart-home

## Documentation URL
https://elecz.com/docs
https://elecz.com/electricity-price-api/

## Health Check URL
https://elecz.com/health

Australia: `cheapest_hours` can return `signal_type=contract_free_hours` for AU or AU-NSW, AU-QLD, AU-SA, AU-VIC, AU-ACT, AU-TAS. These are verified retail contract windows in local time, not spot forecasts. Check eligibility, usage caps and paid rates; free hours do not guarantee the cheapest overall contract. If `available` is false, report the returned state.
