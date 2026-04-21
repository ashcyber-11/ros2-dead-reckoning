#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class ClientNode(Node):
    def __init__(self):
        super().__init__('client_node')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')

        while not self.cli.wait_for_service(timeout_sec=1.0):
            print("Service not available...")

    def send_request(self, a, b):
        req = AddTwoInts.Request()
        req.a = a
        req.b = b
        return self.cli.call_async(req)

def main():
    rclpy.init()
    node = ClientNode()

    a = int(input("Enter number 1: "))
    b = int(input("Enter number 2: "))

    future = node.send_request(a, b)

    rclpy.spin_until_future_complete(node, future)

    print("Result:", future.result().sum)

    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

