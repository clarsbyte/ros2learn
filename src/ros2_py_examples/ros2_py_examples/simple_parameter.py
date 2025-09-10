import rclpy
from rclpy.node import Node
from rcl_interfaces.msg import SetParametersResult
from rclpy.parameter import Parameter

class SimpleParameterNode(Node):
    def __init__(self):
        super().__init__('simple_parameter_node')
        self.declare_parameter('simple_int_param', 28)
        self.declare_parameter('simple_string_param', 'Hello ROS 2')

        self.add_on_set_parameters_callback(self.parameter_callback) # When any paramater is changed

    def parameter_callback(self, params):
        result = SetParametersResult()

        for param in params:
            if param.name == 'simple_int_param' and param.type_ == Parameter.Type.INTEGER:
                self.get_logger().info(f"Changed integer parameter: {param.value}")
                result.successful = True
            elif param.name == 'simple_string_param' and param.type_ == Parameter.Type.STRING:
                self.get_logger().info(f"Changed string parameter: {param.value}")
                result.successful = True

        return result
    
def main():
    rclpy.init()
    node = SimpleParameterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()