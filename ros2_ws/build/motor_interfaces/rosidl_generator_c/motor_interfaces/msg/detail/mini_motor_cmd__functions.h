// generated from rosidl_generator_c/resource/idl__functions.h.em
// with input from motor_interfaces:msg/MiniMotorCmd.idl
// generated code does not contain a copyright notice

#ifndef MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__FUNCTIONS_H_
#define MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__FUNCTIONS_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stdlib.h>

#include "rosidl_runtime_c/visibility_control.h"
#include "motor_interfaces/msg/rosidl_generator_c__visibility_control.h"

#include "motor_interfaces/msg/detail/mini_motor_cmd__struct.h"

/// Initialize msg/MiniMotorCmd message.
/**
 * If the init function is called twice for the same message without
 * calling fini inbetween previously allocated memory will be leaked.
 * \param[in,out] msg The previously allocated message pointer.
 * Fields without a default value will not be initialized by this function.
 * You might want to call memset(msg, 0, sizeof(
 * motor_interfaces__msg__MiniMotorCmd
 * )) before or use
 * motor_interfaces__msg__MiniMotorCmd__create()
 * to allocate and initialize the message.
 * \return true if initialization was successful, otherwise false
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
bool
motor_interfaces__msg__MiniMotorCmd__init(motor_interfaces__msg__MiniMotorCmd * msg);

/// Finalize msg/MiniMotorCmd message.
/**
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
void
motor_interfaces__msg__MiniMotorCmd__fini(motor_interfaces__msg__MiniMotorCmd * msg);

/// Create msg/MiniMotorCmd message.
/**
 * It allocates the memory for the message, sets the memory to zero, and
 * calls
 * motor_interfaces__msg__MiniMotorCmd__init().
 * \return The pointer to the initialized message if successful,
 * otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
motor_interfaces__msg__MiniMotorCmd *
motor_interfaces__msg__MiniMotorCmd__create();

/// Destroy msg/MiniMotorCmd message.
/**
 * It calls
 * motor_interfaces__msg__MiniMotorCmd__fini()
 * and frees the memory of the message.
 * \param[in,out] msg The allocated message pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
void
motor_interfaces__msg__MiniMotorCmd__destroy(motor_interfaces__msg__MiniMotorCmd * msg);

/// Check for msg/MiniMotorCmd message equality.
/**
 * \param[in] lhs The message on the left hand size of the equality operator.
 * \param[in] rhs The message on the right hand size of the equality operator.
 * \return true if messages are equal, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
bool
motor_interfaces__msg__MiniMotorCmd__are_equal(const motor_interfaces__msg__MiniMotorCmd * lhs, const motor_interfaces__msg__MiniMotorCmd * rhs);

/// Copy a msg/MiniMotorCmd message.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source message pointer.
 * \param[out] output The target message pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer is null
 *   or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
bool
motor_interfaces__msg__MiniMotorCmd__copy(
  const motor_interfaces__msg__MiniMotorCmd * input,
  motor_interfaces__msg__MiniMotorCmd * output);

/// Initialize array of msg/MiniMotorCmd messages.
/**
 * It allocates the memory for the number of elements and calls
 * motor_interfaces__msg__MiniMotorCmd__init()
 * for each element of the array.
 * \param[in,out] array The allocated array pointer.
 * \param[in] size The size / capacity of the array.
 * \return true if initialization was successful, otherwise false
 * If the array pointer is valid and the size is zero it is guaranteed
 # to return true.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
bool
motor_interfaces__msg__MiniMotorCmd__Sequence__init(motor_interfaces__msg__MiniMotorCmd__Sequence * array, size_t size);

/// Finalize array of msg/MiniMotorCmd messages.
/**
 * It calls
 * motor_interfaces__msg__MiniMotorCmd__fini()
 * for each element of the array and frees the memory for the number of
 * elements.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
void
motor_interfaces__msg__MiniMotorCmd__Sequence__fini(motor_interfaces__msg__MiniMotorCmd__Sequence * array);

/// Create array of msg/MiniMotorCmd messages.
/**
 * It allocates the memory for the array and calls
 * motor_interfaces__msg__MiniMotorCmd__Sequence__init().
 * \param[in] size The size / capacity of the array.
 * \return The pointer to the initialized array if successful, otherwise NULL
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
motor_interfaces__msg__MiniMotorCmd__Sequence *
motor_interfaces__msg__MiniMotorCmd__Sequence__create(size_t size);

/// Destroy array of msg/MiniMotorCmd messages.
/**
 * It calls
 * motor_interfaces__msg__MiniMotorCmd__Sequence__fini()
 * on the array,
 * and frees the memory of the array.
 * \param[in,out] array The initialized array pointer.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
void
motor_interfaces__msg__MiniMotorCmd__Sequence__destroy(motor_interfaces__msg__MiniMotorCmd__Sequence * array);

/// Check for msg/MiniMotorCmd message array equality.
/**
 * \param[in] lhs The message array on the left hand size of the equality operator.
 * \param[in] rhs The message array on the right hand size of the equality operator.
 * \return true if message arrays are equal in size and content, otherwise false.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
bool
motor_interfaces__msg__MiniMotorCmd__Sequence__are_equal(const motor_interfaces__msg__MiniMotorCmd__Sequence * lhs, const motor_interfaces__msg__MiniMotorCmd__Sequence * rhs);

/// Copy an array of msg/MiniMotorCmd messages.
/**
 * This functions performs a deep copy, as opposed to the shallow copy that
 * plain assignment yields.
 *
 * \param[in] input The source array pointer.
 * \param[out] output The target array pointer, which must
 *   have been initialized before calling this function.
 * \return true if successful, or false if either pointer
 *   is null or memory allocation fails.
 */
ROSIDL_GENERATOR_C_PUBLIC_motor_interfaces
bool
motor_interfaces__msg__MiniMotorCmd__Sequence__copy(
  const motor_interfaces__msg__MiniMotorCmd__Sequence * input,
  motor_interfaces__msg__MiniMotorCmd__Sequence * output);

#ifdef __cplusplus
}
#endif

#endif  // MOTOR_INTERFACES__MSG__DETAIL__MINI_MOTOR_CMD__FUNCTIONS_H_
