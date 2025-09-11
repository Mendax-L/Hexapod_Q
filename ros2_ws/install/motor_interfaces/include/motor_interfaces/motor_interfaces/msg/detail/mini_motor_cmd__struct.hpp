// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from motor_interfaces:msg/MiniMotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__STRUCT_HPP_
#define MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__motor_interfaces__msg__MiniMotorCmd __attribute__((deprecated))
#else
# define DEPRECATED__motor_interfaces__msg__MiniMotorCmd __declspec(deprecated)
#endif

namespace motor_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct MiniMotorCmd_
{
  using Type = MiniMotorCmd_<ContainerAllocator>;

  explicit MiniMotorCmd_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->id = 0;
      this->angle = 0ll;
      this->speed = 0ul;
      this->mode = 0;
      this->iq = 0;
    }
  }

  explicit MiniMotorCmd_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->id = 0;
      this->angle = 0ll;
      this->speed = 0ul;
      this->mode = 0;
      this->iq = 0;
    }
  }

  // field types and members
  using _id_type =
    uint16_t;
  _id_type id;
  using _angle_type =
    int64_t;
  _angle_type angle;
  using _speed_type =
    uint32_t;
  _speed_type speed;
  using _mode_type =
    uint16_t;
  _mode_type mode;
  using _iq_type =
    int16_t;
  _iq_type iq;

  // setters for named parameter idiom
  Type & set__id(
    const uint16_t & _arg)
  {
    this->id = _arg;
    return *this;
  }
  Type & set__angle(
    const int64_t & _arg)
  {
    this->angle = _arg;
    return *this;
  }
  Type & set__speed(
    const uint32_t & _arg)
  {
    this->speed = _arg;
    return *this;
  }
  Type & set__mode(
    const uint16_t & _arg)
  {
    this->mode = _arg;
    return *this;
  }
  Type & set__iq(
    const int16_t & _arg)
  {
    this->iq = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator> *;
  using ConstRawPtr =
    const motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__motor_interfaces__msg__MiniMotorCmd
    std::shared_ptr<motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__motor_interfaces__msg__MiniMotorCmd
    std::shared_ptr<motor_interfaces::msg::MiniMotorCmd_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const MiniMotorCmd_ & other) const
  {
    if (this->id != other.id) {
      return false;
    }
    if (this->angle != other.angle) {
      return false;
    }
    if (this->speed != other.speed) {
      return false;
    }
    if (this->mode != other.mode) {
      return false;
    }
    if (this->iq != other.iq) {
      return false;
    }
    return true;
  }
  bool operator!=(const MiniMotorCmd_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct MiniMotorCmd_

// alias to use template instance with default allocator
using MiniMotorCmd =
  motor_interfaces::msg::MiniMotorCmd_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace motor_interfaces

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__STRUCT_HPP_
