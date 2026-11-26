---
trigger: glob
globs: "*.html"
description: "Strict completeness, live API parsing, and zero-placeholder enforcement for govwave99.html"
---

# Zero-Placeholder & Completeness Audit Rules

Whenever modifying `govwave99.html`, enforce these checks:
1. **Complete Embedded Datasets:**
   - `STATES_51` must contain all 50 US states + DC (exact length === 51), each with valid `https://` URLs for `parks`, `dot511`, `emergency`, and `wildlife`, plus `lat`, `lon`, and `hub`.
   - `NATIONAL_PARKS_63` must contain all 63 US National Parks (exact length === 63) with accurate 4-letter `code`, `name`, `states`, `lat`, `lon`, and `url`.
   - `US_AIRPORTS_60` must contain at least 60 major US commercial airports with `iata`, `icao`, `name`, `city`, `state`, `lat`, `lon`.
   - `NOAA_TIDE_STATIONS` must contain at least 40 real NOAA CO-OPS station IDs spanning Atlantic, Gulf, Pacific, Alaska, Hawaii, and Great Lakes coasts.
2. **Real Visualizers, Not Static Boxes:**
   - Tide module must programmatically generate an inline SVG curve from actual NOAA CO-OPS `predictions` array points.
   - Treasury module must programmatically generate an inline SVG sparkline from actual 30-day `debt_to_penny` records.
   - Space Weather module must render a live Kp bar gauge (0–9) from NOAA SWPC `noaa-planetary-k-index-forecast.json`.
3. **Graceful Real-World Error States:**
   - If a live fetch fails or returns 0 active records (e.g., 0 active NWS alerts or 0 recent FEMA declarations), render a clear, timestamped verified status card with a "Retry Fetch" button and direct official agency link—never leave a spinner stuck or an empty void.
