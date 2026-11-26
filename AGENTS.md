# GOVWAVE 99 — Antigravity Workspace Rules

## Mission
Finish and harden `govwave99.html` into a production-ready, zero-dependency, single-file civic information and recreation web app with a Seapunk × 90's Maximalist Retrofuturist aesthetic.

## Hard Architectural Constraints
1. **Single-File Deliverable:** Everything (HTML, CSS, inline SVG sprite sheet, embedded 51-state/63-park/60-airport/40-tide-station datasets, PWA manifest/canvas icon generator, and all API logic) MUST live inside `govwave99.html`. Never introduce npm packages, build bundlers, external JS/CSS CDNs, or remote image assets (other than live NASA/NOAA media responses).
2. **Zero Placeholders Policy:** Every section, tab, card, chart, and interactive tool MUST populate with real live API data or complete verified embedded datasets. Forbidden patterns: `TODO`, `FIXME`, `Lorem ipsum`, `Coming soon`, `Sample data`, `mockData`, truncated state/park lists (`...add remaining states`), or `href="#"` dead links.
3. **Browser-Safe Government API Hygiene:**
   - NEVER set a custom `User-Agent` header on `api.weather.gov` browser `fetch()` requests (breaks CORS preflight).
   - Pass optional BYOK `api.data.gov` / NPS keys strictly via `?api_key=` query params, never `Authorization` headers.
   - Throttle OpenFEMA requests to max 2 concurrent calls.
   - Use `Promise.allSettled()` so one offline agency never blocks or crashes the dashboard.
   - Escape all untrusted API text before DOM insertion; prefer `textContent` or an explicit `escapeHtml()` helper.
4. **Offline & Export Readiness:**
   - Cache every successful API payload in `localStorage` with TTL and render a visible `LIVE` / `CACHED` / `OFFLINE` status LED per window.
   - The "Download Clean .HTML" exporter MUST clone the document, clear runtime-fetched DOM nodes back to clean loading shells, and strip all user BYOK keys before triggering download.
5. **Visual & Accessibility Guardrails:**
   - Preserve the Seapunk × 90's retrofuturist aesthetic (caustics, wireframe grid, beveled 90s OS windows, collapsible `_` titlebars, inline SVG sprites, marquee ticker).
   - Maintain >= 4.5:1 text contrast on all data cards and >= 44px touch targets on mobile.
   - Ensure zero horizontal overflow at 375px–390px viewport width.
   - `.calm-mode` and `@media (prefers-reduced-motion: reduce)` MUST freeze all animations and switch to high-contrast dark mode.

## Mandatory Verification Before Completion
Before declaring the task done, run `python3 verify_gate1.py govwave99.html`, start a local static server (`python3 -m http.server 8787`), open `http://localhost:8787/govwave99.html` in the Antigravity IDE Browser, capture visual screenshots at both Desktop (`1440×900`) and Mobile (`390×844`), inspect browser console errors, verify live data renders in all 8 modules, and test State switching, Airport lookup, Currency Converter, National Park live weather drawer, Calm Mode, and Clean HTML Export.
