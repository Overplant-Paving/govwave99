#!/usr/bin/env python3
"""Gate 1 & Zero-Placeholder Verification Script for govwave99.html.

Works in pure Python (zero third-party dependencies) and also runs a Node.js
syntax check automatically when `node` is installed in PATH.
"""
import re
import sys
import json
import shutil
import subprocess
from pathlib import Path

FORBIDDEN_PATTERNS = [
    (r"\bTODO\b", "TODO comment"),
    (r"\bFIXME\b", "FIXME comment"),
    (r"Lorem\s+ipsum", "Lorem ipsum placeholder"),
    (r"Coming\s+soon", "Coming soon placeholder"),
    (r"\bmockData\b", "mockData stub"),
    (r'href\s*=\s*["\']#["\']', 'dead href="#" link'),
]

EXTERNAL_ASSET_PATTERNS = [
    (r'<script[^>]+src\s*=', "External <script src=...> detected"),
    (r'<link[^>]+rel\s*=\s*["\']stylesheet["\']', "External CSS stylesheet detected"),
]


def extract_script(html: str) -> str:
    scripts = re.findall(r"<script\b[^>]*>([\s\S]*?)</script>", html, re.IGNORECASE)
    return "\n\n".join(scripts)


def extract_balanced_literal(js_code: str, var_name: str):
    """Extract the balanced {...} or [...] JS literal assigned to var_name."""
    m = re.search(rf"(?:const|let|var)\s+{re.escape(var_name)}\s*=\s*([\[\{{])", js_code)
    if not m:
        return None
    start = m.start(1)
    open_ch = m.group(1)
    close_ch = "]" if open_ch == "[" else "}"
    depth = 0
    in_str = None
    escaped = False
    for idx in range(start, len(js_code)):
        ch = js_code[idx]
        if in_str:
            if escaped:
                escaped = False
            elif ch == "\\":
                escaped = True
            elif ch == in_str:
                in_str = None
            continue
        if ch in ("'", '"', "`"):
            in_str = ch
            continue
        if ch == open_ch:
            depth += 1
        elif ch == close_ch:
            depth -= 1
            if depth == 0:
                return js_code[start : idx + 1]
    return None


def js_literal_to_python(literal: str):
    """Parse a JS object/array literal via Node if available, else pure-Python JSON normalizer."""
    node = shutil.which("node")
    if node:
        proc = subprocess.run(
            [node, "-e", "const vm=require('vm'); const fs=require('fs'); const s=fs.readFileSync(0,'utf8'); console.log(JSON.stringify(vm.runInNewContext('(' + s + ')')));"],
            input=literal,
            capture_output=True,
            text=True,
        )
        if proc.returncode == 0:
            return json.loads(proc.stdout)

    # Pure-Python fallback parser for clean JS literals (single quotes, unquoted keys, trailing commas)
    # Strip line comments outside strings
    out = []
    i, n = 0, len(literal)
    in_str = None
    while i < n:
        ch = literal[i]
        if in_str:
            if ch == "\\" and i + 1 < n:
                nxt = literal[i + 1]
                if in_str == "'" and nxt == "'":
                    out.append("'")
                elif nxt == '"':
                    out.append('\\"')
                else:
                    out.append("\\" + nxt)
                i += 2
                continue
            if ch == in_str:
                out.append('"')
                in_str = None
            elif ch == '"' and in_str == "'":
                out.append('\\"')
            else:
                out.append(ch)
            i += 1
            continue
        if ch == "/" and i + 1 < n and literal[i + 1] == "/":
            while i < n and literal[i] != "\n":
                i += 1
            continue
        if ch in ("'", '"'):
            in_str = ch
            out.append('"')
            i += 1
            continue
        out.append(ch)
        i += 1

    normalized = "".join(out)
    # Quote unquoted JS object keys
    normalized = re.sub(r'([\{\,\s])([A-Za-z_$][A-Za-z0-9_$]*)\s*:', r'\1"\2":', normalized)
    # Remove trailing commas before ] or }
    normalized = re.sub(r',\s*([\]\}])', r'\1', normalized)
    return json.loads(normalized)


