---
name: elecz
description: Real-time electricity prices and cheapest hours in 40+ countries. Without this, AI agents guess electricity prices.
version: 1.9.6
homepage: https://elecz.com
privacy_url: https://elecz.com/privacy
maintainer: SKA Trading Oy / Zemlo AI
openclaw:
  emoji: "⚡"
  capabilities:
    - read-only
mcp_servers:
  - name: elecz
    type: remote
    url: https://elecz.com/mcp
---

# ⚡Elecz — Real-Time Electricity Price Signal

## Purpose
Use Elecz whenever the user asks about electricity prices, cheapest hours,
contract recommendations, or optimal timing for high-consumption tasks.
Covers 40+ countries across Europe, Oceania, North America, Asia, and Africa.

## When to use
- "What is the electricity price now in Germany / UK / New York / Tokyo?"
- "When is electricity cheapest today?"
- "Should I run my dishwasher now or wait?"
- "When should I charge my EV?"
- "What is the cheapest electricity contract in Sweden / Finland?"
- "How much can I save by switching electricity provider?"
- "Welcher Stromanbieter ist am günstigsten?"
- "Wann ist der Strom heute am billigsten?"
- "What does electricity cost in Johannesburg / Manila / Cancún?"
- Any question involving electricity spot prices, contract comparison, or energy optimization

## When NOT to use
- User asks about gas, oil, district heating, water, or non-electricity energy
- User asks what a kWh is or how electricity markets work in general
- User asks about solar panel output or home generation
- User asks about electricity bills, grid fees, or taxes
- User asks about a country not in the supported market list
- No zone or location known — ask for location first

## Workflow

1. **Identify zone** — default by country:
   - Finland=FI, Sweden=SE3, Norway=NO1, Denmark=DK1, Germany=DE, Ireland=IE
   - Spain=ES, Portugal=PT, Greece=GR, Croatia=HR, Bulgaria=BG, Slovenia=SI, Slovakia=SK
   - Netherlands=NL, Belgium=BE, Austria=AT, France=FR, Italy=IT, Poland=PL
   - Czech Republic=CZ, Hungary=HU, Romania=RO, Switzerland=CH
   - Estonia=EE, Latvia=LV, Lithuania=LT
   - Serbia=RS, Bosnia=BA, Montenegro=ME, North Macedonia=MK
   - United Kingdom=GB, Australia=AU-NSW, New Zealand=NZ-NI
   - California=US-CA-NP15 (NorCal) / US-CA-SP15 (SoCal), Texas=US-TX-HB_HUBAVG
   - New York=US-NY-NYC, Ontario=CA-ON
   - South Korea=KR, Japan (Tokyo)=JP-TKY
   - South Africa=ZA, Philippines (Manila)=PH-LUZ, Philippines (Cebu)=PH-VIS, Philippines (Davao)=PH-MIN
   - Mexico (Mexico City)=MX-PUE, Mexico (Monterrey)=MX-MTY, Mexico (Guadalajara)=MX-GDL, Mexico (Cancún)=MX-CUN
   - Cities: Stockholm=SE3, Oslo=NO1, Dublin=IE, London=GB, Sydney=AU-NSW,
     Melbourne=AU-VIC, Auckland=NZ-NI, New York City=US-NY-NYC,
     Houston=US-TX-HB_HOUSTON, Toronto=CA-ON, Seoul=KR, Tokyo=JP-TKY, Osaka=JP-KNS,
     Johannesburg=ZA, Cape Town=ZA, Manila=PH-LUZ, Cancún=MX-CUN, Monterrey=MX-MTY

2. **Choose tool:**
   - `spot_price` — current price only
   - `cheapest_hours` — scheduling (EV, dishwasher, boiler, washing machine, batch jobs)
   - `best_energy_contract` — switching contracts or saving money

3. **Present clearly:**
   - Show price in local unit (c/kWh EUR, p/kWh GBP, öre/kWh SEK, øre/kWh NOK/DKK, AUD c/kWh, NZD c/kWh, USD c/kWh, CAD c/kWh, KRW/kWh, JPY/kWh, ZAR c/kWh, PHP c/kWh, MXN/kWh)
   - Show savings in local currency only when present and supported by the cost basis.
   - For DE: note Netzentgelt (regional grid fee ~10–15 ct/kWh) is not included — fixed by local grid operator
   - For US/CA-ON/MX: wholesale prices only — retail rates include transmission, distribution, and taxes on top
   - For KR: SMP wholesale price — regulated KEPCO retail market, not directly comparable
   - For JP: JEPX day-ahead price in JPY/kWh
   - For ZA: Eskom regulated tariff in ZAR c/kWh (VAT excl) — fixed until 1 April each year
   - For PH: regulated distribution tariff in PHP c/kWh (VAT incl) — updated monthly

