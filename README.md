# HALOVOX 3.0 — Free Professional Vocal Studio for Every Major DAW

A free, $0 vocal chain + preset system built only from industry-standard
free plugins. No paid plugins required. Works in Logic Pro, GarageBand,
Ableton Live, FL Studio, Reaper, Pro Tools, Cubase, Studio One, and Bitwig —
see [DAWS.md](DAWS.md) for your DAW's format (AU / VST3 / AAX) and setup guide.

## Get it
- Clone/download this repo.
- Install the free plugins in `PLUGINS.md` in your DAW's format (see `DAWS.md`).
- Logic: open `HALOVOX-3.0.logicx` (included template). Any DAW: follow your guide in `daws/` to build the chain below and save it as a track preset/template.
- Run `./check-install.sh` on macOS to verify which plugins are present.

## Use it
1. Record/arm a vocal track, input gain peaking around -18 to -12 dBFS.
2. Pick a preset from `presets/halovox-presets.json` (240 included:
   MELODIC, PLUTO, STREET, POPSTAR, AFTER_HOURS, NATURAL × every key/mode + variants).
3. Set pitch-correction root/mode to your song key. Adjust reverb/delay wet to taste.
4. Need more? `python3 generate_presets.py --count 1000 --seed 7` creates
   unlimited new preset variants (a generator, not a fixed "infinite" list).

## Why
Major-label style vocal processing (pitch correction, serial compression,
saturation, parallel OTT, lush reverb/delay, tape glue, loudness-safe limiting)
without buying a single plugin.

## Chain (in order)
1. Auburn Sounds Graillon 3 (pitch/formant) or Logic Pitch Correction
2. TDR Nova (dynamic EQ / de-ess)
3. Analog Obsession FETish (1176-style FET compression)
4. Analog Obsession LALA (LA-2A-style leveling)
5. Analog Obsession Rare (Pultec-style EQ)
6. Klanghelm IVGI2 (saturation)
7. Xfer OTT (parallel multiband, optional, low mix)
8. TAL-Reverb-4 / Valhalla Supermassive (space) — use on a send
9. ChowTapeModel (tape glue)
10. LoudMax (final limiter, mix bus only) + Youlean Loudness Meter 2 to check LUFS

Also supported if installed: TDR Kotelnikov, TDR Molotok, TDR SlickEQ, TDR Prism,
Valhalla Freq Echo, Valhalla Space Modulator, Airwindows Consolidated,
Surge XT, Dexed, Cardinal, Decent Sampler, PaulXStretch.

Presets are production references, not voice cloning. Always tune by ear.
MIT licensed (docs/presets/scripts). Plugins remain under their own licenses;
this repo does not redistribute plugin binaries.
