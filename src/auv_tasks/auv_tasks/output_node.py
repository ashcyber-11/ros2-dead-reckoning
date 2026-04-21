import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class OutputNode(Node):
    def __init__(self):
        super().__init__('output_node')
        self.sub = self.create_subscription(Int32, 'processed_signal', self.callback, 10)

    def callback(self, msg):
        final = msg.data + 10
        self.get_logger().info(f'Final Output: {final}')

def main():
    rclpy.init()
    node = OutputNode()
    rclpy.spin(node)
    rclpy.shutdown()

