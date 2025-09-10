import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class SimpleSubscriber(Node):
    def __init__(self):
        super().__init__("simple_subscriber")
        self.sub = self.create_subscription(String, 'chatter', self.msgCallback, 10) # callback function -> after execution

    def msgCallback(self, msg): # receive input then get msg
        self.get_logger().info("Received message: {}".format(msg.data))

def main():
    rclpy.init()
    node = SimpleSubscriber()
    rclpy.spin(node) # keep up and running
    node.destroy_node() # when terminated aka ctrl c
    rclpy.shutdown() 

if __name__ == '__main__':
    main()