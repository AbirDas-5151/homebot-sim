import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan

def find_closest(ranges, range_min, range_max):
    closest = range_max                      # start with the biggest possible distance
    for distance in ranges:                  # look at every laser beam
        if range_min < distance < closest:   # real, and closer than the best so far?
            closest = distance               # yes: remember it
    return closest

class ClosestObstacle(Node):
    def __init__(self):
        super().__init__('closest_obstacle')
        self.sub = self.create_subscription(
            LaserScan, '/scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, msg):
        closest = find_closest(msg.ranges, msg.range_min, msg.range_max)
        self.get_logger().info(f'closest: {closest:.2f} m')

def main():
    rclpy.init()                 # connect to ROS
    node = ClosestObstacle()
    try:
        rclpy.spin(node)         # wait, and run callbacks when they are due
    except (KeyboardInterrupt, ExternalShutdownException):
        pass                     # Ctrl+C is a normal exit
    finally:
        node.destroy_node()
        rclpy.try_shutdown()