# BTV Polo pak (Gate 3)

Adds full-length season text and four Polo relay logs to the game data. Status (2026-12-03): **builds against the real 7.15.2 files; game starts with it. Log delivery and full-length text not yet verified in game.**

The steps below predate this run where they differ: `tools/extract_vanilla.cmd` extracts and decompiles the three files (to `.MXML`) using the portable tools in `C:\NMS\tools`, and AMUMSS 5.6 outputs a folder `GAMEDATA\MODS\BTV_Polo`, not a `.pak`. To undo, remove that folder. The mod also adds `R_BTV_BASE` (Base Computer blueprint).

## What it does
- **Loc strings** for every `BTV_*` key at full length (`*_LONG` text), so the 31-character inline cap stops mattering. It also adds the `_U` upper-case title keys.
- **Four log items** `BTV_POLO_LOG1..4` ("Polo Relay: Research Log n") whose description is the log text.
- **Four rewards** `R_BTV_LOG1..4` that give the log item. The season's Phase II to V stage-control milestones point at them. No Aquarius mission is advanced, and no official reward ID or `GcRewardUnlockSeasonReward` is used.

Everything is cloned from the game's own `S15_MESSAGE1` item and `R_S15_MESSAGE1` reward, so the XML always matches the installed build. The generator stops with a clear error if those entries or fields are missing.

## Build on the PC (needs MBINCompiler and AMUMSS)
1. Decompile these three files from the game's PCBANKS into one folder, for example `C:\NMS\vanilla\` (MBINCompiler `decompile`, or AMUMSS's extract step):
   - `LANGUAGE\NMS_LOC1_ENGLISH.MBIN`
   - `METADATA\REALITY\TABLES\NMS_REALITY_GCPRODUCTTABLE.MBIN`
   - `METADATA\REALITY\TABLES\REWARDTABLE.MBIN`
2. From the repo root:
   ```
   python tools/build_polo_mod.py --vanilla-dir C:\NMS\vanilla
   ```
   This writes `native-mods/btv-polo/build/ScriptBTVPolo.lua` and `manifest.json` (git-ignored).
3. Put `ScriptBTVPolo.lua` in AMUMSS's `ModScript` folder and run it. Copy the resulting `BTV_Polo.pak` into `...\NMS\GAMEDATA\PCBANKS\MODS\`. If the game has no `MODS` folder, create it, and make sure `GCMODSETTINGS.MXML` has `DisableAllModsAndTheModdingProcess` set to false (AMUMSS notes cover this).
4. Build the season with the Polo rewards and install it:
   ```
   python tools/build_season.py --template expedition/templates/AQUARIUS_R2.JSON --profile full --text-mode keys --polo-rewards
   python tools/install_season.py install
   ```
   `--text-mode keys` makes the season refer to loc keys, which only resolve with the pak installed. Without the pak, keys show as raw `BTV_...` text. Do not combine `--polo-rewards` with `raw` text mode and no pak.
5. To undo: delete `BTV_Polo.pak`, then `python tools/install_season.py restore`.

## Safety
- Run `nms_backup.py snapshot` first, and after testing `verify --only accountdata.hg`.
- The pak only adds IDs. A modded game folder can stop the game from reading a profile on a later official update, so remove the pak before launching online.

## Gate 3 checks (see docs/gates.md)
Anything that fails here is expected information. Tell Claude what the game did.

## Known unknowns (first thing to check if it fails)
- The loc table layout (`English` etc. as plain attributes) is taken from older mod scripts, not from 7.15. The generator errors if the template entry doesn't have that shape.
- AMUMSS keyword syntax (`PRECEDING_KEY_WORDS` with `Table`) is the long-standing form. A newer AMUMSS may want `PKW`.
- Whether a season milestone `Reward` may name a mod-added reward ID.
- Whether `%CURRENT%/%AMOUNT%` fill correctly in the longer loc text.
