# MSML642 Autonomous Robotic System for Surgical Simulation

## Phase-1: Environment Setup

This project focuses on designing an autonomous robotic system for surgical simulation, specifically stereotactic needle biopsy in a 3D brain model environment. Phase-1 focuses on project setup, environment verification, and initial simulation stubs to ensure the system is functional.


## Project Goals (Full Pipeline Overview)

1. Perception
   - Segment brain tumors from MRI scans using 3D U-Net.
   - Extract volumetric coordinates, tumor boundaries, and confidence scores.

2. Planning
   - Compute safe trajectories for the robotic manipulator.
   - Initial trajectories via inverse kinematics; refinement using RL (stub for now).

3. Execution
   - Simulate needle insertion in Gazebo.
   - Monitor trajectory adherence and collisions (stubbed).


## Folder Structure

msml642-robotics-project/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│ ├── perception/
│ │ ├── unet_3d.py
│ │ └── preprocess.py
│ ├── planning/
│ │ ├── ik_planner.py
│ │ └── rl_planner.py
│ ├── execution/
│ │ ├── needle_insertion.py
│ │ └── controllers.py
│ └── utils/
│ ├── data_loader.py
│ └── visualization.py
│
├── models/
│ └── tumor_segmentation_model.pth
│
├── simulation/
│ ├── world.sdf
│ └── robot.urdf
│
├── data/
│ └── sample_mri.nii
│
└── videos/


## Tools and Dependencies

- Simulation and Robotics
  - Gazebo – 3D surgical environment simulation
  - ROS 2 Humble – Middleware for robot control and communication
  - MoveIt! – Motion planning and collision avoidance
  - RViz – Visualization of robot states

- ML and RL
  - Python 3.x
  - PyTorch – For 3D U-Net model
  - NumPy, SciPy, Matplotlib
  - Stub RL planner (Q-learning / DQN placeholders)


Install dependencies:

```bash
pip install -r requirements.txt
Phase-1 Execution Instructions:
Setup ROS 2 and Gazebo
Ensure ROS 2 Humble and Gazebo are installed. Launch the simulation environment (stub world):
ros2 launch simulation world.launch.py

Run the Perception Module (stub):
python src/perception/unet_3d.py
python src/perception/preprocess.py

Run the Planning Module (stub):
python src/planning/ik_planner.py
python src/planning/rl_planner.py

Run the Execution Module (stub):
python src/execution/needle_insertion.py
python src/execution/controllers.py

Use Utility Scripts:
python src/utils/data_loader.py
python src/utils/visualization.py