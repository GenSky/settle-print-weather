#!/usr/bin/env python3
"""Generate static station terminals from klax/index.html.

Every replacement is asserted. A changed master can never produce a silently
half-configured station.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "klax" / "index.html"

STATIONS = {
    "ksfo": dict(station="KSFO", iem="SFO", lat="37.6196", lon="-122.3656",
                 office="MTR", cli="CLISFO", minute="56",
                 tz="America/Los_Angeles", sector="[250,310]", wind="8",
                 label="marine", has_minute="true"),
    "klas": dict(station="KLAS", iem="LAS", lat="36.0719", lon="-115.1634",
                 office="VEF", cli="CLILAS", minute="56",
                 tz="America/Los_Angeles", sector="null", wind="0",
                 label="none", has_minute="false"),
    "kmdw": dict(station="KMDW", iem="MDW", lat="41.7842", lon="-87.7553",
                 office="LOT", cli="CLIMDW", minute="53",
                 tz="America/Chicago", sector="[30,130]", wind="7",
                 label="lake breeze", has_minute="true"),
}

MASTER_CFG = "var CFG={slug:'klax',station:'KLAX',iem:'LAX',lat:33.9381,lon:-118.3889,office:'LOX',cli:'CLILAX',minute:53,tz:'America/Los_Angeles',sector:[230,280],windMin:8,label:'marine',hasMinute:true,cacheVersion:'3-33.9381--118.3889'};"


def asserted_replace(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"{label}: expected exactly one master string, found {count}: {old!r}")
    return text.replace(old, new, 1)


def config_line(slug, s):
    return ("var CFG={slug:'%s',station:'%s',iem:'%s',lat:%s,lon:%s,office:'%s',"
            "cli:'%s',minute:%s,tz:'%s',sector:%s,windMin:%s,label:'%s',"
            "hasMinute:%s,cacheVersion:'3-%s-%s'};" %
            (slug, s['station'], s['iem'], s['lat'], s['lon'], s['office'],
             s['cli'], s['minute'], s['tz'], s['sector'], s['wind'], s['label'],
             s['has_minute'], s['lat'], s['lon']))


def generate(slug, s, master):
    text = master
    replacements = [
        ("<title>KLAX Settle-Print Terminal</title>",
         f"<title>{s['station']} Settle-Print Terminal</title>", "document title"),
        ('<a href="../klax/" class="active">KLAX</a>',
         '<a href="../klax/">KLAX</a>', "KLAX active nav"),
        (f'<a href="../{slug}/">{s["station"]}</a>',
         f'<a href="../{slug}/" class="active">{s["station"]}</a>', "target active nav"),
        ('<span class="brand"><strong>KLAX</strong><small>SETTLE PRINT</small></span>',
         f'<span class="brand"><strong>{s["station"]}</strong><small>SETTLE PRINT</small></span>', "brand"),
        ('<span class="label">NEXT :53 PRINT</span>',
         f'<span class="label">NEXT :{s["minute"]} PRINT</span>', "print minute label"),
        ('<pre id="cliRaw">No matching CLILAX product loaded.</pre>',
         f'<pre id="cliRaw">No matching {s["cli"]} product loaded.</pre>', "CLI placeholder"),
        (MASTER_CFG, config_line(slug, s), "station config"),
    ]
    for old, new, label in replacements:
        text = asserted_replace(text, old, new, f"{slug}/{label}")
    out = ROOT / slug / "index.html"
    out.write_text(text, encoding="utf-8")
    print(f"generated {out.relative_to(ROOT)}")


def main():
    master = MASTER.read_text(encoding="utf-8")
    if master.count(MASTER_CFG) != 1:
        raise RuntimeError("master CFG signature missing or duplicated")
    for slug, station in STATIONS.items():
        generate(slug, station, master)


if __name__ == "__main__":
    main()
