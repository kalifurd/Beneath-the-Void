# Beneath the Void — Visual Asset Specification

**Document:** `assets_spec_v.03.md`  
**Specification version:** 0.03  
**Status:** Revised after Gate 2 implementation tests; custom texture integration pending  
**Scope:** Native offline No Man's Sky expedition, supporting distribution assets, and deferred expansion artwork  
**Design references:** `Beneath_the_Void_Expedition_Design.md` and `Beneath_the_Void_v0.2_Revisions.md`; implementation companion: `docs/design/assets_implementation_notes.md` (reported by implementation team, not inspected for this revision)

## 1. Purpose and scope

Establish a single visual asset inventory for Beneath the Void so that design and implementation can proceed without overlooked assets, duplicate work, or unnecessary scope expansion.

The v1.0 expedition follows the lean v0.2 design: native objectives, vanilla construction and equipment, offline operation, and no custom reward IDs or transfers into the primary save. Custom artwork must not become a prerequisite for the proof of concept. Native texture support, dimensions, formats, and integration methods must be verified against the pinned game build before committing to production.

The inventory contains **160 proposed asset entries**: all 156 original IDs plus four native presentation slots discovered during the proof of concept. These are planning slots, not a requirement to produce 160 unique files. Shared motifs, vanilla icons, and standard interface symbols may be reused. The original 54 branding, phase and milestone entries plus four native presentation slots form the 58-entry initial/compatibility-dependent inventory; the remaining 102 are conditional or deferred. Start with a minimal in-game art test rather than producing all 58.

## 1.1 Native proof of concept — observed evidence

The six developer-supplied screenshots established native expedition presentation. The implementation team's subsequent test report supersedes the earlier screenshot-only conclusions. The report is the source for the following test results; raw logs and repository files were not independently inspected for this revision.

| Finding | Current status |
|---|---|
| Offline play | Proven in tests with Steam offline and NMS blocked by firewall |
| Save isolation | `accountdata.hg` unchanged in both tests; real save slot untouched |
| Gate 2 | Both test milestones, Answer the Signal and First Survey, completed |
| Localization | Literal `%CU` and truncated text fixed; affected fields limited to 31 characters |
| Expedition duration | 424-month timer intentional; end date set far in the future and configurable, not a defect or literal infinite duration |
| Native icon references | Season file specifies opening emblem, separate color and grey incomplete milestone shields, and mission-log icons |
| Custom art | Implementation team identifies an additive game mod as the route; same mod planned for Gate 3 Polo text. Actual custom artwork integration still requires testing |
| Mode-select banner | Not controlled by the season file; source mapping unresolved, artwork on hold |

The screenshots remain the visual reference for rounded-square opening emblem, shield badges, native overlays and mission glyphs. The Angler's Diary popup is a reference only, not proof of custom narrative-item support. Empty reward fields are not a reason to add official reward IDs. `REDUX` release naming remains open.

**Immediate zero-art improvement:** map both proof-of-concept milestones to fitting existing vanilla color/grey badge pairs and mission glyphs. Do the same for subsequent validated milestones. No extraction or redistribution of vanilla art is required. Keep the mod additive; use unique paths and never overwrite shared art.

## 2. Visual direction

**Theme:** Industrial deep-sea research meets science-fiction horror.

- Midnight blue and gunmetal foundations.
- Bioluminescent cyan and teal highlights.
- Amber for equipment, construction, and caution.
- Crimson for critical hazards and biological threats.
- Restrained weathering and metallic detailing where appropriate.
- Strong, recognizable silhouettes that remain readable at small sizes.
- Increasing darkness and isolation as the expedition progresses.
- Consistent visual language across phase emblems, milestone icons, branding, and supporting interfaces.
- Match native NMS visual roles rather than forcing every icon into one circular frame. Use compact illustrated shields for milestone badges; a rounded-square expedition emblem matching the observed initialization slot; simple monochrome silhouettes for small mission glyphs; and wide cinematic artwork for the selection tile.
- The native frame, overlay diamonds, typography and selection highlights may be applied by the game or baked into existing textures; the season explicitly references a separate grey incomplete badge; inspect the source texture and UI mapping before duplicating any of them.
- Favor bold, graphic compositions with restrained texture and a limited palette, closer to the observed native badge art than photorealistic inventory renders. Dark artwork still needs a readable silhouette on the dark purple expedition screen.

