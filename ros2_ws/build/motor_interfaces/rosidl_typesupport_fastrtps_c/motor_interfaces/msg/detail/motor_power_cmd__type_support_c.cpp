// generated from rosidl_typesupport_fastrtps_c/resource/idl__type_support_c.cpp.em
// with input from motor_interfaces:msg/MotorPowerCmd.idl
// generated code does not contain a copyright notice
#include "motor_interfaces/msg/detail/motor_power_cmd__rosidl_typesupport_fastrtps_c.h"


#include <cassert>
#include <limits>
#include <string>
#include "rosidl_typesupport_fastrtps_c/identifier.h"
#include "rosidl_typesupport_fastrtps_c/wstring_conversion.hpp"
#include "rosidl_typesupport_fastrtps_cpp/message_type_support.h"
#include "motor_interfaces/msg/rosidl_typesupport_fastrtps_c__visibility_control.h"
#include "motor_interfaces/msg/detail/motor_power_cmd__struct.h"
#include "motor_interfaces/msg/detail/motor_power_cmd__functions.h"
#include "fastcdr/Cdr.h"

#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-parameter"
# ifdef __clang__
#  pragma clang diagnostic ignored "-Wdeprecated-register"
#  pragma clang diagnostic ignored "-Wreturn-type-c-linkage"
# endif
#endif
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif

// includes and forward declarations of message dependencies and their conversion functions

#if defined(__cplusplus)
extern "C"
{
#endif


// forward declare type support functions


using _MotorPowerCmd__ros_msg_type = motor_interfaces__msg__MotorPowerCmd;

static bool _MotorPowerCmd__cdr_serialize(
  const void * untyped_ros_message,
  eprosima::fastcdr::Cdr & cdr)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  const _MotorPowerCmd__ros_msg_type * ros_message = static_cast<const _MotorPowerCmd__ros_msg_type *>(untyped_ros_message);
  // Field name: close_cmd_1
  {
    cdr << ros_message->close_cmd_1;
  }

  // Field name: close_cmd_2
  {
    cdr << ros_message->close_cmd_2;
  }

  // Field name: close_cmd_3
  {
    cdr << ros_message->close_cmd_3;
  }

  // Field name: close_cmd_4
  {
    cdr << ros_message->close_cmd_4;
  }

  // Field name: close_cmd_5
  {
    cdr << ros_message->close_cmd_5;
  }

  // Field name: close_cmd_6
  {
    cdr << ros_message->close_cmd_6;
  }

  // Field name: close_cmd_7
  {
    cdr << ros_message->close_cmd_7;
  }

  // Field name: close_cmd_8
  {
    cdr << ros_message->close_cmd_8;
  }

  // Field name: close_cmd_9
  {
    cdr << ros_message->close_cmd_9;
  }

  // Field name: close_cmd_10
  {
    cdr << ros_message->close_cmd_10;
  }

  // Field name: close_cmd_11
  {
    cdr << ros_message->close_cmd_11;
  }

  // Field name: close_cmd_12
  {
    cdr << ros_message->close_cmd_12;
  }

  return true;
}

