# Asset spec: implementation notes (Claude, 2026-11-28)

Notes on `assets_spec_v.02.md`, based on Gates 0–2 on build 26924890 and the built season file.

## Corrections to §1.1 "observed evidence"

- **Offline operation is verified.** The season ran with Steam in Offline Mode and a Windows Firewall rule blocking NMS.exe (servers stuck at "Connecting"). The installed season file was not replaced by the live one.
- **Save and account isolation is verified for Gates 1–2.** `accountdata.hg` hashes identical before and after; main save slot untouched; test expeditions land in other slots.
- **Gate 2 passed fully:** both First Survey and The Last Light (20u dive) completed.
- **`%CU` and truncation are fixed.** Cause: season `Description` and milestone `Description`/`DescriptionDone` show only 31 characters, cut before `%CURRENT%` is filled in. All text is now 31 chars or less; the builder warns otherwise.
- **The 424-month timer** is our `end_time_utc` (far future, so the expedition never expires). Easy to change.
- **"Expedition 900 Redux:"** comes from the template's title and `SeasonId` 900, not our text. Renaming is open.

## What the season file already controls (no mod needed)

Every milestone in the season JSON has its own texture references:

| Field | What it is | Current value (copied from template) |
|---|---|---|
| `Icon` | Milestone shield, full colour | `TEXTURES/UI/FRONTEND/ICONS/EXPEDITION/PATCH.FINDSHIP.DDS` |
| `IconGrey` | Shield, incomplete state | grey variant |
| `MissionIcon`, `MissionIconSelected`, `MissionIconNotSelected` | Mission-log glyphs (`native_01`/`native_02`) | `mission.ship.on/off.dds`, `MISSION.SEASONAL.*.DDS` |
| `MainIcon` (season level) | Initialization emblem (`brand_02`) | `PATCH.EXPEDITION.15.DDS` |

So the game supplies the native state treatment as a **separate grey texture**, not a runtime dim. Each badge needs a colour and a grey export.

**Quick win, zero art:** point each milestone at a better-fitting *existing* vanilla patch texture instead of every milestone using the pink starship shield. That only needs a per-milestone `icon` field in `season.json` and the builder change.

## Custom textures

New DDS files need a game mod (a `.pak` in `GAMEDATA/MODS`). That's the same MBINCompiler/AMUMSS pipeline Gate 3 needs for language strings, so one mod can carry both. Use **new, expedition-only paths** (e.g. `TEXTURES/UI/FRONTEND/ICONS/EXPEDITION/BTV/...`) referenced only from our season file, so no vanilla or Aquarius texture is overwritten. That meets the isolation rule in §5.1.

The selection montage (`brand_07`) is not referenced in the season file. It's probably keyed by season or template ID inside game data, so it needs investigating before any art is made for it.

## Suggested order

1. Builder: per-milestone vanilla icon picks (no art, no mod). Test with the full profile run.
2. Gate 3 mod pipeline: language strings plus one test DDS (`milestone_01_01`, colour and grey) at a new path.
3. Only then make the first-pass art pack from §8 step 3.
