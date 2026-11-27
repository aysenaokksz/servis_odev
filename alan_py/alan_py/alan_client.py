import sys

import rclpy
from rclpy.node import Node

from alan_interfaces.srv import RectangleArea


class AlanIstemci(Node):

    def __init__(self):
        super().__init__('rectangle_area_client')
        self.cli = self.create_client(RectangleArea, 'rectangle_area')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Servis bekleniyor...')

    def istek_gonder(self, width, height):
        request = RectangleArea.Request()
        request.width = width
        request.height = height
        return self.cli.call_async(request)


def main(args=None):
    rclpy.init(args=args)
    node = AlanIstemci()
    width = float(sys.argv[1])
    height = float(sys.argv[2])

    future = node.istek_gonder(width, height)
    rclpy.spin_until_future_complete(node, future)
    sonuc = future.result()

    node.get_logger().info(
        f'{width} x {height} = {sonuc.area} | success={sonuc.success}')
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
