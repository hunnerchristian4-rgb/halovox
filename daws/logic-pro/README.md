# HALOVOX 3.0 in Logic Pro

**Plugin format: AU (`.component`).** Install that format from each vendor's official
installer (sources in [`../../PLUGINS.md`](../../PLUGINS.md)), then restart
Logic Pro and rescan if needed.

AU files live in `~/Library/Audio/Plug-Ins/Components/` (user) or
`/Library/Audio/Plug-Ins/Components/` (system). Run `./check-install.sh` from
the repo root to verify what's present. If a plugin is missing in Logic:
**Logic Pro > Settings > Plug-in Manager**, select it, and **Reset & Rescan
Selection**; failed validations usually mean an Intel-only build on Apple
Silicon — get the Universal/Apple Silicon build from the vendor.

## Build the chain

Create a mono audio track for the lead vocal, a stereo aux/return for reverb
(and a second for delay if you want one), a vocal bus, and put the limiter +
meter on the mix/master bus. Inserts on the lead, in order:

1. **Auburn Sounds Graillon 3** — pitch correction / formant (set root + mode to the song key)
2. **TDR Nova** — dynamic EQ / de-ess (high-pass ~70–90 Hz, dynamic cut where sibilance lives)
3. **Analog Obsession FETish** — 1176-style FET compression (fast peaks, ~3–6 dB gain reduction)
4. **Analog Obsession LALA** — LA-2A-style leveling (slow, smooth, ~2–4 dB more)
5. **Analog Obsession Rare** — Pultec-style EQ (low weight + high "air" shelf)
6. **Klanghelm IVGI2** — saturation (drive to taste, watch output level)
7. **Xfer OTT** — parallel multiband, OPTIONAL (low mix, roughly 10–20%; skip if it gets harsh)
8. **TAL-Reverb-4 / Valhalla Supermassive** — space, on a **send/aux at 100% wet**, not as a normal insert
9. **ChowTapeModel** — tape glue (on the vocal bus, after the lead + space returns sum)
10. **LoudMax** — final limiter, **mix/master bus only** + **Youlean Loudness Meter 2** after it to check LUFS/true peak

Fastest start: open the included **`HALOVOX-3.0.logicx`** template from the
repo root — the tracks/buses are already laid out. Building by hand instead:
use **sends to Bus 1 (reverb aux, 100% wet)** and **Bus 2 (delay aux)** from
the lead, route the lead + auxes to a **Vocal bus** with ChowTapeModel, and
put LoudMax + Youlean on **Stereo Out**. Logic-only alternative for slot 1:
Logic's stock **Pitch Correction** (set root/scale to the song key) if you
don't want Graillon 3. While tracking, enable **Low Latency Mode** if the
chain feels delayed.

## Using the preset JSON (`presets/halovox-presets.json`)

The JSON is DAW-neutral on purpose: no DAW can import it directly, so you
translate each preset's `params` onto the chain once, then save the result as
your DAW's native track preset / template (steps below). 240 presets are
included (MELODIC, PLUTO, STREET, POPSTAR, AFTER_HOURS, NATURAL × key/mode),
and `python3 generate_presets.py --count 1000 --seed 7` makes more.

| JSON param | Where it goes |
|---|---|
| `key` + `mode` | Graillon 3 pitch-correction root note + scale/mode |
| `pitch_correction` (0–1) | Graillon 3 correction amount (1.0 = hard-tuned; lower = more natural) |
| `graillon_formant` | Graillon 3 formant shift, in semitones |
| `comp_ratio` | FETish ratio as the starting point; LALA has no ratio knob — set its Peak Reduction by ear for ~2–4 dB leveling |
| `sat_drive` (0–1) | IVGI2 drive (fraction of the knob's travel), then re-check output level |
| `reverb_wet` (0–1) | Reverb **send level** (aux itself stays 100% wet); if you must insert it, use this as the wet/mix |
| `delay_mix` (0–1) | Delay send level (e.g. Valhalla Supermassive / Freq Echo on a second aux), or wet/mix if inserted |
| `air_db` | Rare high-frequency shelf boost, in dB |

Gain-stage first: record/arm the vocal peaking around **-18 to -12 dBFS**
before the chain. Presets are production references, not voice cloning.
Always tune by ear.

## Save it as your reusable HALOVOX preset/template

1. Select the lead vocal channel strip.
2. In the Library (or the channel strip's **Setting** menu), choose
   **Save Channel Strip Setting As…** and name it e.g. `HALOVOX MELODIC`.
   This saves inserts 1–7 with their settings as a `.cst` you can recall on
   any track from the Library.
3. For the whole layout (lead + auxes + vocal bus + master), use
   **File > Save As Template…** so new projects can start from HALOVOX.
4. Recall: select a track, open the Library, click your saved setting;
   re-point its sends at that project's reverb/delay buses.

## Notes / gotchas

- Channel-strip settings don't carry aux/bus routing — that's what the
  project template is for. Save both.
- Keep LoudMax off the vocal strip setting; it belongs on Stereo Out only.
