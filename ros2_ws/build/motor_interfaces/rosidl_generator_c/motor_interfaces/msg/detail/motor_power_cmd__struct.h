// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from motor_interfaces:msg/MotorPowerCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__STRUCT_H_
#define MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/MotorPowerCmd in the package motor_interfaces.
typedef struct motor_interfaces__msg__MotorPowerCmd
{
  uint16_t close_cmd_1;
  uint16_t close_cmd_2;
  uint16_t close_cmd_3;
  uint16_t close_cmd_4;
  uint16_t close_cmd_5;
  uint16_t close_cmd_6;
  uint16_t close_cmd_7;
  uint16_t close_cmd_8;
  uint16_t close_cmd_9;
  uint16_t close_cmd_10;
  uint16_t close_cmd_11;
  uint16_t close_cmd_12;
} motor_interfaces__msg__MotorPowerCmd;

// Struct for a sequence of motor_interfaces__msg__MotorPowerCmd.
typedef struct motor_interfaces__msg__MotorPowerCmd__Sequence
{
  motor_interfaces__msg__MotorPowerCmd * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} motor_interfaces__msg__MotorPowerCmd__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MOTOR_POWER_CMD__STRUCT_H_
