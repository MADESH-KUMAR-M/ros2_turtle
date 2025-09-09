# Import necessary ROS 2 and action-related libraries
import rclpy
from rclpy.action import ActionClient
from rclpy.node import Node

# Import the action definition from the turtlesim package
from turtlesim.action import RotateAbsolute

class RotateAbsoluteActionClient(Node):
    """
    A ROS 2 node that acts as an action client for the turtlesim
    RotateAbsolute action.
    """

    def __init__(self):
        """
        Initializes the node, action client, and logger.
        """
        # Initialize the parent Node class with a unique name
        super().__init__('rotate_absolute_action_client')
        
        # Create an action client.
        # Arguments are:
        #   - self: The node to which the client is attached.
        #   - RotateAbsolute: The type of the action.
        #   - '/turtle1/rotate_absolute': The name of the action server to connect to.
        self._action_client = ActionClient(self, RotateAbsolute, '/turtle1/rotate_absolute')
        self.get_logger().info('Action client initialized.')

    def send_goal(self, theta):
        """
        Sends a goal to the action server to rotate the turtle.

        Args:
            theta (float): The target absolute orientation in radians.
        """
        # Create a goal message instance
        goal_msg = RotateAbsolute.Goal()
        goal_msg.theta = theta

        # Wait for the action server to become available
        self.get_logger().info('Waiting for action server...')
        self._action_client.wait_for_server()

        self.get_logger().info(f'Sending goal request with theta = {theta}...')
        
        # Send the goal asynchronously.
        # The `feedback_callback` is registered to receive updates during execution.
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg,
            feedback_callback=self.feedback_callback)

        # Register a callback to be executed when the future is complete (i.e., when the server has accepted or rejected the goal).
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        """
        Callback function for when the server responds to the goal request.
        """
        # Get the goal handle from the future
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().info('Goal rejected :(')
            return

        self.get_logger().info('Goal accepted :)')

        # Request the result of the action asynchronously
        self._get_result_future = goal_handle.get_result_async()
        # Register a callback for when the result is available
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        """
        Callback function for when the action has finished and the result is available.
        """
        # Get the result from the future
        result = future.result().result
        self.get_logger().info(f'Result: delta = {result.delta}')
        
        # Shutdown rclpy after the action is complete
        rclpy.shutdown()

    def feedback_callback(self, feedback_msg):
        """
        Callback function to receive feedback during the action's execution.
        """
        feedback = feedback_msg.feedback
        self.get_logger().info(f'Received feedback: remaining angle = {feedback.remaining}')


def main(args=None):
    """
    Main function to initialize rclpy, create the node, send the goal, and spin.
    """
    # Initialize the ROS 2 Python client library
    rclpy.init(args=args)

    # Create an instance of our action client node
    action_client = RotateAbsoluteActionClient()

    # Send a goal to rotate the turtle to 90 degrees (pi/2 radians)
    # You can change this value to any angle in radians.
    action_client.send_goal(3.14)

    # Spin the node so it can process callbacks
    rclpy.spin(action_client)


if __name__ == '__main__':
    main()