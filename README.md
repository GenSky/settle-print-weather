# Settle-Print Weather Terminals

Static, build-free station terminals for KLAX, KSFO, KLAS, and KMDW, plus a
local research archive and feed-latency probe. Open `index.html` through any
static server or publish the repository root with GitHub Pages.

The paid Synoptic token is entered in the UI and stored only in localStorage.
No token or secret belongs in source control. Without it, terminals fall back
through IEM and NWS and mark unavailable values with `—`.

## Station generation

KLAX is the master. Regenerate the other three pages after any terminal edit:

```powershell
py -3 tools/gen-stations.py
```

The generator asserts every station-specific substitution and exits nonzero if
the master signature changed.

## Verification

```powershell
npm install
npx playwright install chromium
npm test
```

The harness serves the raw files, intercepts every external request, and tests
degraded feeds, alarm hysteresis, one-minute sensor darkness, shift detection,
incremental cache watermarks, empirical strike probabilities, and generated
station isolation.
