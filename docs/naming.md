# URDF filename structure

[中文](naming.zh-CN.md)

Naming and hardware revision rules for the URDF, collision and initial configuration files in this package.

## Contents

- [1. Purpose and scope](#1-purpose-and-scope)
- [2. Naming structure](#2-naming-structure)
- [3. Models, revisions, and batches](#3-models-revisions-and-batches)
- [4. Additions, modifications, and deletions](#4-additions-modifications-and-deletions)
- [5. Prohibited names](#5-prohibited-names)
- [6. Companion files and release checks](#6-companion-files-and-release-checks)
- [Appendix: extension fields](#appendix-extension-fields)

## 1. Purpose and scope

Filenames use labeled fields to identify the complete hardware configuration of a model. Each supported assembly combination has its own URDF file. Engineering changes are recorded per release in [CHANGELOG.md](../CHANGELOG.md).

Principles:

- Engineering identifiers stay stable when marketing names change.
- Product models, hardware revisions, shipment batches and software changes are managed separately.
- Each hardware change is recorded once, in the revision of the module that owns it.
- Only combinations that are validated and released get files; fields are not combined exhaustively.
- A new revision never overwrites an existing hardware identity.

## 2. Naming structure

Model files use three fields: series, `pf` and `ee`.

```text
<series>__pf-<platform_model>_r<NN>__ee-<end_effector_model>_r<NN>[_collision].urdf
```

Square brackets mark the optional suffix; they are not part of the filename. With no end effector, the `ee` value is `none` without a revision.

Shipped configurations:

| Filename body | Platform | End effector |
|---|---|---|
| `lookie__pf-lookie_neo_r01__ee-agx_gripper_r01` | Neo r01 | Agx gripper r01 |
| `lookie__pf-lookie_neo_r01__ee-revo2std_r01` | Neo r01 | Revo2 Standard hand r01 |
| `lookie__pf-lookie_trio_r01__ee-agx_gripper_r01` | Trio r01 | Agx gripper r01 |
| `lookie__pf-lookie_trio_r01__ee-revo2std_r01` | Trio r01 | Revo2 Standard hand r01 |

Each filename identifies specific, officially validated hardware and never tracks the latest revision. A combination is supported only when it is released as a whole; support for each part on its own does not make the combination supported.

### 2.1 Fields

| Field | Meaning | Registered values |
|---|---|---|
| Series | Product series; not a platform model | `lookie` |
| `pf` (Platform) | Complete robot platform | `lookie_neo` (lower spec), `lookie_trio` |
| `ee` (End Effector) | End effector model | `agx_gripper`, `revo2std`, or `none` |
| `_collision` | Collision-display variant, always last | — |

Field labels are fixed abbreviations; the full English names only explain them. A regular URDF without `_collision` may still contain collision geometry. These rules do not require renaming ROS packages, meshes, links or joints.

Each end effector specification has its own model: Standard and Pro are `revo2std` and `revo2pro`, and tactile variants are `revo2std_tactile` and `revo2pro_tactile`.

### 2.2 Syntax

- Separate fields with a double underscore `__`, and a field label from its value with a single hyphen `-`.
- Identifiers use only lowercase ASCII letters, digits and single underscores. Values contain no double underscores or hyphens.
- Module identities use `<model>_r<number>`, for example `agx_gripper_r02`.
- A revision number is a positive integer with at least two digits: `r01`, `r02`, then `r100` at three digits. `r00` is not used.
- Write `ee-none` when no end effector is present, not `ee-none_r01`.
- Each field appears once. A filename, including its extension, stays within 255 bytes and the limits of the target filesystem and toolchain.

Format examples (not validated assemblies):

```text
lookie__pf-lookie_neo_r01__ee-agx_gripper_r02.urdf
lookie__pf-lookie_neo_r02__ee-agx_gripper_r01.urdf
lookie__pf-lookie_neo_r01__ee-none.urdf
```

The first updates only the gripper revision, the second only the platform revision, and the third has no end effector. A different gripper model uses its own model name starting at `r01`, not the next `agx_gripper` revision.

### 2.3 Parts without their own field

Arms, flanges, adapters and camera stands have no field. Each belongs to exactly one module revision:

- The `pf` revision owns the arms, the arm output flanges and the camera stands.
- The `ee` revision owns the end effector mounting flange or base, and the adapter between the arm flange and the end effector.
- An adapter that differs by platform for the same end effector, or that is selected on its own, gets its own `ea` field instead.

One filename body never stands for two different hardware configurations. When such a part changes in a way the model must represent, update the revision of the module that owns it, or give the part its own field as described in the [appendix](#appendix-extension-fields).

## 3. Models, revisions, and batches

- A model defines what a module is. Standard, Pro, or different opening-range specifications sold at the same time use different models, not successive revisions.
- A revision defines the hardware structure of one model. A hardware change that needs a different model representation gets a new revision, even under the same commercial name.
- A batch traces shipments and does not define structure. A revision can change without a batch change, and the reverse.
- Git commits record software and model-file changes. They do not replace hardware revisions and do not appear in filenames.

The `pf` revision covers the platform with its arms, arm flanges and camera stands. The `ee` revision covers the end effector with its mounting flange and adapter. Omitting a field from the filename never means omitting a revision: a change to an unlisted part updates the revision that owns it.

Revision numbers are not semantic versions such as `1.2.3`. Mechanical compatibility depends on hole patterns, loads, orientation and adapters, and cannot be inferred from revision order.

## 4. Additions, modifications, and deletions

### 4.1 Additions

- A new product or specification sold alongside existing ones: register a new model starting at `r01`.
- A hardware change within one model: assign the next revision, record the differences and assembly compatibility in CHANGELOG.md, and keep the old definition.
- A new assembly combination: add its URDF, collision variant and initial configuration. Existing names keep their meaning, and unchanged modules keep their revisions.
- A new field: follow the [appendix](#appendix-extension-fields). Document the field meaning, whether it is required, what its absence means and its position, and update parsing code as needed.
- Revisions increment per model; different modules can be at different revisions, such as `r01` and `r03`.

### 4.2 Modifications

- Real hardware changes that the model must represent (nominal geometry, hole patterns, thickness, mounting transforms, joint structure, motion range, collision geometry or inertial parameters): update the owning module's revision and provide models for the affected combinations.
- Corrections to URDF errors, model accuracy or file organization with unchanged hardware: record them in Git without a revision change. If links, joints or interfaces that downstream code uses change, assess the software impact separately.
- Changes to production batches, supplier records or commercial names only: keep revisions and filenames.
- Changes to assembly members or combination mappings: update the assembly or combination revision, so one identity never resolves to two structures.
- Identifier corrections: record an explicit mapping from each old name to its new name in CHANGELOG.md.
- Changes to naming semantics, the meaning of an absent field, or field order: publish a new rule version with migration steps instead of reinterpreting existing files.

### 4.3 Deletions and retirement

- Discontinued hardware: mark it retired and keep its model and revision definitions and its CHANGELOG.md entries. Numbers are never reused.
- Removing an adapter or stand from an assembly: update the owning revision, record the change in CHANGELOG.md, and add a new file instead of overwriting the original.
- Merging several components into one module: assign the module a new model or revision and record its members and connections.
- Ending support for a combination: record its retirement in CHANGELOG.md and remove its files. `display.launch.py` then rejects the name instead of substituting another model.
- Removing a file requires a CHANGELOG.md entry that names its replacement and affected users.
- Fields are never removed from a name to rely on a default that can change.

## 5. Prohibited names

| Problem | Wrong | Use |
|---|---|---|
| Full label instead of abbreviation | `__platform-lookie_neo_r01` | `__pf-lookie_neo_r01` |
| Tier instead of model | `__pf-high_r01`, `__pf-low_r01` | `__pf-lookie_trio_r01`, `__pf-lookie_neo_r01` |
| Missing revision | `__ee-agx_gripper` | `__ee-agx_gripper_r01` |
| Dynamic or subjective version | `__ee-agx_gripper_new`, `_latest`, `final_v2.urdf` | A registered revision |
| Batch or date as revision | `__ee-agx_gripper_20261020` | A revision; batches go in CHANGELOG.md |
| Software version or invalid revision | `_v1.2.3`, `_r00`, `_r1` | `_r01` |
| Unclear end effector model | `__ee-revo2_hand_r01`, `__ee-revo2_tactile_r01` | `revo2std`, `revo2pro`, `revo2std_tactile` |
| Absence written as a revision or a missing field | `__ee-none_r01`, no `ee` field | `__ee-none` |
| Repeated or reordered field | `__ee-agx_gripper_r01__pf-lookie_neo_r01` | Each field once, in order |
| Suffix not last | `..._collision__ee-agx_gripper_r01.urdf` | `..._r01_collision.urdf` |
| Nonconforming characters | `Lookie__pf-Neo_r01`, `__ee-agx-gripper-r01` | Lowercase ASCII, `_` before the revision |
| Name over the length limit | Exhaustive fields | Registered short models or combination IDs |

Do not map the name `revo2_hand` to `revo2std` without verifying the hardware.

## 6. Companion files and release checks

Each configuration body has three files:

```text
urdf/<configuration_body>.urdf
urdf/<configuration_body>_collision.urdf
config/<configuration_body>_initial.yaml
```

The regular and collision variants share one initial configuration because their joint definitions are identical. If the joints ever differ, register a separate mapping instead of sharing the file.

`display.launch.py` accepts the stem of every `urdf/*.urdf` file installed with the package as `model`, maps `<body>_collision` and any other `_`-suffixed variant to `<body>_initial.yaml`, and rejects any other name instead of falling back to a default model. To add a configuration, add all three files, rebuild the package, and update the README model table. Release notes are in [CHANGELOG.md](../CHANGELOG.md).

Before releasing a configuration, check that:

- Field format, order, uniqueness, revision format and filename length follow section 2.
- Each model and revision is registered, and the combination is validated and released.
- Arms, flanges, adapters and stands without their own field follow the ownership rules in section 2.3, and hardware changes to them updated the owning revision.
- The assembled device matches the selected URDF, with no part replaced by a newer revision.
- No part is registered under two identities.
- Model geometry, mounting transforms, joint ranges and required parameters match the target hardware.
- The initial configuration matches the joint definitions, and the regular and collision variants map to it.

## Appendix: extension fields

The shipped files use only `pf` and `ee`. This appendix applies when a part needs its own field.

### A.1 Extension fields

| Field | Meaning |
|---|---|
| `arm` (Arm) | Arm model or arm combination model, without left or right |
| `af` (Arm Flange) | Separately managed arm output flange |
| `ef` (End Effector Flange) | Separately managed end effector mounting flange |
| `ec` (End Effector Coupler) | Common coupler that provides both the arm-side and end-effector-side interfaces (case `AE \| T` in A.2) |
| `ea` (End Effector Adapter) | Adapter or adapter assembly between the arm and end effector modules; `ea-none` if absent |
| `cs` (Camera Stand) | Camera stand, not the camera or its sensor configuration; `cs-none` if absent |

The full field order is:

```text
<series>__pf-…__arm-…__af-…__ee-…__ef-…__ec-…__ea-…__cs-…[_collision].urdf
```

`ec` follows the two module-side flanges and precedes `ea`, because it carries both interfaces and `ea` is the matching part fitted to it.

- Add only the fields needed to tell real configurations apart, and keep this relative order. For example, a second camera stand gives `lookie__pf-lookie_neo_r01__ee-agx_gripper_r01__cs-cs02_r01.urdf`.
- Document each new field, its values, and the point at which the part moves from its owning module to the new field. An explicit baseline file with the new field may map to the existing three-field file.
- Adding a field never changes what an existing file describes, and unchanged modules keep their revisions.
- Arms use one `arm` field. Labels such as `left_arm`, `arm_left` or `nero_left_r01` are prohibited. Identical arms share one model, such as `arm-nero_r01`; mixed arms use a combination model, such as `arm-ap01_r01`, whose members per mounting position are recorded in CHANGELOG.md when the model is registered. The same applies to asymmetric end effectors or flanges. URDF links, joints and meshes may still carry left and right.
- Use only the abbreviations above; `__arm_flange-`, `__ee_adapter-`, `__adapter-`, `__camstand-` and `__cam-` are prohibited.

### A.2 Flange and adapter responsibilities

```text
Arm body -> af -> ea (may be absent) -> ef -> End effector body
```

The chain shows logical connections, not three required parts. `af` covers arm-side hole patterns, locating features and mounting surfaces. `ef` covers the same on the end effector side. `ea` is a separate part between the two modules that converts hole patterns, distance, orientation or offset.

- A flange that the `arm` or `ee` revision already determines gets no field; its changes update that revision. A flange selected or replaced on its own gets its own field. Being removable with screws does not decide this.
- An absent `af` or `ef` means the owning module determines the interface, not that there is no interface. `ea-none` means there is no separate adapter.
- Ownership follows function, not the commercial name: a "gripper flange" that is really an adapter plate belongs to `ea`.
- Each part is registered once, never in `af`, `ef` and `ea` at the same time.

A is the arm output interface, T the matching between interfaces, and E the end effector mounting interface. A vertical bar separates parts.

| Case | Parts | Fields |
|---|---|---|
| `A \| T \| E` | Output flange, adapter, mounting flange | `af`, `ea`, `ef` as needed |
| `AT \| E` | Arm flange already fits the end effector | `arm` or `af`; `ea-none` |
| `A \| TE` | End effector base already fits the arm | `ee` or `ef`; `ea-none` |
| `AE \| T` | One part provides both interfaces, plus a matching part | Common part once (`ec` if needed); matching part `ea` |
| `ATE` | One connecting part does everything | Its owning module, or `ea` if it belongs to neither |
| `A \| E` | Interfaces fit directly | `ea-none` |

When the arm and end effector form one module that cannot be selected separately, that module's model and revision determine its internal structure. Several parts managed as one assembly get one identity, with members recorded in CHANGELOG.md; parts that remain selectable get their own fields.

### A.3 Change records

[CHANGELOG.md](../CHANGELOG.md) records every added, changed or retired configuration, revision or field, under `Unreleased` until the release and then under the release version, in the Added, Changed or Removed subsection. Each entry states:

- The module revision and its structural differences from the previous revision, including whether the flange is integrated.
- Any change of owner for a part without its own field, and the boundary when a part moves to a new field.
- Members, revisions and mounting positions of combination and assembly IDs.
- The shipment batches from which a revision applies.
- The configuration status (released or retired), old-name mappings and naming rule version changes.

These entry requirements apply from the first release after 0.1.0. The 0.1.0 entries are a release overview and do not record batches or combination members.

A filename identifies a configuration but does not guarantee compatibility with any other. Parsers identify configurations by field label and reject unknown fields that may affect hardware selection instead of ignoring them or falling back to a default. A program that rejects a newer configuration is behaving correctly. An old name never points to newer hardware.