static bool _MotorPowerCmd__cdr_deserialize(
  eprosima::fastcdr::Cdr & cdr,
  void * untyped_ros_message)
{
  if (!untyped_ros_message) {
    fprintf(stderr, "ros message handle is null\n");
    return false;
  }
  _MotorPowerCmd__ros_msg_type * ros_message = static_cast<_MotorPowerCmd__ros_msg_type *>(untyped_ros_message);
  // Field name: close_cmd_1
  {
    cdr >> ros_message->close_cmd_1;
  }

  // Field name: close_cmd_2
  {
    cdr >> ros_message->close_cmd_2;
  }

  // Field name: close_cmd_3
  {
    cdr >> ros_message->close_cmd_3;
  }

  // Field name: close_cmd_4
  {
    cdr >> ros_message->close_cmd_4;
  }

  // Field name: close_cmd_5
  {
    cdr >> ros_message->close_cmd_5;
  }

  // Field name: close_cmd_6
  {
    cdr >> ros_message->close_cmd_6;
  }

  // Field name: close_cmd_7
  {
    cdr >> ros_message->close_cmd_7;
  }

  // Field name: close_cmd_8
  {
    cdr >> ros_message->close_cmd_8;
  }

  // Field name: close_cmd_9
  {
    cdr >> ros_message->close_cmd_9;
  }

  // Field name: close_cmd_10
  {
    cdr >> ros_message->close_cmd_10;
  }

  // Field name: close_cmd_11
  {
    cdr >> ros_message->close_cmd_11;
  }

  // Field name: close_cmd_12
  {
    cdr >> ros_message->close_cmd_12;
  }

  return true;
}  // NOLINT(readability/fn_size)

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_motor_interfaces
size_t get_serialized_size_motor_interfaces__msg__MotorPowerCmd(
  const void * untyped_ros_message,
  size_t current_alignment)
{
  const _MotorPowerCmd__ros_msg_type * ros_message = static_cast<const _MotorPowerCmd__ros_msg_type *>(untyped_ros_message);
  (void)ros_message;
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  (void)padding;
  (void)wchar_size;

  // field.name close_cmd_1
  {
    size_t item_size = sizeof(ros_message->close_cmd_1);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_2
  {
    size_t item_size = sizeof(ros_message->close_cmd_2);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_3
  {
    size_t item_size = sizeof(ros_message->close_cmd_3);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_4
  {
    size_t item_size = sizeof(ros_message->close_cmd_4);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_5
  {
    size_t item_size = sizeof(ros_message->close_cmd_5);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_6
  {
    size_t item_size = sizeof(ros_message->close_cmd_6);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_7
  {
    size_t item_size = sizeof(ros_message->close_cmd_7);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_8
  {
    size_t item_size = sizeof(ros_message->close_cmd_8);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_9
  {
    size_t item_size = sizeof(ros_message->close_cmd_9);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_10
  {
    size_t item_size = sizeof(ros_message->close_cmd_10);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_11
  {
    size_t item_size = sizeof(ros_message->close_cmd_11);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }
  // field.name close_cmd_12
  {
    size_t item_size = sizeof(ros_message->close_cmd_12);
    current_alignment += item_size +
      eprosima::fastcdr::Cdr::alignment(current_alignment, item_size);
  }

  return current_alignment - initial_alignment;
}

static uint32_t _MotorPowerCmd__get_serialized_size(const void * untyped_ros_message)
{
  return static_cast<uint32_t>(
    get_serialized_size_motor_interfaces__msg__MotorPowerCmd(
      untyped_ros_message, 0));
}

ROSIDL_TYPESUPPORT_FASTRTPS_C_PUBLIC_motor_interfaces
size_t max_serialized_size_motor_interfaces__msg__MotorPowerCmd(
  bool & full_bounded,
  bool & is_plain,
  size_t current_alignment)
{
  size_t initial_alignment = current_alignment;

  const size_t padding = 4;
  const size_t wchar_size = 4;
  size_t last_member_size = 0;
  (void)last_member_size;
  (void)padding;
  (void)wchar_size;

  full_bounded = true;
  is_plain = true;

  // member: close_cmd_1
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_2
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_3
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_4
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_5
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_6
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_7
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_8
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_9
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_10
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_11
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }
  // member: close_cmd_12
  {
    size_t array_size = 1;

    last_member_size = array_size * sizeof(uint16_t);
    current_alignment += array_size * sizeof(uint16_t) +
      eprosima::fastcdr::Cdr::alignment(current_alignment, sizeof(uint16_t));
  }

  size_t ret_val = current_alignment - initial_alignment;
  if (is_plain) {
    // All members are plain, and type is not empty.
    // We still need to check that the in-memory alignment
    // is the same as the CDR mandated alignment.
    using DataType = motor_interfaces__msg__MotorPowerCmd;
    is_plain =
      (
      offsetof(DataType, close_cmd_12) +
      last_member_size
      ) == ret_val;
  }

  return ret_val;
}

static size_t _MotorPowerCmd__max_serialized_size(char & bounds_info)
{
  bool full_bounded;
  bool is_plain;
  size_t ret_val;

  ret_val = max_serialized_size_motor_interfaces__msg__MotorPowerCmd(
    full_bounded, is_plain, 0);

  bounds_info =
    is_plain ? ROSIDL_TYPESUPPORT_FASTRTPS_PLAIN_TYPE :
    full_bounded ? ROSIDL_TYPESUPPORT_FASTRTPS_BOUNDED_TYPE : ROSIDL_TYPESUPPORT_FASTRTPS_UNBOUNDED_TYPE;
  return ret_val;
}


static message_type_support_callbacks_t __callbacks_MotorPowerCmd = {
  "motor_interfaces::msg",
  "MotorPowerCmd",
  _MotorPowerCmd__cdr_serialize,
  _MotorPowerCmd__cdr_deserialize,
  _MotorPowerCmd__get_serialized_size,
  _MotorPowerCmd__max_serialized_size
};

static rosidl_message_type_support_t _MotorPowerCmd__type_support = {
  rosidl_typesupport_fastrtps_c__identifier,
  &__callbacks_MotorPowerCmd,
  get_message_typesupport_handle_function,
};

const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_fastrtps_c, motor_interfaces, msg, MotorPowerCmd)() {
  return &_MotorPowerCmd__type_support;
}

#if defined(__cplusplus)
}
#endif