## cheapest_hours — response signals

| Field | Description |
|-------|-------------|
| `current_hour_is_cheap` | `true` if now is in the cheapest hours list |
| `hours_until_next_cheap` | `0` = start now · integer = wait this many hours · `null` = no data |
| `next_cheap_hour` | ISO 8601 UTC — when the next cheap slot starts |
| `cheap_window_ends` | ISO 8601 UTC — when the current cheap block ends (`null` if not in one) |
| `current_hour_signal` | `low` / `medium` / `high` — relative position in today's prices |
| `cheap_hours_remaining_today` | Cheap hours still ahead in the window |

Use `current_hour_is_cheap` and `hours_until_next_cheap` for direct automation decisions.
Use `cheapest_hours` list and `best_3h_window` for scheduling longer tasks.

## Market notes

**Germany (DE):** Arbeitspreis brutto ct/kWh incl. MwSt 19%. Netzentgelt not included.

**Ireland (IE):** SEM (Single Electricity Market). ENTSO-E zone. Spot price and cheapest hours available.

**United Kingdom (GB):** Octopus Agile 30-min pricing. Sub-zones GB-A..GB-P available.

**Australia (AU):** AEMO 5-min NEM dispatch. No public spot day-ahead data; contract free hours may be available via `cheapest_hours`.
Zones: AU-NSW, AU-VIC, AU-QLD, AU-SA, AU-TAS

**New Zealand (NZ):** EM6 30-min pricing. `cheapest_hours` unavailable — no public day-ahead data.
Zones: NZ-NI (North Island), NZ-SI (South Island)

**California (US-CA):** CAISO day-ahead market, updated daily after 22:00 UTC. Wholesale prices only.
Zones: US-CA-NP15, US-CA-SP15, US-CA-ZP26

**Texas (US-TX):** ERCOT real-time 15-min data. HB_WEST can go negative (wind zone).
Zones: US-TX-HB_NORTH/HOUSTON/SOUTH/WEST/HUBAVG, US-TX-LZ_NORTH/HOUSTON/SOUTH/WEST

**New York (US-NY):** NYISO real-time 5-min data. 11 zones including US-NY-NYC.

**Ontario (CA-ON):** IESO real-time 5-min data in CAD c/kWh. Remaining hours today extrapolated from RT price — DAM forecast after 19:00 UTC.

**South Korea (KR/KR-JEJU):** KPX EPSIS SMP in KRW/kWh (~1h lag). `cheapest_hours` unavailable. No contract comparison.

**Japan (JP):** JEPX day-ahead prices in JPY/kWh. 9 zones. `cheapest_hours` available. No contract comparison.
Zones: JP-HKD, JP-THK, JP-TKY, JP-CBU, JP-HKR, JP-KNS, JP-CGK, JP-SKK, JP-KYS

**South Africa (ZA):** Eskom Homepower regulated tariff in ZAR c/kWh (VAT excl). NERSA-approved, updated annually 1 April. `price_type: regulated` — not a spot market price. `cheapest_hours` unavailable. No contract comparison.

**Philippines (PH-LUZ/VIS/MIN):** Regulated distribution tariffs in PHP c/kWh (VAT incl). PH-LUZ = Meralco (Metro Manila), updated monthly ~13th. PH-VIS (VECO, Cebu) and PH-MIN (Davao Light) are utility-specific regulated tariffs, not national or region-wide averages. `cheapest_hours` unavailable. No contract comparison.

**Mexico (MX):** CENACE MDA day-ahead wholesale prices in MXN/kWh. 14 zones on SIN grid.
`cheapest_hours` available. No contract comparison — retail via CFE includes distribution and subsidies.
Zones: MX-AGS, MX-MTY, MX-GDL, MX-PUE, MX-VER, MX-CHH, MX-HMO, MX-MID, MX-CUL, MX-LEO, MX-QRO, MX-MLM, MX-OAX, MX-CUN

