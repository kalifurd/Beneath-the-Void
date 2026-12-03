# Gate runbook

Run these on Windows from the repo root, in order, with Python 3.11 or newer. Record each result in a note or tell Claude, and Claude will update this file.

Pinned build: Steam build ID `27085133` (re-pinned 2026-12-03 after a game update; was `26924890`). MBINCompiler reports 7.15.2.1 for the decompiled files; the main menu shows 187408.

## Full-season run and first mod test (2026-12-03, build 27085133)

Stopped by Brad partway through Phase II readiness: no blueprints to power the base.

- **Hyperdrive:** the first run could not leave the start system. Official phase rewards are stripped and the loadout had no drive. Fixed with `season.starting_ship_tech`; later runs warped (188 ly, 4 systems).
- **Rendezvous 1** was reached once the ship could warp.
- **Base Computer:** no blueprint for "Coastal Station". Fixed with an `R_BTV_BASE` recipe reward on P1M1 (needs the BTV Polo mod and `--polo-rewards`). Coastal Station then completed; the reward popup itself was not reported.
- **Phase I** shows complete. Done: Answer the Signal, First Landfall, Coastal Station, The Old Facility. Not done: Restore Power, Marine Records, Nautilon, First Survey.
- **Open gap:** no power blueprints, so "Restore Power" cannot be done. Every build/craft milestone needs the same blueprint audit.
- **Mod:** the generator was ported to MXML; AMUMSS 5.6.2.0 built it with 0 errors, and the game started with a mod warning. Log item delivery is **untested**. Full-length text is **untested** (the season was built in `raw` mode, not `keys`).
- Five `TODO_*` part/item params are still unfilled (built with `--allow-todo`).
- `accountdata.hg` and slot 3 verified unchanged after the session. Mod removed and official season cache restored.

## Earlier results (2026-11-28)

- **Gate 0:** passed. Snapshot `nms-20261128-170748-gate0-baseline.zip`, verify identical.
- **Gate 1:** passed with raw text. Season shows on the mode screen, starts on a fresh planet in a new slot (main slots untouched), the log shows all 5 phases, Phase I completes, and there are no rewards. accountdata.hg is unchanged.
  - The season `Description` and milestone `DescriptionDone` fields show only the first **31 characters**. The builder now warns about this, and the long text is kept in `en.json` as `*_LONG` keys for the Gate 3 language mod.
  - Plain milestone `Description` is replaced by the game's own mission text (for example "Discover Underwater Creatures: 0/1").
  - The intro popup is still the template's (Aquarius "Angler's Diary").
  - With Windows Firewall blocking NMS.exe, the servers stay at "Connecting" and the custom season survives.
- **Gate 2:** passed. First Survey (CRE_WATER, amount 1) and The Last Light (DIVE_DEEP, amount 20) both complete, so `Amount` is the depth in units. Custom done-text shows in full once it's 31 chars or less. accountdata.hg is unchanged.
  - Milestone `Description` is also cut at 31 chars, and the cut happens before `%CURRENT%`/`%AMOUNT%` are filled in. Tokens are dropped from all descriptions; the game's own objective line shows the count.
  - Phases unlock in order, and a STAGE milestone with `Amount` 1 completes the phase after any one milestone in it. A creature that counted for one phase doesn't count again for the next.
  - Untested: whether an expedition save survives a rebuild. Assumption for now: text-only rebuilds are fine, but start a new expedition whenever milestones are added, removed or reordered.
  - Not yet done: the `DEEP_BASE` side test (full profile).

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

## Gate 3: Polo message and full-length text

Needs the BTV Polo pak. Sources, generator and build steps are in `native-mods/btv-polo/README.md` (status: built and unit-tested only, never run on the real game files).

1. Take a fresh save snapshot (`nms_backup.py snapshot --label gate3-baseline`).
2. Decompile the three vanilla files and build and install the pak (README steps 1 to 3). If `build_polo_mod.py` stops with an error, send Claude the message. It means the 7.15 schema differs from what we assumed.
3. Build and install the season with the Polo rewards and `--text-mode keys` (README step 4). Offline, firewall on.
4. Start a new expedition (the milestone text keys changed, so an old expedition save may show stale text).

Record:
- [ ] Does the game still start, and does the season appear with full-length title and description (not `BTV_...` keys, not cut at 31 chars)?
- [ ] Milestone text: full-length, and does `%CURRENT%/%AMOUNT%` fill in?
- [ ] Complete Phase II (use the `gate2` or `full` profile). Does a "Polo Relay: Research Log 1" item arrive, and does its description show the log text?
- [ ] Do rewards on the other phases fire without error?
- [ ] Afterwards: `verify --only accountdata.hg`. Any change there means stop.

Not in scope here: a true comms-panel transmission, and the intro popup (still the template's).
