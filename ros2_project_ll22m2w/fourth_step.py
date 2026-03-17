import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import Twist
from cv_bridge import CvBridge


class colourFollower(Node):

    def __init__(self):
        super().__init__('fourth_step')

        self.bridge = CvBridge()

        self.cmd_pub = self.create_publisher(Twist, 'cmd_vel', 10)

        self.subscription = self.create_subscription(
            Image,
            'camera/image_raw',
            self.callback,
            10
        )

    def callback(self, data):
        cv_image = self.bridge.imgmsg_to_cv2(data, "bgr8")
        hsv = cv2.cvtColor(cv_image, cv2.COLOR_BGR2HSV)

        mask_green = cv2.inRange(hsv,
                                 np.array([40,50,50]),
                                 np.array([80,255,255]))

        mask_red1 = cv2.inRange(hsv,
                                np.array([0,120,70]),
                                np.array([10,255,255]))
        mask_red2 = cv2.inRange(hsv,
                                np.array([170,120,70]),
                                np.array([180,255,255]))
        mask_red = mask_red1 + mask_red2

        twist = Twist()

        if cv2.countNonZero(mask_red) > 500:
            twist.linear.x = 0.0
            twist.angular.z = 0.0
            print("Red detected → STOP")

        elif cv2.countNonZero(mask_green) > 500:
            twist.linear.x = 0.2
            twist.angular.z = 0.0
            print("Following green")

        else:
            twist.linear.x = 0.0
            twist.angular.z = 0.3  # search

        self.cmd_pub.publish(twist)


def main():
    rclpy.init()
    node = colourFollower()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
    cv2.destroyAllWindows()


if __name__ == '__main__':
    main()