# HALOVOX 3.0 in Cubase

**Plugin format: VST3 — Cubase does not load AU.** Install that format from each vendor's official
installer (sources in [`../../PLUGINS.md`](../../PLUGINS.md)), then restart
Cubase and rescan if needed.

VST3 files live in `~/Library/Audio/Plug-Ins/VST3/` (Mac) /
`C:\Program Files\Common Files\VST3\` (Windows). In Cubase:
**Studio > VST Plug-in Manager** → confirm the plugins appear and aren't
blocklisted; use the rescan/refresh there after installing. If a plugin was
blocklisted after a crash, re-enable it in the Plug-in Manager.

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

- Lead audio track inserts 1–7 (Cubase gives you plenty of insert slots).
- Reverb/delay on **FX Channels at 100% wet**, fed by the lead's **Sends**;
  JSON `reverb_wet`/`delay_mix` = send levels.
- Route lead + FX returns to a **Group Channel** ("VOCAL BUS") with
  ChowTapeModel; LoudMax + Youlean on the **Stereo Out** (or in the
  Control Room monitor chain for metering only — keep LoudMax in the
  actual output path if it should print on export).
- Cubase's delay compensation is automatic; track at a low buffer
  (**Studio > Studio Setup > Audio System**) and use Constrain Delay
  Compensation while recording if needed.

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

1. **FX chain preset:** in the lead channel's Inserts section, open the
   preset menu → **Save FX Chain Preset…** → `HALOVOX MELODIC`. Recall from
   the same menu on any channel.
2. **Track preset:** right-click the lead track → **Save Track Preset…**
   (captures inserts + channel settings). Recall via the MediaBay / track
   preset browser when adding or right-clicking a track.
3. **Whole layout:** **File > Save as Template…** with lead + FX channels +
   group + output set up, then start new projects from that template.

## Notes / gotchas

- VST2 is legacy in current Cubase — always install the **VST3** build.
- FX chain presets don't include sends/routing; the project template does.
