from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    URDF = (
        Path(get_package_share_directory('quadbot'))
        / 'description'
        / 'robot.urdf'
    )
    robot_config = URDF.read_text(encoding='utf-8')

    return LaunchDescription([
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{
                'robot_description': robot_config
            }]
        )
    ])
