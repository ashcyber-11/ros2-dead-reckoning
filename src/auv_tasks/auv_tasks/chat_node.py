#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import sys


class ChatNode(Node):

    def __init__(self, name):
        super().__init__('chat_node')
        self.name = name

        self.pub = self.create_publisher(String, '/chat', 10)

        self.sub = self.create_subscription(
            String,
            '/chat',
            self.callback,
            10
        )

    def callback(self, msg):
        print(msg.data)

    def send(self):
        text = input("Type: ")
        msg = String()
        msg.data = "[" + self.name + "]: " + text
        self.pub.publish(msg)


def main():
    rclpy.init()

    if len(sys.argv) < 2:
        print("Usage: ros2 run auv_tasks chat_node <name>")
        return

    name = sys.argv[1]
    node = ChatNode(name)

    try:
        while rclpy.ok():
            node.send()
            rclpy.spin_once(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
