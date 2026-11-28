# Beneath the Void: feasibility research for Gates 1–3

**Date:** 2026-11-28 · **Scope:** v0.2 (lean native data mod, PC/Steam) · **Status:** desk research, nothing run in-game yet

Every claim is tagged:

- **[V]** Verified: read directly in a source file or official page (source given).
- **[I]** Inference: my reading of the evidence. Treat it as a hypothesis until a gate test confirms it.

---

## TL;DR

1. **Pinned build: NMS 7.15 (Forsaken cycle), released 2026-11-25.** That's the current Steam build. Record the Steam build ID from your install during Gate 0.
2. **Gate 1 looks feasible.** The offline season cache is a plain JSON file the game reads from `%APPDATA%\HelloGames\NMS\<steamid>\cache\` while Steam is offline. The generator was updated the day 7.15 shipped. It only remixes official expeditions, but the JSON is fully editable, so we can write our own file in the same format. Nobody publicly has a fully original season running yet, so that's the real Gate 1 test.
3. **Milestones can't define new logic in the cache.** Each milestone points at a mission ID that already exists in the game's seasonal mission table. I count **425 distinct mission IDs** across the generator's current files. Many take a parameter (a depth in u, a mass in kg, a base part ID, a tech ID). That's enough for most of an ocean expedition.
4. **Text:** milestone titles and descriptions are localization keys. Option A (text framing) needs either raw strings working in those fields (untested) or a small language mod (standard technique).
5. **Gate 3 (Polo message) is plausible, but not cache-only.** Aquarius's "message in a bottle" is a reward-table entry that gives a readable item (its description is the log text) and fires a mission message. Copying that for Polo needs a small MBIN mod: new reward entries, a product, and loc strings. Option B is a data mod, not a hack.
6. **Milestone score: 21 supported, 17 workaround, 2 unsupported** (replacements suggested). No milestone needs a companion app.
7. **Reward safety is confirmed as a real risk.** Official phase and completion rewards (`RS_S15_PHASE1`, `RS_S15_COMPLETE`) contain `GcRewardUnlockSeasonReward`, which is the account-wide unlock. Use `^` (empty) or item-only rewards only.

---

## 1. Pinned build

| Fact | Source |
|---|---|
| [V] Patch **7.15**, dated 2026-11-25, notes appended to the "Holiday Expeditions 2026" post | https://www.nomanssky.com/2026/11/holiday-expeditions-2026/ |
| [V] Earlier: 7.13 (2026-11-02), 7.14 (2026-11-09) | https://www.nomanssky.com/2026/11/forsaken-7-13/ · https://www.nomanssky.com/2026/11/forsaken-7-14/ |
| [V] Current major update is **Forsaken**. 7.15 is a patch within it, not a named update | Holiday post links "latest patch notes" to /forsaken-update/; https://www.aprasi.com/blogs/trending-topics/no-mans-sky-forsaken-update (third party) |
| [V] 7.15 fixed "Wonder records from a primary save … counted towards milestones in an expedition" | 7.15 notes |
| [V] 7.13/7.14 changed how expired community expeditions finalise from the pause menu | 7.13, 7.14 notes |
| [V] Official **Aquarius** re-run is live **25 Nov – 9 Dec 2026**, then Remnant, Our Journey Continues, Swarm | Holiday post |

**Gate 0 action:** record the in-game version string and the Steam build ID (Steam > Properties > Updates, or SteamDB). Then turn off auto-update for NMS if you can, or at least note when it changes. The 7.13–7.15 changes all touched expedition finalisation, so a mid-project patch could change behaviour.

[I] Because Aquarius is live now, any online launch will overwrite the cache file with the official Aquarius season. Develop with Steam in Offline mode only, and keep a copy of our cache file outside the game folder.

---

## 2. Can a custom season load offline? (Gate 1)

### What the generator is

| Fact | Source |
|---|---|
| [V] A web page that takes an **official** expedition, applies prewritten JSON patches, and downloads a season cache file | https://cwmonkey.github.io/nms-expeditions · repo `cwmonkey/nms-expeditions` |
| [V] Output must be named exactly `SEASON_DATA_CACHE_S22.JSON` (older guides use `SEASON_DATA_CACHE.JSON`) | generator page, Step 2 note |
| [V] Location on Steam PC: `%APPDATA%\HelloGames\NMS\{steam id}\cache` | generator page, Step 3 |
| [V] Must launch NMS **offline**. Going online overwrites the file with the live season and can end the expedition | generator page; Steam thread https://steamcommunity.com/app/275850/discussions/0/4625853520754514575 |
| [V] Last commit **2026-11-25** ("Adding Aquarius Redux 2"), the same day as 7.15 | `git log` of the repo |
| [V] It does **not** author new milestones. Patches swap one existing mission ID for another, for example Beachhead's broken milestone replaced with `^FIND_SHIP_NOM` | `_includes/e02r00_beachhead.fix_milestones.patch.json` |
| [V] Known breakage after game updates: deep-space anomaly milestones broke, and Cosmos broke some rendezvous milestones. Community and multiplayer milestones can't complete offline | generator notices; `_posts/2026-9-*.md` |
| [V] Leodium's ReLive (Nexus 2996) is the predecessor. Its maintainer has retired, and cwmonkey's generator is the live one | Nexus 2996; generator credits |

### What's in the file (inspected `patched/15_AQUARIUS_REDUX_2_SEASON_DATA_CACHE.JSON`)

[V] Top-level fields we care about:

| Field | What it means for us |
|---|---|
| `SeasonId`, `SeasonNumber`, `RemixNumber`, `DisplayNumber` | Identity of the season. Official Aquarius R2 = 48 |
| `Hash` | [V] Unchanged by the generator's patches (Aquarius R2 patched file and original both `3280797536`, though `EndTimeUTC` differs). [I] So it's not enforced as a content checksum offline |
| `StartTimeUTC` / `EndTimeUTC` | Generator sets end to year 2061. That covers "no time gates" |
| `Title`, `Description`, `MainMissionTitle`, `MainMissionMessage`, `SeasonName` | Loc keys (`^UI_…`) |
| `InitialJoaoBox` / `InitialJoaoBoxNoMainSave` | The intro popup at expedition start: title, description, image, 4 bullet points. **This is where the opening Polo transmission goes** |
| `Stages[]` → `{Title, Description, Milestones[]}` | 5 stages. Each milestone has `Mission`, `Title`, `Description`, `DescriptionDone`, `Amount`, `IdToUseInMissionData`, `Reward`, icons, `IsOptional`, `IsRendezvous`, `IsStageControl`, and more |
| `ScanEventTable.Events[]` | Season-defined markers and locations, with filters like `NeedsWaterPlanet`, `NeedsDeepWaterPlanet` and `BuildingClass`. Useful for steering to ocean worlds and abandoned buildings |
| `ProductTable`, `TechnologyTable`, `SubstanceTable` | [V] Some seasons override item definitions inline (Utopia, Omega, Adrift, Titan, Relics, Remnant, OJC). [I] Unknown whether **new** IDs can be added here or only existing ones overridden. Worth a Gate 2 side test because it could avoid a PAK mod for Polo log items |
| `FinalReward` | Aquarius: `^RS_S15_COMPLETE`. **Must become `^`** |
| `GameMode`, `DifficultyMinimums`, starting inventory and ship, etc. | Fully configurable |

[V] Each stage ends with a `STAGEn` control milestone, and stage sizes vary (Aquarius stage 2 has 8 content milestones plus `STAGE2`). So "8 per phase" means 8 content milestones plus one `STAGEn` marker. [I] That's allowed.

### Gate 1 verdict

[I] **Likely feasible.** We author a cache JSON from scratch using an official file as a template, keep only mission IDs live in 7.15, strip rewards, and launch offline. Open risks to test, in order:

1. **`SeasonId`:** does a novel ID (e.g. 900) load, or does the game reject or mismatch it? Fallback: reuse an old official ID with every reward set to `^`. That could interact with account records for that official season, so check `accountdata` before and after (Gate 5 style).
2. **Raw text** in `Title`/`Description` (see §4).
3. **Mission IDs from older expeditions** may be silently broken in 7.15. Start from IDs used by Aquarius R2 and Our Journey Continues, since both shipped or were refreshed during the current Forsaken cycle.

Minimal Gate 1 file: Aquarius R2 template, all 5 stages cut to 1 milestone (`FIND_SHIP`) plus `STAGEn`, every `Reward` set to `^`, `FinalReward` set to `^`, `SeasonId` changed. Pass condition: it appears on the expedition select screen and starts.

---

## 3. Native mission/objective types

[V] Source: every milestone across the generator's 23 `*_LATEST_*.JSON` files, with titles and descriptions resolved through the English loc dump in `_includes/PCBANKS/language/`. That gives 425 mission IDs (471 ID+parameter combos). Full list: `docs/feasibility/mission-ids.tsv`. Its columns are mission, param, amount, expedition numbers, title and description.

**Parameterized missions (key for us).** [V] `Amount` and `IdToUseInMissionData` vary between expeditions for the same mission:

| Mission | Param seen | Meaning (from loc text) |
|---|---|---|
| `DIVE_DEEP` | Amount 60 | "Reach ocean depths: %CURRENT%/%AMOUNT%u" |
| `DIVE_WATERWORLD` | Amount 1001 | "Crush Zone" – same, deep |
| `DEEP_BASE` | Amount 30 | "Establish an underwater base" ([I] Amount is probably a depth) |
| `W_CRE_WATER` | Amount 50 | "Record an underwater creature over %AMOUNT%kg" |
| `CRE_WATER` | Amount 4 | "Discover %AMOUNT% aquatic creatures" |
| `POWER_BASE` | Amount 150 | "Generate %AMOUNT% power" |
| `BUILD_PART` | `HOLO_DISCO_0` | "Build a %ITEM%" – **any base part ID** [I] |
| `BUILD_EXO_ANY` | `GARAGE_S` | deploy exocraft from a given garage type |
| `GET_TECHITEM` / `INSTALL_TECH` | `STRONGLASER`, `F_SCANNER` | "Install a %ITEM%" – any tech ID [I] |
| `FARM_N_CRAFT` | `FARMPROD6` | "Manufacture %ITEM%" |

[I] Depth zones from v0.1 §6 map directly onto `DIVE_DEEP`/`DIVE_WATERWORLD` thresholds. They're the strongest native tool we have for "deeper each phase".

**Ocean-relevant missions available:** `DIVE_DEEP`, `DIVE_WATERWORLD`, `FLOATER`, `DEEP_BASE`, `BUILD_SUB` ("Deploy a Submarine" = Nautilon), `CRE_WATER`, `W_CRE_WATER`, `UNWLOOT` ("Acquire an aquatic treasure"), `GOT_PEARLS`, `GOT_VENTGEMS` (Crystal Sulphide from vents), `SEAGLASS`, `FISH_SWARM` ("Lure deep-sea monstrosities"), `GRABPLANT` ("Survive the clutches of a deep-sea horror"), `NO_PRESSURE` ("Install an Exosuit Pressure Membrane"), `AQUA_LAND`, the full fishing set (`CATCH_*`, `FISH_BAIT`), `S15_BOTTLEMSG`.

**Location missions:** `PARTY_PLANET1–5` and `S15_PLANET1` (rendezvous). Aquarius runs these live in 7.15 [I]. Targets come from season data (`UAsList`, ScanEvents with water filters).

**Avoid:** story-bound IDs (`S10_*`, `S12_*`, `S16_*`, `S2_MYSTERY*`, `ROGUE_*`, `SPOOKY_*`), community and multiplayer milestones, deep-space anomaly milestones, and anything only seen in pre-Cosmos expeditions until tested.

---

## 4. Custom text and the Polo message (Gates 2–3)

### Option A: text framing

- [V] All milestone text fields hold loc keys prefixed `^` (e.g. `^UI_EXPED_FIND_SHIP_DESC`). None of the generator's patches use raw strings, so there's no precedent.
- [I] Two paths:
  - **A1 (zero-mod):** put raw English in the fields. Many NMS UIs fall back to showing the key text when no loc entry exists, but this is unverified for season data. **Gate 2 test #1.**
  - **A2 (standard):** add our own keys (`UI_BTV_*`) to the language tables with an AMUMSS/MBINCompiler language mod. That's a normal, well-trodden modding technique. Cost: we ship a small `.pak` alongside the cache.
- [V] `InitialJoaoBox` (intro popup) carries the opening transmission. [I] With A1 or A2 it can say anything.
- [V] `STAGEn` milestones have their own Title and Description, which is a natural home for each phase-end research log.

### Option B: triggered message (how Aquarius does it)

[V] From `rewardtable.MXML.json` in the generator repo:

```
R_S15_MESSAGE1 = GiveAll [
  GcRewardSpecificProduct  ID "S15_MESSAGE1"     → item "The Angler's Diary", description = the log text
  GcRewardMissionMessage   MessageID "GOT_S15_BOT_1" → advances mission S15_BOTTLEMSG (param S15_BOT_1)
]
```

The milestone `S15_BOTTLEMSG` with `IdToUseInMissionData = S15_BOT_n` completes when that message fires, and the player reads the log in the item description.

[V] Other reward types that show text exist in the table: `GcRewardOSDMessage` (on-screen message with text key, icon, colour and duration), `GcRewardShipMessage` (enum only, no free text), `GcRewardOpenPage`, and `GcRewardDummyLocID`.

[I] **Recommended B design:** each phase-end milestone's `Reward` points at a new `R_BTV_LOGn` entry that gives a readable "Polo Relay: Log n" product (cloned from `S15_MESSAGE1`) plus a `GcRewardOSDMessage` ("Polo: incoming relay…"). It fires when the player claims the milestone. This needs a small MBIN data mod (REWARDTABLE, PRODUCTTABLE and language entries via AMUMSS). It's the same pak as A2, so B costs little extra once A2 exists.

[I] Unknowns for Gate 3: whether rewards on season milestones may reference mod-added reward IDs (very likely, since they're resolved by ID like any other), and whether the in-cache `ProductTable` can define the log product without a pak (see §2). A true comms-panel transmission (like Nada/Polo dialogue) would need interaction or dialog table edits. That's more work, so don't start there.

---

## 5. Milestone scorecard (v0.1 §5 with v0.2 §4 replacements)

**Supported** = existing mission fits, cache-only (plus text). **Workaround** = fits with reframing, an unverified param, or the game won't enforce the "underwater/at depth" part. **Unsupported** = nothing native, so a replacement is proposed.

### Phase I – The Signal

| # | Milestone | Score | Native mission | Notes |
|---|---|---|---|---|
| 1 | Receive the anomalous transmission | Workaround | `InitialJoaoBox` + `FIND_SHIP` | No "receive" mission. Intro popup delivers it; first milestone reframed "Answer the signal" |
| 2 | Reach the first designated ocean world | Supported | `PARTY_PLANET1` / `S15_PLANET1` | Target planet needs tuning (ScanEvent `NeedsWaterPlanet`) |
| 3 | Establish a coastal research station | Supported | `BUILD_BASE` | "Coastal" is text only. HG blocks bases at the start POI |
| 4 | Restore communications and power | Supported | `POWER_BASE` (low Amount) | Could pair with `SIGNAL_BOOSTER` but that's used in III-3 |
| 5 | Locate the abandoned coastal facility | Workaround | `VISIT_ANY` or `S16_GOTO_ABAND` | Generic building visit. Steering to an *Abandoned* building class via ScanEvent is a test item |
| 6 | Recover the initial marine research logs | Workaround | `ANALYSE_PROP` ("Analyse recovered data") | From Relics. Verify it works outside that expedition |
| 7 | Construct the Nautilon | Supported | `BUILD_SUB` | "Deploy a Submarine" |
| 8 | Perform the first aquatic survey | Supported | `CRE_WATER` (Amount 2–3) | |

### Phase II – Below the Surface

| # | Milestone | Score | Native mission | Notes |
|---|---|---|---|---|
| 1 | Establish a submerged habitat | Supported | `DEEP_BASE` | |
| 2 | Build an observation window or dome | Supported | `BUILD_PART` + glass dome/aquarium part ID | Look up the part ID in basepart tables |
| 3 | Survey shallow-water fauna | Supported | `CRE_WATER` (higher Amount) | |
| 4 | Collect biological samples | Supported | `GOT_PEARLS` | Living Pearls are underwater |
| 5 | Investigate a submerged ruin | Workaround | `UNWLOOT` ("Acquire an aquatic treasure") | Ruins themselves aren't trackable underwater. `VISIT_RUINS` is land ruins |
| 6 | Salvage buried technology underwater | Workaround | `GOT_BURIED_PROP` | "Underwater" not enforced. Alt: second `UNWLOOT` |
| 7 | Scan aquatic fauna in the shallows | Supported | `W_CRE_WATER` (low kg) | Differentiates from II-3 |
| 8 | Polo relays first research log | Workaround | `STAGE2` (A) / custom reward (B) | See §4 |

### Phase III – The Last Light

| # | Milestone | Score | Native mission | Notes |
|---|---|---|---|---|
| 1 | Reach the boundary of natural sunlight | Supported | `DIVE_DEEP` (Amount ≈ zone depth) | Calibrate to real terrain (Gate 4) |
| 2 | Install an underwater-relevant upgrade | Supported | `NO_PRESSURE` or `INSTALL_TECH` + tech ID | |
| 3 | Place a signal booster or beacon | Supported | `SIGNAL_BOOSTER` | Location not enforced |
| 4 | Build underwater floodlights | Supported | `BUILD_PART` + light part ID | Part ID lookup |
| 5 | Investigate a geothermal vent | Supported | `GOT_VENTGEMS` | Crystal Sulphide from vents |
| 6 | Survey a bioluminescent ecosystem | Workaround | `BASIC_SCAN_PLA` or `CATCH_NGHT_FISH` | Bioluminescence isn't checkable. Text framing |
| 7 | Scan a large aquatic creature | Supported | `W_CRE_WATER` (higher kg) | |
| 8 | Polo relays twilight research log | Workaround | `STAGE3` / custom reward | |

### Phase IV – Into the Abyss

| # | Milestone | Score | Native mission | Notes |
|---|---|---|---|---|
| 1 | Reach an abyssal research location | Supported | `DIVE_WATERWORLD` (deep Amount) | Or rendezvous on a `NeedsDeepWaterPlanet` target |
| 2 | Establish a heavy-pressure research facility | Workaround | `DEEP_BASE` (higher Amount) | Only works as "deeper" if Amount is depth. Test |
| 3 | Build a Nautilon chamber | Supported | `BUILD_PART` + Nautilon chamber ID | Or `BUILD_EXO_ANY` with garage param |
| 4 | Establish an advanced power supply | Supported | `POWER_BASE` (high Amount) or `SURVEY_GAS` | |
| 5 | Investigate a deep underwater cavern | **Unsupported** | — | No underwater-cave mission. **Replace:** "Cut into the trench wall" with `EXCAVATOR`, or "Harvest deep vent crystals" with `GOT_VENTGEMS` at higher Amount |
| 6 | Recover missing expedition research logs | Workaround | `ANALYSE_PROP` / `RUIN_LOOT` | |
| 7 | Scan an aquatic creature at abyssal depth | Workaround | `W_CRE_WATER` (very high kg) or `FISH_SWARM` | Depth not enforced. `FISH_SWARM` ("lure deep-sea monstrosities") fits the tone, if it still works |
| 8 | Polo relays abyssal research log | Workaround | `STAGE4` / custom reward | |

### Phase V – The Witness

| # | Milestone | Score | Native mission | Notes |
|---|---|---|---|---|
| 1 | Reconstruct the original transmission | Workaround | `FARM_N_CRAFT` + product ID | Craft a "signal decoder"-ish vanilla product. Test param freedom |
| 2 | Triangulate its probable source | Workaround | `VISIT_TOWER` ("Attempt to raise a signal") | From Adrift. Verify |
| 3 | Reach the final observation site | Supported | `PARTY_PLANET5` | Deep-water target |
| 4 | Place the expedition's final beacon | Supported | `BUILD_PART` + beacon part ID | |
| 5 | Recover the final recordings | Workaround | `ANALYSE_PROP` / `RUIN_LOOT` | |
| 6 | Reach the source of the signal | **Unsupported** as written | — | Being *at* the source can't be checked. **Replace:** "Descend to the source" with `DIVE_WATERWORLD` at max calibrated depth (or `FLOATER` "hold position over the abyss"). Story stays in text |
| 7 | Upload the expedition's discoveries | Workaround | `CASH_SCAN_CRE` ("Earn N units for discovering a creature") | Upload payout is the closest native "upload" |
| 8 | Complete the storyline, unlock free exploration | Workaround | `STAGE5` + `FinalReward = ^` | Native end behaviour applies (save can be continued or converted). Confirm no forced exit |

**Totals:** 21 supported · 17 workaround · 2 unsupported (replacements above).

Biggest design gap [I]: the game can't enforce "do X underwater / at depth" for most actions. Depth is only enforced by the dive missions, `DEEP_BASE` and rendezvous targets. Lean on those for pacing and let text carry the rest.

---

## 6. Rewards and account safety

- [V] `RS_S15_PHASE1` and `RS_S15_COMPLETE` contain `GcRewardUnlockSeasonReward`, the account-wide unlock. `RS_S15_S1M1` is items only (`GcRewardMultiSpecificItems`).
- [V] Two milestones in the current generator files already use an empty reward (`^`). [I] So empty rewards are accepted by the game.
- **Rule:** all `Reward` and `FinalReward` values start as `^`. Item-only rewards (or our own `R_BTV_*`) come later, after auditing each ID's reward types for `UnlockSeasonReward`, `UnlockTitle` or `SpecificSpecial`.

---

## 7. Notes on Brad's extra tool list

Kept to what v0.2 needs now:

| Tool | Use now? |
|---|---|
| NMS Expedition Generator | **Yes.** Template files plus a working reference for current mission IDs (above) |
| MBINCompiler / AMUMSS | **Yes.** Needed for A2/B (language, reward and product entries) and Gate 4 ocean edits |
| ReLive (leodium) | Reference only. Superseded by the generator |
| NMSE / libNOM.io | Gate 0/5 only: read-only checks that `accountdata` is unchanged. No writes |
| NMSDK, Portable Nexus Suite, NoMansTerrain, runtime framework | Deferred per v0.2 (custom assets, blueprints, runtime). Portable Nexus Suite is a useful reference later because it reportedly adds custom missions and products via data mods, which would confirm the B path. Not audited |

Licences and redistribution: not checked. We don't bundle any third-party files; we only use them as references.

---

## 8. Next steps (proposed test order)

1. **Gate 0:** back up the save folder and `accountdata.hg`, Steam Cloud off, record the build ID, Steam offline.
2. **Gate 1:** minimal cache (§2), novel `SeasonId`, all rewards `^`. Does it list and start?
3. **Gate 2:** one milestone (`DIVE_DEEP` Amount 20) with raw-string title and description (A1). If the text shows as keys, build the A2 language pak.
4. **Gate 2 side tests:** does `DEEP_BASE` Amount act as depth; does `BUILD_PART` accept an arbitrary underwater part ID; can `ProductTable` add a new ID.
5. **Gate 3:** `R_BTV_LOG1` reward pak (item + OSD message) on the `STAGE1` milestone.
6. Check `accountdata.hg` hash before and after each run.

## Sources

- Official patch notes: https://www.nomanssky.com/2026/11/holiday-expeditions-2026/ , https://www.nomanssky.com/2026/11/forsaken-7-14/ , https://www.nomanssky.com/2026/11/forsaken-7-13/
- Third-party patch summaries: https://updatecrazy.com/no-mans-sky-nms-update-7-15-patch-notes-v7-15/ , https://www.aprasi.com/blogs/trending-topics/no-mans-sky-forsaken-update
- Generator: https://cwmonkey.github.io/nms-expeditions , https://github.com/cwmonkey/nms-expeditions (files inspected at commit dated 2026-11-25: `patched/*_LATEST_*.JSON`, `_includes/original/*.JSON`, `_includes/*.patch.json`, `_includes/PCBANKS/metadata/reality/tables/rewardtable.MXML.json`, `_includes/PCBANKS/language/nms_all_usenglish.sorted.json`). [I] The game build those table dumps came from isn't stated, though the Aquarius R2 data matches the current re-run.
- ReLive: https://www.nexusmods.com/nomanssky/mods/2996
- Steam discussions: https://steamcommunity.com/app/275850/discussions/0/3791506516128936594 (2023 community view that custom expeditions are infeasible, now partly outdated), https://steamcommunity.com/app/275850/discussions/0/4625853520754514575
