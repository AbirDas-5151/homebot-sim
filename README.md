# homebot-sim

A simulated Robile robot that explores a room, builds a map, and finds a coloured object using a camera and YOLO. Built with ROS 2 Humble and Gazebo.

## Demo
Coming soon (video at the end of Stage 1).

## Part of a 4-stage home robot project
| Stage | Repo | What it does | Status |
|---|---|---|---|
| 1 | homebot-sim | Exploration, SLAM, object search in simulation | In progress |
| 2 | homebot-base | Same on the real Robile | Planned |
| 3 | homebot-arm | Robot arm learns to pick objects | Planned |
| 4 | homebot-agent | Plain-language commands via an LLM | Planned |

## Roadmap (Stage 1)
- [x] Repo setup
- [ ] Read /scan, publish /cmd_vel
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
