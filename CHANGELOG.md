# Changelog

[中文](CHANGELOG.zh-CN.md)

This document records releases of `lookie_description`. See [README.md](README.md) for usage and [docs/naming.md](docs/naming.md) for naming rules.

## 0.5.0 - 2026-12-17

### Changed

- Reduced the model size.
- Neo `torso_joint2` (waist pitch) limits: ±75° → ±90°.
- Arm mount heights lowered: Neo ±0.0665 → ±0.0625 m (4 mm), Trio ±0.1615 → ±0.159 m (2.5 mm).

## 0.4.0 - 2026-12-15

### Changed

- Trio `imu_link` shows the chassis IMU mesh `sensors/imu/imu`, the same part as on Neo, instead of a 1 cm box.
- Inertials from the 2026-12-15 CAD mass properties: `fisheye_link`, the hand cameras, the gripper camera stands and the gripper cameras.
- `livox_frame` gets a mass of 265 g. Its CAD inertia is invalid, so the centre of mass and inertia come from the mesh.
- Neo `chassis_base_link`: 58.90 kg, centre of mass (-36.7, 0.3, 77.2) mm, inertia 2.07 / 1.79 / 3.44 kg·m². The CAD chassis includes the LiDAR with its invalid inertia; the LiDAR is removed from the total because it is a separate link.
- `D405_link` gets the CAD mass of 10.2 g. The CAD frame does not match the mesh, so the centre of mass and inertia come from the mesh.
- Estimated inertials for the parts without CAD mass data: the chassis `imu_link` (10.7 g) and the camera plugs (9.9 g), from the mesh at 1.4 g/cm³, the mean density of the CAD hand camera, D405 and fisheye.
- Trio `torso_link4` mesh updated; its inertial is unchanged.
- Collision URDFs model the chassis assembly as one primitive on `chassis_base_link`, covering the chassis, wheels, LiDAR and IMU: Neo box 0.677 × 0.6186 × 0.2578 m, Trio cylinder r 0.3454 m × 0.2802 m. The wheels, `livox_frame` and `imu_link` no longer have collision geometry, which removes their collision pairs.

### Added

- New `chest_camera_link` (D405 mesh) on the chest: Neo `torso_link2` (0.108, -0.3005, 0.009) m, Trio `torso_link4` (0.10713, 0.00901, 0.14052) m, axes parallel to the world frame at the zero pose.
- New `head_imu_link` on `head_link2` at (0.043, 0, 0.092) m, axes parallel to `head_link2`, with the CAD mass properties. No mesh.
- New camera plug links `l/r_hand_camera_plug_link` and `l/r_gripper_camera_plug_link` (mesh `sensors/hand_camera/camera_plug`) on each end-effector camera, at (12.5, -2.75, -13.74) mm, rotated 180° about x and z.

## 0.3.0 - 2026-12-15

### Changed

Meshes, from the 2026-12-14 CAD export (DAE for visual, STL for collision):

- Neo chassis base, lift torso, head, MID-360S, fisheye and D405.
- Neo `imu_link` shows the chassis IMU mesh `sensors/imu/imu` instead of a 1 cm box.
- Neo wheels use one mesh per part: `chassis/diff/drive_wheel_link` for both drive wheels, `caster_wheel_base_link` and `caster_wheel_link` for all three casters. The per-wheel meshes are removed.
- Revo2 hand flange `flange1` loses the old camera ring and gets a DAE visual.
- Trio `torso_link1` and `torso_link2` no longer show scattered black and grey patches. Geometry is unchanged.
- Inertials follow the CAD mass properties, including products of inertia: Neo `torso_base_link`, `torso_link1`, `torso_link2` and the three caster bases, plus the three head links on all models and `l/r_flange1` on the Revo2 models. Neo `chassis_base_link` drops from 67.98 to 59.44 kg after the chassis weight reduction and takes the CAD centre of mass. Its CAD inertia is about two orders of magnitude too large, so the inertia is scaled by the mass ratio.

Collision:

- Trio collision URDFs: the chassis cylinder r 0.332481 → 0.334481 m and the three wheel cylinders r 0.103015 → 0.105015 m, so they fully enclose the meshes.

Origins:

- Neo, per the CAD frame table: front caster bases `(0.2005, ±0.1785, 0.0615)` → `(0.2205, ±0.1785, 0.0585)`, back caster base Z 0.0615 → 0.06135 m, `imu_joint` `(0.199, 0, 0.11641)` → `(0.194, 0, 0.0776)`, `torso_joint1` Z 0.685 → 0.684 m.
- Trio torso column +3.5 mm: `head_base_fixed` 0.2085 → 0.212 m, `l_arm_mount` / `r_arm_mount` 0.158 → 0.1615 m. The `torso_link4` mesh and inertial are unchanged.

Joint limits:

- `head_joint1`: -0.5 / 0.9 rad → -20° / +50°, the new mechanical stop (all models).
- Neo `torso_joint2` (waist pitch): ±1.55225 rad → ±75°.

### Added

- End-effector cameras as fixed links. The hand camera stands carry CAD inertials; the gripper stand and the cameras have none yet. All hand cameras use the mesh `sensors/hand_camera/hand_camera`.

  | Models | Stand link (parent) | Camera link | Stand mesh in `end_effector/camera_stand/` |
  |---|---|---|---|
  | Revo2 | `l/r_hand_camera_stand_link` (`l/r_flange1`) | `l/r_hand_camera_link` | `left_hand_camera_stand`, `right_hand_camera_stand` |
  | AGX gripper | `l/r_gripper_camera_stand_link` (`l/r_gripper_base_link`) | `l/r_gripper_camera_link` | `gripper_camera_stand` |

  Poses come from the CAD frame table and were checked against the mounting holes in RViz.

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
