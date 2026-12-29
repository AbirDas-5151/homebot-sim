import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions
from sensor_msgs.msg import LaserScan

from homebot_basics.closest_obstacle import find_closest

STOP_DISTANCE = 0.8
FORWARD_SPEED = 0.2
FRONT_BEAMS = 20


class StopBeforeWall(Node):
    def __init__(self):
        super().__init__('stop_before_wall')
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub = self.create_subscription(
            LaserScan, '/scan', self.on_scan, qos_profile_sensor_data)
        
    def on_scan(self, msg):
        middle = len(msg.ranges) // 2
        front = msg.ranges[middle - FRONT_BEAMS:middle + FRONT_BEAMS]
        closest = find_closest(front, msg.range_min, msg.range_max)

        cmd = Twist()
        if closest > STOP_DISTANCE:
            cmd.linear.x = FORWARD_SPEED
        self.pub.publish(cmd)

    def stop(self):
        self.pub.publish(Twist())

def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)
    node = StopBeforeWall()        # CHANGED: was Drive()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        node.stop()
        time.sleep(0.2)
        node.destroy_node()
        rclpy.try_shutdown()