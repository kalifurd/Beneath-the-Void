# Gate runbook

Run these on Windows from the repo root, in order, with Python 3.11 or newer. Record each result in a note or tell Claude, and Claude will update this file.

Pinned build: **NMS 7.15** (2026-11-25). Write the Steam build ID here once known: `____`

## Gate 0: protect the main game

1. Steam > NMS > Properties > General: turn **Steam Cloud off**.
2. Steam > Properties > Updates: set NMS to update only when launched, and note the build ID above.
3. Close NMS, then take a snapshot:
   ```
   python tools/backup_restore/nms_backup.py snapshot --label gate0-baseline
   ```
4. Copy the zip from `backups/` somewhere off this drive too.
5. Practice a restore once, so it's proven before we need it:
   ```
   python tools/backup_restore/nms_backup.py restore --snapshot backups/<gate0 zip>
   python tools/backup_restore/nms_backup.py verify --snapshot backups/<gate0 zip>
   ```
   Pass: `identical to snapshot`.

**After every test session from here on:**
```
python tools/backup_restore/nms_backup.py verify --snapshot backups/<gate0 zip> --only accountdata.hg
```
Pass: `identical to snapshot`. If it flags `accountdata.hg`, stop and tell Claude.

## Gate 1: minimal custom season loads offline

1. Put the Aquarius R2 template in `expedition/templates/` (see the README there).
2. Build and install:
   ```
   python tools/build_season.py --template expedition/templates/AQUARIUS_R2.JSON --profile gate1
   python tools/install_season.py install
   ```
3. Set Steam to **Offline mode**, then launch NMS.
4. Start a new expedition from the expedition screen.

Record:
- [ ] Does "Beneath the Void" appear on the expedition screen? What does the title and description text look like (readable text, `BTV_…` keys, or blank)?
- [ ] Does it start? Which planet, and is there an intro popup?
- [ ] Does the milestone log show 5 phases?
- [ ] Afterwards, run `verify --only accountdata.hg`.

If it doesn't appear, rebuild with `--text-mode raw-noprefix`, then try changing `season_id` in `expedition/season.json` to `48` (Aquarius's own ID) as a fallback, and tell Claude which one worked.

When you're done: `python tools/install_season.py restore`.

## Gate 2: one native milestone with custom text

```
python tools/build_season.py --template expedition/templates/AQUARIUS_R2.JSON --profile gate2
python tools/install_season.py install
```

- [ ] Phase I "First Survey" (discover 1 aquatic creature) completes.
- [ ] Phase III "The Last Light" (reach 20u depth) completes. This confirms `Amount` is the depth in units.
- [ ] The milestone text displays correctly. Which text mode did you use?
- [ ] Side test: what number does `DEEP_BASE` show when you build an underwater base (Phase II, full profile)?

## Gate 3: Polo message

This gate is blocked on a small language and reward data mod (MBINCompiler/AMUMSS) that isn't built yet. See feasibility doc §4.
