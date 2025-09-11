// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from motor_interfaces:msg/MotorPowerCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__TRAITS_HPP_
#define MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "motor_interfaces/msg/detail/motor_power_cmd__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace motor_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const MotorPowerCmd & msg,
  std::ostream & out)
{
  out << "{";
  // member: close_cmd_1
  {
    out << "close_cmd_1: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_1, out);
    out << ", ";
  }

  // member: close_cmd_2
  {
    out << "close_cmd_2: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_2, out);
    out << ", ";
  }

  // member: close_cmd_3
  {
    out << "close_cmd_3: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_3, out);
    out << ", ";
  }

  // member: close_cmd_4
  {
    out << "close_cmd_4: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_4, out);
    out << ", ";
  }

  // member: close_cmd_5
  {
    out << "close_cmd_5: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_5, out);
    out << ", ";
  }

  // member: close_cmd_6
  {
    out << "close_cmd_6: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_6, out);
    out << ", ";
  }

  // member: close_cmd_7
  {
    out << "close_cmd_7: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_7, out);
    out << ", ";
  }

  // member: close_cmd_8
  {
    out << "close_cmd_8: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_8, out);
    out << ", ";
  }

  // member: close_cmd_9
  {
    out << "close_cmd_9: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_9, out);
    out << ", ";
  }

  // member: close_cmd_10
  {
    out << "close_cmd_10: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_10, out);
    out << ", ";
  }

  // member: close_cmd_11
  {
    out << "close_cmd_11: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_11, out);
    out << ", ";
  }

  // member: close_cmd_12
  {
    out << "close_cmd_12: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_12, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MotorPowerCmd & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: close_cmd_1
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_1: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_1, out);
    out << "\n";
  }

  // member: close_cmd_2
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_2: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_2, out);
    out << "\n";
  }

  // member: close_cmd_3
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_3: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_3, out);
    out << "\n";
  }

  // member: close_cmd_4
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_4: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_4, out);
    out << "\n";
  }

  // member: close_cmd_5
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_5: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_5, out);
    out << "\n";
  }

  // member: close_cmd_6
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_6: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_6, out);
    out << "\n";
  }

  // member: close_cmd_7
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_7: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_7, out);
    out << "\n";
  }

  // member: close_cmd_8
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_8: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_8, out);
    out << "\n";
  }

  // member: close_cmd_9
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_9: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_9, out);
    out << "\n";
  }

  // member: close_cmd_10
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_10: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_10, out);
    out << "\n";
  }

  // member: close_cmd_11
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_11: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_11, out);
    out << "\n";
  }

  // member: close_cmd_12
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "close_cmd_12: ";
    rosidl_generator_traits::value_to_yaml(msg.close_cmd_12, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MotorPowerCmd & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace msg

}  // namespace motor_interfaces

namespace rosidl_generator_traits
{

[[deprecated("use motor_interfaces::msg::to_block_style_yaml() instead")]]
inline void to_yaml(
  const motor_interfaces::msg::MotorPowerCmd & msg,
  std::ostream & out, size_t indentation = 0)
{
  motor_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use motor_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const motor_interfaces::msg::MotorPowerCmd & msg)
{
  return motor_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<motor_interfaces::msg::MotorPowerCmd>()
{
  return "motor_interfaces::msg::MotorPowerCmd";
}

template<>
inline const char * name<motor_interfaces::msg::MotorPowerCmd>()
{
  return "motor_interfaces/msg/MotorPowerCmd";
}

template<>
struct has_fixed_size<motor_interfaces::msg::MotorPowerCmd>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<motor_interfaces::msg::MotorPowerCmd>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<motor_interfaces::msg::MotorPowerCmd>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__TRAITS_HPP_