**Non-negotiable narrative rule:** Never reveal the final organism. No icon, banner, loading screen, promotional art, silhouette, or collectible should disclose its physical appearance. Represent it through distorted signals, interference, unexplained readings, or darkness.

## 3. Asset inventory

Status checkboxes indicate that an asset entry has been resolved and approved, whether through original artwork or documented reuse. IDs are proposed stable identifiers for the future manifest; they do not represent native game IDs.

### 3.1 Branding and installation — 9

**Priority:** Native opening emblem first; selection banner is on hold pending discovery of its source. Other branding follows. Installer and application assets are conditional on the final distribution method; native selection and loading artwork are conditional on integration support.

- [ ] `brand_01` — Primary project logo
- [ ] `brand_02` — Primary native expedition emblem (rounded-square presentation)
- [ ] `brand_03` — Transparent wordmark
- [ ] `brand_04` — Application icon
- [ ] `brand_05` — Installer icon
- [ ] `brand_06` — GitHub repository banner
- [ ] `brand_07` — Expedition selection artwork — HOLD: native source unresolved
- [ ] `brand_08` — Loading or promotional artwork
- [ ] `brand_09` — Expedition completion emblem

### 3.2 Expedition phase emblems — 5

**Priority:** After the first native badge test; phase completion presentation has not yet been verified. Do not assume phase emblems use a circular or shield frame; inspect their actual slots. The colors below are proposed accent colors, not mandatory native UI values.

| Status | Asset ID | Phase | Visual concept | Accent |
|---|---|---|---|---|
| [ ] | `phase_01` | I — The Signal | Transmission tower emitting a signal | `#59C5E5` |
| [ ] | `phase_02` | II — Below the Surface | Submerged research habitat | `#249DA8` |
| [ ] | `phase_03` | III — The Last Light | Lone floodlight piercing darkness | `#466DAE` |
| [ ] | `phase_04` | IV — Into the Abyss | Research facility descending into a trench | `#8064B5` |
| [ ] | `phase_05` | V — The Witness | Distorted signal emerging from darkness | `#BB454F` |

### 3.3 Milestone icons — 40

**Priority:** Test the two visible proof-of-concept objectives first. Eight planned entries per phase, aligned with the v0.2 milestone revisions. Names below describe icon subjects, not finalized player-facing milestone titles. Proposed objectives remain subject to native mission-type validation.

**Badge template:** rounded upper corners, broad top, curved/tapered sides and rounded bottom point, following the visible native starship shield. Keep the main subject within the shield safe area and leave room for framing. Transparent outside the shield if the source texture requires it; exact native mask and aspect ratio must be measured, not guessed from screenshots. Test full-color completion, compact grid, large preview and separate grey incomplete state. Each badge requires a color export and a separate grey incomplete export, with identical framing, alpha and geometry. Generate grey from the approved color master; inspect contrast at native size. Do not paint state labels or UI highlights into the art.

**First two badge concepts:** `milestone_01_01` (Answer the Signal) — coastal antenna and concentric cyan transmissions above dark water; `milestone_01_08` (First Survey) — ordinary aquatic fauna silhouette within a scanner reticle, teal shallows. These are provisional semantic mappings, not confirmed season indices; First Survey is the second visible test milestone but maps to the eighth planned Phase I subject. Preserve stable asset IDs and record the actual season milestone IDs separately.

#### Phase I — The Signal

- [ ] `milestone_01_01` — Anomalous transmission
- [ ] `milestone_01_02` — Ocean world
- [ ] `milestone_01_03` — Coastal research station
- [ ] `milestone_01_04` — Communications and power
- [ ] `milestone_01_05` — Abandoned coastal facility
- [ ] `milestone_01_06` — Recovered research logs
- [ ] `milestone_01_07` — Nautilon construction
- [ ] `milestone_01_08` — Aquatic survey

