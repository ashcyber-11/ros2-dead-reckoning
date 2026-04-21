import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class ServiceNode(Node):
    def __init__(self):
        super().__init__('service_node')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.callback)

    def callback(self, request, response):
        response.sum = request.a + request.b
        self.get_logger().info(f"Incoming request: {request.a} + {request.b}")
        return response

def main(args=None):
    rclpy.init(args=args)
    node = ServiceNode()
    print("Service Ready...")
    rclpy.spin(node)
    rclpy.shutdown()

