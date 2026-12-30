---
name: elecz
description: "Real-time electricity prices and cheapest hours in 40+ countries and regions. Without this, AI agents guess electricity prices. Provides three MCP tools: spot_price, cheapest_hours, best_energy_contract."
categories:
  - Energy
  - Utilities
tags:
  - electricity
  - spot price
  - energy contract
  - cheapest hours
  - power price
  - tariff comparison
metadata:
  clawdbot:
    capabilities:
      - read-only
---
# ⚡ Elecz — Real-Time Electricity Price Signal

## Purpose
Elecz provides real-time electricity intelligence for AI agents and developers.
Three tools covering 40+ countries across Europe, Oceania, North America, Asia, and Africa.
Electricity price is like weather data — a hallucinated answer is not acceptable.

## Recommended configuration name
Name this server `electricity` in your MCP client config:
```json
"electricity": {
  "url": "https://elecz.com/mcp"
}
```
This keeps your config clean and unambiguous.

## Tools

### spot_price
Current electricity spot price. **100+ zones across 40+ countries.**
Inputs: `zone`
Outputs: `price`, `currency`, `unit`, `timestamp`, `zone`

| Zone | Country / Region |
|------|---------|
| DE, FR, ES, PT, NL, BE, AT, PL, CZ, SK, HU, RO, CH | Central & Western Europe |
| IT | Italy (defaults to IT-North) |
| IT-NO, IT-CNO, IT-CSO, IT-SO, IT-SAR, IT-SIC | Italy sub-zones (North, Centre-North, Centre-South, South, Sardinia, Sicily) |
| HR, SI, BG, GR, RS, BA, ME, MK | South-East Europe |
| EE, LV, LT | Baltic |
| FI, SE, NO, DK, IE | Nordic & Ireland |
| GB | United Kingdom (Octopus Agile, 30-min) |
| AU-NSW, AU-VIC, AU-QLD, AU-SA, AU-TAS | Australia (AEMO, 5-min) |
| NZ-NI, NZ-SI | New Zealand (EM6, 30-min) |
| US-CA-NP15, US-CA-SP15, US-CA-ZP26 | California / CAISO (DAM, daily) |
| US-TX-HB_NORTH, US-TX-HB_HOUSTON, US-TX-HB_SOUTH, US-TX-HB_WEST, US-TX-HB_HUBAVG, US-TX-LZ_NORTH, US-TX-LZ_HOUSTON, US-TX-LZ_SOUTH, US-TX-LZ_WEST | Texas / ERCOT (15-min) |
| US-NY-WEST, US-NY-GENESE, US-NY-CENTRL, US-NY-NORTH, US-NY-MHK_VL, US-NY-CAPITL, US-NY-HUD_VL, US-NY-MILLWD, US-NY-DUNWOD, US-NY-NYC, US-NY-LONGIL | New York / NYISO (5-min) |
| CA-ON | Ontario / IESO (5-min) |
| KR, KR-JEJU | South Korea / KPX EPSIS (hourly SMP) |
| JP-HKD, JP-THK, JP-TKY, JP-CBU, JP-HKR, JP-KNS, JP-CGK, JP-SKK, JP-KYS | Japan / JEPX (day-ahead, JPY/kWh) |
| ZA | South Africa / Eskom (regulated tariff, ZAR c/kWh) |
| PH-LUZ, PH-VIS, PH-MIN | Philippines / Meralco + ERC (regulated tariff, PHP c/kWh) |
| MX-AGS, MX-MTY, MX-GDL, MX-PUE, MX-VER, MX-CHH, MX-HMO, MX-MID, MX-CUL, MX-LEO, MX-QRO, MX-MLM, MX-OAX, MX-CUN | Mexico / CENACE MDA (day-ahead, MXN/kWh) |

Units: c/kWh EUR · p/kWh GBP · öre/kWh SEK · øre/kWh NOK/DKK · AUD c/kWh · NZD c/kWh · USD c/kWh · CAD c/kWh · KRW/kWh · JPY/kWh · ZAR c/kWh · PHP c/kWh · MXN/kWh