#### Phase II — Below the Surface

- [ ] `milestone_02_01` — Submerged habitat
- [ ] `milestone_02_02` — Observation dome
- [ ] `milestone_02_03` — Shallow-water fauna survey
- [ ] `milestone_02_04` — Biological samples
- [ ] `milestone_02_05` — Submerged ruins
- [ ] `milestone_02_06` — Buried technology salvage
- [ ] `milestone_02_07` — Aquatic fauna scanning
- [ ] `milestone_02_08` — First Polo research relay

#### Phase III — The Last Light

- [ ] `milestone_03_01` — Sunlight boundary
- [ ] `milestone_03_02` — Underwater equipment upgrade
- [ ] `milestone_03_03` — Signal booster
- [ ] `milestone_03_04` — Underwater floodlights
- [ ] `milestone_03_05` — Geothermal site
- [ ] `milestone_03_06` — Bioluminescent ecosystem
- [ ] `milestone_03_07` — Large aquatic creature scan
- [ ] `milestone_03_08` — Twilight research log

#### Phase IV — Into the Abyss

- [ ] `milestone_04_01` — Abyssal location
- [ ] `milestone_04_02` — Heavy-pressure facility
- [ ] `milestone_04_03` — Nautilon chamber
- [ ] `milestone_04_04` — Advanced power supply
- [ ] `milestone_04_05` — Underwater cavern
- [ ] `milestone_04_06` — Missing expedition logs
- [ ] `milestone_04_07` — Abyssal creature scan
- [ ] `milestone_04_08` — Abyssal research log

#### Phase V — The Witness

- [ ] `milestone_05_01` — Reconstructed transmission
- [ ] `milestone_05_02` — Signal triangulation
- [ ] `milestone_05_03` — Final observation site
- [ ] `milestone_05_04` — Final beacon
- [ ] `milestone_05_05` — Recovered recordings
- [ ] `milestone_05_06` — Signal source (abstract only)
- [ ] `milestone_05_07` — Discovery upload
- [ ] `milestone_05_08` — Expedition completion

### 3.4 Environmental and hazard icons — 16

**Priority:** Conditional. Reuse vanilla icons where possible. Depth and hazard labels are design concepts, not claims that custom hazard mechanics exist in v1.0.

- [ ] `environment_01` — Surface zone
- [ ] `environment_02` — Sunlight zone
- [ ] `environment_03` — Twilight zone
- [ ] `environment_04` — Midnight zone
- [ ] `environment_05` — Abyssal zone
- [ ] `environment_06` — Hadal trench
- [ ] `environment_07` — Extreme pressure
- [ ] `environment_08` — Oxygen depletion
- [ ] `environment_09` — Extreme temperatures
- [ ] `environment_10` — Limited visibility
- [ ] `environment_11` — Biological threat
- [ ] `environment_12` — Unknown signal
- [ ] `environment_13` — Geothermal vent
- [ ] `environment_14` — Underwater cavern
- [ ] `environment_15` — Underwater ruins
- [ ] `environment_16` — Safe habitat

### 3.5 Construction icons — 24

**Priority:** Deferred to future expansion. Use vanilla construction assets in v1.0.

- [ ] `construction_01` — Habitation module
- [ ] `construction_02` — Reinforced corridor
- [ ] `construction_03` — Glass corridor
- [ ] `construction_04` — Observation window
- [ ] `construction_05` — Observation dome
- [ ] `construction_06` — Pressure airlock
- [ ] `construction_07` — Vertical access shaft
- [ ] `construction_08` — Research laboratory
- [ ] `construction_09` — Containment chamber
- [ ] `construction_10` — Submarine dock
- [ ] `construction_11` — Landing platform
- [ ] `construction_12` — Aquatic biodome
- [ ] `construction_13` — Aquatic grow bed
- [ ] `construction_14` — Structural foundation
- [ ] `construction_15` — Structural supports
- [ ] `construction_16` — Exterior floodlights
- [ ] `construction_17` — Interior lighting
- [ ] `construction_18` — LED grow lights
- [ ] `construction_19` — Emergency lighting
- [ ] `construction_20` — Decorative panels
- [ ] `construction_21` — Reinforced walls
- [ ] `construction_22` — Floor panels
- [ ] `construction_23` — Ceiling panels
- [ ] `construction_24` — Stairs and ladders

