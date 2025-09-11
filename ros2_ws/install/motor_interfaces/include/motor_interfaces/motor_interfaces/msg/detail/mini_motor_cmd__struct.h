// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from motor_interfaces:msg/MiniMotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__STRUCT_H_
#define MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/MiniMotorCmd in the package motor_interfaces.
typedef struct motor_interfaces__msg__MiniMotorCmd
{
  uint16_t id;
  int64_t angle;
  uint32_t speed;
  uint16_t mode;
  int16_t iq;
} motor_interfaces__msg__MiniMotorCmd;

// Struct for a sequence of motor_interfaces__msg__MiniMotorCmd.
typedef struct motor_interfaces__msg__MiniMotorCmd__Sequence
{
  motor_interfaces__msg__MiniMotorCmd * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} motor_interfaces__msg__MiniMotorCmd__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__STRUCT_H_
