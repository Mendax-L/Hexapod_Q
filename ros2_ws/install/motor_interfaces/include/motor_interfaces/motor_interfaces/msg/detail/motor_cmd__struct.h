// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from motor_interfaces:msg/MotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__STRUCT_H_
#define MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'id_list'
// Member 'angle_list'
// Member 'speed_list'
#include "rosidl_runtime_c/primitives_sequence.h"

/// Struct defined in msg/MotorCmd in the package motor_interfaces.
typedef struct motor_interfaces__msg__MotorCmd
{
  rosidl_runtime_c__uint16__Sequence id_list;
  rosidl_runtime_c__float__Sequence angle_list;
  rosidl_runtime_c__float__Sequence speed_list;
} motor_interfaces__msg__MotorCmd;

// Struct for a sequence of motor_interfaces__msg__MotorCmd.
typedef struct motor_interfaces__msg__MotorCmd__Sequence
{
  motor_interfaces__msg__MotorCmd * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} motor_interfaces__msg__MotorCmd__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MOTOR_CMD__STRUCT_H_
