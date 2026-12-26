#!/usr/bin/env python3
"""Generate unlimited HALOVOX preset variants (seeded, reproducible)."""
import argparse, json, random
STYLES = {
 "MELODIC": dict(pitch_correction=.85, graillon_formant=0, comp_ratio=4, sat_drive=.25, reverb_wet=.22, delay_mix=.12, air_db=3),
 "PLUTO": dict(pitch_correction=1.0, graillon_formant=2, comp_ratio=6, sat_drive=.4, reverb_wet=.3, delay_mix=.18, air_db=4),
 "STREET": dict(pitch_correction=.6, graillon_formant=-1, comp_ratio=8, sat_drive=.55, reverb_wet=.12, delay_mix=.08, air_db=2),
 "POPSTAR": dict(pitch_correction=.9, graillon_formant=1, comp_ratio=5, sat_drive=.3, reverb_wet=.25, delay_mix=.15, air_db=5),
 "AFTER_HOURS": dict(pitch_correction=.75, graillon_formant=0, comp_ratio=3, sat_drive=.35, reverb_wet=.45, delay_mix=.28, air_db=1),
 "NATURAL": dict(pitch_correction=.35, graillon_formant=0, comp_ratio=2.5, sat_drive=.1, reverb_wet=.1, delay_mix=.05, air_db=1.5),
}
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--count", type=int, default=100)
    ap.add_argument("--seed", type=int, default=42); ap.add_argument("--out", default="my-presets.json")
    a = ap.parse_args(); rng = random.Random(a.seed); out = []
    for i in range(a.count):
        s = rng.choice(list(STYLES)); p = {k: round(v * rng.uniform(.75, 1.25), 3) for k, v in STYLES[s].items()}
        out.append({"name": f"{s} GEN {a.seed}-{i+1}", "style": s, "params": p})
    json.dump({"count": len(out), "presets": out}, open(a.out, "w"), indent=1)
    print(f"wrote {len(out)} presets to {a.out}")
if __name__ == "__main__": main()
