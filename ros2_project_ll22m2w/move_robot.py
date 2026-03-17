import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class MoveRobotNode(Node):
    def __init__(self):
        super().__init__('move_robot_node')  # Initialize the node with a name
        self.publisher_ = self.create_publisher(Twist, 'cmd_vel', 10)  # Publisher to /cmd_vel

        # Timer to call the move_robot function periodically
        self.timer = self.create_timer(1.0, self.move_robot)  # Call every 1 second

    def move_robot(self):
        msg = Twist()

        # Example of moving forward (linear velocity)
        msg.linear.x = 0.5  # Move forward at 0.5 meters per second
        msg.angular.z = 0.0  # No rotation (straight)

        # Publish the message
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: Linear: %.2f, Angular: %.2f' % (msg.linear.x, msg.angular.z))

def main(args=None):
    rclpy.init(args=args)  # Initialize the ROS2 Python client library

    # Create the node
    move_robot_node = MoveRobotNode()

    # Spin the node to keep it alive
    rclpy.spin(move_robot_node)

    # Clean up on exit
    move_robot_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()