### 3.6 Industrial and research equipment icons — 24

**Priority:** Deferred to future expansion. Reuse existing equipment and avoid introducing new mechanics in the core release.

- [ ] `equipment_01` — Underwater mineral extractor
- [ ] `equipment_02` — Oxygen extractor
- [ ] `equipment_03` — Water resource extractor
- [ ] `equipment_04` — Mineral refiner
- [ ] `equipment_05` — Nutrient processor
- [ ] `equipment_06` — Geothermal generator
- [ ] `equipment_07` — Tidal generator
- [ ] `equipment_08` — Battery bank
- [ ] `equipment_09` — Storage container
- [ ] `equipment_10` — Research terminal
- [ ] `equipment_11` — Communications terminal
- [ ] `equipment_12` — Sonar array
- [ ] `equipment_13` — Hydrophone
- [ ] `equipment_14` — Standard camera
- [ ] `equipment_15` — Low-light camera
- [ ] `equipment_16` — Deepwater camera
- [ ] `equipment_17` — Camera control terminal
- [ ] `equipment_18` — Specimen tank
- [ ] `equipment_19` — Sample container
- [ ] `equipment_20` — Biological scanner
- [ ] `equipment_21` — Automated bait dispenser
- [ ] `equipment_22` — Fauna feeder
- [ ] `equipment_23` — Environmental monitor
- [ ] `equipment_24` — Submarine terminal

### 3.7 Discoveries and collectible icons — 18

**Priority:** Deferred to future expansion. These entries do not authorize custom collectible items, official rewards, or account-wide unlocks. Unknown-organism artwork must remain abstract.

- [ ] `discovery_01` — Biological tissue
- [ ] `discovery_02` — Unknown genetic material
- [ ] `discovery_03` — Aquatic plant sample
- [ ] `discovery_04` — Bioluminescent sample
- [ ] `discovery_05` — Aquatic egg
- [ ] `discovery_06` — Aquatic fossil
- [ ] `discovery_07` — Ancient artifact
- [ ] `discovery_08` — Recovered recording
- [ ] `discovery_09` — Corrupted recording
- [ ] `discovery_10` — Research data
- [ ] `discovery_11` — Engineering schematic
- [ ] `discovery_12` — Recovered black box
- [ ] `discovery_13` — Unknown mineral
- [ ] `discovery_14` — Geothermal sample
- [ ] `discovery_15` — Classified organism
- [ ] `discovery_16` — Unclassified organism (abstract only)
- [ ] `discovery_17` — Megafauna discovery
- [ ] `discovery_18` — Leviathan discovery

### 3.8 Interface and utility icons — 20

**Priority:** Conditional on the final distribution interface. Prefer standard system icons or a suitable licensed icon library over custom artwork for generic operations. The presence of an icon does not imply that a launcher, updater, or graphical save manager is required.

- [ ] `utility_01` — Install
- [ ] `utility_02` — Uninstall
- [ ] `utility_03` — Backup save
- [ ] `utility_04` — Restore save
- [ ] `utility_05` — Verify installation
- [ ] `utility_06` — Launch expedition
- [ ] `utility_07` — Continue expedition
- [ ] `utility_08` — Settings
- [ ] `utility_09` — Information
- [ ] `utility_10` — Warning
- [ ] `utility_11` — Error
- [ ] `utility_12` — Success
- [ ] `utility_13` — Locked
- [ ] `utility_14` — Unlocked
- [ ] `utility_15` — Completed
- [ ] `utility_16` — In progress
- [ ] `utility_17` — Download
- [ ] `utility_18` — Update
- [ ] `utility_19` — Offline mode
- [ ] `utility_20` — Exit

### 3.9 Native presentation and narrative slots — 4 new entries

These entries supplement, rather than replace, the original 156 slots. They record distinct native UI roles observed in the screenshots. Their artwork and integration are conditional on native mapping support; reuse where possible.

