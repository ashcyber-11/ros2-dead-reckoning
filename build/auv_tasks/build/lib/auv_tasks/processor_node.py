import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class ProcessorNode(Node):
    def __init__(self):
        super().__init__('processor_node')
        self.sub = self.create_subscription(Int32, 'raw_signal', self.callback, 10)
        self.pub = self.create_publisher(Int32, 'processed_signal', 10)

    def callback(self, msg):
        result = msg.data * 5
        new_msg = Int32()
        new_msg.data = result
        self.pub.publish(new_msg)
        self.get_logger().info(f'Processed: {result}')

def main():
    rclpy.init()
    node = ProcessorNode()
    rclpy.spin(node)
    rclpy.shutdown()
