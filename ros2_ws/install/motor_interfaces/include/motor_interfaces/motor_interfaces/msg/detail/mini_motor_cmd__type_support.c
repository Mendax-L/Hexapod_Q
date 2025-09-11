// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from motor_interfaces:msg/MiniMotorCmd.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "motor_interfaces/msg/detail/mini_motor_cmd__rosidl_typesupport_introspection_c.h"
#include "motor_interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "motor_interfaces/msg/detail/mini_motor_cmd__functions.h"
#include "motor_interfaces/msg/detail/mini_motor_cmd__struct.h"


#ifdef __cplusplus
extern "C"
{
#endif

void motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  motor_interfaces__msg__MiniMotorCmd__init(message_memory);
}

void motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_fini_function(void * message_memory)
{
  motor_interfaces__msg__MiniMotorCmd__fini(message_memory);
}

static rosidl_typesupport_introspection_c__MessageMember motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_message_member_array[5] = {
  {
    "id",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(motor_interfaces__msg__MiniMotorCmd, id),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "angle",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT64,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(motor_interfaces__msg__MiniMotorCmd, angle),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "speed",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT32,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(motor_interfaces__msg__MiniMotorCmd, speed),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "mode",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_UINT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(motor_interfaces__msg__MiniMotorCmd, mode),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "iq",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_INT16,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(motor_interfaces__msg__MiniMotorCmd, iq),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_message_members = {
  "motor_interfaces__msg",  // message namespace
  "MiniMotorCmd",  // message name
  5,  // number of fields
  sizeof(motor_interfaces__msg__MiniMotorCmd),
  motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_message_member_array,  // message members
  motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_init_function,  // function to initialize message memory (memory has to be allocated)
  motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_message_type_support_handle = {
  0,
  &motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_motor_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, motor_interfaces, msg, MiniMotorCmd)() {
  if (!motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_message_type_support_handle.typesupport_identifier) {
    motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &motor_interfaces__msg__MiniMotorCmd__rosidl_typesupport_introspection_c__MiniMotorCmd_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif
