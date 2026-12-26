# HALOVOX 3.0 in FL Studio

**Plugin format: VST3 (AU also loads on Mac; VST3 keeps projects portable to Windows).** Install that format from each vendor's official
installer (sources in [`../../PLUGINS.md`](../../PLUGINS.md)), then restart
FL Studio and rescan if needed.

VST3 files live in `~/Library/Audio/Plug-Ins/VST3/` (Mac) /
`C:\Program Files\Common Files\VST3\` (Windows). In FL: **Options > Manage
plugins** → make sure the VST3 folder is in the search paths → **Find more
plugins** / rescan, then star/favorite the HALOVOX plugins so they appear in
mixer slot menus. Effects load in **Mixer** track slots (10 per track — the
chain fits).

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

- Route the vocal recording channel to its own **Mixer track** ("LEAD")
  with inserts 1–7 in slots 1–7.
- **Send tracks:** route LEAD to a reverb mixer track (100% wet
  TAL-Reverb-4 / Supermassive) and a delay track using the routing/send
  knobs at the bottom of the mixer; JSON `reverb_wet`/`delay_mix` = send
  levels. Sidechain-style routing in FL is just track routing — don't
  confuse the send knob with the sidechain input.
- Route LEAD + space tracks into a **VOCAL BUS** mixer track with
  ChowTapeModel, then to **Master** with LoudMax + Youlean.
- Alternative: build inserts 1–7 inside **Patcher** on one slot if you want
  parallel OTT routing or to free mixer slots.
- Record with low latency (**Options > Audio settings**, small buffer);
  FL's plugin delay compensation handles the chain at mix time.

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

1. Select the LEAD mixer track with the finished chain.
2. Mixer menu → **File > Save mixer track state** → name it
   `HALOVOX MELODIC`. This saves the whole slot chain + settings as an
   `.fst` state file.
3. Recall: select the destination mixer track → Mixer menu →
   **File > Open mixer track state** → pick the file. (Dragging
   "Save mixer track state" onto another track copies the chain there.)
4. Save the reverb/delay/bus/master tracks the same way, or save the whole
   project into FL's **Templates** folder so it appears under
   **File > New from template**.

## Notes / gotchas

- A single effect's "Save preset as" saves only that plugin; the **mixer
  track state** is the whole HALOVOX chain.
- Keep LoudMax on Master only — saving it into the LEAD state is the classic
  mistake.
