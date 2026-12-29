# homebot-sim

A simulated Robile robot that explores a room, builds a map, and finds a coloured object using a camera and YOLO. Built with ROS 2 Humble and Gazebo.

## Demo

Coming soon (video at the end of Stage 1).

## What works so far

The package `homebot_basics` contains my first ROS 2 nodes:

| Node               | What it does                                      |
| ------------------ | ------------------------------------------------- |
| `heartbeat`        | Prints a counter twice per second                 |
| `closest_obstacle` | Reads `/scan` and prints the closest distance     |
| `drive`            | Drives in a circle and stops cleanly on Ctrl+C    |
| `stop_before_wall` | Drives forward and stops 0.8 m before an obstacle |

### Run it

Terminal 1, start the simulator:

```bash
ros2 launch robile_gazebo gazebo_4_wheel.launch.py
```

Terminal 2, from the workspace root:

```bash
colcon build --packages-select homebot_basics
source install/setup.zsh
ros2 run homebot_basics stop_before_wall
```

## Part of a 4-stage home robot project

| Stage | Repo          | What it does                                   | Status      |
| ----- | ------------- | ---------------------------------------------- | ----------- |
| 1     | homebot-sim   | Exploration, SLAM, object search in simulation | In progress |
| 2     | homebot-base  | Same on the real Robile                        | Planned     |
| 3     | homebot-arm   | Robot arm learns to pick objects               | Planned     |
| 4     | homebot-agent | Plain-language commands via an LLM             | Planned     |

## Roadmap (Stage 1)

- [x] Repo setup
- [x] Read /scan, publish /cmd_vel
- [ ] Obstacle avoidance + wall following
- [ ] Launch files, parameters, tests
- [ ] Camera in RViz
- [ ] SLAM map
- [ ] Nav2 navigation
- [ ] Object detection (colour, then YOLO)
- [ ] "Find object" behaviour tree
- [ ] Demo video

## Setup

Requires ROS 2 Humble and Gazebo Classic 11.
(Full steps coming soon.)

## Acknowledgements

Robile packages by [HBRS-AMR](https://github.com/HBRS-AMR).