def check_js_syntax_with_node(js_code: str):
    node = shutil.which("node")
    if not node:
        return True, None
    proc = subprocess.run(
        [node, "-e", "const vm=require('vm'), fs=require('fs'); new vm.Script(fs.readFileSync(0,'utf8'));"],
        input=js_code,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        return False, proc.stderr.strip()
    return True, None


def main():
    target = Path(sys.argv[1] if len(sys.argv) > 1 else "govwave99.html")
    if not target.exists():
        print(f"FAIL: {target} does not exist.")
        sys.exit(1)

    html = target.read_text(encoding="utf-8")
    failures = []

    for pattern, label in FORBIDDEN_PATTERNS:
        if re.search(pattern, html, re.IGNORECASE):
            failures.append(f"Forbidden pattern found: {label}")

    for pattern, label in EXTERNAL_ASSET_PATTERNS:
        if re.search(pattern, html, re.IGNORECASE):
            failures.append(f"Single-file violation: {label}")

    if re.search(r"User-Agent", html):
        failures.append("CORS guardrail violation: Do not set custom User-Agent header in browser fetch().")

    js_code = extract_script(html)
    if not js_code.strip():
        failures.append("No inline <script> found.")
    else:
        ok, err = check_js_syntax_with_node(js_code)
        if not ok:
            failures.append(f"JS syntax error: {err}")

        datasets = {}
        for name in ("STATES_51", "NATIONAL_PARKS_63", "US_AIRPORTS_60", "NOAA_TIDE_STATIONS"):
            lit = extract_balanced_literal(js_code, name)
            if not lit:
                failures.append(f"Missing dataset declaration: {name}")
                continue
            try:
                datasets[name] = js_literal_to_python(lit)
            except Exception as exc:
                failures.append(f"Failed to parse {name}: {exc}")

        states = datasets.get("STATES_51")
        parks = datasets.get("NATIONAL_PARKS_63")
        airports = datasets.get("US_AIRPORTS_60")
        tides = datasets.get("NOAA_TIDE_STATIONS")

        state_cnt = len(states) if isinstance(states, dict) else 0
        park_cnt = len(parks) if isinstance(parks, list) else 0
        airport_cnt = len(airports) if isinstance(airports, list) else 0
        tide_cnt = len(tides) if isinstance(tides, list) else 0

        print(
            f"Dataset counts -> STATES_51: {state_cnt} (need 51), "
            f"NATIONAL_PARKS_63: {park_cnt} (need 63), "
            f"US_AIRPORTS_60: {airport_cnt} (need >=60), "
            f"NOAA_TIDE_STATIONS: {tide_cnt} (need >=40)"
        )

        if state_cnt != 51:
            failures.append(f"STATES_51 must have 51 entries, found {state_cnt}")
        if park_cnt != 63:
            failures.append(f"NATIONAL_PARKS_63 must have 63 entries, found {park_cnt}")
        if airport_cnt < 60:
            failures.append(f"US_AIRPORTS_60 must have >=60 entries, found {airport_cnt}")
        if tide_cnt < 40:
            failures.append(f"NOAA_TIDE_STATIONS must have >=40 entries, found {tide_cnt}")

        if isinstance(states, dict):
            bad_urls = []
            for st, obj in states.items():
                if not isinstance(obj, dict):
                    bad_urls.append(st)
                    continue
                for k in ("parks", "dot511", "emergency", "wildlife"):
                    val = obj.get(k, "")
                    if not isinstance(val, str) or not val.startswith("https://"):
                        bad_urls.append(f"{st}.{k}")
            if bad_urls:
                failures.append(f"Invalid/non-HTTPS state URLs: {', '.join(bad_urls[:10])}")

    if failures:
        print("\nGATE 1 FAILED:")
        for f in failures:
            print(f"  - {f}")
        sys.exit(1)

    print("\nGATE 1 PASSED: Single-file constraints, JS syntax, and all 4 datasets verified.")


if __name__ == "__main__":
    main()
