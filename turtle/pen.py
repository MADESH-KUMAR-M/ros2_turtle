import rclpy
from rclpy.node import Node
from turtlesim.srv import SetPen

class PenClient(Node):
    def __init__(self):
        super().__init__("pen_client")

        self.client = self.create_client(SetPen, 'turtle1/set_pen')
        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Service not available, waiting ...")

        self.request = SetPen.Request()
#turtlesim/srv/SetPen 
# uint8 r
# uint8 g
# uint8 b
# uint8 width
# uint8 off

        self.send_request()

    def send_request(self):
        self.request.r = 255
        self.request.g = 0
        self.request.b  = 0
        self.request.width = 5
        self.request.off = 1

        future = self.client.call_async(self.request)
        # future.add_done_callback(self.callback)

    # def callback(self, future):
    #     try:
    #         reponse = future.result()
    #         self.get_logger().info("Pen Service called success..")
    #     except Exception as e:
    #         self.get_logger().error(f"Service call failed: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = PenClient()
    rclpy.spin_once(node  , timeout_sec=2)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()