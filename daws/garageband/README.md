# HALOVOX 3.0 in GarageBand (Mac)

**Plugin format: AU (`.component`) — GarageBand loads AU only, never VST or AAX.** Install that format from each vendor's official
installer (sources in [`../../PLUGINS.md`](../../PLUGINS.md)), then restart
GarageBand (Mac) and rescan if needed.

## Enable Audio Units (required, off by default)

GarageBand hides all third-party plugins until you turn them on:

1. Quit GarageBand, run each plugin's Mac installer, and keep **AU** ticked
   if it offers format choices. AU files land in
   `~/Library/Audio/Plug-Ins/Components/` or
   `/Library/Audio/Plug-Ins/Components/`.
2. Open GarageBand → **GarageBand > Settings > Audio/MIDI** (older macOS:
   **Preferences**) → tick **Enable Audio Units**.
3. Quit and reopen GarageBand so it scans the new AUs.
4. Select your vocal track, press **B** for Smart Controls, open the
   **Plug-ins** area, click an empty slot → **Audio Units** → maker → plugin.
   Click the middle of a slot to reopen that plugin's window.

Still missing? Check the `.component` file is actually in one of the two
Components folders above (if it's only in a VST3 folder, re-run the installer
with AU ticked), confirm an Apple Silicon/Universal build on M-series Macs,
and re-check that **Enable Audio Units** is still ticked. GarageBand has no
plug-in manager/rescan button — quitting and reopening is the rescan.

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

GarageBand is the constrained one: no custom aux/send routing like the pro
DAWs, and limited plug-in slots per track. Practical HALOVOX layout:

- **Vocal track inserts, priority order:** Graillon 3 → TDR Nova → FETish →
  LALA → Rare → IVGI2 → OTT (optional). If you run out of slots, drop OTT
  first, then IVGI2 — pitch, EQ, and the two compressors are the core.
- **Space:** use the track's built-in **Reverb/Echo send sliders** in Smart
  Controls, or insert TAL-Reverb-4 / Valhalla Supermassive last on the vocal
  track and use the JSON `reverb_wet`/`delay_mix` as its wet/mix instead of
  a send level. Keep it modest — inserted reverb is harder to keep clear.
- **Master track:** ChowTapeModel (light) → LoudMax → Youlean, via
  **Master** in Smart Controls. This is the one place the bus-only plugins
  can go in GarageBand.
- Need the full send/bus architecture? The same AU installs open in Logic
  Pro, and GarageBand projects open in Logic — record in GarageBand, mix in
  Logic if you have it.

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

GarageBand has no track-preset/channel-strip file you can share, so save a
**template project** instead:

1. Build the layout above in an empty project (vocal track + master chain,
   no audio).
2. **File > Save As…** → name it `HALOVOX Template`, keep it somewhere
   obvious.
3. For each new song, open that file and immediately **Save As** the song
   name, so the template stays clean. (Or duplicate the file in Finder.)
4. Per-style variants: duplicate the template file per JSON style
   (MELODIC, PLUTO, …) after translating that preset's params.

## Notes / gotchas

- iPhone/iPad GarageBand uses AUv3 app extensions, not these Mac `.component`
  plugins — this guide is Mac-only.
- No AAX/VST workaround exists in GarageBand; AU is the only door.