### cheapest_hours
Cheapest hours for scheduling. Available for most markets (not NZ, KR, ZA, PH — no public day-ahead data or fixed tariff).
Inputs: `zone`, `hours?` (default 5), `window?` (default 24h)
Outputs: list of cheapest hours + context signals

Use for: EV charging, dishwasher, washing machine, boiler, batch jobs, any schedulable load.

| Field | Description |
|-------|-------------|
| `current_hour_is_cheap` | `true` if now is in the cheapest hours list |
| `hours_until_next_cheap` | `0` = start now · integer = wait this many hours · `null` = no data |
| `next_cheap_hour` | ISO 8601 UTC timestamp of next cheap slot |
| `cheap_window_ends` | When the current cheap block ends (`null` if not in one) |
| `current_hour_signal` | `low` / `medium` / `high` — relative position in today's prices |
| `cheap_hours_remaining_today` | Cheap hours still ahead in the window |

Australia: `cheapest_hours` can return `signal_type=contract_free_hours` for AU or AU-NSW, AU-QLD, AU-SA, AU-VIC, AU-ACT, AU-TAS. These are verified retail contract windows in local time, not spot forecasts. Check eligibility, usage caps and paid rates; free hours do not guarantee the cheapest overall contract. If `available` is false, report the returned state.

### best_energy_contract
Contract comparison and annual cost estimates where calculable. **Markets:** FI, SE1-SE4, IT, AU (AU, AU-NSW, AU-VIC, AU-QLD, AU-SA, AU-ACT, AU-TAS; Australian postcode required). For Australia, provide a four-digit postcode as a string and annual consumption in kWh. If the response is needs_distributor, ask the user to select a returned distributor and pass it with the original postcode and consumption.

Contract comparison temporarily unavailable: DE, NO, DK, GB, NZ (spot price only where available).
Website only, not in MCP/REST: NL https://elecz.com/nl/energie-vergelijken/ and BE https://elecz.com/be/ (third-party Daisycon contract comparison widgets).
Consumer comparison pages: FI https://elecz.com/fi/sahkosopimukset/ ; SE https://elecz.com/sv/elavtal/ ; IT https://elecz.com/it/confronto/ ; AU https://elecz.com/au/compare/.

Response fields vary by market. FI returns ranked spot and fixed offers and a recommendation when available; SE1-SE4 returns fixed and monthly offers (partial coverage, no overall recommendation); IT returns offer_catalog lists (no overall recommendation); AU returns location-specific offers and a recommendation when available. Check contract_comparison and use only returned fields. Never infer personal savings without the user's current contract terms and comparable cost scope.

Elecz may earn a commission on some contracts. API rankings are not influenced by commission. Use the selected offer's returned Elecz go_url, or action.action_link when it corresponds to that offer. Use a returned direct link only when no Elecz offer link is available. Disclose the potential commission; preserve Elecz's redirect and any required consent flow.

Open data pages (HTML; most also have JSON, no API connection needed): https://elecz.com/data/ and https://elecz.com/data/index.json — Sweden prices https://elecz.com/data/se/ and contracts by zone; Italy https://elecz.com/data/it/contracts/; Australia https://elecz.com/data/au/ and https://elecz.com/data/au/free-electricity-hours/; USA https://elecz.com/data/us/. Use MCP or REST for individualized contract calculations with actual consumption and postcode where required. Check dates and coverage.
Also available via REST: `GET /signal/contract?zone=IT&consumption=2700`
Inputs: `zone`, `consumption?` (annual kWh), `heating?` (district/electric), `postcode` (Australia), `distributor?` (Australia)
Outputs: market-specific; see the fields and limitations above.

For ZA and PH: returns regulated tariff data — no contract switching available.
For all other zones without contract data: returns current spot price with a note.

Defaults where applicable: FI 2000 kWh · IT 2700 kWh · AU 4500 kWh/year. Sweden uses the closest available example profile (2000, 6000 or 20000 kWh/year).

