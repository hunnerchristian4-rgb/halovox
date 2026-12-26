# HALOVOX 3.0 in every major DAW

HALOVOX is a chain + preset system, not a single plugin, so it ports to any
DAW that can load the same free plugins. This page is the map; each folder in
[`daws/`](daws/) has the exact build + save-as-template steps for one DAW.

## Which format do I install?

Install **only the format your DAW loads** (tick it in each plugin's installer;
see `PLUGINS.md` for official sources). Installing every format is harmless
but clutters plugin menus.

| DAW | Format | Guide |
|---|---|---|
| Logic Pro | **AU** (`.component`) | [daws/logic-pro](daws/logic-pro/README.md) |
| GarageBand (Mac) | **AU** (`.component`) — AU only, no VST/AAX | [daws/garageband](daws/garageband/README.md) |
| Ableton Live | **VST3** (AU also works on Mac; VST3 keeps projects portable) | [daws/ableton-live](daws/ableton-live/README.md) |
| FL Studio | **VST3** (AU also works on Mac; VST3 keeps projects portable) | [daws/fl-studio](daws/fl-studio/README.md) |
| Reaper | **VST3** (AU/CLAP also load; VST3 is the common denominator) | [daws/reaper](daws/reaper/README.md) |
| Pro Tools | **AAX only** — see the honest notes below | [daws/pro-tools](daws/pro-tools/README.md) |
| Cubase | **VST3** (Cubase does not load AU) | [daws/cubase](daws/cubase/README.md) |
| Studio One | **VST3** (AU also works on Mac; VST3 keeps projects portable) | [daws/studio-one/README.md) |
| Bitwig Studio | **VST3** (CLAP/AU also load where offered; VST3 is the common denominator) | [daws/bitwig/README.md) |

### Where plugins install

| Format | macOS | Windows |
|---|---|---|
| AU | `~/Library/Audio/Plug-Ins/Components/` or `/Library/Audio/Plug-Ins/Components/` | — (Mac only) |
| VST3 | `~/Library/Audio/Plug-Ins/VST3/` or `/Library/Audio/Plug-Ins/VST3/` | `C:\Program Files\Common Files\VST3\` |
| AAX | `/Library/Application Support/Avid/Audio/Plug-Ins/` | `C:\Program Files\Common Files\Avid\Audio\Plug-Ins\` |

Prefer each vendor's installer over dragging files by hand. On Apple Silicon,
use the Apple Silicon / Universal build when offered. After installing,
restart the DAW and rescan plugins if the new ones don't appear (exact menu
in each guide). On macOS, `./check-install.sh` verifies the AU set.

## The chain (same in every DAW)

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

Routing that matters everywhere:

- **Lead vocal track** → inserts 1–7 → **Vocal bus** (ChowTapeModel) → mix bus.
- **Reverb (and delay) live on aux/return tracks at 100% wet**, fed by sends
  from the lead. That keeps the dry vocal intelligible and lets one space
  serve every vocal track.
- **LoudMax + Youlean go on the mix/master bus only**, never on the vocal
  track. If you're only recording/mixing vocals over a beat, put them on the
  stereo-out and aim for loudness-safe levels, not maximum loudness.
- While tracking, keep the buffer low (64–128 samples) and bypass anything
  that adds obvious latency; mix with the full chain after recording.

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

## Pro Tools / AAX — the honest version

Pro Tools loads **AAX only**: no AU, no VST3, and there is no setting that
changes that. AAX coverage in this free chain is **partial**:

- Some of these plugins do ship AAX builds (for example Graillon 3, the TDR
  range, and Valhalla Supermassive — check the format list in each vendor's
  current installer, because free-plugin formats change between versions).
- Others have historically been AU/VST3-only (for example Xfer OTT and
  ChowTapeModel), so the exact chain may not assemble natively in Pro Tools.
- **Wrappers:** AU/VST-to-AAX wrapper plugins exist (e.g. Blue Cat Audio
  PatchWork, DDMF Metaplugin), but they are **paid**, which breaks HALOVOX's
  $0 rule, and wrapped plugins can be less stable / higher-latency. They are
  an option if you already own one — never a requirement here.
- **$0 Pro Tools route:** use the AAX builds that exist, cover any missing
  slot with a stock Pro Tools plugin (EQ III, Dyn3, D-Verb, Maxim), or build
  the full chain in another DAW and bounce/print the vocal into Pro Tools.
  Full detail: [daws/pro-tools](daws/pro-tools/README.md).

## Saving it once, reusing it forever

Build the chain once per DAW, translate one JSON preset onto it, then save
that DAW's native reusable form — channel-strip setting (Logic), Audio
Effect Rack (Ableton), mixer track state (FL Studio), FX chain / track
template (Reaper), track preset (Cubase / Studio One / Pro Tools), device
chain preset (Bitwig), or a saved project/template (GarageBand). Each guide
below gives the exact menu. After that, HALOVOX is one click in that DAW.

Plugins remain under their own licenses; this repo does not redistribute
plugin binaries. MIT licensed (docs/presets/scripts).