- [ ] `native_01` — Primary expedition mission-log glyph: simple white signal/sonar ring silhouette, replacing the generic primary mission icon only if an expedition-local reference exists.
- [ ] `native_02` — Active milestone mission-log glyph family: begin with an aquatic scanner/fish symbol for First Survey and a transmission symbol for Answer the Signal if applicable. One planning slot for a reusable glyph family, not a commitment to 40 extra files. Expand only after mapping is verified.
- [ ] `native_03` — Research log / recovered recording inventory and popup icon: pressure-rated data capsule or recovered recorder with subtle cyan illumination. The observed Angler's Diary bottle is a reference only. Reuse `discovery_08` artwork if suitable; do not add a custom item or change Aquarius's bottle globally just for this icon.
- [ ] `native_04` — Expedition phase-completion presentation mapping: determine whether the phase badge, completion cinematic and reward presentation share an existing `phase_01`–`phase_05` or `brand_09` asset. Reuse if possible; a separate art file is not presumed.

The expedition selection tile and initialization emblem are existing slots `brand_07` and `brand_02`; no duplicate IDs are needed. Native UI decorations and state effects are not new asset requirements unless source inspection demonstrates otherwise.

## 4. Inventory summary

| Category | Entries | Production scope |
|---|---:|---|
| Branding and installation | 9 | Initial design / conditional |
| Expedition phases | 5 | Initial design / compatibility-dependent |
| Milestones | 40 | Initial design / compatibility-dependent |
| Environments and hazards | 16 | Conditional |
| Construction | 24 | Deferred |
| Industrial and research equipment | 24 | Deferred |
| Discoveries and collectibles | 18 | Deferred |
| Interface and utilities | 20 | Conditional |
| Native presentation and narrative | 4 | Compatibility-dependent; reuse preferred |
| **Total** | **160** | |

Initial / compatibility-dependent inventory: **58** entries (including the banner on hold). Conditional additional inventory: **36** entries. Deferred inventory: **66** entries. The 160 stable IDs are unchanged. If all 40 milestone badges receive original artwork, they require 40 color and 40 grey exports (80 badge textures), not 80 distinct design IDs. The opening emblem and mission glyphs are additional textures as needed. Vanilla reuse reduces original-art output.

## 5. Asset production standards

| Property | Proposed standard |
|---|---|
| Raster master icon dimensions | 1024 × 1024 px working canvas where appropriate; preserve native shape and aspect ratio on export |
| Editable source | SVG where practical; preserve original raster masters otherwise |
| General-purpose export | Transparent PNG |
| Preview dimensions | 32, 64, 128, 256 px |
| Native game texture export | DDS only if supported/required; verify exact dimensions, compression, alpha and mipmap requirements against the pinned build |
| Primary palette | Midnight blue, gunmetal, cyan, teal |
| Hazard palette | Amber and crimson |
| Lighting | Restrained bioluminescent accents |
| Text inside icons | None; wordmarks and banners are exceptions |
| Backgrounds | Transparent wherever practical; native texture requirements may differ |
| Non-square artwork | Native aspect ratio or destination-specific dimensions; confirm before production |

Use consistent padding, stroke weight, contrast, and icon framing. Do not rely on color alone to distinguish status or hazard meanings. Test recognition at small sizes and against both light and dark backgrounds where applicable. Do not bake localized milestone titles into icon textures.

### 5.1 Native presentation targets and composition

| Surface | Working composition | Export requirement |
|---|---|---|
| Initialization emblem | Rounded-square badge; descending signal through a dark ocean, restrained cyan glow; no creature | Determine native frame ownership, size, alpha and texture reference |
| Selection tile | Wide cinematic underwater scene, abandoned habitat and a narrow cone of light; readable behind native title, subtitle and timer | HOLD: season file does not set this tile; locate source before any production |
| Milestone badges | Native-style illustrated shield; distinct subject per milestone | Separate color and grey textures; inspect native canvas, padding, alpha and compression |
| Phase completion | Phase motif from §3.2; shape follows verified destination | Not established by screenshots; inspect phase completion references |
| Mission log glyphs | Single-color, bold silhouette with transparent surroundings | Verify whether UI tints glyphs and whether references are shared |
| Research record | Compact illustrated object; data capsule or recorder | Conditional on actual narrative delivery and item mapping; inspect vanilla icon format |

