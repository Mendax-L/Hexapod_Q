// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from motor_interfaces:msg/PwmMotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__STRUCT_HPP_
#define MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__motor_interfaces__msg__PwmMotorCmd __attribute__((deprecated))
#else
# define DEPRECATED__motor_interfaces__msg__PwmMotorCmd __declspec(deprecated)
#endif

namespace motor_interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct PwmMotorCmd_
{
  using Type = PwmMotorCmd_<ContainerAllocator>;

  explicit PwmMotorCmd_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->id = 0;
      this->motion = 0;
      this->pwm = 0;
    }
  }

  explicit PwmMotorCmd_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_alloc;
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->id = 0;
      this->motion = 0;
      this->pwm = 0;
    }
  }

  // field types and members
  using _id_type =
    uint16_t;
  _id_type id;
  using _motion_type =
    uint16_t;
  _motion_type motion;
  using _pwm_type =
    uint16_t;
  _pwm_type pwm;

  // setters for named parameter idiom
  Type & set__id(
    const uint16_t & _arg)
  {
    this->id = _arg;
    return *this;
  }
  Type & set__motion(
    const uint16_t & _arg)
  {
    this->motion = _arg;
    return *this;
  }
  Type & set__pwm(
    const uint16_t & _arg)
  {
    this->pwm = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator> *;
  using ConstRawPtr =
    const motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__motor_interfaces__msg__PwmMotorCmd
    std::shared_ptr<motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__motor_interfaces__msg__PwmMotorCmd
    std::shared_ptr<motor_interfaces::msg::PwmMotorCmd_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const PwmMotorCmd_ & other) const
  {
    if (this->id != other.id) {
      return false;
    }
    if (this->motion != other.motion) {
      return false;
    }
    if (this->pwm != other.pwm) {
      return false;
    }
    return true;
  }
  bool operator!=(const PwmMotorCmd_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct PwmMotorCmd_

// alias to use template instance with default allocator
using PwmMotorCmd =
  motor_interfaces::msg::PwmMotorCmd_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace motor_interfaces

#endif  // MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__STRUCT_HPP_
