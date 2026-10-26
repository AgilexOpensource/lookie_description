# Changelog

This document records the revision history of project files, naming rules, and launch configurations. See [README.md](README.md) for current usage and [URDF_Filename_Structure.md](URDF_Filename_Structure.md) for general naming rules.

## 2026-10-26

### Naming Standard Adoption and File Migration

- Model configurations now use three fields: series, platform (`pf`), and end effector (`ee`).
- The legacy entry-level `low` model has been confirmed as `lookie_neo`, the legacy higher-spec `high` model as `lookie_trio`, and the legacy `revo2_hand` dexterous hand as `revo2std`.
- Platform and end-effector revisions start at `r01` when first registered. This is an engineering naming migration, not a hardware change; it does not increment the hardware revisions of registered modules.
- Renamed 8 URDF files and 4 initial joint configurations, and updated the README, naming specification, and launch registrations. Only model-description comments in YAML files were updated; initial joint values were unchanged.

The old-to-new name mappings for the four configuration stems are:

```text
robo_low_with_agx_gripper  -> lookie__pf-lookie_neo_r01__ee-agx_gripper_r01
robo_high_with_agx_gripper -> lookie__pf-lookie_trio_r01__ee-agx_gripper_r01
robo_low_with_revo2_hand   -> lookie__pf-lookie_neo_r01__ee-revo2std_r01
robo_high_with_revo2_hand  -> lookie__pf-lookie_trio_r01__ee-revo2std_r01
```

Regular URDF files, `_collision.urdf` variants, and `_initial.yaml` files use the same configuration stem. Regular and collision variants share the corresponding initial joint configuration.

Neo + gripper and Trio + dexterous hand remain the initial assembly definitions. The other two combinations are retained as existing project model configurations; renaming does not expand the range of supported hardware assemblies.

### Launch and Compatibility

- Changed the default launch configuration from the higher-spec platform + Agx gripper to Trio + Revo2 Standard dexterous hand: `lookie__pf-lookie_trio_r01__ee-revo2std_r01`.
- Legacy file paths and legacy `model` argument aliases are not retained. The mappings above are for migration traceability only, not runtime compatibility; external callers must update model names and file paths.
- Legacy model contents remain traceable through Git history. Legacy names, unregistered revisions, and unknown configuration fields are explicitly rejected, without falling back to the default model.
- The ROS package name `robo_description`, launch filename, RViz configuration names, mesh paths, URDF link/joint names, and model geometry remain unchanged.

### Documentation Organization

Migration records, old-to-new name mappings, default changes, and compatibility decisions are consolidated here. The README describes only current configurations and usage; the naming specification defines only general rules and no longer embeds revision history.
