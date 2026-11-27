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
        # Negatif kenar girilirse istegi reddet.
        if request.width < 0.0 or request.height < 0.0:
            response.area = 0.0
            response.success = False
            self.get_logger().warn(
                'Negatif kenar girilemez.')
        else:
            response.area = request.width * request.height
            response.success = True
            self.get_logger().info(
                f'{request.width} x {request.height} = {response.area}')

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
