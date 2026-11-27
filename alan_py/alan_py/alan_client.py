import argparse
import sys

import rclpy
from rclpy.node import Node
from rclpy.utilities import remove_ros_args

from alan_interfaces.srv import RectangleArea


class AlanIstemci(Node):
    def __init__(self):
        super().__init__('rectangle_area_client')
        self.cli = self.create_client(RectangleArea, 'rectangle_area')

    def istek_gonder(self, width, height):
        request = RectangleArea.Request()
        request.width = width
        request.height = height
        return self.cli.call_async(request)


def main(args=None):
    parser = argparse.ArgumentParser(
        description='Dikdortgenin alanini ROS 2 servisinden hesapla.')
    parser.add_argument('width', type=float, help='Genislik')
    parser.add_argument('height', type=float, help='Yukseklik')
    argv = sys.argv if args is None else [sys.argv[0], *args]
    kenarlar = parser.parse_args(remove_ros_args(args=argv)[1:])

    rclpy.init(args=args)
    node = AlanIstemci()
    try:
        if not node.cli.wait_for_service(timeout_sec=10.0):
            node.get_logger().error(
                'Servis bulunamadi. Once alan_server dugumunu baslatin.')
            return 1

        future = node.istek_gonder(kenarlar.width, kenarlar.height)
        rclpy.spin_until_future_complete(node, future, timeout_sec=10.0)
        if not future.done():
            node.get_logger().error('Servis yaniti zamaninda gelmedi.')
            return 1
        if future.exception() is not None:
            node.get_logger().error(f'Servis cagrisi basarisiz: {future.exception()}')
            return 1

        response = future.result()
        if not response.success:
            node.get_logger().warn(
                f'Istek reddedildi: width={kenarlar.width}, '
                f'height={kenarlar.height} | area={response.area} | success=False')
            return 1

        node.get_logger().info(
            f'{kenarlar.width} x {kenarlar.height} = {response.area} '
            '| success=True')
        return 0
    except KeyboardInterrupt:
        return 130
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    sys.exit(main())
