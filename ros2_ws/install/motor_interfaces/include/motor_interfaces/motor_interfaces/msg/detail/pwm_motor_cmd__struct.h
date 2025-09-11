// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from motor_interfaces:msg/PwmMotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__STRUCT_H_
#define MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

/// Struct defined in msg/PwmMotorCmd in the package motor_interfaces.
typedef struct motor_interfaces__msg__PwmMotorCmd
{
  uint16_t id;
  uint16_t motion;
  uint16_t pwm;
} motor_interfaces__msg__PwmMotorCmd;

// Struct for a sequence of motor_interfaces__msg__PwmMotorCmd.
typedef struct motor_interfaces__msg__PwmMotorCmd__Sequence
{
  motor_interfaces__msg__PwmMotorCmd * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} motor_interfaces__msg__PwmMotorCmd__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // MOTOR_INTERFACES__MSG__DETAIL__PWM_MOTOR_CMD__STRUCT_H_
