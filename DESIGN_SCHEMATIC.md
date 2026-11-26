# GOVWAVE 99 // SEAPUNK CIVIC HUB — COMPLETE DESIGN SCHEMATIC

## 1. Deliverable & Architecture Contract
- **Final Output:** `govwave99.html` (single self-contained HTML file).
- **Runtime Dependencies:** ZERO external JS frameworks, CSS libraries, web fonts, CDNs, or static remote images. Every stylesheet, inline SVG sprite, embedded dataset, PWA icon generator, and API client ships inside the final HTML file.
- **Zero-Placeholder Mandate:** No `TODO`, `FIXME`, `Lorem ipsum`, mock arrays, truncated state/park lists, or dead `#` anchors. Every module hydrates from live official US government endpoints on initial load without requiring API keys. Optional BYOK keys only enrich already-working views.

### Responsive Layout Wireframe

```text
DESKTOP (>= 1024px) — 12-Column Bento OS Desktop
+======================================================================================+
| [LIVE MARQUEE TICKER: NWS ALERTS • US DEBT $XX.XXT • LATEST M4.2 QUAKE • KP INDEX]   |
+======================================================================================+
| [🐬 GOVWAVE 99] [📍 GPS] [State: TX ▼] [Airport: KDFW] [⚡Calm] [🚨Kit] [🔑Keys] [📤] |
+--------------------------------------------------------------------------------------+
| [ALL] [☁️WEATHER/H2O] [✈️FLIGHTS] [🚨SAFETY] [💰FINANCE] [🏛️NEWS/SPACE] [🌲PARKS]    |
+--------------------------+--------------------------+--------------------------------+
| [NOAA_WX.EXE     _ ↻]    | [SEAPUNK_H2O.SYS _ ↻]    | [FAA_RADAR.EXE        _ ↻]     |
| • Live Obs & Alerts      | • Nearest Tide Sine SVG  | • Live METAR & VFR/IFR Badge   |
| • 12h Hourly Strip       | • High/Low + Water Temp  | • Wind/Vis/Ceiling/Altimeter   |
| • 7-Day Forecast Cards   | • USGS River/Lake Gages  | • FAA NAS Status + 1-Tap Tools |
+--------------------------+--------------------------+--------------------------------+
| [HAZARD_NET.EXE  _ ↻]    | [TREASURY_99.XLS _ ↻]    | [CIVIC_WIRE.EXE       _ ↻]     |
| • USGS Quakes (Distance) | • Debt to Penny + SVG    | • Federal Register Docs        |
| • OpenFEMA Disasters     | • Avg Interest Rates     | • NASA APOD / NOAA Solar Img   |
| • openFDA Recalls + SWPC | • Live FX Converter      | • Filterable Gov Bulletins     |
+--------------------------+--------------------------+--------------------------------+
| [PARKS_ATLAS.EXE (8-col span)                _ ↻]   | [STATE_50.DIR (4-col) _ ↻]     |
| • 63 National Parks (Nearest / By State / All 63)   | • Selected State Parks Portal  |
| • Click Park -> Live NWS Park Weather + NPS Alerts  | • 511 Traffic / EM / Wildlife  |
+-----------------------------------------------------+--------------------------------+

MOBILE (375px–430px) — Single Column + Sticky 1-Thumb Dock
+------------------------------------+
| [MARQUEE TICKER]                   |
| [🐬 GOVWAVE 99] [⚡] [🚨] [🔑] [📤] |
| [📍GPS] [TX ▼] [KDFW]              |
+------------------------------------+
| [ACTIVE MODULE WINDOW(S)]          |
| (Collapsible 90s Titlebar,         |
|  44px+ touch targets,              |
|  zero horizontal overflow)         |
+------------------------------------+
| [☁️WX] [✈️AIR] [🚨SAFE] [💰$] [🌲PK]| <-- Fixed bottom dock (safe-area-inset-bottom)
+------------------------------------+
```

---

## 2. Visual Design System: Seapunk × 90's Maximalist Retrofuturism

