# URDF filename structure

[中文](naming.zh-CN.md)

Naming and hardware revision rules for the URDF, collision and initial configuration files in this package.

## Contents

- [1. Purpose and scope](#1-purpose-and-scope)
- [2. Basic naming structure](#2-basic-naming-structure)
- [3. Boundaries between models, revisions, and batches](#3-boundaries-between-models-revisions-and-batches)
- [4. No left or right distinction in the arm field](#4-no-left-or-right-distinction-in-the-arm-field)
- [5. Responsibilities of flanges and adapters](#5-responsibilities-of-flanges-and-adapters)
- [6. Combined responsibilities and assembly cases](#6-combined-responsibilities-and-assembly-cases)
- [7. Rules for additions, deletions, and modifications](#7-rules-for-additions-deletions-and-modifications)
- [8. Prohibited names and examples](#8-prohibited-names-and-examples)
- [9. Compatibility and configuration manifest](#9-compatibility-and-configuration-manifest)
- [10. Companion files and implementation checks](#10-companion-files-and-implementation-checks)

## 1. Purpose and scope

Use a naming structure with labeled fields to identify the actual configuration of the complete robot platform, arms, end effectors, connecting components, and camera stands, and maintain actually supported combinations by adding URDF files.

This specification defines naming, hardware revisions, and general migration rules for official files. Revision records for specific engineering changes must be maintained separately.

Basic principles:

- Keep engineering identifiers stable; do not rename them when marketing names change.
- Manage product models, hardware revisions, shipment batches, and software changes separately.
- Assign fields to entities or assemblies whose configurations can be determined independently; do not require a field for every logical responsibility.
- Record each change to the same entity in only one place of ownership; do not increment the revisions of multiple modules for the same change.
- Enumerate only actually supported assembly combinations, not the arbitrary Cartesian product of all fields.
- New versions do not overwrite old hardware identities and do not guarantee automatic compatibility with old versions.

## 2. Basic naming structure

To accommodate future hardware revisions, optional end effectors, gripper model replacements, and camera stand replacements, the initial official files use three fields: series, `pf`, and `ee`. Both platform and end effector registration starts at `r01`. Fields may subsequently be added to new URDFs as needed for actual hardware differences, with corresponding documentation.

```text
<series>__pf-<model_and_revision>__ee-<model_and_revision_or_none>[_collision].urdf
```

In the initial assembly, Neo uses the `agx_gripper` gripper and Trio uses the `revo2std` dexterous hand. Their official configuration names are:

```text
lookie__pf-lookie_neo_r01__ee-agx_gripper_r01.urdf
lookie__pf-lookie_trio_r01__ee-revo2std_r01.urdf
```

These end effector assignments describe the initial assembly, not a permanent restriction on which end effector a platform can accept. Future options use the actual end effector model and revision and must be complete assembly combinations officially validated and released; support for each component individually does not establish support for their combination. An official configuration name always identifies specific hardware, not an entry point that automatically tracks the latest hardware.

In the three-field version, the specific configurations of the arms, flanges on both sides, adapters, and camera stands are determined by the configuration manifest and are not written separately in the filename. The manifest must specify whether each configuration not represented by a separate field belongs to the platform or the end effector: the platform identity uniquely determines platform-owned configurations such as arms and stands, and the end effector identity uniquely determines end-effector-owned configurations such as mounting bases and stands. Together, the platform and end effector identities determine the mounting interfaces and adapter relationships. The same complete configuration identity must not implicitly represent different hardware, and files must not vary the fixed configurations owned by a module under the same platform or end effector revision.

When hardware changes to these configurations require different model representations, a new URDF may be added. If the three-field structure is retained, update the revision of the platform or end effector that carries the configuration definition. If a module needs to be represented independently, add its field, model, and revision, together with field and configuration documentation. Neither approach may change the hardware configuration represented by an old filename.

The following structures illustrate future extensions; they are not templates that must be filled in completely at once. Add only fields needed to distinguish actual configurations, and retain the specified relative order of existing fields. For example, if only camera stands need to be distinguished, add:

```text
lookie__pf-lookie_neo_r01__ee-agx_gripper_r01__cs-cs02_r01.urdf
```

Also document the meaning of `cs`, the original stand configuration, and the hardware corresponding to `cs02_r01`, and register the boundary at which stand management moves from its original owning module to independent management. An explicit baseline file with `cs` may be created for the original configuration, with its correspondence to the original three-field file registered. The original file still represents the original fixed stand and does not automatically switch to the new stand. In the new file, `cs` explicitly selects the stand, while configurations not represented by separate fields remain uniquely determined by their owning modules. This must not retroactively change the definition of an old identity. Unchanged modules such as arms and end effectors do not automatically receive new revisions when the stand field is added.

When arms, adapters, and camera stands all need independent management, use:

```text
<series>__pf-<model_and_revision>__arm-<model_and_revision>__ee-<model_and_revision_or_none>__ea-<model_and_revision_or_none>__cs-<model_and_revision_or_none>[_collision].urdf
```

If flanges on both sides later need independent management, the structure may be extended further:

```text
<series>__pf-<model_and_revision>__arm-<model_and_revision>__af-<model_and_revision>__ee-<model_and_revision_or_none>__ef-<model_and_revision>__ea-<model_and_revision_or_none>__cs-<model_and_revision_or_none>[_collision].urdf
```

Square brackets indicate only an optional suffix and are not part of actual filenames. The standard field order is fixed. The positions of new extension fields must be specified in the specification, not arbitrarily reordered.

Field definitions:

Filenames use the fixed abbreviations below. The full English names explain their meanings only; they are not an alternative set of interchangeable field labels. Abbreviations change only the written form, not module responsibilities, hardware identities, or revision rules.

- Series: the series has been established as Lookie; all model filenames use the lowercase engineering identifier `lookie`. Model naming rules do not require renaming ROS packages, meshes, links, or joints. Mappings from historical names to official models must be verified and recorded separately.
- `pf` (Platform): the main complete-robot platform. The registered models are `lookie_neo` and `lookie_trio`, with `lookie_neo` being the lower-spec model.
- Series and platform model are different levels: the filename prefix `lookie` denotes the product series, while `pf-lookie_neo_r01` and `pf-lookie_trio_r01` denote a specific platform and revision within that series. `lookie` is not a platform model.
- `arm` (Arm): an arm model or arm combination model. Always use this field without distinguishing left and right.
- `af` (Arm Flange): an independently managed arm output flange. It appears only when its configuration must be determined separately and does not denote an end effector flange or adapter.
- `ee` (End Effector): a specific end effector model, such as `agx_gripper`, `revo2std`, or `revo2pro`.
- `ef` (End Effector Flange): an independently managed end effector mounting flange. It appears only when its configuration must be determined separately and does not denote an arm-side flange or adapter.
- `ea` (End Effector Adapter): an independent end effector adapter or adapter assembly outside the two side modules. It is not interchangeable with `af` or `ef`.
- `cs` (Camera Stand): a camera stand, not a camera model, sensor configuration, or revision of the camera itself.
- `ec` (End Effector Coupler): a reserved field for an independent connecting component. Its applicability boundaries are given in Section 6.4; it is not an initial-version field.
- `_collision`: a suffix for collision-display use, always at the end of the filename body. A regular URDF has no such suffix; this does not mean it cannot contain collision geometry.

Naming syntax:

- Separate fields with a double underscore `__`, and separate a field label from its value with a single hyphen `-`.
- Identifiers use only lowercase ASCII letters, digits, and single underscores. Values must not contain double underscores or hyphens.
- Module identities use `<model>_r<number>`, for example `nero_r01` or `agx_gripper_r02`.
- A revision number is a positive integer with at least two digits: use `r01`, `r02`, and `r100` when reaching three digits. Do not use `r00`.
- In the three-field version, write `ee-none` when no end effector is present, not `none_r01`. Once adapter and stand fields are officially enabled, write `ea-none` and `cs-none` respectively when the corresponding component is absent.
- Each field may appear only once. An actual filename, including its extension, must not exceed 255 bytes and must satisfy the target filesystem and toolchain limits.

Examples of future hardware revisions and configurations without an end effector illustrate formatting only, not validated actual assemblies:

```text
lookie__pf-lookie_neo_r01__ee-agx_gripper_r02.urdf
lookie__pf-lookie_neo_r02__ee-agx_gripper_r01.urdf
lookie__pf-lookie_neo_r01__ee-none.urdf
```

The first example updates only the gripper hardware revision, the second updates only the platform hardware revision, and the third explicitly indicates no end effector. When replacing a gripper with another model, `ee` uses the new model and starts at `r01`; do not use the next `agx_gripper` revision to represent a different product. Unchanged modules do not automatically receive new revisions, and the same hardware change must not be counted in both the platform and end effector revisions.

Future extension examples, with models and revisions illustrating formatting only, not validated actual assemblies:

```text
lookie__pf-lookie_neo_r01__arm-nero_r01__ee-agx_gripper_r01__ea-none__cs-cs01_r01.urdf
lookie__pf-lookie_trio_r01__arm-nero_r01__ee-revo2std_r01__ea-ea01_r01__cs-cs01_r01_collision.urdf
```

Before an official tactile-version model name is established, `revo2std_tactile` may be registered. If Pro also has a tactile version, use `revo2std_tactile` and `revo2pro_tactile` separately, avoiding the ambiguous `revo2_tactile`.

## 3. Boundaries between models, revisions, and batches

- A model defines what a module is. Standard, Pro, or different opening-range specifications sold concurrently must use different models or specification IDs, not be disguised as successive revisions.
- A revision defines the specific hardware structure of the same model. Natural hardware replacement under the same commercial name also requires a new engineering revision whenever a different model representation is needed.
- A batch traces actual shipments; it does not define structure. Different revisions can exist without a batch change, and a batch change does not necessarily change the revision.
- Git commits record software and model-file changes; they do not replace hardware revisions and should not be written directly into filenames.

In the three-field version, the `pf` revision covers the main platform and platform-owned configurations not represented by separate fields, such as arms and stands. The `ee` revision covers the end effector and its owned mounting configurations. The complete configuration manifest records mounting interfaces and adapter relationships; changes to the relevant entities update revisions according to ownership. Independently selectable entities must be represented by separate fields, so that the same complete identity cannot imply multiple mounting schemes. When real hardware changes require different models, update the corresponding identity carrying the configuration definition; omitting a field must not mean omitting a revision.

Once modules are represented independently, the `pf` revision no longer aggregates changes to independently managed modules. All enabled fields jointly determine the complete configuration; an independent arm or gripper update does not automatically increment the platform revision. Extensions must explicitly define configuration boundaries and mappings between new and old identities, without retroactively changing the definition of an old platform revision.

Revision numbers do not use software semantic versions such as `1.2.3`. Mechanical compatibility may depend on hole patterns, loads, orientation, or adapters and cannot be inferred from revision-number order.

## 4. No left or right distinction in the arm field

This section specifies naming when the `arm` field is officially enabled in the future. The three-field version does not add an arm field; the actual arm configuration must still be explicitly recorded in the manifest.

Always use `arm` for arms in filenames. Left/right labels such as `left_arm`, `right_arm`, `arm_left`, `arm_right`, `l_arm`, and `r_arm` are prohibited. Appending `_left` or `_right` to an arm model to circumvent this rule is also prohibited.

- When left and right arms share the same hardware definition, use one module model, such as `arm-nero_r01`.
- The URDF and configuration manifest express left/right mounting positions, mirroring, joint names, and coordinate relationships; these do not enter arm filename labels.
- If a robot actually mixes different arm hardware, register a stable combination model, such as `arm-ap01_r01`, and explicitly record the actual module model and revision for each mounting position in the manifest.
- If internal members, revisions, or mounting-position mappings of a combination change and require a different model, update the combination revision. Do not keep the original combination ID pointing to a new definition.
- When end effectors or flanges on the two sides need asymmetric configurations, combination models may likewise be registered in their owning fields, with specific members and positions expanded in the manifest.

This rule constrains only filenames and configuration identities. It does not require changing existing link, joint, or mesh names that identify left and right in URDFs.

## 5. Responsibilities of flanges and adapters

This section and Section 6 reserve responsibility and ownership rules for future extensions. The three-field version does not add flange or adapter fields; their entities and revisions are traced in the configuration manifest. Examples involving these fields apply only after the corresponding fields have been officially enabled.

```text
Arm body -> af -> ea (may be absent) -> ef -> End effector body
```

This represents logical connection relationships, not a requirement for three separate parts.

### 5.1 Arm flange (af)

The output mounting interface provided by the arm itself, responsible for arm-side hole patterns, locating registers, mounting surfaces, and their geometric relationship to the arm end. It includes the arm-side output-end structure, but excludes the gripper's own mounting base and extra adapter plates.

### 5.2 End effector flange (ef)

The mounting interface provided by the end effector itself, responsible for end-effector-side hole patterns, locating features, mounting surfaces, and their geometric relationship to the end effector body. Body characteristics such as gripper opening range and finger length belong to `ee`, not `ef`.

### 5.3 End effector adapter (ea)

An independent matching structure introduced outside the two side modules to connect them, responsible for hole-pattern conversion, mounting distance, orientation, or offset. It may be an adapter plate, spacer block, or connecting assembly.

If a part sold by a supplier as a "gripper flange" is actually an independent adapter plate connecting the arm on one side and the gripper on the other, it still belongs to `ea`. Ownership must not be determined from the commercial name alone.

### 5.4 When to use separate fields

- If an integrated flange is already uniquely determined by the model and revision of its owning `arm` or `ee`, do not give it a separate flange field; express its structural changes through the owning module revision.
- If a flange is selected or replaced as an independent configuration item, use the corresponding separate flange field; its changes update only that flange's revision.
- Being removable with screws does not make independent coding mandatory. Configuration and material-management boundaries determine the decision.
- Omitting `af` or `ef` means the interface is uniquely determined by its owning module definition, not that there is "no interface." These fields must not be omitted if the same module revision can use multiple flanges.
- `ea-none` means there is no independent adapter, not that the interfaces on both sides lack matching features.
- When flange management changes from integrated to independent, explicitly expand the fields in new configurations. Old configurations continue to be interpreted according to their original manifests; do not retroactively change old names' meanings.
Independent management example:

```text
lookie__pf-lookie_neo_r01__arm-nero_r01__af-af01_r02__ee-agx_gripper_r01__ef-ef01_r01__ea-ea01_r03__cs-cs01_r01.urdf
```

## 6. Combined responsibilities and assembly cases

Let A represent the arm output interface responsibility, E the end effector mounting interface responsibility, and T the matching responsibility. Vertical bars indicate different entities; letters in the same group mean one entity performs multiple responsibilities. These are responsibility groupings, not assembly order, and they do not require a separate part for every responsibility.

### 6.1 Three independent entities: A | T | E

Manage the output flange, adapter, and end effector mounting flange separately. Use `af`, `ea`, and `ef` respectively when independent configuration is needed; integrated flanges may still be represented by their owning module revisions.

### 6.2 Arm output interface also performs matching: AT | E

The dedicated arm output flange already fits the end effector interface, so there is no additional adapter. This structure belongs to `arm` or `af`; use `ea-none` and do not register the matching responsibility twice.

### 6.3 End effector mounting interface also performs matching: A | TE

The dedicated end effector mounting base already fits the arm interface, so there is no additional adapter. This structure belongs to `ee` or `ef`; use `ea-none`.

### 6.4 One entity provides both interfaces, with an independent matching part: AE | T

This applies only when an actual common component provides both interfaces and there is a separate matching part. Two ordinary flanges connected with screws do not belong to this case.

Register the common component only once. If it cannot fit within existing module boundaries, an independent connecting-component field such as `ec` may be formally added, but must be enabled only after its semantics, order, and revision are defined. The independent matching part still belongs to `ea`. It is not a basic field and must not be added to all models in advance.

### 6.5 One entity performs all responsibilities: ATE

An integrated connecting part provides the output interface, matching, and end effector mounting interface. If it is part of the arm's standard structure, it belongs to `arm` or `af`; if it is part of the end effector's standard structure, it belongs to `ee` or `ef`; if it is an independent connecting part outside both, it belongs to `ea`. Record only one identity, not three copies of the same entity revision.

### 6.6 Directly compatible interfaces: A | E

The interfaces on both sides are directly compatible, requiring no independent matching part; use `ea-none`. Interfaces may be machined directly into the bodies; the absence of separate flange parts does not mean the absence of mounting interfaces.

### 6.7 Integrated module without an independent connection boundary

When the arm and end effector are managed as an integrated module that cannot be selected independently, the integrated module model and revision determine its internal structure. Redefine the configuration boundaries of `arm` and `ee` explicitly, rather than inventing three nonexistent independent connecting parts.

### 6.8 Multiple parts managed as one assembly

Even if there are physically multiple parts, record only the assembly identity when its revision uniquely determines all internal members; place the internal members and revisions in the bill of materials. If internal members remain independently selectable, expand the corresponding fields or register a new, explicit combination identity.

## 7. Rules for additions, deletions, and modifications

### 7.1 Additions

- New products or new specifications that coexist with existing ones: register a new model starting at `r01`; do not use an existing model revision to represent another product.
- Hardware replacement within the same model: assign the next revision number, register differences and assembly compatibility, and preserve the old definition.
- New actual assembly combinations: add the corresponding URDF and configuration record without changing existing names' meanings or automatically incrementing unchanged module revisions.
- New naming fields: when adding a URDF, document the field meaning, model and revision, whether it is required, the fixed configuration it represents when omitted, and field order. Update launch registration or parsing logic as required by existing programs; adding a field does not require publishing a separate naming-specification version every time.
- The initial version uses three fields: series, `pf`, and `ee`. When new hardware configurations need to be distinguished later, add a URDF and the corresponding fields, along with field meanings, revisions, and configuration documentation. Old filenames still represent their original hardware configurations and do not change meaning when fields are added.
- New and old files may coexist. If only fields are added, retaining old files and their configuration documentation is sufficient; old-name mappings are not mandatory. Apply the compatibility mapping rules in Section 9 only when renaming or replacing an old entry point.
- Splitting an original single component into multiple independent configuration items: use explicit fields for new configurations and keep the old assembly or module identity traceable. Do not change member definitions under an old revision.
- Increment each independent model's revisions separately; different modules may simultaneously have different revisions such as `r01` and `r03`.

### 7.2 Modifications

- When nominal geometry, hole patterns, thickness, mounting transforms, joint structure, motion range, collision geometry, or inertial parameters that the model must represent change because of real hardware changes: update the owning entity's revision and provide models for the combinations actually affected.
- When real hardware is unchanged and only URDF errors, model accuracy, or file organization are corrected: record the change in Git without incrementing the hardware revision. If downstream links, joints, or usage interfaces change, software compatibility and migration still require a separate assessment.
- When only production batches, supplier records, or commercial display names change without changing the hardware definition: do not increment hardware revisions or rename files.
- When assembly members, combination mappings, or internal hardware definitions change: update the assembly or combination revision. The same identity must not resolve to different structures.
- Identifier corrections or engineering-name migrations: establish explicit mappings from old names to specific new names; do not simply erase old identities.
- Incompatible changes to naming semantics, interpretations of omitted fields, or field order: publish a new specification version and migration rules; do not directly reinterpret existing files.

### 7.3 Deletions and retirement

- Hardware naturally discontinued or no longer recommended: mark it as retired or deprecated, retaining model and revision definitions, historical models, and traceability records. Never reuse numbers.
- Actual new configurations that remove an independent adapter or stand: in the three-field version, update the corresponding revision carrying the configuration definition and the manifest. Once the relevant fields are enabled, write `ea-none` or `cs-none` respectively and generate a new configuration file without overwriting the original assembly.
- Merging multiple independent components into an integrated module: assign a new model or revision to the integrated module and register internal members and connection relationships; do not merely delete old fields.
- Ending support for a combination: explicitly record its status in the manifest. Launch entry points must explicitly reject it or warn of deprecation, not silently fall back to another combination.
- Removing files or support for old names requires an explicit migration and compatibility decision, specifying replacements, affected users, and archive locations. Do not directly delete an old version merely because a new version exists.
- Do not arbitrarily remove fields from existing names and make them depend on default configurations that can change.

## 8. Prohibited names and examples

All fragments and names below are counterexamples and must not be used for files under the new specification. Historical names retained as compatibility entry points must be explicitly marked as old names; immediate deletion is not required.

- Mixing full labels and abbreviations: `__platform-lookie_neo_r01`, `__arm_flange-af01_r01`, `__ee_flange-ef01_r01`, `__ee_adapter-ea01_r01`, `__camstand-cs01_r01`, `__ee_coupler-ec01_r01`. New files use `pf`, `af`, `ef`, `ea`, `cs`, and `ec` respectively, without parallel synonymous labels.
- Left/right arm fields: `__left_arm-nero_r01__right_arm-nero_r01`, `__arm_left-nero_r01`. Use `__arm-nero_r01`; asymmetric configurations use combination models defined in the manifest.
- Left/right implied in model names: `__arm-nero_left_r01`. Mounting position is not part of the arm model and must be expressed by the URDF and manifest.
- Ambiguous field names: `__adapter-ea01_r01`, `__cam-cs01_r01`. Use `ea` and `cs`.
- Replacing established models with tiers: `__pf-high_r01`, `__pf-low_r01`. New files use `lookie_neo` or `lookie_trio`, with `__pf-lookie_neo_r01` for the lower-spec model. Do not replace official models with tier names.
- Omitting module revisions: `__arm-nero`, `__ee-agx_gripper`. Use registered identities such as `nero_r01` and `agx_gripper_r01` respectively.
- Dynamic or subjective versions: `__arm-nero_latest`, `__ee-agx_gripper_new`, `__cs-default`, `final_v2.urdf`. Names must identify specific hardware identities.
- Batches or dates in place of hardware revisions: `__arm-nero_batch202610`, `__ee-agx_gripper_20261020`. Record batches and dates in the traceability manifest.
- Software versions or invalid revisions: `__arm-nero_v1.2.3`, `__arm-nero_r00`, `__arm-nero_r1`. Use the `r01` format: a positive integer with at least two digits.
- Unclear end effector models: `__ee-revo2_hand_r01`, `__ee-revo2_tactile_r01`. New models must distinguish Standard, Pro, and tactile specifications. Do not map the old `revo2_hand` to `revo2std` without verification.
- Confusing absence with defaults: in the three-field version, deleting the `ee` field to indicate no end effector, or using `__ee-none_r01`, is invalid; use `__ee-none`. Once `ea` is enabled, do not delete the field to indicate no adapter or use `__ea-none_r01`; use `__ea-none`.
- Recording the same part as three configurations: registering the same connecting plate in `af`, `ef`, and `ea` simultaneously. Register it only once according to entity ownership.
- Repeated fields or arbitrary reordering: `__arm-nero_r01__arm-nero_r02`, or arbitrarily moving `cs` before `pf`. Each field appears once, in the specified order.
- Incorrect use suffix: `..._collision__cs-cs01_r01.urdf`. `_collision` must follow all configuration fields.
- Nonconforming characters: `Lookie__arm-Nero_r01.urdf`, module identifiers containing spaces or Chinese characters, or `__arm-nero-r01`. Identifiers use lowercase ASCII, with a single underscore before the revision.
- Excessively long filenames: exhaustive fields exceeding the target system's filename-length limit. Use registered short models or combination IDs; do not arbitrarily truncate names, remove revisions, or use untraceable abbreviations.

## 9. Compatibility and configuration manifest

A filename identifies only a configuration identity; it cannot independently guarantee forward or backward compatibility. The configuration manifest must record at least:

- Series, platform commercial names and engineering IDs, and verified mappings from existing high/low tiers to official models.
- The initial Neo gripper configuration and Trio dexterous-hand configuration, and their respective official `r01` configuration identities. Later optional end effectors do not change the initial configuration definitions.
- Material numbers, drawing versions, structural differences, and whether flanges are integrated for each module and revision.
- Ownership and fixed configurations of modules not represented by separate fields, and management boundaries and correspondences between old and new configurations when fields are expanded later.
- Internal members, revisions, and mounting-position mappings of combination or assembly IDs.
- Actually permitted assembly combinations of arms, flanges, end effectors, adapters, and stands.
- Mappings from serial numbers or shipment batches to complete configurations.
- Old-name mappings, configuration status, deprecation notes, and naming-specification versions.

Backward compatibility: retain old file paths or provide explicit old-name mappings at launch entry points. If external users read old paths directly, launch aliases alone are insufficient; the corresponding old paths must also be retained or provided. Old names must not automatically point to the latest hardware.

Label abbreviations and engineering-name migrations are not hardware changes and do not increment registered module revisions. Initial registration uses `r01`; subsequent real hardware changes update each owning module's revision independently, without automatically tracking the latest version.

Forward extension: parsers identify configurations by field labels. Explicitly reject unknown fields that may affect hardware selection rather than silently ignoring them or automatically falling back to default modules. New models and fields must be registered in programs that support them. An old program explicitly rejecting a new configuration is acceptable protective behavior; it does not mean that the old program already supports the new hardware.

## 10. Companion files and implementation checks

Use the following companion files for the same configuration body:

```text
<configuration_body>.urdf
<configuration_body>_collision.urdf
<configuration_body>_initial.yaml
```

Regular and collision-display versions may share an initial configuration when their joint definitions are identical. If joints differ, explicitly register configuration mappings rather than sharing blindly.

`display.launch.py` accepts the stem of every `urdf/*.urdf` file installed with the package as `model`, maps `<body>_collision` to `<body>_initial.yaml`, and rejects any other name instead of falling back to a default model. When adding a configuration, add its URDF, collision variant and initial configuration together, rebuild the package, and update README examples as needed. Defaults and compatibility changes are recorded in [CHANGELOG.md](../CHANGELOG.md).

Before releasing a new configuration, check that:

- Field format, order, uniqueness, revision format, and filename length meet the specification.
- Each model and revision is registered, and the combination actually exists and is permitted for assembly.
- Arm, flange, adapter, and stand configurations not represented by separate fields can be uniquely determined from the manifest, and hardware replacements have updated the corresponding revisions carrying configuration definitions.
- The actual device's complete assembly matches the selected official URDF. Its combination of platform, end effector, and mounting components is within the officially validated and released scope, without automatic replacement by the latest revisions.
- Omitted flanges can be uniquely determined from owning module definitions, and no entity is registered twice.
- Model geometry, mounting transforms, joint ranges, and required parameters match the target hardware.
- Initial configurations match joint definitions, and regular and collision versions are correctly associated.
- The behavior of new and old configurations and old-name entry points is explicit, with no silent substitution.