For every native texture record the original reference, owning game data field, verified dimensions, compression, alpha mode, mipmap policy, frame/mask ownership, and whether its path is shared with vanilla content. The screenshot dimensions and proportions are presentation evidence only, not native file specifications. Use fresh expedition-local texture paths and references via the additive Gate 3 mod; do not overwrite shared Aquarius or other vanilla assets. If isolation is unavailable, retain the vanilla art and document the limitation.

## 6. Proposed repository layout

The following extends the existing lean expedition repository without requiring additional runtime services. Create subdirectories only when needed.

```text
beneath-the-void/
├── assets/
│   ├── manifest.json
│   ├── source/
│   │   ├── branding/
│   │   ├── phases/
│   │   ├── milestones/
│   │   ├── environments/
│   │   ├── construction/
│   │   ├── equipment/
│   │   ├── discoveries/
│   │   ├── utilities/
│   │   └── native-ui/
│   ├── exports/
│   │   ├── png/
│   │   └── dds/          # only after native texture validation
│   ├── previews/
│   └── references/     # local reference screenshots; do not redistribute without permission
└── docs/
    └── assets_spec_v.03.md
```

Use lowercase stable asset IDs as filenames, e.g. `phase_01.svg`, `phase_01.png`, and `milestone_01_01.svg`. Export badge variants as `milestone_01_01_color.png` and `milestone_01_01_grey.png`, with corresponding native-format exports once verified. Native packaging paths and filenames may differ; record mappings rather than renaming source assets or replacing global game textures unnecessarily.

## 7. Asset manifest

Maintain `assets/manifest.json` as the single machine-readable source of asset status and implementation mappings. The manifest is proposed, not included as a separate deliverable with this specification.

Minimum fields: asset ID, filename or source path, category, version, purpose, priority, status, and provenance. Record exports, native mappings, and reuse decisions when applicable.

Illustrative entry (not an existing asset):

```json
{
  "id": "phase_01",
  "filename": "phase_01.svg",
  "source": "source/phases/phase_01.svg",
  "category": "phases",
  "version": "0.03",
  "purpose": "Phase I — The Signal emblem",
  "priority": "initial",
  "status": "planned",
  "provenance": null,
  "exports": [],
  "native_mapping": null,
  "season_milestone_id": null,
  "native_surfaces": [],
  "native_texture_spec": null,
  "state_rendering": null,
  "badge_variants": null,
  "mission_log_icon": null,
  "isolation_verified": false,
  "test_evidence": [],
  "reuse_of": null
}
```

For milestone entries, `badge_variants` must record separate `color` and `grey` references, exports and reuse decisions; `mission_log_icon` records the corresponding glyph reference. Use `null` only for roles that do not apply or are not yet resolved. The actual game field names must be taken from the implementation notes/season file, not invented from these manifest keys.

Suggested statuses: `planned`, `in_progress`, `review`, `approved`, `integrated`, `reuse`, `deferred`, `blocked`, `not_applicable`. Use `reuse` with a documented reference rather than duplicating identical assets. A checkbox in this document may be marked complete after approval, accepted reuse, or a documented not-applicable decision. Track actual game integration separately.

Record the origin and license or usage permissions of third-party assets and icon libraries. Do not distribute extracted proprietary game assets without appropriate permission; prefer references to installed vanilla assets when technically possible.

## 8. Production order and release gates

