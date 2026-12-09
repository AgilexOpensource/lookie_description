# Changelog

[中文](CHANGELOG.zh-CN.md)

This document records releases of `lookie_description`. See [README.md](README.md) for usage and [docs/naming.md](docs/naming.md) for naming rules.

## Unreleased

### Changed

- Trio torso column +3.5 mm: on `torso_link4`, `head_base_fixed` 0.2085 → 0.212 m and `l_arm_mount` / `r_arm_mount` 0.158 → 0.1615 m. Meshes and the `torso_link4` inertial are unchanged until the new CAD export.
- Neo origins follow the CAD frame table: front caster bases `(0.2005, ±0.1785, 0.0615)` → `(0.2205, ±0.1785, 0.0585)` (wheels keep their offset to the base), `imu_joint` `(0.199, 0, 0.11641)` → `(0.194, 0, 0.0776)`, `torso_joint1` Z 0.685 → 0.684 m.
- `head_joint1` limits -0.5 / 0.9 rad → -20° / +50° (-0.349066 / 0.872665 rad), the new mechanical stop (all 8 URDFs).

## 0.2.0 - 2026-12-03

### Changed

- `display.launch.py` picks the initial YAML by head match: the `config/<head>_initial.yaml` whose `<head>` is the model name or its start followed by `_`. Unless exactly one matches, it logs a warning and keeps the all-zero pose. Other `_`-suffixed variants work without launch changes. A `_collision` part anywhere in the name selects `display_collision.rviz`.
- Neo `torso_joint1` (lift) upper limit 0.4 → 0.395 m, the highest position the column reaches, and velocity limit 0.01 → 0.015 m/s.
- Trio torso meshes and inertials follow the new 4-DOF folding-leg CAD: `torso_base_link`, `torso_link1`, `torso_link2` and `torso_link3` geometry plus their mass, centre of mass and inertia tensor, `torso_joint2` origin 0.400 → 0.345 m, `torso_joint3` origin 0.330 → 0.385 m. The two lengths still sum to 0.730 m, so the chest keeps its height.
- Trio initial torso angles `-0.688 / 1.219 / -0.531` → `-0.791 / 1.215 / -0.424`, which keeps `chest_link` where it was: X ≈ 0 and Z 1.000 m above `chassis_base_link` (both Trio initial YAMLs).

### Added

- Optional build-time generators through the `robot_description_generators` package group and extension point, without naming any generator.
- `test/test_models.py` checks mesh files, joint links and initial YAMLs of every model; `colcon test` passes all linters.
- The Revo2 hand URDFs add the palm points `l_palm` / `r_palm` (fixed links) at +0.07 m Z on `left/right_base_link` (knuckles at 0.08 m), the arm end teleop maps to.
- `base_footprint` root link in all URDFs (REP-105), the ground point under `chassis_base_link`, attached by the fixed joint `base_footprint_joint` (Trio +0.19795 m Z, Neo +0.035 m Z).
- `display.launch.py` arguments `fixed_frame` (default `base_footprint`) and `rviz` (default `true`).
- `chest_link` reference frame with a red marker sphere in all URDFs, attached by the fixed joint `chest_fixed` to `torso_link4` (Trio, +0.108 m Z) or `torso_link2` (Neo).

## 0.1.0 - 2026-10-26

### Initial Release

- ROS 2 description package for the Lookie Neo and Trio platforms with Agx gripper and Revo2 Standard dexterous hand configurations.
- Eight URDF files covering four model configurations, each with regular and collision visualization variants, plus four shared initial joint configurations and mesh assets.
- Configuration filenames identify the series, platform (`pf`), and end effector (`ee`), with initial platform and end-effector hardware revisions set to `r01`.
- RViz visualization through `display.launch.py`, defaulting to Trio + Revo2 Standard dexterous hand: `lookie__pf-lookie_trio_r01__ee-revo2std_r01`.
- Launch options for model selection, namespaces, joint GUI control, physical robot feedback, and configurable control and feedback topics.
- English usage documentation and a bilingual English/Chinese URDF filename specification.
