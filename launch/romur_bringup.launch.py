from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='romur_driver_communication',
            executable='driver_data_publisher',
            name='driver_data_publisher'
        ),
        Node(
            package='romur_camera_publisher',
            executable='mjpeg_camera_feed_publisher',
            name='camera_feed_publisher',
        )
    ])