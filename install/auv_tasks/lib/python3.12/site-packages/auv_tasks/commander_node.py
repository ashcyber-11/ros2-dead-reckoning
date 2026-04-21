import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class Commander(Node):
    def __init__(self):
        super().__init__('commander_node')
        self.pub = self.create_publisher(String, '/cmd', 10)

        while True:
            cmd = input("Enter command: ")
            msg = String()
            msg.data = cmd
            self.pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = Commander()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
