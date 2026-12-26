# HALOVOX 3.0 in Bitwig Studio

**Plugin format: VST3 (CLAP and AU also load where offered; VST3 is the common denominator).** Install that format from each vendor's official
installer (sources in [`../../PLUGINS.md`](../../PLUGINS.md)), then restart
Bitwig Studio and rescan if needed.

VST3 files live in `~/Library/Audio/Plug-Ins/VST3/` (Mac) /
`C:\Program Files\Common Files\VST3\` (Windows). Bitwig scans plugin
locations automatically; check **Settings > Plug-ins** for locations and any
crashed/blocked plugins, and rescan there after installing. Plugins appear
in the Browser / device popup under their maker.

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

- Lead audio track device chain = inserts 1–7, left to right.
- Reverb/delay on **FX tracks at 100% wet**, fed by the lead's send knobs;
  JSON `reverb_wet`/`delay_mix` = send levels.
- Put lead + FX tracks in a **group track** ("VOCAL BUS") with
  ChowTapeModel on the group; LoudMax + Youlean on the **Master**.
- Optional Bitwig-native tricks: wrap inserts 1–7 in a **Chain** device for
  one-click bypass/macro control, or use an **FX Layer** for the parallel
  OTT instead of OTT's own mix knob.
- Where a plugin offers CLAP (e.g. Graillon 3, ChowTapeModel), CLAP is fine
  in Bitwig — but VST3 keeps the project portable to other DAWs.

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

1. Select inserts 1–7 (or the Chain device containing them), right-click →
   **Save Preset to Library** → name it `HALOVOX MELODIC`. It lands in your
   Bitwig Library as a device-chain preset, recallable from the Browser on
   any track.
2. For the full layout (lead + FX + group + master), save the project and
   mark/use it as a **template** from the Dashboard's template section, or
   keep a `HALOVOX Template` project you open and Save-As per song.
3. Recall: drag the preset from the Browser onto a track's device chain.

## Notes / gotchas

- Bitwig sandboxes plugins, so one bad plugin won't take the session down;
  check Settings > Plug-ins if one shows as crashed.
- Device-chain presets don't include sends/group routing; the template
  project does.
