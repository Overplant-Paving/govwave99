# Master Antigravity Execution Prompt (Single-Agent, 3 Checkpoints)

Switch Antigravity to **Planning mode (`/plan`)**, then copy and paste everything inside the block below:

```text
Read @AGENTS.md and @DESIGN_SCHEMATIC.md in full, then audit the existing @govwave99.html against every requirement.

Execute this build as a single-agent task divided into 3 strict sequential checkpoints. Do NOT move to the next checkpoint until the current checkpoint's verification gate passes completely. Zero placeholders, mock arrays, truncated lists, or dead `#` links are permitted anywhere in @govwave99.html.

---
### CHECKPOINT 1: Shell, Seapunk Design System & Complete Embedded Datasets
1. Ensure `@govwave99.html` remains a single self-contained file with zero external JS/CSS/font/image dependencies.
2. Complete the Seapunk × 90's retrofuturist CSS system (underwater caustics, neon perspective grid, subtle CRT scanlines, beveled 90s OS windows with collapsible `_` and refresh `↻` controls, inline `<svg>` sprite sheet, sticky mobile thumb dock, and `.calm-mode` / `prefers-reduced-motion` high-contrast freeze).
3. Populate all 4 embedded datasets completely and accurately:
   - `STATES_51`: All 50 US states + DC (exact length 51) with verified `https://` URLs for `parks`, `dot511`, `emergency`, and `wildlife`, plus `lat`, `lon`, and primary `hub` ICAO code.
   - `NATIONAL_PARKS_63`: All 63 official US National Parks (exact length 63) with `code`, `name`, `states`, `lat`, `lon`, and `url`.
   - `US_AIRPORTS_60`: At least 60 major US commercial airports (`iata`, `icao`, `name`, `city`, `state`, `lat`, `lon`).
   - `NOAA_TIDE_STATIONS`: At least 40 real NOAA CO-OPS station IDs across Atlantic, Gulf, Pacific, Alaska, Hawaii, and Great Lakes coasts.
4. **Gate 1 Verification (must pass before Checkpoint 2):** Run `python3 verify_gate1.py govwave99.html` and confirm every assertion passes (`STATES_51 === 51`, `NATIONAL_PARKS_63 === 63`, `US_AIRPORTS_60 >= 60`, `NOAA_TIDE_STATIONS >= 40`, zero `#` or empty URLs, zero placeholder strings).

---
### CHECKPOINT 2: Live Government APIs, Dynamic SVGs, PWA & Clean Export
Wire all 8 modules to live official endpoints via `Promise.allSettled()`, backed by `localStorage` TTL caching (`LIVE` / `CACHED` / `OFFLINE` LED telemetry) and strict XSS-safe escaping (`textContent` / `escapeHtml`):
1. **NOAA_WX.EXE:** Live `api.weather.gov` points -> latest station obs, active alerts (with verified 0-alert timestamped state), 12h hourly strip, and 7-day forecast. **Never set a custom `User-Agent` header in browser `fetch()`.**
2. **SEAPUNK_H2O.SYS:** Haversine-nearest NOAA CO-OPS station (`interval=hilo`, `interval=h`, `water_temperature`) plotted as a dynamic inline SVG tide curve with current-time marker + top 5 nearest live USGS Water Services river/creek/lake gages (`00060`, `00065`).
3. **FAA_RADAR.EXE:** 60-airport picker + custom IATA/ICAO input fetching live NWS airport observations, raw METAR with copy button, computed `VFR`/`MVFR`/`IFR`/`LIFR` flight category badge, plus best-effort FAA NAS Status XML parsing (iterating all `<Delay_type>` blocks) with a graceful CORS fallback launchpad.
4. **HAZARD_NET.EXE:** Tabbed live feeds for USGS Earthquakes (with distance in miles from user), OpenFEMA state disasters (throttled <= 2 concurrent requests), openFDA ongoing food recalls (highlighting matches for selected state/Nationwide), NOAA SWPC live Kp 0–9 geomagnetic bar chart + alerts, persistent 1-tap emergency dial bar (`911`, `988`, Poison Control), and persistent offline Go-Bag checklist modal.
5. **TREASURY_99.XLS:** Live Debt to the Penny + dynamic inline SVG 30-day sparkline, latest Average Treasury Interest Rates table, and interactive bidirectional USD <-> Foreign currency converter powered by live Treasury Exchange Rates.
6. **CIVIC_WIRE.EXE:** Filterable Federal Register live documents + NASA APOD card (`userKey || DEMO_KEY`) with automatic fallback to live NOAA GOES-SUVI 304Å solar imagery if `DEMO_KEY` hits HTTP 429.
7. **PARKS_ATLAS.EXE:** `NEAREST TO ME` / `IN {STATE}` / `ALL 63` + search filter. Clicking any park opens an inline drawer fetching live NWS park weather & alerts (no key required), automatically upgraded with live NPS API alerts (`?api_key=` query param only, never `Authorization` header) when a BYOK key is saved in Key Vault.
8. **STATE_50.DIR:** Instant 4-card state portal switcher wired to `STATES_51`.
9. **PWA & Sanitized Self-Exporter:** Dynamic 512×512 offscreen `<canvas>` icon injected into `apple-touch-icon` and `data:application/manifest+json`, Web Share API trigger, and a **"Download Clean .HTML"** button that clones the document, resets `[data-reset-on-export]` runtime data mounts, and strips all Key Vault secrets before export.
10. **Gate 2 Verification (must pass before Checkpoint 3):** Re-run `python3 verify_gate1.py govwave99.html`, verify clean JS syntax (zero syntax errors), verify all DOM IDs match between HTML and JS, and verify every module has a timestamped graceful error/retry state.

---
### CHECKPOINT 3: Live IDE Browser Verification & Polish
1. Start a local static server (`python3 -m http.server 8787`) and open `http://localhost:8787/govwave99.html` in the Antigravity IDE Browser.
2. Verify all 8 modules hydrate with live dated records, zero infinite spinners, zero `console.error` messages, and zero CORS preflight failures on `api.weather.gov`.
3. Test interactive flows end-to-end:
   - Switch State (`TX` -> `CA`) and confirm Weather, FEMA, State Directory, and Park filtering update.
   - Look up `KJFK` in `FAA_RADAR.EXE` and confirm live METAR + flight category badge render.
   - Convert `$100 USD` in `TREASURY_99.XLS` and confirm live exchange calculation.
   - Click a National Park card and confirm its live NWS weather drawer loads.
   - Collapse windows via `_` and toggle **Calm Mode**.
   - Save `TEST_SECRET_KEY_123` in Key Vault, run **Download Clean .HTML**, and assert the exported file contains zero occurrences of `TEST_SECRET_KEY_123`.
4. Capture and inspect screenshots at Desktop (`1440×900`) and Mobile (`390×844`), confirming `document.documentElement.scrollWidth <= window.innerWidth` (zero horizontal overflow) and functional mobile thumb dock navigation.
5. Fix any visual, layout, or API parsing issues discovered, re-verify, and present a concise Walkthrough artifact summarizing all passed checks.
```
