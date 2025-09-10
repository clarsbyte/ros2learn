from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable
import os
from ament_index_python.packages import get_package_share_directory
from launch_ros.parameter_descriptions import ParameterValue
from launch.substitutions import Command, LaunchConfiguration

def generate_launch_description():
    model_arg = DeclareLaunchArgument(
        name='model',
        default_value=os.path.join(get_package_share_directory('ros2_description'), 'urdf', 'ros2bot.urdf.xacro'),
        description='Path to the robot model URDF file'
    )
    gaszebo_resource_path = SetEnvironmentVariable(name='GZ_SIM_RESOURCE_PATH', value=os.path.join(get_package_share_directory('ros2_description'), 'meshes'))
    # convert xacro to urdf
    robot_description = ParameterValue(Command(['xacro ', LaunchConfiguration('model')]))
    robot_state_publisher = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description, "use_sim_time": True}]
    )
    return LaunchDescription([])