### 2.1 Color & Surface Tokens (`:root`)
```css
:root {
  /* Abyssal Canvas & Perspective Grid */
  --bg-abyss: #021820;
  --bg-deep: #042533;
  --grid-cyan: #00f5d4;
  --dolphin-blue: #00bbf9;
  --vapor-pink: #ff2a85;
  --acid-lime: #b5ff00;
  --warn-amber: #ffbe0b;
  --alert-red: #ff3864;

  /* 90s OS Chrome & High-Contrast Readable Surfaces */
  --win-bg: rgba(5, 29, 40, 0.94);
  --win-card: #082735;
  --win-card-alt: #0b3344;
  --bevel-light: #7ef9e8;
  --bevel-mid: #1d6f82;
  --bevel-dark: #011017;
  --text-main: #ebffff;      /* >= 12:1 contrast against --win-card */
  --text-muted: #9ad8e6;     /* >= 7:1 contrast against --win-card */

  /* Typography (Zero-Latency System Stacks) */
  --font-display: 'Trebuchet MS', 'Arial Black', Impact, sans-serif;
  --font-mono: ui-monospace, 'SFMono-Regular', Menlo, Consolas, monospace;
  --font-ui: system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;

  /* Radii & Shadows */
  --shadow-hard: 4px 4px 0px #010c11;
  --touch-min: 44px;
}
```

### 2.2 Signature Atmospheric Layers (Pure CSS)
1. **Underwater Caustic Backdrop:** Fixed background layer using 3 overlapping `radial-gradient` pools (`--dolphin-blue` 14%, `--grid-cyan` 10%, `--vapor-pink` 8%) animated with slow `background-position` drift (`24s linear infinite`).
2. **Perspective Neon Wireframe Floor:** Fixed bottom `38vh` pseudo-element using repeating linear-gradient grid lines (`--grid-cyan` 22%) with `transform: perspective(420px) rotateX(65deg)` and top fade mask (`linear-gradient(to bottom, transparent, black 45%)`).
3. **Subtle CRT Scanline Overlay:** `pointer-events: none; z-index: 999;` repeating 1px horizontal lines at `rgba(0, 245, 212, 0.03)`.
4. **90's OS Window Chrome:**
   - Outer frame: `border: 3px outset var(--bevel-mid); box-shadow: var(--shadow-hard); background: var(--win-bg);`
   - Titlebar: `linear-gradient(90deg, #0077b6 0%, #00f5d4 55%, #ff2a85 100%)` with high-contrast shadowed crisp title `[☁️ NOAA_WX.EXE]`, live status LED (`LIVE` lime / `CACHED` amber / `OFFLINE` pink), and tactile `_` (collapse/expand body) + `↻` (manual module refresh) buttons.

### 2.3 Calm / Emergency Mode (`.calm-mode` & `prefers-reduced-motion`)
When `body.calm-mode` is toggled (persisted in `localStorage`) OR `@media (prefers-reduced-motion: reduce)` matches:
- Disable all animations and transitions (`animation: none !important; transition: none !important;`).
- Hide caustic glow, wireframe grid, and CRT scanlines (`display: none`).
- Pause scrolling marquee ticker and wrap items into a readable static alert strip.
- Switch surfaces to matte high-contrast `#0b1115` background, `#131d24` cards, `#ffffff` primary text, and `1px solid #355061` borders.

### 2.4 Inline SVG Sprite Sheet (`<svg style="display:none">`)
Must define clean, stroke/gradient `<symbol viewBox="0 0 32 32">` icons:
- `#ico-dolphin`, `#ico-globe`, `#ico-palm`, `#ico-yinyang`, `#ico-radar`, `#ico-hazard`, `#ico-wave`, `#ico-money`, `#ico-news`, `#ico-share`.

---

## 3. State Management, Telemetry & Cache Architecture

### 3.1 Persistent Application State (`gw99_prefs_v1`)
```json
{
  "lat": 32.7767,
  "lon": -96.7970,
  "locationLabel": "Dallas, TX",
  "state": "TX",
  "airportIcao": "KDFW",
  "calmMode": false,
  "activeTab": "all",
  "collapsedWindows": [],
  "keys": {
    "nps": "",
    "nasa": ""
  }
}
```
Switching the State dropdown updates `state`, sets `lat`/`lon` to that state's capital/major hub coordinates, picks the primary hub `airportIcao` for that state, and re-runs location-sensitive fetchers (`weather`, `water`, `aviation`, `hazards/fema`, `parks`, `stateDir`). Clicking `📍 GPS` updates `lat`/`lon`, resolves nearest state/city via NWS `/points/`, picks nearest airport and tide station via Haversine distance, and refreshes.

