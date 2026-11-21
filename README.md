## Aung Kaung Myat

Robotics software engineer. At work: ROS 2 navigation and LiDAR perception on real mobile robots. Personal projects: robot learning in MuJoCo, trained on a laptop CPU and measured against a baseline. Every number below comes from a script in its repo, with seeds and hardware stated.

### Robot learning

| Project | What it is | Result |
|---|---|---|
| **[so-arm100-sim](https://github.com/AungKaung1928/so-arm100-sim)** · [rl](https://github.com/AungKaung1928/so-arm100-rl) · [il](https://github.com/AungKaung1928/so-arm100-il) · [vla](https://github.com/AungKaung1928/so-arm100-vla) | One bench for the SO-ARM100 arm, three ways to learn on it: PPO, imitation, language | From the camera, ACT lifts 0.77, behaviour cloning 0.05 |
| **[microduck-rl](https://github.com/AungKaung1928/microduck-rl)** | PPO balance policy for a 14-servo biped | 344.8 of 500 vs a PD baseline's 175.8, 5 seeds |
| **[mujoco-vecenv-cpp](https://github.com/AungKaung1928/mujoco-vecenv-cpp)** | The biped env in C++17 threads, drop-in for the Python trainer | Bit-identical to Python, 1.9–2.0x its speed at 8 workers |
| **[mujoco-clutter-detect](https://github.com/AungKaung1928/mujoco-clutter-detect)** | Object detector trained on synthetic MuJoCo scenes | 0.911 mAP; INT8 in 1.38 ms on one CPU thread |

### ROS 2

- **[TF-Transform-Explorer](https://github.com/AungKaung1928/TF-Transform-Explorer)** — TF2, SLAM, Nav2 and a custom Nav2 plugin on TurtleBot3 in Gazebo Harmonic
- **[moveit_pickplace_demo](https://github.com/AungKaung1928/moveit_pickplace_demo)** — MoveIt 2 camera-to-grasp loop on a simulated Franka Panda
- **[fleet_monitoring_ws](https://github.com/AungKaung1928/fleet_monitoring_ws)** — TurtleBot3 fleet telemetry: ROS 2 → Kafka → QuestDB, containerised

All projects with walkthroughs: [aungkaung1928.github.io/projects](https://aungkaung1928.github.io/projects/)

### Open source

Pull requests to [LeRobot](https://github.com/huggingface/lerobot/pulls?q=is%3Apr+author%3AAungKaung1928) · [OpenArm](https://github.com/enactic/openarm_dataset/pulls?q=is%3Apr+author%3AAungKaung1928)

### Stack

**Robot learning** &nbsp;PPO · imitation (BC, DAgger, ACT) · domain randomisation · system identification<br>
**Robotics** &nbsp;ROS 2 · Nav2 · SLAM · TF2 · MoveIt 2 · LiDAR<br>
**ML and systems** &nbsp;PyTorch · ONNX Runtime · MuJoCo · C++17 · Python · Docker

[Portfolio](https://aungkaung1928.github.io) · [LinkedIn](https://www.linkedin.com/in/aung-kaung-myat-30943a215/) · [Email](mailto:aungkaungmyattt1928@gmail.com)
