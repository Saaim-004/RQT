"""
fern_rqt.launch.py
------------------
Launches rqt with the fern_rqt perspective (MissionControlGUI + SteeringGUI).

Usage:
  ros2 launch fern_rqt fern_rqt.launch.py

Optional args:
  perspective:=<path>   Override the perspective file (default: fern_sim.perspective)
"""

import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():

    fern_rqt_share = get_package_share_directory("fern_rqt")

    # Default perspective file installed from config/fern_sim.perspective
    default_perspective = os.path.join(fern_rqt_share, "config", "fern_sim.perspective")

    arg_perspective = DeclareLaunchArgument(
        "perspective",
        default_value=default_perspective,
        description="Path to rqt perspective file",
    )

    rqt_node = Node(
        package="rqt_gui",
        executable="rqt_gui",
        name="fern_rqt",
        arguments=[
            "--force-discover",
            "--perspective-file", LaunchConfiguration("perspective"),
        ],
        output="screen",
    )

    return LaunchDescription([
        arg_perspective,
        rqt_node,
    ])
