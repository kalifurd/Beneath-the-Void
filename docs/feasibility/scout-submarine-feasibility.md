# Scout submarine from Corvette parts: feasibility

**Date:** 2026-11-29 · **Build:** NMS 7.15 (Forsaken), Steam build 26924890 · **Status:** research only, no game files extracted

**Scope note:** submarines and custom assets are **deferred** in v0.2. This study is for a later phase. Nothing here changes the v1.0 plan.

## Verdict (short)

1. **"Corvette construction system + Nautilon underwater behaviour" is not achievable as a data mod.** The two live in different game systems (starship vs exocraft). Joining them would need engine code changes, which we don't do.
2. **The simplest viable Scout is a Nautilon reskin:** keep the Nautilon (its physics, collision, camera, controls) and swap or add visual geometry by referencing existing Corvette part models from the Nautilon scene file. No new meshes, no new construction system. It is a model mod, so it belongs in the deferred phase, not v1.0.
3. **For v1.0, the Scout is the vanilla Nautilon,** framed by Polo text ("Scout-class submersible"). Zero extra risk, already fits v0.2.
4. **Explorer and Leviathan as moving, walkable subs: not feasible.** The realistic version of the "deep-sea lab" is a static seabed base built from vanilla base parts, which v0.2 already allows.

## Why the combo doesn't work

| | Corvette | Nautilon |
|---|---|---|
| Game class | Starship (flight, space, landing, pulse) | Exocraft (ground/water vehicle) |
| Construction | Modular, built from base-building objects (`B_*` IDs) snapped together **[verified]** | One fixed scene, no modules **[inferred, standard exocraft design]** |
| Interior | Walkable **[verified]** | None, seated only |
| Water | Starships don't operate underwater in vanilla; old flight mods that forced it showed blank viewscreens **[verified for 2016 starships, not tested on Corvettes]** | Built for it: buoyancy, depth, dive controls **[verified, vanilla]** |
| Limits | 160 exterior parts; interior shares the save-wide 16,000 placeable cap **[verified, Fandom, as of 6.03]** | n/a |

The behaviour we want (swimming, diving, depth) is code attached to the exocraft vehicle type. The thing we want to reuse (modular building) is code attached to the starship/base type. Data files choose *which* model and *which* stats an object uses; they don't let one object type borrow another type's controller. So "build a Corvette, drive it like a Nautilon" has no data switch. **[inferred from how both systems are exposed in MBINs; Brad's PC can confirm by inspecting the vehicle and ship component lists]**

How Corvettes are stored **[verified, third-party Corvette Optimizer docs]**: parts are base-building objects with IDs like `B_CON_4`, `B_GEN_4`, `B_LAN_B`, `B_SHL_D`, `B_WALL_BUNK0` (Crew Berth), `B_DOOR0`, `B_ALK_D` (landing bay). The ship carries a base-style part list (the tool mentions `PersistentBaseTypes/UITempShipBase` and `.nmsbase` exports). Rule-of-thumb behaviours come from part order: first cockpit is the camera cockpit, highest landing bay is the beam-up point.

## The Scout reskin path (deferred phase)

How it would work:

1. Copy the Nautilon's scene MBIN into our additive mod pak (unique path, never overwrite shared files).
2. Hide or shrink its hull meshes; add `REFERENCE` nodes pointing at the Corvette part scenes we like (cockpit, a domed casing, a propeller-style module, fins, windows).
3. Keep the Nautilon's own collision and vehicle components. The visual hull won't match the collision exactly, so keep the silhouette close to the Nautilon's size.
4. Strip anything from referenced parts that isn't geometry (interaction points, ship-only components, thruster FX that expect a ship controller).

What it gives: a sub that looks like Corvette tech and drives like a Nautilon. What it doesn't: building it in-game, walking inside, or picking parts. It would replace the Nautilon look for everyone using the mod (or we could only enable it in the expedition pak).

Risks, all **[inferred, untested]**: Corvette part materials/LODs may assume ship lighting; part scenes may carry components that crash or misbehave on a vehicle; scale and pivot alignment is manual trial and error; game updates may move part paths. It touches models, which v0.2 deferred.

Effort guess: one or two evenings for a rough prototype once the paths are known. Most of the cost is iteration in-game on Brad's PC.

## Part list check

None of the Scout parts can be confirmed by in-game ID from the cloud. What public sources show:

| Proposed part | Status |
|---|---|
| Titan-Class Cockpit | "Titan" is a Corvette **style family** (with Thunderbird and Ambassador), not one part name. Exact cockpit ID unknown. |
| Ambassador-Class Hab | Same: Ambassador is a style family. Habs are required parts. Not useful on a reskinned Nautilon (no interior). |
| Titan-Class Walkway | Walkways exist. Not useful for the Scout (no interior). |
| Rockhopper Propeller / Fin | "Rockhopper Wing Modules" exist **[verified]**. "Propeller" and "Fin" variants **not confirmed**. |
| Ballast Tank | **Not found** in any source checked. May be a community nickname for another part. Need the in-game name. |
| Domed Casing, Rounded Window | Plausible (windows and platings are Corvette part classes). IDs unknown. |
| Ceto-Class Reactor | Exists as "Ceto Reactor" **[verified]**. |
| Torpedo Launcher | Exists (named in optimizer changelog) **[verified name only]**. As a reskin it would be visual only, no weapon. |

Interior parts (Medi-Pod, Crew Berth, Nutrition Unit, etc.) only matter for a walkable sub, so they drop out of the Scout entirely.

## What needs Brad's PC

MBINCompiler + a PAK extractor on the 7.15 install. In order:

1. **Base-building table.** Extract `METADATA/REALITY/TABLES/BASEBUILDINGOBJECTSTABLE.MBIN` and convert to MXML. Filter to Corvette-group parts; for each Scout candidate record its ID, display name, and placement scene path. (Path is right for recent builds; confirm it still exists in 7.15.)
2. **Nautilon.** Find its scene (likely under `MODELS/COMMON/VEHICLES/SUBMARINE/`) and its vehicle entry in the vehicle globals/data tables. Record which components sit on the root node.
3. **One Corvette part scene** (e.g. the cockpit). List its components so we know what to strip.
4. **Prototype:** reference one Corvette part on the Nautilon, load into an offline test save, check it renders, drives and doesn't crash.

Step 1 also resolves the part-name question (Ballast Tank, Titan cockpit).

## How this fits v0.2

- v1.0: vanilla Nautilon, named "Scout" in Polo text. Leviathan/lab = static seabed base from vanilla parts. No change to scope.
- Later phase: Nautilon reskin as the first submarine item, after Gate 3's language pak exists (same additive pak can carry the scene).
- Not planned: modular or walkable submarines. Recommend we drop Explorer/Leviathan as vehicles rather than keep them as "someday" items, because they need engine changes.

## Sources

- Corvette Optimizer and build notes (TAZmd): https://sites.google.com/view/tazmd/corvette-optimizer , https://sites.google.com/view/tazmd/build-notes
- NMS Wiki, Corvette (as of 2025-10-21): https://nomanssky.fandom.com/wiki/Corvette
- PC Gamer on the 2016 LowFlight mod: https://www.pcgamer.com/no-mans-sky-mod-lets-you-fly-your-ship-close-to-the-ground-inside-caves-and-underwater
- Not readable from the cloud: Nexus pages for the Corvette Optimizer (mod 4103) and mod 3882.
