# URDF Filename Structure

## Table of Contents

- [Switch to 中文](#urdf-文件命名与硬件修订规范)
- [1. Purpose and Scope](#1-purpose-and-scope)
- [2. Basic Naming Structure](#2-basic-naming-structure)
- [3. Boundaries Between Models, Revisions, and Batches](#3-boundaries-between-models-revisions-and-batches)
- [4. No Left or Right Distinction in the Arm Field](#4-no-left-or-right-distinction-in-the-arm-field)
- [5. Responsibilities of Flanges and Adapters](#5-responsibilities-of-flanges-and-adapters)
- [6. Combined Responsibilities and Assembly Cases](#6-combined-responsibilities-and-assembly-cases)
- [7. Rules for Future Additions, Deletions, and Modifications](#7-rules-for-future-additions-deletions-and-modifications)
- [8. Prohibited Names and Examples](#8-prohibited-names-and-examples)
- [9. Compatibility and Configuration Manifest](#9-compatibility-and-configuration-manifest)
- [10. Companion Files and Implementation Checks](#10-companion-files-and-implementation-checks)

## 1. Purpose and Scope

Use a naming structure with labeled fields to identify the actual configuration of the complete robot platform, arms, end effectors, connecting components, and camera stands, and maintain actually supported combinations by adding URDF files.

This specification defines naming, hardware revisions, and general migration rules for official files. Revision records for specific engineering changes must be maintained separately.

Basic principles:

- Keep engineering identifiers stable; do not rename them when marketing names change.
- Manage product models, hardware revisions, shipment batches, and software changes separately.
- Assign fields to entities or assemblies whose configurations can be determined independently; do not require a field for every logical responsibility.
- Record each change to the same entity in only one place of ownership; do not increment the revisions of multiple modules for the same change.
- Enumerate only actually supported assembly combinations, not the arbitrary Cartesian product of all fields.
- New versions do not overwrite old hardware identities and do not guarantee automatic compatibility with old versions.

## 2. Basic Naming Structure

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

In the current version, the specific configurations of the arms, flanges on both sides, adapters, and camera stands are determined by the configuration manifest and are not written separately in the filename. The manifest must specify whether each configuration not represented by a separate field belongs to the platform or the end effector: the platform identity uniquely determines platform-owned configurations such as arms and stands, and the end effector identity uniquely determines end-effector-owned configurations such as mounting bases and stands. Together, the platform and end effector identities determine the mounting interfaces and adapter relationships. The same complete configuration identity must not implicitly represent different hardware, and files must not vary the fixed configurations owned by a module under the same platform or end effector revision.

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
- `pf` (Platform): the main complete-robot platform. The only current models are `lookie_neo` and `lookie_trio`, with `lookie_neo` being the lower-spec model.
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
- In the current version, write `ee-none` when no end effector is present, not `none_r01`. Once adapter and stand fields are officially enabled, write `ea-none` and `cs-none` respectively when the corresponding component is absent.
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

## 3. Boundaries Between Models, Revisions, and Batches

- A model defines what a module is. Standard, Pro, or different opening-range specifications sold concurrently must use different models or specification IDs, not be disguised as successive revisions.
- A revision defines the specific hardware structure of the same model. Natural hardware replacement under the same commercial name also requires a new engineering revision whenever a different model representation is needed.
- A batch traces actual shipments; it does not define structure. Different revisions can exist without a batch change, and a batch change does not necessarily change the revision.
- Git commits record software and model-file changes; they do not replace hardware revisions and should not be written directly into filenames.

In the current three-field version, the `pf` revision covers the main platform and platform-owned configurations not represented by separate fields, such as arms and stands. The `ee` revision covers the end effector and its owned mounting configurations. The complete configuration manifest records mounting interfaces and adapter relationships; changes to the relevant entities update revisions according to ownership. Independently selectable entities must be represented by separate fields, so that the same complete identity cannot imply multiple mounting schemes. When real hardware changes require different models, update the corresponding identity carrying the configuration definition; omitting a field must not mean omitting a revision.

Once modules are represented independently, the `pf` revision no longer aggregates changes to independently managed modules. All enabled fields jointly determine the complete configuration; an independent arm or gripper update does not automatically increment the platform revision. Extensions must explicitly define configuration boundaries and mappings between new and old identities, without retroactively changing the definition of an old platform revision.

Revision numbers do not use software semantic versions such as `1.2.3`. Mechanical compatibility may depend on hole patterns, loads, orientation, or adapters and cannot be inferred from revision-number order.

## 4. No Left or Right Distinction in the Arm Field

This section specifies naming when the `arm` field is officially enabled in the future. The current three-field version does not add an arm field; the actual arm configuration must still be explicitly recorded in the manifest.

Always use `arm` for arms in filenames. Left/right labels such as `left_arm`, `right_arm`, `arm_left`, `arm_right`, `l_arm`, and `r_arm` are prohibited. Appending `_left` or `_right` to an arm model to circumvent this rule is also prohibited.

- When left and right arms share the same hardware definition, use one module model, such as `arm-nero_r01`.
- The URDF and configuration manifest express left/right mounting positions, mirroring, joint names, and coordinate relationships; these do not enter arm filename labels.
- If a robot actually mixes different arm hardware, register a stable combination model, such as `arm-ap01_r01`, and explicitly record the actual module model and revision for each mounting position in the manifest.
- If internal members, revisions, or mounting-position mappings of a combination change and require a different model, update the combination revision. Do not keep the original combination ID pointing to a new definition.
- When end effectors or flanges on the two sides need asymmetric configurations, combination models may likewise be registered in their owning fields, with specific members and positions expanded in the manifest.

This rule constrains only filenames and configuration identities. It does not require changing existing link, joint, or mesh names that identify left and right in URDFs.

## 5. Responsibilities of Flanges and Adapters

This section and Section 6 reserve responsibility and ownership rules for future extensions. The current version does not add flange or adapter fields; their entities and revisions are traced in the configuration manifest. Examples involving these fields apply only after the corresponding fields have been officially enabled.

```text
Arm body -> af -> ea (may be absent) -> ef -> End effector body
```

This represents logical connection relationships, not a requirement for three separate parts.

### 5.1 Arm Flange (af)

The output mounting interface provided by the arm itself, responsible for arm-side hole patterns, locating registers, mounting surfaces, and their geometric relationship to the arm end. It includes the arm-side output-end structure, but excludes the gripper's own mounting base and extra adapter plates.

### 5.2 End Effector Flange (ef)

The mounting interface provided by the end effector itself, responsible for end-effector-side hole patterns, locating features, mounting surfaces, and their geometric relationship to the end effector body. Body characteristics such as gripper opening range and finger length belong to `ee`, not `ef`.

### 5.3 End Effector Adapter (ea)

An independent matching structure introduced outside the two side modules to connect them, responsible for hole-pattern conversion, mounting distance, orientation, or offset. It may be an adapter plate, spacer block, or connecting assembly.

If a part sold by a supplier as a "gripper flange" is actually an independent adapter plate connecting the arm on one side and the gripper on the other, it still belongs to `ea`. Ownership must not be determined from the commercial name alone.

### 5.4 When to Use Separate Fields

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

## 6. Combined Responsibilities and Assembly Cases

Let A represent the arm output interface responsibility, E the end effector mounting interface responsibility, and T the matching responsibility. Vertical bars indicate different entities; letters in the same group mean one entity performs multiple responsibilities. These are responsibility groupings, not assembly order, and they do not require a separate part for every responsibility.

### 6.1 Three Independent Entities: A | T | E

Manage the output flange, adapter, and end effector mounting flange separately. Use `af`, `ea`, and `ef` respectively when independent configuration is needed; integrated flanges may still be represented by their owning module revisions.

### 6.2 Arm Output Interface Also Performs Matching: AT | E

The dedicated arm output flange already fits the end effector interface, so there is no additional adapter. This structure belongs to `arm` or `af`; use `ea-none` and do not register the matching responsibility twice.

### 6.3 End Effector Mounting Interface Also Performs Matching: A | TE

The dedicated end effector mounting base already fits the arm interface, so there is no additional adapter. This structure belongs to `ee` or `ef`; use `ea-none`.

### 6.4 One Entity Provides Both Interfaces, with an Independent Matching Part: AE | T

This applies only when an actual common component provides both interfaces and there is a separate matching part. Two ordinary flanges connected with screws do not belong to this case.

Register the common component only once. If it cannot fit within existing module boundaries, an independent connecting-component field such as `ec` may be formally added, but must be enabled only after its semantics, order, and revision are defined. The independent matching part still belongs to `ea`. This is not currently a basic field and must not be added to all models in advance.

### 6.5 One Entity Performs All Responsibilities: ATE

An integrated connecting part provides the output interface, matching, and end effector mounting interface. If it is part of the arm's standard structure, it belongs to `arm` or `af`; if it is part of the end effector's standard structure, it belongs to `ee` or `ef`; if it is an independent connecting part outside both, it belongs to `ea`. Record only one identity, not three copies of the same entity revision.

### 6.6 Natively Compatible Interfaces with Direct Connection: A | E

The interfaces on both sides are directly compatible, requiring no independent matching part; use `ea-none`. Interfaces may be machined directly into the bodies; the absence of separate flange parts does not mean the absence of mounting interfaces.

### 6.7 Native Integration Without an Independent Connection Boundary

When the arm and end effector are managed as an integrated module that cannot be selected independently, the integrated module model and revision determine its internal structure. Redefine the configuration boundaries of `arm` and `ee` explicitly, rather than inventing three nonexistent independent connecting parts.

### 6.8 Multiple Parts Managed as One Assembly

Even if there are physically multiple parts, record only the assembly identity when its revision uniquely determines all internal members; place the internal members and revisions in the bill of materials. If internal members remain independently selectable, expand the corresponding fields or register a new, explicit combination identity.

## 7. Rules for Future Additions, Deletions, and Modifications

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

### 7.3 Deletions and Retirement

- Hardware naturally discontinued or no longer recommended: mark it as retired or deprecated, retaining model and revision definitions, historical models, and traceability records. Never reuse numbers.
- Actual new configurations that remove an independent adapter or stand: in the current version, update the corresponding revision carrying the configuration definition and the manifest. Once the relevant fields are enabled, write `ea-none` or `cs-none` respectively and generate a new configuration file without overwriting the original assembly.
- Merging multiple independent components into an integrated module: assign a new model or revision to the integrated module and register internal members and connection relationships; do not merely delete old fields.
- Ending support for a combination: explicitly record its status in the manifest. Launch entry points must explicitly reject it or warn of deprecation, not silently fall back to another combination.
- Removing files or support for old names requires an explicit migration and compatibility decision, specifying replacements, affected users, and archive locations. Do not directly delete an old version merely because a new version exists.
- Do not arbitrarily remove fields from existing names and make them depend on default configurations that can change.

## 8. Prohibited Names and Examples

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
- Confusing absence with defaults: in the current version, deleting the `ee` field to indicate no end effector, or using `__ee-none_r01`, is invalid; use `__ee-none`. Once `ea` is enabled, do not delete the field to indicate no adapter or use `__ea-none_r01`; use `__ea-none`.
- Recording the same part as three configurations: registering the same connecting plate in `af`, `ef`, and `ea` simultaneously. Register it only once according to entity ownership.
- Repeated fields or arbitrary reordering: `__arm-nero_r01__arm-nero_r02`, or arbitrarily moving `cs` before `pf`. Each field appears once, in the specified order.
- Incorrect use suffix: `..._collision__cs-cs01_r01.urdf`. `_collision` must follow all configuration fields.
- Nonconforming characters: `Lookie__arm-Nero_r01.urdf`, module identifiers containing spaces or Chinese characters, or `__arm-nero-r01`. Identifiers use lowercase ASCII, with a single underscore before the revision.
- Excessively long filenames: exhaustive fields exceeding the target system's filename-length limit. Use registered short models or combination IDs; do not arbitrarily truncate names, remove revisions, or use untraceable abbreviations.

## 9. Compatibility and Configuration Manifest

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

## 10. Companion Files and Implementation Checks

Use the following companion files for the same configuration body:

```text
<configuration_body>.urdf
<configuration_body>_collision.urdf
<configuration_body>_initial.yaml
```

Regular and collision-display versions may share an initial configuration when their joint definitions are identical. If joints differ, explicitly register configuration mappings rather than sharing blindly.

The launch program uses a model whitelist, initial-configuration mappings, and `_collision` suffix recognition. When adding a configuration, maintain launch registration, configuration mappings, and README examples together. Unregistered names must be explicitly rejected, not fall back to a default model. Specific defaults and compatibility changes are recorded in a separate revision document.

Before releasing a new configuration, check that:

- Field format, order, uniqueness, revision format, and filename length meet the specification.
- Each model and revision is registered, and the combination actually exists and is permitted for assembly.
- Arm, flange, adapter, and stand configurations not represented by separate fields can be uniquely determined from the manifest, and hardware replacements have updated the corresponding revisions carrying configuration definitions.
- The actual device's complete assembly matches the selected official URDF. Its combination of platform, end effector, and mounting components is within the officially validated and released scope, without automatic replacement by the latest revisions.
- Omitted flanges can be uniquely determined from owning module definitions, and no entity is registered twice.
- Model geometry, mounting transforms, joint ranges, and required parameters match the target hardware.
- Initial configurations match joint definitions, and regular and collision versions are correctly associated.
- The behavior of new and old configurations and old-name entry points is explicit, with no silent substitution.

---

<!-- markdownlint-disable-next-line MD025 -->
# URDF 文件命名与硬件修订规范

## 目录

- [Switch to English](#urdf-filename-structure)
- [1. 目的与适用范围](#1-目的与适用范围)
- [2. 基础命名结构](#2-基础命名结构)
- [3. 型号、修订与批次的边界](#3-型号修订与批次的边界)
- [4. 机械臂字段不区分左右](#4-机械臂字段不区分左右)
- [5. 法兰与转接件的职责范围](#5-法兰与转接件的职责范围)
- [6. 职责合并与装配情况](#6-职责合并与装配情况)
- [7. 后续新增、删除、修改规范](#7-后续新增删除修改规范)
- [8. 不允许的命名与示例](#8-不允许的命名与示例)
- [9. 兼容性与配置清单](#9-兼容性与配置清单)
- [10. 配套文件与实施检查](#10-配套文件与实施检查)

## 1. 目的与适用范围

采用带字段标签的命名结构，明确整机平台、机械臂、末端执行器、连接件和相机支架的实际配置，支持通过新增 URDF 文件维护实际支持的组合。

本规范定义正式文件的命名、硬件修订与通用迁移规则。具体工程变更的修订记录需要单独维护。

基本原则：

- 工程标识保持稳定，不跟随营销名称变化而重命名。
- 产品型号、硬件修订、出货批次和软件修改分别管理。
- 按可独立确定配置的实体或总成分配字段，不按逻辑职责数量强制分配字段。
- 同一实体的同一次变化只在一个归属位置记录，不重复增加多个模块的修订号。
- 只枚举实际支持的装配组合，不生成所有字段的任意笛卡尔积。
- 新版本不覆盖旧硬件身份，也不保证自动兼容旧版本。

## 2. 基础命名结构

后续如有硬件修订、末端选配、夹爪型号更换及相机支架更换，初版正式文件即采用三个字段：系列、`pf`、`ee`，平台和末端均从 `r01` 开始登记。后续可以根据实际硬件差异，在新增 URDF 中按需增加字段，并补充对应说明。

```text
<系列>__pf-<型号及修订>__ee-<型号及修订或none>[_collision].urdf
```

初始装配中，Neo 对应 `agx_gripper` 夹爪，Trio 对应 `revo2std` 灵巧手，正式配置名为：

```text
lookie__pf-lookie_neo_r01__ee-agx_gripper_r01.urdf
lookie__pf-lookie_trio_r01__ee-revo2std_r01.urdf
```

上述末端关系表示初始装配，不表示平台永远只能安装该末端。后续选配使用实际末端型号及修订，并以官方已验证、已发布的完整装配组合为准；不能仅凭各部件分别受支持就认定组合受支持。正式配置名始终对应确定的硬件，不作为自动跟随最新硬件的入口。

当前版本中，机械臂、两侧法兰、转接件及相机支架的具体配置由配置清单确定，不单独写入文件名。清单必须明确各未展开配置归属于平台还是末端：平台身份唯一确定归属平台的机械臂、支架等配置，末端身份唯一确定归属末端的安装底座、支架等配置；平台与末端身份共同确定安装接口和转接关系。同一完整配置身份不能隐含不同硬件，也不能让同一平台或末端修订下归属该模块的固定配置随文件变化。

当上述未展开配置发生需要不同模型表达的硬件变化时，可以新增 URDF：继续使用三字段结构时，更新承载该配置定义的平台或末端修订；需要独立表达某个模块时，增加相应字段及其型号、修订，并补充字段与配置说明。两种方式都不能改变旧文件名所代表的硬件配置。

以下结构是后续扩展示例，不是必须一次填满的模板。只增加实际需要区分的字段，已有字段保持规定的相对顺序。例如，只需要区分相机支架时，可以新增：

```text
lookie__pf-lookie_neo_r01__ee-agx_gripper_r01__cs-cs02_r01.urdf
```

同时说明 `cs` 的含义、原支架配置及 `cs02_r01` 对应的硬件，并登记支架从原所属模块转为独立管理的边界。可以为原配置建立带 `cs` 的显式基线文件，登记其与原三字段文件的对应关系；原文件仍对应原来的固定支架，不自动改为新支架。新文件中由 `cs` 明确支架选择，未展开的配置仍由所属模块唯一确定；不能据此追溯改变旧身份的定义。机械臂、末端等未变化的模块不因增加支架字段而自动升版。

需要同时独立管理机械臂、转接件和相机支架时，可以使用：

```text
<系列>__pf-<型号及修订>__arm-<型号及修订>__ee-<型号及修订或none>__ea-<型号及修订或none>__cs-<型号及修订或none>[_collision].urdf
```

后续需要独立管理两侧法兰时，可以进一步启用扩展结构：

```text
<系列>__pf-<型号及修订>__arm-<型号及修订>__af-<型号及修订>__ee-<型号及修订或none>__ef-<型号及修订>__ea-<型号及修订或none>__cs-<型号及修订或none>[_collision].urdf
```

方括号仅表示可选后缀，不属于实际文件名。规范字段顺序固定，新扩展字段的位置应在规范中明确，不能随意调换顺序。

字段说明：

文件名使用以下固定缩写，完整英文仅用于解释含义，不作为另一套可混用的字段标签。字段缩写只改变写法，不改变模块职责、硬件身份或修订规则。

- 系列：已确定为 Lookie，模型文件名统一使用小写工程标识 `lookie`。模型命名规则不要求重命名 ROS 包、mesh、link 或 joint；历史名称到正式型号的映射须单独核实并记录。
- `pf`（Platform）：整机主体平台，当前型号只有 `lookie_neo` 和 `lookie_trio`，其中低配型号为 `lookie_neo`。
- 系列与平台型号是不同层级：文件名前缀 `lookie` 表示产品系列，`pf-lookie_neo_r01`、`pf-lookie_trio_r01` 表示该系列下的具体平台及修订；`lookie` 不作为平台型号。
- `arm`（Arm）：机械臂型号或机械臂组合型号，统一使用这个字段，不区分左右。
- `af`（Arm Flange）：独立管理的机械臂输出法兰，仅在需要单独确定配置时出现，不表示末端侧法兰或转接件。
- `ee`（End Effector）：具体末端执行器型号，例如 `agx_gripper`、`revo2std`、`revo2pro`。
- `ef`（End Effector Flange）：独立管理的末端执行器安装法兰，仅在需要单独确定配置时出现，不表示机械臂侧法兰或转接件。
- `ea`（End Effector Adapter）：两侧模块之外的独立末端转接件或转接总成，不与 `af`、`ef` 混用。
- `cs`（Camera Stand）：相机支架，不表示相机型号、传感器配置或相机本身的修订。
- `ec`（End Effector Coupler）：预留的独立连接组件字段，适用边界见第 6.4 节，不属于初版字段。
- `_collision`：碰撞展示用途后缀，保持在文件名主体最后。普通 URDF 无此后缀，不表示其中不能包含碰撞几何。

命名语法：

- 双下划线 `__` 分隔字段，字段标签和值之间用一个连字符 `-`。
- 标识只使用小写 ASCII 字母、数字和单下划线；值内部不得使用双下划线或连字符。
- 模块身份采用 `<型号>_r<编号>`，例如 `nero_r01`、`agx_gripper_r02`。
- 修订号为至少两位正整数，使用 `r01`、`r02`，到百位时使用 `r100`；不使用 `r00`。
- 当前版本缺少末端时写 `ee-none`，不写 `none_r01`。后续正式启用转接件、支架字段后，缺少对应部件时分别写 `ea-none`、`cs-none`。
- 同一字段只能出现一次。实际文件名含扩展名不得超过 255 字节，并应满足目标文件系统和工具链限制。

后续硬件修订及无末端配置示例，仅为格式示意，不代表已验证的实际装配：

```text
lookie__pf-lookie_neo_r01__ee-agx_gripper_r02.urdf
lookie__pf-lookie_neo_r02__ee-agx_gripper_r01.urdf
lookie__pf-lookie_neo_r01__ee-none.urdf
```

第一项仅更新夹爪硬件修订，第二项仅更新平台硬件修订，第三项明确表示无末端。夹爪换为另一型号时，`ee` 使用新型号并从 `r01` 开始，不借用 `agx_gripper` 的下一修订表示另一产品。未变化模块不自动升版，同一次硬件变化不能同时计入平台和末端修订。

后续扩展示例，型号及修订均为格式示意，不代表已验证的实际装配：

```text
lookie__pf-lookie_neo_r01__arm-nero_r01__ee-agx_gripper_r01__ea-none__cs-cs01_r01.urdf
lookie__pf-lookie_trio_r01__arm-nero_r01__ee-revo2std_r01__ea-ea01_r01__cs-cs01_r01_collision.urdf
```

触觉版正式型号未确定前，可以登记 `revo2std_tactile`；若 Pro 也有触觉版，分别使用 `revo2std_tactile`、`revo2pro_tactile`，避免含义不明确的 `revo2_tactile`。

## 3. 型号、修订与批次的边界

- 型号定义模块是什么。Standard、Pro 或同时销售的不同张开范围规格，应使用不同型号或规格 ID，不伪装成前后修订。
- 修订定义同一型号的具体硬件结构。同一商品名称下的自然硬件更替，只要需要不同模型表达，也要分配新的工程修订。
- 批次用于追溯实际出货，不定义结构。批次不变也可能存在不同修订；批次变化也不一定改变修订。
- Git 提交记录软件及模型文件修改，不代替硬件修订，也不应直接写入文件名。

当前三字段版本中，`pf` 的修订覆盖主体平台以及归属平台的机械臂、支架等未展开配置；`ee` 的修订覆盖末端及归属末端的安装配置。安装接口和转接关系由完整配置清单记录，相关实体的变化按其归属更新修订；独立选配的实体应展开字段，不能让相同完整身份隐含多个安装方案。真实硬件变化需要不同模型时，更新对应的配置承载身份，不能因省略字段而省略修订。

后续模块独立展开后，`pf` 的修订不再汇总已独立管理模块的变化。完整配置由全部已启用字段共同确定，独立机械臂或夹爪更新不自动导致平台升版。扩展时明确新旧身份的配置边界和映射，不能追溯改变旧平台修订的定义。

修订号不用软件语义化版本 `1.2.3`。机械兼容性可能依赖孔位、载荷、方向或转接件，不能根据编号大小推定。

## 4. 机械臂字段不区分左右

本节规定后续正式启用 `arm` 字段时的命名方式；当前三字段版本不添加机械臂字段，实际机械臂配置仍须在清单中明确记录。

文件名中机械臂统一使用 `arm`，禁止 `left_arm`、`right_arm`、`arm_left`、`arm_right`、`l_arm`、`r_arm` 等左右标签，也禁止在机械臂型号中附加 `_left`、`_right` 来绕过此规则。

- 左右机械臂具有同一硬件定义时，使用一个模块型号，例如 `arm-nero_r01`。
- 左右安装位置、镜像关系、关节名和坐标关系由 URDF 与配置清单表达，不进入机械臂文件名标签。
- 如果一套机器实际混用了不同机械臂硬件，登记稳定的组合型号，例如 `arm-ap01_r01`，在清单中明确各安装位置对应的实际模块型号及修订。
- 组合内部成员、修订或安装位置映射改变且需要不同模型时，更新组合修订；不能继续用原组合 ID 指向新定义。
- 两侧末端或法兰需要不对称配置时，同样可以在其所属字段登记组合型号，具体成员和位置在清单中展开。

该规则只约束文件名与配置身份，不要求修改现有 URDF 中用于识别左右的 link、joint、mesh 名称。

## 5. 法兰与转接件的职责范围

本节及第 6 节保留后续扩展时的职责与归属规则。当前版本不添加法兰或转接件字段，其实体和修订在配置清单中追溯；涉及字段的示例仅适用于正式启用对应字段后的版本。

```text
机械臂本体 -> af -> ea（可不存在）-> ef -> 末端执行器本体
```

这表示逻辑连接关系，不表示一定存在三个独立零件。

### 5.1 af

机械臂自身提供的输出安装接口，负责机械臂侧孔位、定位止口、安装面及其相对机械臂末端的几何关系。包含机械臂侧输出端结构，不包含夹爪自身安装底座或额外转接板。

### 5.2 ef

末端执行器自身提供的安装接口，负责末端侧孔位、定位结构、安装面及其相对末端本体的几何关系。夹爪张开范围、手指长度等本体特性属于 `ee`，不属于 `ef`。

### 5.3 ea

两侧模块之外，为连接两者而额外引入的独立匹配结构，负责孔位转换、安装距离、方向或偏置，可为转接板、垫高块或连接总成。

供应商叫作“夹爪法兰”的零件，如果实际是一面接机械臂、一面接夹爪的独立转接板，仍归 `ea`，不能仅凭商品名称判断归属。

### 5.4 字段何时单列

- 集成法兰已由所属 `arm` 或 `ee` 的型号及修订唯一确定时，不单列法兰字段；其结构变化由所属模块修订表达。
- 法兰作为独立配置项选配或更换时，单列对应法兰字段，其变化只更新该法兰的修订。
- 能通过螺钉拆卸，不等于必须独立编码，判断依据是配置与物料管理边界。
- 省略 `af`、`ef` 表示由所属模块定义唯一确定，不表示“没有接口”。同一模块修订可配多种法兰时不得省略。
- `ea-none` 表示没有独立转接件；不表示两侧接口没有匹配特征。
- 法兰管理边界从集成改为独立时，新配置明确展开字段，旧配置仍按原清单解析，不追溯改变旧名称含义。
独立管理示例：

```text
lookie__pf-lookie_neo_r01__arm-nero_r01__af-af01_r02__ee-agx_gripper_r01__ef-ef01_r01__ea-ea01_r03__cs-cs01_r01.urdf
```

## 6. 职责合并与装配情况

用 A 表示机械臂输出接口职责，E 表示末端安装接口职责，T 表示匹配职责。竖线表示不同实体，同组字母表示一个实体承担多项职责。这是职责分组，不是装配顺序，也不要求每项职责都必须有独立零件。

### 6.1 三者独立：A | T | E

输出法兰、转接件、末端安装法兰分别管理。需要独立配置时分别使用 `af`、`ea`、`ef`；集成法兰仍可由所属模块修订表达。

### 6.2 机械臂输出接口兼做匹配：AT | E

机械臂专用输出法兰已经适配末端接口，没有额外转接件。该结构归 `arm` 或 `af`，使用 `ea-none`，不重复登记匹配职责。

### 6.3 末端安装接口兼做匹配：A | TE

末端专用安装底座已经适配机械臂接口，没有额外转接件。该结构归 `ee` 或 `ef`，使用 `ea-none`。

### 6.4 一个实体提供两侧接口，匹配件独立：AE | T

仅当实际存在一个共用组件承担两侧接口、另有独立匹配件时适用；普通的两块法兰通过螺钉连接不属于此类。

共用组件只登记一次。若无法归入现有模块边界，可以正式扩展连接组件字段，例如 `ec`，明确语义、顺序和修订后再启用；独立匹配件仍归 `ea`。该字段目前不是基础字段，不预先加入所有模型。

### 6.5 一个实体承担全部职责：ATE

一体连接件承担输出接口、匹配和末端安装接口。属于机械臂标准结构时归 `arm` 或 `af`；属于末端标准结构时归 `ee` 或 `ef`；属于两者之外的独立连接件时归 `ea`。只记录一个身份，不写三份相同实体修订。

### 6.6 两侧原生兼容，直接连接：A | E

两侧接口直接兼容，无需独立匹配件，使用 `ea-none`。接口可以直接加工在本体上，没有独立法兰零件也不等于没有安装接口。

### 6.7 原生一体化，无独立连接边界

机械臂与末端作为不可独立选配的一体模块管理时，由一体模块型号及修订确定内部结构，重新明确 `arm`、`ee` 的配置边界，不人为填出三个不存在的独立连接件。

### 6.8 多个零件统一作为总成管理

物理上仍是多个零件，但总成修订能唯一确定全部内部成员时，只记录总成身份，内部成员及修订放入物料清单。内部成员仍可独立选配时，需展开相应字段或登记新的明确组合身份。

## 7. 后续新增、删除、修改规范

### 7.1 新增

- 新增产品或同时存在的新规格：登记新型号，从 `r01` 开始，不借用已有型号修订表达另一个产品。
- 同一型号发生硬件更替：分配下一修订号，登记差异和装配兼容性，保留旧定义。
- 新增实际装配组合：新增对应 URDF 与配置记录，不改变已有名称的含义，也不自动增加未变化模块的修订。
- 新增命名字段：在新增 URDF 时补充字段含义、型号与修订、是否需要填写、未填写时对应的固定配置及字段顺序。按现有程序的需要同步更新启动注册或解析逻辑，不要求每次加字段都单独发布一套命名规范版本。
- 初版采用系列、`pf`、`ee` 三字段。后续需要区分新的硬件配置时，可以新增 URDF 并增加相应字段，同时补充字段含义、修订及配置说明。旧文件名仍对应原有硬件配置，不因新增字段而改变含义。
- 新旧文件可以并存。仅新增字段时，保留旧文件及其配置说明即可，不强制建立旧名映射；重命名或替换旧入口时，才按第 9 节处理兼容映射。
- 将原来的单一部件拆成多个独立配置项：新配置使用明确字段，旧总成或模块身份仍可追溯，不能在旧修订下改变成员定义。
- 每个独立型号的修订分别递增，允许不同模块同时处于 `r01`、`r03` 等不同修订。

### 7.2 修改

- 名义几何、孔位、厚度、安装变换、关节结构、运动范围、碰撞几何或模型需要表达的惯性参数因真实硬件变化而改变：更新所属实体修订，并提供实际受影响的组合模型。
- 真实硬件没变，只是修正 URDF 错误、模型精度或文件组织：由 Git 记录，不增加硬件修订。若改变下游 link、joint 或使用接口，仍需单独评估软件兼容与迁移。
- 只改变生产批次、供应商记录或商品展示名，不改变硬件定义：不增加硬件修订，不重命名文件。
- 改变总成成员、组合映射或内部硬件定义：更新总成或组合修订；不能让相同身份解析出不同结构。
- 标识纠错或工程名称迁移：建立旧名到确定新名的显式映射，不直接抹除旧身份。
- 命名语义、缺省解释或字段顺序发生不兼容变化：发布新的规范版本及迁移规则，不能直接重新解释既有文件。

### 7.3 删除与停用

- 硬件自然停产或不再推荐：标记为停用或弃用，保留型号、修订定义、历史模型和追溯记录；编号永不回收。
- 删除独立转接件或支架的实际新配置：当前版本更新对应的配置承载修订与清单；后续启用相关字段后，分别写 `ea-none`、`cs-none`，生成新的配置文件，不覆盖原装配。
- 将多个独立部件合并为集成模块：分配集成模块的新型号或修订，登记内部成员及连接关系，不仅删除旧字段。
- 停止支持某个组合：在清单中明确状态，启动入口应明确拒绝或提示弃用，不静默回退到其他组合。
- 移除文件或旧名称支持必须经过明确的迁移与兼容性决策，说明替代项、受影响用户和归档位置；不能因为已有新版本就直接删除旧版本。
- 不从既有名称随意删去字段，使其依赖会变化的默认配置。

## 8. 不允许的命名与示例

以下片段和名称均为反例，不可用于新规范文件。现有历史名称作为兼容入口保留时，应明确标记为旧名，不要求立即删除。

- 混用完整标签和缩写：`__platform-lookie_neo_r01`、`__arm_flange-af01_r01`、`__ee_flange-ef01_r01`、`__ee_adapter-ea01_r01`、`__camstand-cs01_r01`、`__ee_coupler-ec01_r01`。新文件分别使用 `pf`、`af`、`ef`、`ea`、`cs`、`ec`，不并列使用同义标签。
- 左右机械臂字段：`__left_arm-nero_r01__right_arm-nero_r01`、`__arm_left-nero_r01`。应使用 `__arm-nero_r01`，不对称配置使用清单定义的组合型号。
- 型号中隐含左右：`__arm-nero_left_r01`。安装位置不属于机械臂型号，应由 URDF 与清单表达。
- 模糊字段名：`__adapter-ea01_r01`、`__cam-cs01_r01`。应使用 `ea`、`cs`。
- 用等级替代已确定的型号：`__pf-high_r01`、`__pf-low_r01`。新文件使用 `lookie_neo` 或 `lookie_trio`，低配使用 `__pf-lookie_neo_r01`，不用等级名代替正式型号。
- 省略模块修订：`__arm-nero`、`__ee-agx_gripper`。应分别写成 `nero_r01`、`agx_gripper_r01` 等已登记身份。
- 动态或主观版本：`__arm-nero_latest`、`__ee-agx_gripper_new`、`__cs-default`、`final_v2.urdf`。必须指向确定的硬件身份。
- 批次或日期代替硬件修订：`__arm-nero_batch202610`、`__ee-agx_gripper_20261020`。批次和日期应记录在追溯清单。
- 软件版本或无效修订：`__arm-nero_v1.2.3`、`__arm-nero_r00`、`__arm-nero_r1`。使用正整数且至少两位的 `r01` 格式。
- 不明确的末端型号：`__ee-revo2_hand_r01`、`__ee-revo2_tactile_r01`。新型号应明确 Standard、Pro 及触觉规格；不能未经核实就将旧 `revo2_hand` 映射为 `revo2std`。
- 缺失与默认混用：当前删除 `ee` 字段来表示没有末端，或使用 `__ee-none_r01`，应写 `__ee-none`；后续启用 `ea` 后，不能删除该字段来表示没有转接件，也不能使用 `__ea-none_r01`，应写 `__ea-none`。
- 把同一零件写成三份配置：将同一连接板同时登记在 `af`、`ef` 和 `ea` 中。按实体归属只登记一次。
- 重复字段或任意改序：`__arm-nero_r01__arm-nero_r02`，或把 `cs` 任意移到 `pf` 前。一个字段只出现一次，按规范顺序排列。
- 错误用途后缀：`..._collision__cs-cs01_r01.urdf`。`_collision` 必须位于所有配置字段之后。
- 非规范字符：`Lookie__arm-Nero_r01.urdf`、含空格或中文的模块标识、`__arm-nero-r01`。标识使用小写 ASCII，修订前用单下划线。
- 超长文件名：超过目标系统文件名长度限制的字段穷举。应使用已登记的短型号或组合 ID，不能任意截断、删除修订或使用不可追溯缩写。

## 9. 兼容性与配置清单

文件名只能明确配置身份，不能单独保证向前、向后兼容。配置清单至少应记录：

- 系列、平台商品名与工程 ID，以及现有高低配到正式型号的已核实映射。
- 初始 Neo 夹爪配置、Trio 灵巧手配置及各自的 `r01` 正式配置身份；后续末端选配不改变初始配置定义。
- 各模块和修订对应的物料号、图纸版本、结构差异及是否集成法兰。
- 未展开模块的归属与固定配置，以及后续展开字段时新旧配置的管理边界和对应关系。
- 组合或总成 ID 的内部成员、修订与安装位置映射。
- 实际允许装配的机械臂、法兰、末端、转接件和支架组合。
- 序列号或出货批次到完整配置的对应关系。
- 旧名映射、配置状态、弃用说明及命名规范版本。

向后兼容：保留旧文件路径，或在启动入口提供显式旧名映射。若外部用户直接读取旧路径，仅提供启动别名不足以保证兼容，还需保留或提供对应旧路径。旧名字不能自动指向最新硬件。

标签缩写及工程名称迁移不属于硬件变更，不增加已登记模块的修订。首次登记使用 `r01`；以后真实硬件变化按所属模块独立更新修订，不自动跟随最新版本。

向前扩展：解析器按字段标签识别配置；对未知且可能影响硬件选择的字段明确报错，不静默忽略，也不自动降级到默认模块。新型号和字段需在支持它们的程序中注册；旧程序明确拒绝新配置是可接受的保护行为，不等于旧程序已经支持新硬件。

## 10. 配套文件与实施检查

同一配置主体配套使用：

```text
<配置主体>.urdf
<配置主体>_collision.urdf
<配置主体>_initial.yaml
```

普通版和碰撞展示版在关节定义一致时可以共享初始配置，若存在关节差异则明确登记配置映射，不能盲目共享。

启动程序使用模型白名单、初始配置映射和 `_collision` 后缀识别。新增配置时同步维护启动注册、配置映射及 README 示例；未注册名称应明确拒绝，不回退到默认模型。具体默认项及兼容性变更记录在独立修订文档中。

发布一个新配置前应检查：

- 字段格式、顺序、唯一性、修订格式和文件名长度符合规范。
- 每个型号及修订已登记，组合真实存在且允许装配。
- 未展开的机械臂、法兰、转接件及支架配置可以从清单唯一确定，硬件更替已更新对应的配置承载修订。
- 实际设备的完整装配与所选正式 URDF 匹配；平台、末端及安装部件的组合属于官方已验证、已发布范围，不按最新修订自动替换。
- 省略的法兰能够从所属模块定义唯一确定，实体没有重复登记。
- 模型几何、安装变换、关节范围及所需参数与目标硬件一致。
- 初始配置与关节定义匹配，普通版和碰撞版关联正确。
- 新旧配置和旧名入口的行为明确，不产生静默替换。
