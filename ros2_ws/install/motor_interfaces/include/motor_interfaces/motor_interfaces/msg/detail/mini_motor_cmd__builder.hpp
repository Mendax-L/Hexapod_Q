// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from motor_interfaces:msg/MiniMotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__BUILDER_HPP_
#define MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "motor_interfaces/msg/detail/mini_motor_cmd__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace motor_interfaces
{

namespace msg
{

namespace builder
{

class Init_MiniMotorCmd_iq
{
public:
  explicit Init_MiniMotorCmd_iq(::motor_interfaces::msg::MiniMotorCmd & msg)
  : msg_(msg)
  {}
  ::motor_interfaces::msg::MiniMotorCmd iq(::motor_interfaces::msg::MiniMotorCmd::_iq_type arg)
  {
    msg_.iq = std::move(arg);
    return std::move(msg_);
  }

private:
  ::motor_interfaces::msg::MiniMotorCmd msg_;
};

class Init_MiniMotorCmd_mode
{
public:
  explicit Init_MiniMotorCmd_mode(::motor_interfaces::msg::MiniMotorCmd & msg)
  : msg_(msg)
  {}
  Init_MiniMotorCmd_iq mode(::motor_interfaces::msg::MiniMotorCmd::_mode_type arg)
  {
    msg_.mode = std::move(arg);
    return Init_MiniMotorCmd_iq(msg_);
  }

private:
  ::motor_interfaces::msg::MiniMotorCmd msg_;
};

class Init_MiniMotorCmd_speed
{
public:
  explicit Init_MiniMotorCmd_speed(::motor_interfaces::msg::MiniMotorCmd & msg)
  : msg_(msg)
  {}
  Init_MiniMotorCmd_mode speed(::motor_interfaces::msg::MiniMotorCmd::_speed_type arg)
  {
    msg_.speed = std::move(arg);
    return Init_MiniMotorCmd_mode(msg_);
  }

private:
  ::motor_interfaces::msg::MiniMotorCmd msg_;
};

class Init_MiniMotorCmd_angle
{
public:
  explicit Init_MiniMotorCmd_angle(::motor_interfaces::msg::MiniMotorCmd & msg)
  : msg_(msg)
  {}
  Init_MiniMotorCmd_speed angle(::motor_interfaces::msg::MiniMotorCmd::_angle_type arg)
  {
    msg_.angle = std::move(arg);
    return Init_MiniMotorCmd_speed(msg_);
  }

private:
  ::motor_interfaces::msg::MiniMotorCmd msg_;
};

class Init_MiniMotorCmd_id
{
public:
  Init_MiniMotorCmd_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_MiniMotorCmd_angle id(::motor_interfaces::msg::MiniMotorCmd::_id_type arg)
  {
    msg_.id = std::move(arg);
    return Init_MiniMotorCmd_angle(msg_);
  }

private:
  ::motor_interfaces::msg::MiniMotorCmd msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::motor_interfaces::msg::MiniMotorCmd>()
{
  return motor_interfaces::msg::builder::Init_MiniMotorCmd_id();
}

}  // namespace motor_interfaces

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__BUILDER_HPP_
