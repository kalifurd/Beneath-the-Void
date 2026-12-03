# Beneath the Void: deep ocean layers feasibility

**Date:** 2026-12-03 · **Build:** NMS 7.15 · **Status:** desk research only. Nothing was run in-game and no game files were extracted. Not part of v0.2.

Source design: Brad's "Deep Ocean Layers" doc (feasibility branch; layers, leviathan rules, research facility).

Tags: **[V]** read on a public reference page (MBINCompiler class docs, Nexus mod pages, Step wiki). **[I]** inference. Confidence is High / Medium / Low.

---

## TL;DR

| Priority question | Verdict | Confidence |
|---|---|---|
| 1. Depth-restricted aquatic fauna/flora spawning | **Partly.** Global water-spawn depth knobs exist. A per-depth-band spawn table was not found. | Medium (fields), Low (per-band) |
| 2. Underwater light/fog/visibility independent control | **Probably partly.** Water colour/"heavy air" colour and fog settings exist as data. No depth-based darkness field found. | Low-Medium |
| 3. Extreme creature scaling + emissive materials | **Scaling: yes, within caps. Emissive: material-level edit, not a creature field.** | Medium / Low |
| Expedition-only effects | **Not by itself.** The relevant tables are global. See section 4. | Medium |

[I] Overall: a "Twilight/Midnight" feel via darker water colour and reduced visibility plus recoloured existing glowing creatures looks achievable with a data mod. True hard depth bands (and the Void layer) look unlikely without custom assets or a gameplay trick, and need in-game testing on PC before committing.

---

## 1. Depth-restricted spawning

[V] `GcCreatureGlobals` (global) has: `MinWaterSpawnDepth`, `WaterSpawnOffset`, `SpawnDistanceModifierForUnderwater`, `FishDesiredDepth`, `FishMinHeightAboveSeaBed`, `FishWaterSurfaceAnticipate`, `FishWaterSurfaceAvoidStrength`, `FishSpeedMin/Max`, `WaterDiets`, `SharkPatrolRadius`, `SharkPatrolEnd`, `MaxFishFiends`.
Source: https://monkeyman192.github.io/MBINCompiler/classes/globals/

[V] `GcCreatureSpawnData` (per spawn entry) has group size, density per km², spawn/despawn distance, day/night chances, `Rarity`, `Filter`, `MinScale`/`MaxScale`. It has **no depth field and no water flag**.

[V] Spawn-related tables listed by the community: `CREATUREGENERATIONDATA`, `CREATUREGENERATIONARCHETYPES`, `CREATUREROLEDESCRIPTIONTABLE`, `CREATUREDATATABLE` (Step wiki SIMULATION page, Nexus mod 1541).

Assessment:
- [I] `MinWaterSpawnDepth` and `FishDesiredDepth` push *all* aquatic spawns below a minimum depth or toward a preferred depth. That gives a "nothing near the surface / things live deep" shift, but it is one global value, not a band table.
- [I] Whether `GcCreatureSpawnData.Filter` or `TileType` can express "only deeper than X m" is **unknown** (not documented). **Low** confidence it can.
- [V] No page documents a flora-by-depth spawn rule. Seabed flora is placed by biome object lists (`GcBiomeData.ExternalObjectLists`, contents not read). **Not investigated.**
- [I] Fallback for scattered wreckage and flora: hand-placed or seeded objects near a fixed location (a static seabed base, as in the submarine study) instead of generated spawning.

**Next test (PC):** extract `GCCREATUREGLOBALS.GLOBAL.MBIN` and `CREATUREGENERATIONDATA.MBIN` with MBINCompiler, raise `MinWaterSpawnDepth`, dive, and see what spawns where.

## 2. Underwater lighting, fog, visibility

[V] `GcWaterGlobals` (global): `WaterHeavyAirColour`, `WaterDataDay` (`GcPlanetWaterData`), `WaterColourNight` (`GcPlanetWaterColourData`), wave and fresnel floats, `UseNewWater`, `RenderReflections`. No depth-darkness or visibility-distance field was listed. `GcPlanetWaterData` and `GcPlanetWaterColourData` were **not read** and are the likeliest homes for more.

