// generated from rosidl_generator_cpp/resource/idl__builder.hpp.em
// with input from motor_interfaces:msg/PwmMotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__BUILDER_HPP_
#define MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__BUILDER_HPP_

#include <algorithm>
#include <utility>

#include "motor_interfaces/msg/detail/pwm_motor_cmd__struct.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


namespace motor_interfaces
{

namespace msg
{

namespace builder
{

class Init_PwmMotorCmd_pwm
{
public:
  explicit Init_PwmMotorCmd_pwm(::motor_interfaces::msg::PwmMotorCmd & msg)
  : msg_(msg)
  {}
  ::motor_interfaces::msg::PwmMotorCmd pwm(::motor_interfaces::msg::PwmMotorCmd::_pwm_type arg)
  {
    msg_.pwm = std::move(arg);
    return std::move(msg_);
  }

private:
  ::motor_interfaces::msg::PwmMotorCmd msg_;
};

class Init_PwmMotorCmd_motion
{
public:
  explicit Init_PwmMotorCmd_motion(::motor_interfaces::msg::PwmMotorCmd & msg)
  : msg_(msg)
  {}
  Init_PwmMotorCmd_pwm motion(::motor_interfaces::msg::PwmMotorCmd::_motion_type arg)
  {
    msg_.motion = std::move(arg);
    return Init_PwmMotorCmd_pwm(msg_);
  }

private:
  ::motor_interfaces::msg::PwmMotorCmd msg_;
};

class Init_PwmMotorCmd_id
{
public:
  Init_PwmMotorCmd_id()
  : msg_(::rosidl_runtime_cpp::MessageInitialization::SKIP)
  {}
  Init_PwmMotorCmd_motion id(::motor_interfaces::msg::PwmMotorCmd::_id_type arg)
  {
    msg_.id = std::move(arg);
    return Init_PwmMotorCmd_motion(msg_);
  }

private:
  ::motor_interfaces::msg::PwmMotorCmd msg_;
};

}  // namespace builder

}  // namespace msg

template<typename MessageType>
auto build();

template<>
inline
auto build<::motor_interfaces::msg::PwmMotorCmd>()
{
  return motor_interfaces::msg::builder::Init_PwmMotorCmd_id();
}

}  // namespace motor_interfaces

#endif  // MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__BUILDER_HPP_
