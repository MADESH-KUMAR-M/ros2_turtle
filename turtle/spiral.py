import rclpy ## ROS2 python client library
from rclpy.node import Node 
from geometry_msgs.msg import Twist ## Message type used for publishing

class MoveTurtle(Node):
    def __init__(self):
        super().__init__('move_turtle')
        self.publisher_ = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        timer_period = 0.1
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.angular_speed = 1.0   # 180 deg (3.14 radian) in one second
        self.linear_speed = 0.2

## (0.0, 0.0) point at bottom left of window
# (5.5 , 5.5) center point in window 
## (11.08 , 11.08 ) point at top right of window
## 11 units is total size of turtle window

    def timer_callback(self):
        msg = Twist() # Create an object for the message type   
        msg.linear.x = self.linear_speed
        msg.angular.z = self.angular_speed
        self.publisher_.publish(msg)

        self.linear_speed += 0.01
        # self.angular_speed += 0.01

def main(args=None):
    rclpy.init(args=args)
    move_turtle = MoveTurtle()
    try:
        rclpy.spin(move_turtle)
    except KeyboardInterrupt:
        pass
    move_turtle.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()