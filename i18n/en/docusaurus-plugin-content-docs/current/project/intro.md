---
sidebar_position: 1
---
# About the project

KPI Rover is an open wheeled mobile robot platform on ROS 2 for teaching and research. The project is run at the Department of Computer Engineering, Faculty of Informatics and Computer Engineering, Igor Sikorsky Kyiv Polytechnic Institute. The mechanics, electronics and software can be reproduced from the documentation on this site.

## The problem it solves {#problem}

In a student robotics project, most of the time goes not into algorithms but into the chassis, the electronics and getting the motors to turn. KPI Rover takes care of that part. You build the platform from the guide and go straight to navigation, SLAM or your own task.

## Platform {#platform}

| Part | What is used |
| --- | --- |
| Chassis | Three plywood levels, 6 and 3 mm. Holes are drilled from 1:1 paper templates. |
| Drive | 4 JGB37-520 gear motors with encoders, 87 mm wheels, up to ~4 km/h. |
| Motor control | STM32 chassis controller (PWM, encoders, serial protocol) and 2 L298N drivers. |
| Onboard computer | Raspberry Pi 5, SSD on an M.2 HAT+. |
| Sensors | RPLIDAR C1 lidar. |
| Power | 4 × 21700 battery (Molicel P45B) in a custom case. |
| Software | ROS 2 Jazzy: robot description, ros2_control, localization, SLAM, navigation. |

## Principles {#principles}

- **Available parts.** Everything is sold in ordinary electronics shops. No machine tools or special tools are needed.
- **One codebase for simulation and the robot.** The ROS 2 stack runs in Gazebo on a PC and on the Raspberry Pi without changes. Docker images are built for both.
- **You can start without hardware.** Develop navigation and your own nodes in simulation, then move them to the robot.
- **Open.** Code, models, templates and documentation are on GitHub.

## Who it is for {#audience}

- Students who want to work with ROS 2, SLAM and navigation on a real robot.
- Teachers who need the same platform for lab work and course projects.
- Teams looking for a base for their own project or for competitions.
