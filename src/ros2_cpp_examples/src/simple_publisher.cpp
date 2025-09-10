#include <rclcpp/rclcpp.hpp>
#include <std_msgs/msg/string.hpp>

class SimplePublisher : public rclcpp::Node{
public: 
// Constructor
    SimplePublisher() : Node("simple_publisher"), counter_(0)
    {
        pub_ = create_publisher<>();
    }
private:
    unsigned int counter_;
    rclcpp::Publisher<std_msgs::msg::String>::SharedPtr pub_;
}