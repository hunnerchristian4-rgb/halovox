# HALOVOX 3.0 in Ableton Live

**Plugin format: VST3 (AU also loads on Mac; VST3 keeps projects portable to Windows).** Install that format from each vendor's official
installer (sources in [`../../PLUGINS.md`](../../PLUGINS.md)), then restart
Ableton Live and rescan if needed.

VST3 files live in `~/Library/Audio/Plug-Ins/VST3/` or
`/Library/Audio/Plug-Ins/VST3/` (Mac) / `C:\Program Files\Common Files\VST3\`
(Windows). In Live: **Settings/Preferences > Plug-Ins** → enable **Use VST3
Plug-In System Folders** (and AU if you installed those), then **Rescan**.
Plugins appear in the Browser under **Plug-Ins > VST3**.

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

- Lead vocal = audio track with inserts 1–7. **Return tracks** A/B =
  reverb / delay at 100% wet; feed them with the lead's send knobs
  (`reverb_wet` / `delay_mix` from the JSON).
- Route lead + returns to a **group track** ("VOCAL BUS") with
  ChowTapeModel; LoudMax + Youlean on the **Main** track.
- OTT is already parallel-friendly: use its own mix/depth at a low setting
  rather than a separate parallel chain.
- Tracking: low buffer in **Settings > Audio**; freeze/flatten is for after
  the take, not while monitoring through the chain.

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

1. Select inserts 1–7 on the lead track (click first, Shift-click last) and
   press **Cmd+G / Ctrl+G** to group them into an **Audio Effect Rack**.
2. Name the rack `HALOVOX MELODIC` (or the style you translated).
3. Click the rack's **Save Preset** (floppy-disk) icon — it saves as an
   `.adg` in your **User Library**, recallable from the Browser on any track.
   (Dragging the rack into a Browser folder also saves it.)
4. For the full layout incl. returns/bus/master, save the set and use
   **Settings > File > Save Current Set as Default** only if you want it as
   your default set; otherwise keep it as a template set you open and
   Save-As per song.
5. Note: saving a single plug-in's "default configuration" in Live saves
   only its parameter panel layout, not its settings — the Rack preset is
   what captures the actual HALOVOX settings.

## Notes / gotchas

- If both AU and VST3 copies show up, pick VST3 consistently so projects
  open on Windows too.
- Map rack macros (e.g. reverb send, IVGI2 drive) if you want one-knob
  style tweaks — optional, not required.
