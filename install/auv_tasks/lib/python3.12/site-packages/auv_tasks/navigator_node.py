import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from auv_tasks.msg import BotPose


class Navigator(Node):
    def __init__(self):
        super().__init__('navigator_node')

        self.subscription = self.create_subscription(
            String,
            '/cmd',
            self.callback,
            10
        )

        self.publisher = self.create_publisher(BotPose, '/bot_pose', 10)

        # Initial state
        self.x = 0.0
        self.y = 0.0
        self.direction = "North"

    def callback(self, msg):
        command = msg.data

        if command == "forward":
            if self.direction == "North":
                self.y += 1
            elif self.direction == "East":
                self.x += 1
            elif self.direction == "South":
                self.y -= 1
            elif self.direction == "West":
                self.x -= 1

        elif command == "turn right":
            if self.direction == "North":
                self.direction = "East"
            elif self.direction == "East":
                self.direction = "South"
            elif self.direction == "South":
                self.direction = "West"
            elif self.direction == "West":
                self.direction = "North"

        elif command == "turn left":
            if self.direction == "North":
                self.direction = "West"
            elif self.direction == "West":
                self.direction = "South"
            elif self.direction == "South":
                self.direction = "East"
            elif self.direction == "East":
                self.direction = "North"

        elif command == "backward":
            if self.direction == "North":
                self.y -= 1
            elif self.direction == "East":
                self.x -= 1
            elif self.direction == "South":
                self.y += 1
            elif self.direction == "West":
                self.x += 1

        # Publish pose
        pose = BotPose()
        pose.x = float(self.x)
        pose.y = float(self.y)
        pose.facing_direction = self.direction

        self.publisher.publish(pose)

        self.get_logger().info(
            f"Position: ({self.x}, {self.y}), Facing: {self.direction}"
        )


def main(args=None):
    rclpy.init(args=args)
    node = Navigator()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
