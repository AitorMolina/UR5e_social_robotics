"""Start the Teacher-side gesture server and the table transform."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


DEFAULT_GESTURES_DIR = (
    '/home/biorob/Desktop/UR5e_social_robotics/'
    'src/ur5e_gesture_control/motions'
)


def generate_launch_description():
    gestures_dir = LaunchConfiguration('gestures_dir')
    execute = LaunchConfiguration('execute')
    publish_table_tf = LaunchConfiguration('publish_table_tf')
    return LaunchDescription([
        DeclareLaunchArgument(
            'gestures_dir', default_value=DEFAULT_GESTURES_DIR,
            description='Teacher directory containing gesture YAML files'),
        DeclareLaunchArgument('execute', default_value='false'),
        DeclareLaunchArgument('publish_table_tf', default_value='true'),
        Node(
            package='tf2_ros', executable='static_transform_publisher',
            name='gesture_table_tf', output='screen',
            condition=IfCondition(publish_table_tf),
            arguments=['0', '0', '0', '0', '0', '1', '0', 'base_link', 'table'],
        ),
        Node(
            package='ur5e_gesture_control', executable='ur5e_gesture_server',
            name='ur5e_gesture_server', output='screen',
            parameters=[{
                'gestures_dir': gestures_dir,
                'execute': ParameterValue(execute, value_type=bool),
            }],
        ),
    ])
