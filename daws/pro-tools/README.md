# HALOVOX 3.0 in Pro Tools

**Plugin format: AAX only — Pro Tools does not load AU or VST3.** Install that format from each vendor's official
installer (sources in [`../../PLUGINS.md`](../../PLUGINS.md)), then restart
Pro Tools and rescan if needed.

AAX files live in `/Library/Application Support/Avid/Audio/Plug-Ins/`
(Mac) / `C:\Program Files\Common Files\Avid\Audio\Plug-Ins\` (Windows).
Installers place them there; Pro Tools scans on launch. If a plugin is
missing, it almost certainly has no AAX build installed — re-run its
installer and check whether AAX is even offered.

## The honest AAX situation

- **Some HALOVOX plugins ship AAX** (e.g. Graillon 3, the TDR range,
  Valhalla Supermassive — verify in each vendor's current installer, since
  free-plugin format lists change between versions).
- **Some have historically been AU/VST3-only** (e.g. Xfer OTT,
  ChowTapeModel). Those slots cannot load natively in Pro Tools.
- **Wrappers exist but are paid** — Blue Cat Audio PatchWork, DDMF
  Metaplugin, etc. host AU/VST inside an AAX shell. That breaks HALOVOX's
  $0 rule and can add latency/instability. Use one only if you already own
  it; HALOVOX never requires buying one.
- **$0 route:** AAX builds where they exist + stock Pro Tools plugins for
  the gaps (EQ III for Nova-style cleanup, Dyn3 Compressor/Limiter, D-Verb
  or the included reverbs, Maxim as limiter), **or** build the exact chain
  in another DAW (Reaper/GarageBand/etc.) and print/bounce the processed
  vocal into Pro Tools.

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

- Lead audio track inserts (10 slots): Graillon 3 (AAX) → TDR Nova (AAX) →
  FETish / LALA / Rare / IVGI2 **if** their current installers offer AAX,
  otherwise Dyn3 + EQ III stock substitutes → OTT slot: skip or stock
  multiband substitute (no native AAX OTT).
- Reverb/delay on **aux input tracks at 100% wet**, fed by sends; JSON
  `reverb_wet`/`delay_mix` = send levels.
- Lead + auxes → **VOCAL BUS** aux (tape slot: stock saturation substitute
  or skip — no native AAX ChowTapeModel) → mix bus with LoudMax **if** an
  AAX build is offered, otherwise Maxim; Youlean if AAX is offered,
  otherwise Pro Tools' loudness metering.
- Enable **Options > Delay Compensation**; track at a low H/W buffer and
  bypass heavy inserts while recording.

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

1. Select the lead track → right-click track name → **Save Track Preset…**
   (Track Presets, Pro Tools 2020+) → name it `HALOVOX MELODIC`. Recall via
   **Track > New Track…** with the preset, or right-click a track →
   **Recall Track Preset**.
2. For the full layout (lead + auxes + buses + master), use
   **File > Save As Template…** and start new sessions from it
   (**File > Create New > Create Session from Template**).
3. Older Pro Tools without Track Presets: use **File > Import > Session
   Data** from your HALOVOX template session to pull the tracks in.

## Notes / gotchas

- Never buy a wrapper just for this chain — the stock-substitute and
  bounce-from-another-DAW routes are free and sound fine.
- AAX DSP (HDX) is a different thing from AAX Native; these free plugins
  are Native at best, so they run on your CPU, not HDX cards.
