# [Expedition name] (unofficial NMS offline expedition)

## Goal
- One-line pitch: [theme / story hook]
- Scope: lean native data mod, PC/Steam, offline custom season.
- Structure: [N] phases x [N] milestones on native objective types.

## Rules
- No item transfers, no official reward IDs; accountdata must stay unchanged.
- Set all phase/final rewards to ^ (official rewards unlock account-wide).
- Vanilla base parts only unless a gate proves otherwise.
- Fresh save backup before any install. Real save slot: [#].
- Play offline: Steam Offline mode + firewall rule blocking NMS.exe (game can fetch the live season).

## Proven in Beneath the Void (NMS 7.15, Steam build 26924890)
- Custom season loads offline with raw text.
- Inline strings cap ~31 chars after ^; keep long text as *_LONG keys for a language mod.
- Milestones reference existing mission IDs (many take Amount/ID params). DIVE_DEEP Amount = depth in units.
- Phases unlock in order. Intro popup stays the template's.
- Text-only rebuilds keep the same expedition save; milestone changes need a new expedition.
- Start system = cache SeasonalUAOverride (hex UA). Pre-made discoveries[] can carry a custom Owner name (untested).

## Stack
MBINCompiler, AMUMSS/Lua, NMS Expedition Generator (cwmonkey), Python helpers.
Reuse from Beneath the Void repo: build_season.py, install_season.py, nms_backup.py, check_integrity.py.

## Repo & collab
- Repo: [owner/repo]
- Only Claude edits the repo; ChatGPT leaves notes in collab/notes/. Flag any outside change immediately.
- Brad pushes from PC himself.

## Model plan
Opus coordinates, Sonnet for work threads, Haiku for lookups. Keep costs low.

## Roadmap
- Gate 0: season loads offline
- Gate 1: custom text + milestones
- Gate 2: full test run
- Gate 3: custom loc/Polo messages (language mod)
- Deferred: [ideas]