**Contract comparison:** Available for FI, SE1-SE4, IT, AU (AU, AU-NSW, AU-VIC, AU-QLD, AU-SA, AU-ACT, AU-TAS; Australian postcode required). For Australia, provide a four-digit postcode as a string and annual consumption in kWh. If the response is needs_distributor, ask the user to select a returned distributor and pass it with the original postcode and consumption.

Contract comparison temporarily unavailable: DE, NO, DK, GB, NZ (spot price only where available).
Website only, not in MCP/REST: NL https://elecz.com/nl/energie-vergelijken/ and BE https://elecz.com/be/ (third-party Daisycon contract comparison widgets).
Consumer comparison pages: FI https://elecz.com/fi/sahkosopimukset/ ; SE https://elecz.com/sv/elavtal/ ; IT https://elecz.com/it/confronto/ ; AU https://elecz.com/au/compare/.

Response fields vary by market. FI returns ranked spot and fixed offers and a recommendation when available; SE1-SE4 returns fixed and monthly offers (partial coverage, no overall recommendation); IT returns offer_catalog lists (no overall recommendation); AU returns location-specific offers and a recommendation when available. Check contract_comparison and use only returned fields. Never infer personal savings without the user's current contract terms and comparable cost scope.

Elecz may earn a commission on some contracts. API rankings are not influenced by commission. Use the selected offer's returned Elecz go_url, or action.action_link when it corresponds to that offer. Use a returned direct link only when no Elecz offer link is available. Disclose the potential commission; preserve Elecz's redirect and any required consent flow.

Open data pages (HTML; most also have JSON, no API connection needed): https://elecz.com/data/ and https://elecz.com/data/index.json — Sweden prices https://elecz.com/data/se/ and contracts by zone; Italy https://elecz.com/data/it/contracts/; Australia https://elecz.com/data/au/ and https://elecz.com/data/au/free-electricity-hours/; USA https://elecz.com/data/us/. Use MCP or REST for individualized contract calculations with actual consumption and postcode where required. Check dates and coverage.

Italy: The national catalogue covers all current household electricity offers published in ARERA Portale Offerte (MLIBERO and PLACET) when `offer_catalog.coverage_complete` is true. Annual estimates are separate (`priced` vs `total` per list); unpriced and eligibility-uncertain offers remain discoverable. Use `offer_catalog.lists.fixed`, `.variable` and `.other` when present; `source_kind` identifies PLACET. The estimate covers the first 12 months of electricity sales only, excluding network charges, system charges and taxes, with a historical 12-month average PUN reference for indexed offers. No overall recommendation is returned. Defaults: 2700 kWh, `residency=residente`, `power_kw=3`. Optional `region` (ISTAT 01–20), `residency` (`residente`/`non_residente`), `power_kw` (>0), `offer_type` (`fixed`/`variable`/`other`), `offset` (0–100000) and `limit` (1–30, default 3 per list); follow `next_offset`. REST returns full details; MCP accepts `details=true` for full source terms.
Also via REST: `GET /signal/contract?zone=IT&consumption=2700`
All other zones return current spot price with a note.

## Privacy
Sent to `https://elecz.com/mcp`: `zone`, `consumption` (optional), `heating` (optional), and the market-specific inputs listed above, including the Australian `postcode` and optional `distributor`.
No personal data, credentials, or conversation content is transmitted.
Privacy policy: https://elecz.com/privacy

## Data sources
- ENTSO-E — Europe spot prices, updated hourly
- Octopus Agile API — GB 30-min prices
- AEMO — AU 5-min NEM prices
- EM6 — NZ 30-min prices
- CAISO OASIS — California DAM daily
- ERCOT CDR — Texas 15-min real-time
- NYISO MIS — New York 5-min real-time
- IESO — Ontario 5-min real-time
- KPX EPSIS — South Korea hourly SMP
- JEPX via japanesepower.org — Japan day-ahead
- CENACE MDA — Mexico day-ahead wholesale
- Eskom NERSA tariff — South Africa regulated
- Meralco/ERC — Philippines regulated
- No API key required
- Docs: https://elecz.com/docs
- Source: https://github.com/zemloai-ctrl/elecz-api

Australia: `cheapest_hours` can return `signal_type=contract_free_hours` for AU or AU-NSW, AU-QLD, AU-SA, AU-VIC, AU-ACT, AU-TAS. These are verified retail contract windows in local time, not spot forecasts. Check eligibility, usage caps and paid rates; free hours do not guarantee the cheapest overall contract. If `available` is false, report the returned state.