### 3.2 `CACHE_STORE` TTL Policy (`gw99_cache_{key}`)
| Cache Key | TTL | Stale-Offline Fallback |
| :--- | :--- | :--- |
| `nws_points_{lat}_{lon}` | 6 hours | Serve stale + `OFFLINE` LED |
| `nws_wx_{grid}` | 15 min | Serve stale + timestamp |
| `noaa_tides_{station}_{date}` | 3 hours | Serve stale + timestamp |
| `usgs_water_{bbox}` | 15 min | Serve stale + timestamp |
| `aviation_{icao}` | 10 min | Serve stale + timestamp |
| `usgs_quakes` | 10 min | Serve stale + timestamp |
| `openfema_{state}` | 6 hours | Serve stale + timestamp |
| `openfda_recalls` | 6 hours | Serve stale + timestamp |
| `swpc_spacewx` | 15 min | Serve stale + timestamp |
| `treasury_all` | 12 hours | Serve stale + timestamp |
| `fedreg_docs` | 1 hour | Serve stale + timestamp |
| `nasa_apod_{date}` | 12 hours | Auto-fallback to live NOAA SUVI 304Å sun PNG |
| `nps_park_{code}` | 30 min | Fallback to live NWS park weather |

Every fetcher returns `{ status: 'LIVE' | 'CACHED' | 'OFFLINE' | 'ERROR', updatedAt: ISOString, data }`. All 8 module initializers execute concurrently via `Promise.allSettled()`.

---

## 4. Complete API Contracts & UI Specifications (All 8 Modules)

### Module 1: `NOAA_WX.EXE` — Weather, Hourly, 7-Day & Alerts
- **Endpoints (Keyless, CORS OK):**
  1. `GET https://api.weather.gov/points/{lat.toFixed(4)},{lon.toFixed(4)}`
  2. Returned `properties.forecast`, `properties.forecastHourly`, `properties.observationStations` -> `features[0].id` -> `/observations/latest`
  3. `GET https://api.weather.gov/alerts/active?point={lat.toFixed(4)},{lon.toFixed(4)}` (fallback `?area={STATE}`)
- **CORS Guardrail:** NEVER pass a custom `User-Agent` header in `fetch()` options.
- **Required Rendered UI:** Active Alerts banner (or verified `✓ 0 Active NWS Alerts • Checked HH:MM`), current conditions hero, 12-hour horizontal hourly strip, and 7-day forecast cards with expandable detail text.

### Module 2: `SEAPUNK_H2O.SYS` — Coastal Tides & Inland Rivers/Lakes
- **Endpoints (Keyless, CORS OK):**
  1. **NOAA CO-OPS** (Haversine-nearest station from `NOAA_TIDE_STATIONS`):
     - `GET https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?date=today&station={id}&product=predictions&datum=MLLW&time_zone=lst_ldt&interval=hilo&units=english&format=json`
     - Hourly curve points: same URL with `interval=h`
     - Water temp: same URL with `product=water_temperature&date=latest`
  2. **USGS Water Services** (±0.65° bbox, auto-expanding to ±1.5° if <3 sites):
     - `GET https://waterservices.usgs.gov/nwis/iv/?format=json&bBox={w},{s},{e},{n}&parameterCd=00060,00065&siteStatus=active`
- **Required Rendered UI:** Nearest tide station info + water temp pill, **dynamic inline SVG tide curve** (`viewBox="0 0 360 120"`) with current-time marker + High/Low chips, and top 5 nearest USGS river/creek/lake gages (ft & cfs).

### Module 3: `FAA_RADAR.EXE` — Live Airport Weather, Flight Category & NAS Status
- **Endpoints:**
  1. **Primary Live (Keyless, CORS OK):** `GET https://api.weather.gov/stations/{ICAO}/observations/latest` (auto-normalize 3-letter codes: `DFW`->`KDFW`, `ANC`->`PANC`, `FAI`->`PAFA`, `HNL`->`PHNL`, `OGG`->`PHOG`, `SJU`->`TJSJ`).
     - Compute `LIFR` / `IFR` / `MVFR` / `VFR` from ceiling & visibility.
  2. **Best-Effort FAA NAS Status XML:** `GET https://nasstatus.faa.gov/api/airport-status-information` parsed with `DOMParser`, iterating ALL `<Delay_type>` blocks. If CORS blocks it, gracefully display NWS live airport weather + 1-tap launch buttons (`nasstatus.faa.gov`, `aviationweather.gov/data/metar/?ids={ICAO}&hours=3&taf=1`, `tsa.gov`, `flightaware.com/live/airport/{ICAO}`).
- **Required Rendered UI:** 60-airport `<select>` + free-text IATA/ICAO input + Fetch button, Flight Category badge, wind/vis/ceiling/altimeter/temp/dewpoint cards, raw METAR box with Copy button, and FAA NAS status / launchpad.