1. Record the reported Gate 1–2 test results and retain backup/profile safeguards. No need to repeat passed tests solely for artwork planning; rerun regression tests when the mod changes.
2. **Batch A — zero original art:** replace the pink placeholder shields and generic mission icons with suitable existing native color/grey pairs and glyphs. Verify both test milestones in the native UI. Extend this approach to remaining validated objectives.
3. **Gate 3 integration:** use the same additive game mod planned for Polo text to test new unique texture paths. Inspect exact native dimensions, formats, alpha, mipmaps, frame ownership and season fields. Never overwrite official textures.
4. **Batch B — first original artwork:** `brand_02` opening emblem plus `milestone_01_01` Answer the Signal and `milestone_01_08` First Survey, each with color and grey variants: five core texture outputs total. Test one badge pair before expanding; mission glyphs can remain vanilla initially. The planned IDs are not native season indices.
5. Capture initialization, milestone completion cinematic, large preview, compact grid in both states and mission log. Check isolation from official expeditions. Verify custom glyphs only as needed; phase-completion mapping and optional research-record support remain open.
6. **Banner hold:** `brand_07` stays in inventory but is not part of Batch B. Locate the mode-select source and confirm an isolated mapping before commissioning artwork.
7. Lock the template after successful native testing; expand milestone and phase art only for validated objectives. Keep future construction, equipment and collectible assets deferred. No new item mechanics or external UI are implied.
8. Run offline, installation/removal and vanilla-restoration regression tests on disposable data; confirm real saves and `accountdata.hg` remain unchanged, including reward records (Gate 5). Check Gate 3 narrative delivery independently.

If additive custom icons are not successfully integrated, ship the lean expedition with better-fitting vanilla references. Do not create an external interface solely to support custom art.

## 9. Acceptance checklist

- [ ] All 160 inventory entries have stable IDs and a recorded disposition before their applicable release or expansion is finalized.
- [ ] Required release assets are approved or have documented vanilla/standard-icon alternatives.
- [ ] Phase and milestone mappings match the final validated expedition objectives; planned asset IDs are not mistaken for actual native milestone indices.
- [ ] Selection banner is explicitly held until its source is verified; if integrated later, check title/subtitle/timer overlays.
- [ ] Initialization emblem fits its native rounded-square presentation.
- [ ] Shield artwork is legible in the cinematic, large preview, small grid and separate grey incomplete state; both textures use matching geometry.
- [ ] Mission glyphs are readable at native log size; research-record icon is only integrated if the actual item or message supports it.
- [ ] Native frame, highlight and completion state treatment are verified; no duplicate borders or baked UI overlays.
- [ ] Before/after screenshots and actual texture mappings are recorded; unrelated vanilla expeditions retain their original artwork.
- [ ] Regression-check the reported localization fixes: affected fields are at most 31 characters; no literal `%CU`; blank rewards are not filled with official reward IDs.
- [ ] Icon silhouettes remain legible at small sizes.
- [ ] Transparent exports have clean edges and no unintended background or clipping.
- [ ] Native exports match verified format and packaging requirements.
- [ ] Branding is consistent across shipped surfaces.
- [ ] No visual asset reveals the final organism.
- [ ] Source files, approved exports, and provenance are recorded in the manifest.
- [ ] No unauthorized official reward IDs, primary-save transfers, or permanent global game changes are introduced by asset integration.
- [ ] Installation, offline play, removal, and vanilla restoration regression tests pass on a disposable profile after adding custom textures.
- [ ] Deferred assets are not treated as core-release blockers.

## 10. Revision history

| Version | Change |
|---|---|
| 0.01 | Initial visual asset specification: 156 inventory entries, revised milestone alignment, phase concepts, production standards, proposed manifest and integration gates. |
| 0.02 | Native screenshot review: rounded-square emblem, shield badges, selection banner, log glyphs and narrative icon mapping; four new slots (160 total), first-pass art pack, verified-vs-pending evidence and isolation tests. |
| 0.03 | Implementation findings: offline and two milestone tests passed, save isolation reported, 31-character text constraint, intentional far-future expiry, explicit color/grey badge pairs and mission glyph references, additive Gate 3 mod approach, vanilla reuse first, mode-select banner held. All 160 IDs preserved. |

**Open decisions:** Actual custom texture integration and isolation regression, exact texture format/dimensions and frame ownership, mode-select banner source, phase completion mapping, final milestone IDs/order, Polo narrative delivery and research item support, distribution interface and release naming. No new artwork has been created in this revision. Implementation test results are attributed to the team's report; no independent repository or test-log verification was performed.