[V] `GcBiomeData` (per biome) has a `Water` (`GcPlanetWaterData`) member, so water look can differ per biome. [V] `WATERCOLOURS.MBIN` ("sets of water colours") is editable; mod 1284 edited it and changed underwater fog colour (https://www.nexusmods.com/nomanssky/mods/1284).

[V] `GcFogProperties` has strength/max/height-fog floats and a `HeavyAir` setting, but nothing water-specific. [V] Per-weather files hold fog, storm, filter and hazard settings (Step wiki). `UNDERWATERHEAVYAIRLIST` is the "underwater effects" list.

[V] Some water mods work by editing shaders (`.spv`), not data (https://www.nexusmods.com/nomanssky/mods/2882). The Step wiki says shaders are hard to edit.

Assessment:
- [I] Darker, colder, less transparent water via `WATERCOLOURS` / `WaterHeavyAirColour` is **likely** (Medium). Precedent exists.
- [I] Fog distance that *increases with depth* (true layering) is **not shown** in any data field found. It may be hard-wired or in shaders. **Low** confidence. A cheap approximation is one darker water profile everywhere (no gradient).
- [I] "Independent control" of light vs fog vs visibility is unconfirmed. Colour and fog appear to be separate structures, but their coupling is unknown.
- [I] Player torch/lamp range underwater was not researched. The leviathan silhouette "beyond effective lighting range" depends on it.

**Next test (PC):** edit `WaterHeavyAirColour` and the `WATERCOLOURS` entries to near-black blue, confirm change at 10 m / 100 m / 500 m, and read `GcPlanetWaterData` fields.

## 3. Creature scale and emissive materials

[V] Scale: `GcCreatureSpawnData.MinScale`/`MaxScale` per entry; `GcCreatureGlobals.MaxCreatureSize`, `CreatureScaleMangle`, size-class minimums, `FishFiendSmallScale`/`BigScale`. Mod 1541 lists a "creature giants" mod via `CREATUREDATATABLE`.

[V] Emissive: no emissive or glow field was found on creature classes. Glow lives in **materials**: e.g. `JELLYFISHCAP_MAT`, `JELLYFISHINNER_MAT`, `JELLYFISHTENT_MAT`, `GLOWAURACAM_MAT` (`.MATERIAL.MBIN`), which community mods recolour.

Assessment:
- [I] Large aquatic fauna via `MaxScale` and the global cap is **likely** (Medium). Behaviour and collision at extreme scale is unknown; the `MaxCreatureSize` cap may clamp.
- [I] Recolouring or intensifying glow on existing jellyfish and similar is **likely** (Medium) by editing material MBINs. This affects every spawn of that creature, not one archetype instance.
- [I] An *enormous silhouette* (leviathan) is a different matter: scale caps, spawn rarity, AI behaviour and the "never scannable" rule all need custom handling. **Low** confidence with data only. Safest early version is audio plus environmental clues (Polo text, log items, wreck props), with the silhouette deferred.

## 4. Can effects be limited to the expedition?

- [V] `GcWaterGlobals` and `GcCreatureGlobals` are global tables. [I] A pak that edits them changes *every* save while installed.
- [I] Biome-level edits (`GcBiomeData.Water`) are per biome, not per save. The expedition does not own its own biomes or planets in the offline cache (the start system is a `SeasonalUAOverride`), so we cannot target "expedition planets only" by data alone. Unverified.
- [I] Practical meaning of "expedition-only" is therefore **"only while the BTV deep-layers pak is installed."** The existing install tooling (`tools/install_season.py`, backups) could install and remove it with the season. This matches the current approach (season + firewall + separate save), but it conflicts with the v0.2 principle of no lasting effect on normal play. **Decision (Brad, 2026-12-03): accepted.** "Expedition-only" means only while the deep-layers pak is installed, toggled with the season. Brad is fine with this and welcomes a fresh save for it.
- [I] Risk: a game patch or another mod touching `GCCREATUREGLOBALS` / `WATERCOLOURS` conflicts. Mod 1284 says it is incompatible with other `WATERCOLOURS` mods.

## 5. Proposed staged test plan (PC, no new models)

1. Extract and diff the four files above (`GCWATERGLOBALS`, `GCCREATUREGLOBALS`, `WATERCOLOURS`, `CREATUREGENERATIONDATA`) plus one jellyfish material. Record real field lists for `GcPlanetWaterData`/`GcPlanetWaterColourData`.
2. Dark-water pak: one profile, check visibility and lamp range at three depths.
3. Spawn depth pak: `MinWaterSpawnDepth` and fish depth, plus bigger `MaxScale`.
4. Glow pak: recolour or brighten jellyfish materials.
5. Only then decide on custom objects for the facility and the leviathan.

Keep all of it in a separate optional pak. Do not touch the v0.2 season build.

## Gaps and caveats

- Subagent-read pages: the second half of `GcCreatureGlobals` was summarised, not read verbatim. Field lists may be incomplete.
- Not read: `GcPlanetWaterData`, `GcPlanetWaterColourData`, `GcScreenFilterOption`, `GcEcosystemSpawnData`, `GcCreatureData`, `GcCreatureSizeClasses`.
- Nexus and Step wiki pages describe older builds in places; field names are from MBINCompiler docs and may not match 7.15 exactly.
- Direct downloads of those sites are blocked from the cloud environment, so pages were read through a fetch tool.
