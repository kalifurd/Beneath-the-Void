# Beneath the Void — Visual Asset Specification

**Document:** `assets_spec_v.01.md`  
**Specification version:** 0.01  
**Status:** Draft / proposed asset inventory  
**Scope:** Native offline No Man's Sky expedition, supporting distribution assets, and deferred expansion artwork  
**Design references:** `Beneath_the_Void_Expedition_Design.md` and `Beneath_the_Void_v0.2_Revisions.md`

## 1. Purpose and scope

Establish a single visual asset inventory for Beneath the Void so that design and implementation can proceed without overlooked assets, duplicate work, or unnecessary scope expansion.

The v1.0 expedition follows the lean v0.2 design: native objectives, vanilla construction and equipment, offline operation, and no custom reward IDs or transfers into the primary save. Custom artwork must not become a prerequisite for the proof of concept. Native texture support, dimensions, formats, and integration methods must be verified against the pinned game build before committing to production.

The inventory contains **156 proposed asset entries**. These are planning slots, not a requirement to produce 156 unique files. Shared motifs, vanilla icons, and standard interface symbols may be reused. The initial branding, phase, and milestone inventory contains 54 entries; the remaining 102 are conditional or deferred.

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

**Non-negotiable narrative rule:** Never reveal the final organism. No icon, banner, loading screen, promotional art, silhouette, or collectible should disclose its physical appearance. Represent it through distorted signals, interference, unexplained readings, or darkness.

## 3. Asset inventory

Status checkboxes indicate that an asset entry has been resolved and approved, whether through original artwork or documented reuse. IDs are proposed stable identifiers for the future manifest; they do not represent native game IDs.

### 3.1 Branding and installation — 9

**Priority:** Initial design batch. Installer and application assets are conditional on the final distribution method; native selection and loading artwork are conditional on integration support.

- [ ] `brand_01` — Primary project logo
- [ ] `brand_02` — Circular expedition emblem
- [ ] `brand_03` — Transparent wordmark
- [ ] `brand_04` — Application icon
- [ ] `brand_05` — Installer icon
- [ ] `brand_06` — GitHub repository banner
- [ ] `brand_07` — Expedition selection artwork
- [ ] `brand_08` — Loading or promotional artwork
- [ ] `brand_09` — Expedition completion emblem

### 3.2 Expedition phase emblems — 5

**Priority:** Initial design batch, subject to native texture support. The colors below are proposed accent colors, not mandatory native UI values.

| Status | Asset ID | Phase | Visual concept | Accent |
|---|---|---|---|---|
| [ ] | `phase_01` | I — The Signal | Transmission tower emitting a signal | `#59C5E5` |
| [ ] | `phase_02` | II — Below the Surface | Submerged research habitat | `#249DA8` |
| [ ] | `phase_03` | III — The Last Light | Lone floodlight piercing darkness | `#466DAE` |
| [ ] | `phase_04` | IV — Into the Abyss | Research facility descending into a trench | `#8064B5` |
| [ ] | `phase_05` | V — The Witness | Distorted signal emerging from darkness | `#BB454F` |

### 3.3 Milestone icons — 40

**Priority:** Initial design batch, after the native milestone proof of concept. Eight entries per phase, aligned with the v0.2 milestone revisions. Names below describe icon subjects, not finalized player-facing milestone titles. Proposed objectives remain subject to native mission-type validation.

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
| **Total** | **156** | |

Initial design inventory: **54** entries. Conditional additional inventory: **36** entries. Deferred inventory: **66** entries.

## 5. Asset production standards

| Property | Proposed standard |
|---|---|
| Raster master icon dimensions | 1024 × 1024 px |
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
│   │   └── utilities/
│   ├── exports/
│   │   ├── png/
│   │   └── dds/          # only after native texture validation
│   └── previews/
└── docs/
    └── assets_spec_v.01.md
```

Use lowercase stable asset IDs as filenames, e.g. `phase_01.svg`, `phase_01.png`, and `milestone_01_01.png`. Native packaging paths and filenames may differ; record mappings rather than renaming source assets or replacing global game textures unnecessarily.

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
  "version": "0.01",
  "purpose": "Phase I — The Signal emblem",
  "priority": "initial",
  "status": "planned",
  "provenance": null,
  "exports": [],
  "native_mapping": null,
  "reuse_of": null
}
```

Suggested statuses: `planned`, `in_progress`, `review`, `approved`, `integrated`, `reuse`, `deferred`, `not_applicable`. Use `reuse` with a documented reference rather than duplicating identical assets. A checkbox in this document may be marked complete after approval, accepted reuse, or a documented not-applicable decision. Track actual game integration separately.

Record the origin and license or usage permissions of third-party assets and icon libraries. Do not distribute extracted proprietary game assets without appropriate permission; prefer references to installed vanilla assets when technically possible.

## 8. Production order and release gates

1. Confirm the native offline season loads and one revised milestone works (existing Gates 0–2).
2. Inspect native expedition icon references and test a single custom texture on a disposable profile. Determine whether custom phase, milestone, and selection art are supported without permanent global changes.
3. Establish the primary logo, expedition emblem, and icon style. Produce and review a small sample: one phase emblem, one milestone icon, and a hazard icon as a style test.
4. Complete the five phase emblems and applicable milestone icons only after milestone types and texture integration are validated. Reuse approved art and vanilla references where sensible.
5. Finalize only the branding and interface assets necessary for the actual distribution method. Use an installer/application icon only if those components ship.
6. Keep custom construction, equipment, and collectible art deferred until their underlying features are approved for a later release.
7. Validate the packaged expedition, remove it from the test environment, and confirm the primary save, vanilla game behavior, and `accountdata` reward records remain unchanged (existing Gate 5).

If native custom icons are unsupported, ship the lean expedition with existing vanilla icons and retain original branding for external distribution. Do not build a custom UI framework or an external research terminal just to accommodate artwork.

## 9. Acceptance checklist

- [ ] All 156 inventory entries have stable IDs and a recorded disposition before their applicable release or expansion is finalized.
- [ ] Required release assets are approved or have documented vanilla/standard-icon alternatives.
- [ ] Phase and milestone mappings match the final validated expedition objectives.
- [ ] Icon silhouettes remain legible at small sizes.
- [ ] Transparent exports have clean edges and no unintended background or clipping.
- [ ] Native exports match verified format and packaging requirements.
- [ ] Branding is consistent across shipped surfaces.
- [ ] No visual asset reveals the final organism.
- [ ] Source files, approved exports, and provenance are recorded in the manifest.
- [ ] No unauthorized official reward IDs, primary-save transfers, or permanent global game changes are introduced by asset integration.
- [ ] Installation, offline play, removal, and vanilla restoration tests pass on a disposable profile.
- [ ] Deferred assets are not treated as core-release blockers.

## 10. Revision history

| Version | Change |
|---|---|
| 0.01 | Initial visual asset specification: 156 inventory entries, revised milestone alignment, phase concepts, production standards, proposed manifest and integration gates. |

**Open decisions:** Native texture support, exact game texture formats, banner dimensions, final distribution interface, and which inventory entries can reuse existing icons. All remain subject to testing and approval; no artwork or implementation is claimed complete by this specification.
