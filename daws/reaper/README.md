# HALOVOX 3.0 in Reaper

**Plugin format: VST3 (AU and CLAP also load where offered; VST3 is the common denominator).** Install that format from each vendor's official
installer (sources in [`../../PLUGINS.md`](../../PLUGINS.md)), then restart
Reaper and rescan if needed.

VST3 files live in `~/Library/Audio/Plug-Ins/VST3/` (Mac) /
`C:\Program Files\Common Files\VST3\` (Windows). In Reaper:
**Options > Preferences > Plug-ins > VST** → confirm the VST3 path is listed
→ **Re-scan**. Plugins appear in the FX browser under **VST3**.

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

- Lead track FX chain = inserts 1–7. Reverb/delay = separate tracks at
  100% wet, fed by **sends** from the lead (drag from the lead's routing, or
  Track > Sends); JSON `reverb_wet`/`delay_mix` = send levels.
- Put lead + space tracks in a **folder track** ("VOCAL BUS") with
  ChowTapeModel on the folder; LoudMax + Youlean on the **Master**.
- Reaper's automatic PDC keeps the parallel OTT and sends in time; no
  manual compensation needed.
- Optional: some of these plugins also ship CLAP builds — fine to use, but
  VST3 keeps the project openable everywhere.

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

Two levels, save both:

1. **FX chain:** open the lead's FX window → **FX > Save FX chain…** →
   `HALOVOX MELODIC` (`.RfxChain`). Recall via FX browser > FX Chains, or
   **FX > Load FX chain…** on any track.
2. **Track template (full layout):** select lead + reverb + delay + vocal
   bus tracks → right-click → **Save tracks as track template…**
   (`.RTrackTemplate`) — this preserves routing/sends too. Insert later via
   **Track > Insert track from template**.
3. Whole-session version: **File > Project Templates > Save project as
   template…**

## Notes / gotchas

- Track templates can include media items if you save them carelessly —
  save from empty tracks.
- Reaper is the easiest DAW here to keep 100% $0 end-to-end (discounted
  license aside, it never expires into silence).
