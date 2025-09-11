// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from motor_interfaces:msg/MotorPowerCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__STRUCT_HPP_
#define MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__motor_interfaces__msg__MotorPowerCmd __attribute__((deprecated))
#else
# define DEPRECATED__motor_interfaces__msg__MotorPowerCmd __declspec(deprecated)
#endif

namespace motor_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct MotorPowerCmd_
{
  using Type = MotorPowerCmd_<ContainerAllocator>;

  explicit MotorPowerCmd_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->close_cmd_1 = 0;
      this->close_cmd_2 = 0;
      this->close_cmd_3 = 0;
      this->close_cmd_4 = 0;
      this->close_cmd_5 = 0;
      this->close_cmd_6 = 0;
      this->close_cmd_7 = 0;
      this->close_cmd_8 = 0;
      this->close_cmd_9 = 0;
      this->close_cmd_10 = 0;
      this->close_cmd_11 = 0;
      this->close_cmd_12 = 0;
    }
  }

  explicit MotorPowerCmd_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->close_cmd_1 = 0;
      this->close_cmd_2 = 0;
      this->close_cmd_3 = 0;
      this->close_cmd_4 = 0;
      this->close_cmd_5 = 0;
      this->close_cmd_6 = 0;
      this->close_cmd_7 = 0;
      this->close_cmd_8 = 0;
      this->close_cmd_9 = 0;
      this->close_cmd_10 = 0;
      this->close_cmd_11 = 0;
      this->close_cmd_12 = 0;
    }
  }

  // field types and members
  using _close_cmd_1_type =
    uint16_t;
  _close_cmd_1_type close_cmd_1;
  using _close_cmd_2_type =
    uint16_t;
  _close_cmd_2_type close_cmd_2;
  using _close_cmd_3_type =
    uint16_t;
  _close_cmd_3_type close_cmd_3;
  using _close_cmd_4_type =
    uint16_t;
  _close_cmd_4_type close_cmd_4;
  using _close_cmd_5_type =
    uint16_t;
  _close_cmd_5_type close_cmd_5;
  using _close_cmd_6_type =
    uint16_t;
  _close_cmd_6_type close_cmd_6;
  using _close_cmd_7_type =
    uint16_t;
  _close_cmd_7_type close_cmd_7;
  using _close_cmd_8_type =
    uint16_t;
  _close_cmd_8_type close_cmd_8;
  using _close_cmd_9_type =
    uint16_t;
  _close_cmd_9_type close_cmd_9;
  using _close_cmd_10_type =
    uint16_t;
  _close_cmd_10_type close_cmd_10;
  using _close_cmd_11_type =
    uint16_t;
  _close_cmd_11_type close_cmd_11;
  using _close_cmd_12_type =
    uint16_t;
  _close_cmd_12_type close_cmd_12;

  // setters for named parameter idiom
  Type & set__close_cmd_1(
    const uint16_t & _arg)
  {
    this->close_cmd_1 = _arg;
    return *this;
  }
  Type & set__close_cmd_2(
    const uint16_t & _arg)
  {
    this->close_cmd_2 = _arg;
    return *this;
  }
  Type & set__close_cmd_3(
    const uint16_t & _arg)
  {
    this->close_cmd_3 = _arg;
    return *this;
  }
  Type & set__close_cmd_4(
    const uint16_t & _arg)
  {
    this->close_cmd_4 = _arg;
    return *this;
  }
  Type & set__close_cmd_5(
    const uint16_t & _arg)
  {
    this->close_cmd_5 = _arg;
    return *this;
  }
  Type & set__close_cmd_6(
    const uint16_t & _arg)
  {
    this->close_cmd_6 = _arg;
    return *this;
  }
  Type & set__close_cmd_7(
    const uint16_t & _arg)
  {
    this->close_cmd_7 = _arg;
    return *this;
  }
  Type & set__close_cmd_8(
    const uint16_t & _arg)
  {
    this->close_cmd_8 = _arg;
    return *this;
  }
  Type & set__close_cmd_9(
    const uint16_t & _arg)
  {
    this->close_cmd_9 = _arg;
    return *this;
  }
  Type & set__close_cmd_10(
    const uint16_t & _arg)
  {
    this->close_cmd_10 = _arg;
    return *this;
  }
  Type & set__close_cmd_11(
    const uint16_t & _arg)
  {
    this->close_cmd_11 = _arg;
    return *this;
  }
  Type & set__close_cmd_12(
    const uint16_t & _arg)
  {
    this->close_cmd_12 = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator> *;
  using ConstRawPtr =
    const motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__motor_interfaces__msg__MotorPowerCmd
    std::shared_ptr<motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__motor_interfaces__msg__MotorPowerCmd
    std::shared_ptr<motor_interfaces::msg::MotorPowerCmd_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MotorPowerCmd_ & other) const
  {
    if (this->close_cmd_1 != other.close_cmd_1) {
      return false;
    }
    if (this->close_cmd_2 != other.close_cmd_2) {
      return false;
    }
    if (this->close_cmd_3 != other.close_cmd_3) {
      return false;
    }
    if (this->close_cmd_4 != other.close_cmd_4) {
      return false;
    }
    if (this->close_cmd_5 != other.close_cmd_5) {
      return false;
    }
    if (this->close_cmd_6 != other.close_cmd_6) {
      return false;
    }
    if (this->close_cmd_7 != other.close_cmd_7) {
      return false;
    }
    if (this->close_cmd_8 != other.close_cmd_8) {
      return false;
    }
    if (this->close_cmd_9 != other.close_cmd_9) {
      return false;
    }
    if (this->close_cmd_10 != other.close_cmd_10) {
      return false;
    }
    if (this->close_cmd_11 != other.close_cmd_11) {
      return false;
    }
    if (this->close_cmd_12 != other.close_cmd_12) {
      return false;
    }
    return true;
  }
  bool operator!=(const MotorPowerCmd_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MotorPowerCmd_

// alias to use template instance with default allocator
using MotorPowerCmd =
  motor_interfaces::msg::MotorPowerCmd_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace motor_interfaces

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__STRUCT_HPP_
