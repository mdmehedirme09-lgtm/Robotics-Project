# Dobot Magician Lite — Pick and Place (Webots)

A ready-to-run Webots project using an already-built 3-DOF manipulator
model (plus a 4th wrist-yaw joint), performing an automatic pick-and-place
cycle with a suction-cup end effector.

## Attribution (important)

This robot model and controller are **not something I built from scratch**
— they come from Carnegie Mellon University's IDeATe course *"Robotics for
Creative Practice"* (16-375/54-375), created by **Garth Zeglin**:

- World file / robot model: © Garth Zeglin, licensed
  [CC-BY-4.0](http://creativecommons.org/licenses/by/4.0/)
- `controllers/dobot/dobot.py`: explicitly placed in the **public domain**
  by the author
- Original source: https://courses.ideate.cmu.edu/16-375/f2023/text/simulations/dobot.html

**One change was made** for portability: the original world referenced an
external `../protos/pedestal.proto` file from the course's private asset
folder, which isn't publicly hosted on its own. I couldn't verify/fetch
that file, so it's replaced here with a plain inlined `Solid` box of the
exact same dimensions (1 × 0.5 × 0.8 m) — visually and functionally
identical, but with no external dependency. Everything else (the robot
geometry, joints, kinematics, and controller) is the original, unmodified
content.

## What it is

The **Dobot Magician Lite** approximates the real commercial educational
arm of the same name. Its core arm genuinely has **3 degrees of freedom**:

- **J1** — base yaw (rotation about Z)
- **J2** — "shoulder" (rotation about Y)
- **J3** — "elbow" (rotation about Y)

J2 and J3 are each implemented as a **four-bar linkage** (a real mechanical
design feature of the physical Dobot), which keeps the end effector
vertical throughout its motion and keeps both motors mounted low, near the
base — reducing the inertial load on J1. A 4th joint, **J4** (wrist yaw),
exists only to rotate the end effector about the vertical axis; it doesn't
add positioning freedom, only orientation about Z.

The end effector is a suction cup, implemented with a Webots `Connector`
(`autoLock TRUE`) — calling `.lock()` / `.unlock()` performs the actual
grasp/release, matching how the real machine's vacuum pickup works.

## How to run
1. Open Webots (R2023b or newer recommended).
2. `File > Open World...` → select `worlds/dobot_pick_and_place.wbt`.
3. Press **Play**. The arm will automatically:
   - go home,
   - descend onto the red block at (250, 0) mm,
   - lock the suction connector (grasp),
   - lift, move to (300, 0) mm and place it down,
   - unlock (release),
   - then reverse the cycle, moving the block back and forth indefinitely.

## How the controller works
`controllers/dobot/dobot.py` implements full analytic **forward and
inverse kinematics** for the arm (not just fixed joint-angle waypoints):

- `inverse_kinematics(x, y, z, r)` — given a target end-effector position
  (mm) and yaw rotation (rad), returns the four joint angles, using the law
  of cosines/sines to solve the 2-link planar sub-problem for J2/J3.
- `forward_kinematics(j1, j2, j3, j4)` — the inverse of the above, useful
  for sanity-checking.
- `cycle_gen()` — a generator that yields the sequence of named poses
  (home → lift → grasp → lift → lift → place → lift → ...) driving the
  pick-and-place cycle, locking/unlocking the suction connector at the
  right points.

To change what gets picked/placed, edit the `(x, y, z, r)` arguments passed
to `inverse_kinematics()` inside `cycle_gen()` — everything downstream
(joint angles, motion) is computed automatically.

## Files
```
dobot_pick_and_place/
├── worlds/
│   └── dobot_pick_and_place.wbt
├── controllers/
│   └── dobot/
│       └── dobot.py
└── README.md
```