### Module 4: `HAZARD_NET.EXE` — Quakes, FEMA, FDA Recalls & Space Weather
- **Endpoints (Keyless, CORS OK):**
  1. **USGS Quakes:** `https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&limit=15&minmagnitude=2.5&orderby=time` (compute miles from user).
  2. **OpenFEMA (max 2 concurrent):** `https://www.fema.gov/api/open/v2/DisasterDeclarationsSummaries?$filter=state eq '{STATE}'&$orderby=declarationDate desc&$top=8`.
  3. **openFDA Food Recalls:** `https://api.open.fda.gov/food/enforcement.json?search=status:"Ongoing"&sort=report_date:desc&limit=8` (highlight matches for selected `STATE` or `Nationwide`).
  4. **NOAA SWPC:** `https://services.swpc.noaa.gov/products/noaa-planetary-k-index-forecast.json` & `https://services.swpc.noaa.gov/products/alerts.json`.
- **Required Rendered UI:** Persistent 1-tap dial strip (`911`, `988`, Poison Control `1-800-222-1222`) + Go-Bag Checklist modal trigger, 4 internal sub-tabs (`QUAKES`, `FEMA`, `FDA RECALLS`, `SPACE WX`), and dynamic Kp 0–9 bar chart.

### Module 5: `TREASURY_99.XLS` — Debt, Yields & Live FX Converter
- **Endpoints (Keyless, CORS OK):**
  1. `https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny?sort=-record_date&page[size]=30`
  2. `https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/avg_interest_rates?sort=-record_date&page[size]=17`
  3. `https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/rates_of_exchange?sort=-record_date&page[size]=120`
- **Required Rendered UI:** National Debt headline + Public/Intragov split + 30-day delta + **dynamic inline SVG 30-day sparkline**, Average Treasury Interest Rates table, and interactive bidirectional **USD <-> Foreign Currency Converter**.

### Module 6: `CIVIC_WIRE.EXE` — Federal Register News & NASA/Space Media
- **Endpoints (Keyless / `DEMO_KEY`, CORS OK):**
  1. `https://www.federalregister.gov/api/v1/documents.json?per_page=12&order=newest` (filter chips: `ALL`, `PRESDOCU`, `RULE`, `PRORULE`, `NOTICE`).
  2. `https://api.nasa.gov/planetary/apod?api_key={userNasaKey || 'DEMO_KEY'}` with automatic fallback to `https://services.swpc.noaa.gov/images/animations/suvi/primary/304/latest.png` if HTTP 429 or failure.

### Module 7: `PARKS_ATLAS.EXE` — All 63 US National Parks + Live Park Weather & NPS BYOK
- **Embedded Dataset:** `NATIONAL_PARKS_63` (exact length `=== 63`: `code`, `name`, `states`, `lat`, `lon`, `url`).
- **Live On-Demand:** Clicking any park opens an inline drawer fetching live `api.weather.gov/points/{lat},{lon}` 3-day forecast + alerts (keyless), plus official NPS Conditions, Maps, and Recreation.gov links.
- **Optional BYOK Upgrade:** When `keys.nps` is set in Key Vault, fetch `https://developer.nps.gov/api/v1/alerts?parkCode={code}&api_key={KEY}` (query param only, NEVER `Authorization` header).
- **UI:** `NEAREST TO ME` | `IN {STATE}` | `ALL 63` toggle + search box.

### Module 8: `STATE_50.DIR` — Complete 50-State + DC Civic & Recreation Directory
- **Embedded Dataset:** `STATES_51` (exact length `=== 51`: AL–WY + DC), each with verified `https://` URLs for `parks`, `dot511`, `emergency`, and `wildlife`, plus `lat`, `lon`, `hub`.
- **UI:** 4 tactile 90s link-cards updating instantly when selected state changes.

---

## 5. PWA Bootstrap, Mobile Sharing & Sanitized Self-Export
1. **Dynamic Canvas Icon & Manifest (`PWA_BOOT`):** Offscreen `512×512` `<canvas>` generating PNG Data URL for `apple-touch-icon`, `icon`, and inline `data:application/manifest+json`.
2. **Share & Export Modal:** Web Share API (`navigator.share`) when supported, iOS/Android home-screen install guide, and **"Download Clean .HTML"** self-exporter that clones `document.documentElement`, resets `[data-reset-on-export]` containers, and strips all Key Vault input values/secrets before downloading.

---

## 6. Security, Accessibility & Browser Verification Acceptance Criteria
- All API strings escaped via `escapeHtml()` or `textContent`; validate `https://` URLs before assigning `href`.
- Keyboard-navigable tabs/modals (`Escape` closes modals), `>= 44×44px` mobile tap targets, `>= 4.5:1` contrast, zero horizontal overflow at `390×844`.
- Must pass `python3 verify_gate1.py govwave99.html` AND live IDE Browser verification on `http://localhost:8787/govwave99.html`.