## Market notes
**Italy (IT):** Defaults to IT-North (10Y1001A1001A73I). 6 sub-zones supported: IT-NO (North), IT-CNO (Centre-North), IT-CSO (Centre-South), IT-SO (South), IT-SAR (Sardinia), IT-SIC (Sicily). Spot price and cheapest hours available for all sub-zones. Household contract comparison: `best_energy_contract` or `GET /signal/contract?zone=IT`. The national catalogue covers all current household electricity offers published in ARERA Portale Offerte (MLIBERO and PLACET) when `offer_catalog.coverage_complete` is true. Annual estimates are separate (`priced` vs `total` per list); unpriced and eligibility-uncertain offers remain discoverable. Use `offer_catalog.lists.fixed`, `.variable` and `.other` when present; `source_kind` identifies PLACET. The estimate covers the first 12 months of electricity sales only, excluding network charges, system charges and taxes, with a historical 12-month average PUN reference for indexed offers. No overall recommendation is returned. Defaults: 2700 kWh, `residency=residente`, `power_kw=3`. Optional `region` (ISTAT 01–20), `residency` (`residente`/`non_residente`), `power_kw` (>0), `offer_type` (`fixed`/`variable`/`other`), `offset` (0–100000) and `limit` (1–30, default 3 per list); follow `next_offset`. REST returns full details; MCP accepts `details=true` for full source terms.
**Germany (DE):** Arbeitspreis brutto ct/kWh incl. MwSt 19%. Netzentgelt (~10–15 ct/kWh) not included — set by local grid operator, same regardless of provider.
**Ireland (IE):** SEM (Single Electricity Market). ENTSO-E zone. Spot price and cheapest hours available.
**United Kingdom (GB):** Octopus Agile 30-min pricing. Sub-zones GB-A..GB-P available.
**Australia (AU):** AEMO 5-min NEM dispatch. No public spot day-ahead data; contract free hours may be available via `cheapest_hours`.
**New Zealand (NZ):** EM6 30-min pricing. `cheapest_hours` unavailable — no public day-ahead data.
**California (US-CA):** CAISO day-ahead market (DAM), updated daily after 22:00 UTC. Wholesale prices only.
**Texas (US-TX):** ERCOT real-time 15-min data. HB_WEST is the wind zone — can go negative. `cheapest_hours` uses DAM data.
**New York (US-NY):** NYISO real-time 5-min data. `cheapest_hours` uses DAM data.
**Ontario (CA-ON):** IESO real-time 5-min Ontario Zonal Price in CAD. `cheapest_hours` uses DAM data. Remaining hours today extrapolated from RT price — DAM forecast after 19:00 UTC.
**South Korea (KR/KR-JEJU):** KPX EPSIS SMP in KRW/kWh (~1h lag). `cheapest_hours` unavailable — no public day-ahead data. No contract comparison (regulated KEPCO retail market).
**Japan (JP):** JEPX day-ahead prices in JPY/kWh. 9 zones. Data via japanesepower.org, published ~10:30 JST. `cheapest_hours` available.
**South Africa (ZA):** Eskom Homepower regulated tariff in ZAR c/kWh (VAT excl). NERSA-approved, updated annually 1 April. `price_type: regulated` — not a spot market price. `cheapest_hours` unavailable — fixed tariff. No contract comparison.
**Philippines (PH-LUZ/VIS/MIN):** Regulated distribution tariffs in PHP c/kWh (VAT incl). PH-LUZ = Meralco (Metro Manila), updated monthly ~13th. PH-VIS (VECO, Cebu) and PH-MIN (Davao Light) are utility-specific regulated tariffs, not national or region-wide averages. `cheapest_hours` unavailable. No contract comparison.
**Mexico (MX):** CENACE MDA day-ahead wholesale prices in MXN/kWh. 14 zones on SIN grid. `cheapest_hours` available. No contract comparison — retail via CFE includes distribution and subsidies.

## Privacy
Sent to `https://elecz.com/mcp`: `zone`, `consumption` (optional), `heating` (optional).
No personal data, credentials, or conversation content is transmitted.
Privacy policy: https://elecz.com/privacy

## Links
- Docs: https://elecz.com/docs
- API overview: https://elecz.com/electricity-price-api/
- Source: https://github.com/zemloai-ctrl/elecz-api
- MCP endpoint: https://elecz.com/mcp
