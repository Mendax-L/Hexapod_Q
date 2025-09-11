// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from motor_interfaces:msg/MotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__BUILDER_HPP_
#define MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "motor_interfaces/msg/detail/motor_cmd__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace motor_interfaces
{

namespace msg
{

namespace builder
{

class Init_MotorCmd_speed_list
{
public:
  explicit Init_MotorCmd_speed_list(::motor_interfaces::msg::MotorCmd & msg)
  : msg_(msg)
  {}
  ::motor_interfaces::msg::MotorCmd speed_list(::motor_interfaces::msg::MotorCmd::_speed_list_type arg)
  {
    msg_.speed_list = std::move(arg);
    return std::move(msg_);
  }

private:
  ::motor_interfaces::msg::MotorCmd msg_;
};

class Init_MotorCmd_angle_list
{
public:
  explicit Init_MotorCmd_angle_list(::motor_interfaces::msg::MotorCmd & msg)
  : msg_(msg)
  {}
  Init_MotorCmd_speed_list angle_list(::motor_interfaces::msg::MotorCmd::_angle_list_type arg)
  {
    msg_.angle_list = std::move(arg);
    return Init_MotorCmd_speed_list(msg_);
  }

private:
  ::motor_interfaces::msg::MotorCmd msg_;
};

class Init_MotorCmd_id_list
{
public:
  Init_MotorCmd_id_list()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MotorCmd_angle_list id_list(::motor_interfaces::msg::MotorCmd::_id_list_type arg)
  {
    msg_.id_list = std::move(arg);
    return Init_MotorCmd_angle_list(msg_);
  }

private:
  ::motor_interfaces::msg::MotorCmd msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::motor_interfaces::msg::MotorCmd>()
{
  return motor_interfaces::msg::builder::Init_MotorCmd_id_list();
}

}  // namespace motor_interfaces

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__BUILDER_HPP_
