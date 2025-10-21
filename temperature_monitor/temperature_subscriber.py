import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class TemperatureSubscriber(Node):
    def __init__(self):
        super().__init__('temperature_subscriber')
        self.subscription = self.create_subscription(Float32, 'temperature', self.listener_callback, 10)
        self.subscription  # prevent unused variable warning
        self.get_logger().info('Temperature Subscriber started.')

    def listener_callback(self, msg):
        temp = msg.data
        status = "Normal"
        if temp > 40 and temp <= 50:
            status = "Panas"
        elif temp > 50:
            status = "Bahaya"

        self.get_logger().info(f"Temperature: {temp:.2f} °C | Status: {status}")

def main(args=None):
    rclpy.init(args=args)
    node = TemperatureSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
