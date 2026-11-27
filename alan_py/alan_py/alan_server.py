import math

import rclpy
from rclpy.node import Node

from alan_interfaces.srv import RectangleArea


class AlanSunucu(Node):
    def __init__(self):
        super().__init__('rectangle_area_server')
        self.srv = self.create_service(
            RectangleArea, 'rectangle_area', self.alan_hesapla)
        self.get_logger().info('RectangleArea servisi hazir: /rectangle_area')

    def alan_hesapla(self, request, response):
        width = request.width
        height = request.height
        response.area = 0.0
        response.success = False

        # Bonus: negatif kenarlari sunucuda reddet.
        if (not math.isfinite(width) or not math.isfinite(height)
                or width < 0.0 or height < 0.0):
            self.get_logger().warn(
                f'Istek reddedildi: width={width}, height={height}. '
                'Kenarlar negatif olmayan sonlu sayilar olmali.')
            return response

        area = width * height
        if not math.isfinite(area):
            self.get_logger().warn('Istek reddedildi: alan sayisal siniri asti.')
            return response

        response.area = area
        response.success = True
        self.get_logger().info(
            f'Alan: {width} x {height} = {area} | success=True')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = AlanSunucu()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
