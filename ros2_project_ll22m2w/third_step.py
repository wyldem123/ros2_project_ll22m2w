import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge


class colourIdentifier(Node):

    def __init__(self):
        super().__init__('third_step')
        self.bridge = CvBridge()

        self.green_found = False
        self.red_found = False
        self.blue_found = False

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

        mask_blue = cv2.inRange(hsv,
                                np.array([100,150,0]),
                                np.array([140,255,255]))

        # Check pixel count
        self.green_found = cv2.countNonZero(mask_green) > 500
        self.red_found = cv2.countNonZero(mask_red) > 500
        self.blue_found = cv2.countNonZero(mask_blue) > 500

        if self.green_found:
            print("Green detected")
        if self.red_found:
            print("Red detected")
        if self.blue_found:
            print("Blue detected")


def main():
    rclpy.init()
    node = colourIdentifier()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
