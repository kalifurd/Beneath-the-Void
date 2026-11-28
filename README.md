# Beneath the Void

> *Not all darkness exists between the stars.*

An **unofficial**, offline No Man's Sky community expedition (T1NK3R-V3R53). It's built as a lean native data mod for PC/Steam. It isn't affiliated with or endorsed by Hello Games, and it grants no official expedition rewards.

**Status:** pre-alpha. Gates 0–2 are ready to test (see [docs/gates.md](docs/gates.md)).

## Layout

```
expedition/
  season.json          5 phases, 40 milestones, test profiles (gate1, gate2, full)
  text/en.json         every string: Polo transmissions, logs, milestone text
  templates/           local-only official season file used as structure (git-ignored)
native-mods/           data mods (language/reward pak, ocean, lighting). Coming at Gates 3-4
tools/
  build_season.py      season.json + text + template -> build/SEASON_DATA_CACHE_S22.JSON
  install_season.py    copy into the NMS cache folder, and put the original back
  backup_restore/      Gate 0 save snapshot / verify / restore
  check_integrity.py   flags changes Claude didn't make (see collab/)
tests/                 python -m unittest discover -s tests
docs/
  feasibility/         what's verified about the engine, and the milestone scorecard
  gates.md             step-by-step test runbook
collab/                notes area for other collaborators (read-only for the project)
```

## Quick start

```
python tools/backup_restore/nms_backup.py snapshot --label baseline
python tools/build_season.py --template expedition/templates/AQUARIUS_R2.JSON --profile gate1
python tools/install_season.py install
# Steam -> Offline mode -> launch NMS -> Expeditions
python tools/install_season.py restore
```

## Safety rules

- Nothing writes to your main save. The season's rewards are all empty, and the builder refuses to write any non-empty reward.
- Always play the custom season with Steam **offline**. Going online replaces the cache file with the live official season.
- After each session, check that `accountdata.hg` is unchanged with `nms_backup.py verify`.

## Collaboration

Only Claude changes the project. Other collaborators leave notes in `collab/notes/`. See [collab/README.md](collab/README.md).
