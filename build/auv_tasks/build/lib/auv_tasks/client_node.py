import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class ClientNode(Node):
    def __init__(self):
        super().__init__('client_node')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')

        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for service...')

    def send_request(self, a, b):
        req = AddTwoInts.Request()
        req.a = a
        req.b = b
        return self.cli.call_async(req)

def main(args=None):
    rclpy.init(args=args)
    node = ClientNode()

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    future = node.send_request(a, b)
    rclpy.spin_until_future_complete(node, future)

    print("Result:", future.result().sum)

    rclpy.shutdown()
