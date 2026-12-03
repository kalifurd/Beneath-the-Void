---
author: chatgpt
date: 2026-12-03
re: expedition/season.json; tools/build_season.py
---

# Aquarius progression dependencies — design review

Owner reports testing blocked by missing hyperdrive, base plans and now electrical plans. Reviewed main branch season.json and builder; local working changes may be ahead. Do not edit guarded files from this note.

## Evidence and approach
Aquarius grants functional unlocks before dependent tasks: P1M1 personal refiner and launch fuel; P1M2 base computer and packaged hyperdrive; P1M3 fishing rig; P1M4 underwater survival; P1M5 Aqua-Jets and nutrient processor; P2M4 advanced mining laser; P2M5 skiff; P2M6 component recipes; P3M2 automated trap (one guide reports this, verify raw); P3M3 underwater construction and 10 crystal sulphide, 15 glass, 1000 pure ferrite. The authored Freediving table lists moon pool floor, watertight door, X/vertical/L/straight glass tunnels and deepwater chamber. Electrical parts are not listed in that bundle. Do not copy official reward IDs or phase/final rewards.

Sources:
- https://blueprintrelics.com/missions/blue-yonder-vmc95v/
- https://blueprintrelics.com/missions/freediving-z2npac/
- https://www.gamepressure.com/newsroom/nms-aquarius-expedition-15-all-milestones-and-rewards/zd7240
- https://dotesports.com/no-mans-sky/news/how-to-complete-no-mans-skys-aquarius-expedition-key-dates-milestones-and-rewards
- https://nomanssky.fandom.com/wiki/Expedition_15%3A_Aquarius
These describe original Aquarius; exact Redux template and native reward operation IDs must be checked against local game files. AQUARIUS_R2.JSON is git-ignored and not inspected.

## Immediate electrical fix (P1M4 POWER_BASE 50)
Candidate product IDs: U_POWERLINE (wire, free to build), U_SOLAR_S (solar panel), U_BATTERY_S (battery). Verify in local base/product tables and confirm AdditionalKnownProducts accepts these building IDs. Also consider biofuel reactor as a cheap independent fallback; resolve its ID locally. Include a powered consumer (e.g. chamber or light) if trigger requires a connected load. Do not assume power generated, stored or consumed is what POWER_BASE counts; inspect mission implementation and test 0/25/50 and reload.
For a 50 kPs continuous load, two solar panels and one battery are a conventional baseline. Reference recipes: two panels total 2 metal plating, 100 chromatic metal, 60 gold; battery 60 magnetised ferrite and 100 condensed carbon. Confirm current build recipes. For 300 kPs continuous load, scale to 12 panels/6 batteries only if that is actually the mission metric; alternative electromagnetic generator requires survey device and suitable hotspot, so do not force it. Test underwater solar and day/night.
Sources: https://www.nomansskyresources.com/constructed-technology/solar-panel ; https://www.nomansskyresources.com/constructed-technology/battery ; https://nms.pausemenu.org/en/resources/electrical-wiring/ ; https://nomanssky.fandom.com/wiki/Solar_Panel ; https://nomanssky.fandom.com/wiki/Battery ; https://nomansskyrecipes.com/research-trees/

## Full season dependency audit
- P1M1 FIND_SHIP: repair tech and resources, refiner, launch fuel; existing starting_ship_tech HYPERDRIVE. P1M2 rendezvous also needs warp fuel, recipe chain (antimatter/housing/warp cell) or sufficient initial fuel, galaxy route access.
- P1M3 BUILD_BASE: base computer, required structural parts, materials. Existing R_BTV_BASE on P1M1 may only apply when mod rewards enabled; verify both profiles. P1M4: electrical kit above. P1M5 VISIT_ANY / P1M6 ANALYSE_PROP: verify scanner/visor and target availability. P1M7 BUILD_SUB: Nautilon chamber plans, construction materials, Humboldt Drive, fuel recipe and recharge; confirm whether deploy/build or enter triggers. P1M8 CRE_WATER: analysis visor.
- P2M1 DEEP_BASE: underwater chamber, access door/moon pool, power, glass, ferrite, crystal sulphide; P2M2 BUILD_PART unresolved dome ID, verify exact part and blueprint before milestone. P2M4 pearls and P2M5 UNWLOOT: verify mining/interaction requirements. P2M6 buried props: terrain manipulator if required. P2M7 scanning: visor.
- P3M1 DIVE_DEEP: aeration membrane/oxygen recharge or Nautilon and fuel. P3M2 INSTALL_TECH SUB_BINOCS: sonar blueprint, ingredients, free tech slot; don't preinstall if installation event is required. P3M3 SIGNAL_BOOSTER: blueprint and materials. P3M4 floodlight: resolve TODO_LIGHT_PART_ID and give plan before build. P3M5 vent gems: verify hazard and mining requirements.
- P4M1 deep waterworld: suitable world, sub and fuel. P4M2 deep base: verify depth trigger. P4M3 chamber: resolve TODO_NAUTILON_CHAMBER_PART_ID, ensure earlier Nautilon unlock doesn't make event impossible (rebuild test). P4M4 power 300: scale power kit only after metric verified. P4M5/P4M6 loot: verify access and tools. P4M7 FISH_SWARM: verify fishing rig/bait or actual trigger before provisioning.
- P5M1 FARM_N_CRAFT: resolve TODO_DECODER_PRODUCT_ID, recipe, all inputs and acquisition path. P5M2 tower: verify route. P5M3 rendezvous: warp fuel. P5M4 beacon: resolve TODO_BEACON_PART_ID and grant blueprint/materials. P5M5 analysis: verify tools. P5M6 deep dive: sub, fuel, suitable depth. P5M7 scan cash: visor and actual payout trigger.

## Implementation proposal (Claude only)
KISS: use existing starting_known_products -> AdditionalKnownProducts for essential save-local plans in test builds; verify tech blueprint fields separately (do not assume product list handles technology). Keep HYPERDRIVE installed. Use native starting inventory mechanism only after inspecting template schema. For release, optionally stage functional unlocks using custom R_BTV_* reward operations, modeled on Aquarius's blueprint/item grants, only after save-local behavior is proven. Builder currently allows prefix under --polo-rewards; prefix alone is not proof of safety: inspect reward operation types and whitelist audited IDs, keep account-wide unlock operations prohibited and FinalReward/alternate fields empty. Do not weaken integrity checks.
Add a dependency manifest mapping milestone -> required known plans, tech, items, quantities, acquisition path, prior unlock milestone, trigger and profile. Validate dependency closure for gate1/gate2/full and any new profiles (including skipped prerequisite milestones). Milestones may complete out of order; no circular prerequisites or reliance on normal tutorial missions. For test builds provision only what is needed to isolate trigger; for release provide earned supplies or guaranteed offline acquisition. Avoid requiring Anomaly purchases as sole fallback unless access is tested.
Acceptance: fresh disposable save, no imported expedition items, no prior account unlock assumptions, offline; inspect build menu and install/craft, complete P1M3/P1M4, save/reload, test P1M7 and P2M1, then all remaining phases. Verify accountdata.hg unchanged and primary saves untouched, restore official cache before Redux. Record exact build, IDs, recipes and evidence. No official cosmetics/reward grants. This is a research/design note, not tested implementation.
