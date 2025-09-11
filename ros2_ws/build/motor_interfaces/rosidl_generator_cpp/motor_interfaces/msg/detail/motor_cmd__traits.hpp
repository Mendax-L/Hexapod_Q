// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from motor_interfaces:msg/MotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__TRAITS_HPP_
#define MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "motor_interfaces/msg/detail/motor_cmd__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace motor_interfaces
{

namespace msg
{

inline void to_flow_style_yaml(
  const MotorCmd & msg,
  std::ostream & out)
{
  out << "{";
  // member: id_list
  {
    if (msg.id_list.size() == 0) {
      out << "id_list: []";
    } else {
      out << "id_list: [";
      size_t pending_items = msg.id_list.size();
      for (auto item : msg.id_list) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: angle_list
  {
    if (msg.angle_list.size() == 0) {
      out << "angle_list: []";
    } else {
      out << "angle_list: [";
      size_t pending_items = msg.angle_list.size();
      for (auto item : msg.angle_list) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
    out << ", ";
  }

  // member: speed_list
  {
    if (msg.speed_list.size() == 0) {
      out << "speed_list: []";
    } else {
      out << "speed_list: [";
      size_t pending_items = msg.speed_list.size();
      for (auto item : msg.speed_list) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const MotorCmd & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: id_list
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.id_list.size() == 0) {
      out << "id_list: []\n";
    } else {
      out << "id_list:\n";
      for (auto item : msg.id_list) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: angle_list
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.angle_list.size() == 0) {
      out << "angle_list: []\n";
    } else {
      out << "angle_list:\n";
      for (auto item : msg.angle_list) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }

  // member: speed_list
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.speed_list.size() == 0) {
      out << "speed_list: []\n";
    } else {
      out << "speed_list:\n";
      for (auto item : msg.speed_list) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const MotorCmd & msg, bool use_flow_style = false)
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
  const motor_interfaces::msg::MotorCmd & msg,
  std::ostream & out, size_t indentation = 0)
{
  motor_interfaces::msg::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use motor_interfaces::msg::to_yaml() instead")]]
inline std::string to_yaml(const motor_interfaces::msg::MotorCmd & msg)
{
  return motor_interfaces::msg::to_yaml(msg);
}

template<>
inline const char * data_type<motor_interfaces::msg::MotorCmd>()
{
  return "motor_interfaces::msg::MotorCmd";
}

template<>
inline const char * name<motor_interfaces::msg::MotorCmd>()
{
  return "motor_interfaces/msg/MotorCmd";
}

template<>
struct has_fixed_size<motor_interfaces::msg::MotorCmd>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<motor_interfaces::msg::MotorCmd>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<motor_interfaces::msg::MotorCmd>
  : std::true_type {};

}  // namespace rosidl_generator_traits

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__TRAITS_HPP_
