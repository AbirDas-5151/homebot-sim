import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node


class Heartbeat(Node):
    def __init__(self):
        super().__init__('heartbeat')                    # name shown in ros2 node list
        self.count = 0                                   # start counting at 0
        self.timer = self.create_timer(0.5, self.tick)   # run tick every 0.5 s

    def tick(self):
        self.count += 1                                  # add 1 each time
        self.get_logger().info(f'alive {self.count}')    # print the number


def main():
    rclpy.init()                 # connect to ROS
    node = Heartbeat()
    try:
        rclpy.spin(node)         # wait, and run callbacks when they are due
    except (KeyboardInterrupt, ExternalShutdownException):
        pass                     # Ctrl+C is a normal exit
    finally:
        node.destroy_node()
        rclpy.try_shutdown()