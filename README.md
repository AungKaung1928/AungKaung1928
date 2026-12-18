## Aung Kaung Myat

Robotics software engineer. At work: C++/Python, ROS 2 navigation, mapping and LiDAR on real mobile robots. Robot learning is personal work: MuJoCo simulation on a laptop CPU, every policy measured against a baseline. Each number below is stated in its repo's README, with the conditions it was measured under.

### Start here

| Project | Shows | Result |
|---|---|---|
| **[so-arm100-sim](https://github.com/AungKaung1928/so-arm100-sim)** · [rl](https://github.com/AungKaung1928/so-arm100-rl) · [il](https://github.com/AungKaung1928/so-arm100-il) · [vla](https://github.com/AungKaung1928/so-arm100-vla) | Building and evaluating a policy: one arm bench, PPO, imitation, language | Cube lift from the camera: ACT-style 0.77 vs behaviour cloning 0.05, same 200 demos; 1 training seed, 5 eval seeds, sim only |
| **[camera-lidar-perception](https://github.com/AungKaung1928/camera-lidar-perception)** | Sensor fusion on real data: how much LiDAR-to-camera calibration error matters, and a label-free check that detects it | Real KITTI drive, 154 frames: 1 deg yaw shifts projected points 14.3-15.5 px; the edge check flags it in 100 % of frames, but only 71 % for roll |
| **[mujoco-vecenv-cpp](https://github.com/AungKaung1928/mujoco-vecenv-cpp)** | Correct, fast C++: the biped env in C++17 threads, drop-in for the Python trainer | Bit-identical to Python (6,275 / 6,275 observations); 1.93x its env-steps/s at 8 workers, one laptop |
| **[TF-Transform-Explorer](https://github.com/AungKaung1928/TF-Transform-Explorer)** | Diagnosing failures: TF anomaly detector, SLAM, Nav2 patrol, keepout costmap plugin | 12 patrol goals, 0 aborts: recorded Gazebo observation, two 50 s windows (TurtleBot3, sim) |

### More robot learning

| Project | What it is | Result |
|---|---|---|
| **[microduck-rl](https://github.com/AungKaung1928/microduck-rl)** | PPO balance policy for a 14-servo biped | 344.8 of 500 vs a PD baseline's 175.8; 1 training seed, 5 eval seeds, sim only |
| **[mujoco-clutter-detect](https://github.com/AungKaung1928/mujoco-clutter-detect)** | Object detector trained on synthetic MuJoCo scenes | FP32 0.911 mAP@[.5:.95] on synthetic val vs 0.53 classical; static INT8 1.38 ms model-only, one CPU thread |

### More ROS 2

- **[moveit_pickplace_demo](https://github.com/AungKaung1928/moveit_pickplace_demo)**: MoveIt 2 camera-to-grasp loop on a simulated Franka Panda
- **[fleet_monitoring_ws](https://github.com/AungKaung1928/fleet_monitoring_ws)**: TurtleBot3 fleet telemetry: ROS 2 → Kafka → QuestDB, containerised

### Teaching

- **[Robotics 101](https://robotics-101.vercel.app)**: free interactive course, 51 chapters in English, Japanese and Burmese: from what a robot is to ROS 2, TF, LiDAR, mapping, localization, Nav2 path planning and behavior trees, PID control and MoveIt ([code](https://github.com/AungKaung1928/robotics-101))
- **[Hello Physical AI](https://hello-physical-ai.vercel.app)**: interactive study app in English, Japanese and Burmese that follows one SO-ARM100 arm from real logs to a fitted MuJoCo simulator, then to the policies trained and tested on it ([code](https://github.com/AungKaung1928/hello-physical-ai))

All projects with walkthroughs: [aungkaung1928.github.io/projects](https://aungkaung1928.github.io/projects/)

### Open source

Code (open): [LeRobot: SARM subtask annotations written to the right rows](https://github.com/huggingface/lerobot/pull/5423) · [OpenArm dataset: smoothing cutoff applied as given](https://github.com/enactic/openarm_dataset/pull/82)<br>
Review feedback incorporated by a maintainer: fixed-base `filterparent` correction, credited in the description of [MuJoCo Menagerie #372](https://github.com/google-deepmind/mujoco_menagerie/pull/372) (merged)<br>
Curated lists: [awesome_mujoco, microduck-rl](https://github.com/Tadinu/awesome_mujoco/pull/11) (merged) · [best-of-robot-simulators, so-arm100-sim](https://github.com/knmcguire/best-of-robot-simulators/pull/318) (open)

### Stack

**Robot learning** &nbsp;PPO · imitation (BC, DAgger, ACT) · domain randomisation · system identification<br>
**Robotics** &nbsp;ROS 2 · Nav2 · SLAM · TF2 · MoveIt 2 · LiDAR<br>
**ML and systems** &nbsp;PyTorch · ONNX Runtime · MuJoCo · C++17 · Python · Docker

[Portfolio](https://aungkaung1928.github.io) · [LinkedIn](https://www.linkedin.com/in/aung-kaung-myat-30943a215/) · [Email](mailto:aungkaungmyattt1928@gmail.com)
