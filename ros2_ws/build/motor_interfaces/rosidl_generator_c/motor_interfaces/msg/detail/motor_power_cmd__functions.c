// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from motor_interfaces:msg/MotorPowerCmd.idl
// generated code does not contain a copyright notice
#include "motor_interfaces/msg/detail/motor_power_cmd__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


bool
motor_interfaces__msg__MotorPowerCmd__init(motor_interfaces__msg__MotorPowerCmd * msg)
{
  if (!msg) {
    return false;
  }
  // close_cmd_1
  // close_cmd_2
  // close_cmd_3
  // close_cmd_4
  // close_cmd_5
  // close_cmd_6
  // close_cmd_7
  // close_cmd_8
  // close_cmd_9
  // close_cmd_10
  // close_cmd_11
  // close_cmd_12
  return true;
}

void
motor_interfaces__msg__MotorPowerCmd__fini(motor_interfaces__msg__MotorPowerCmd * msg)
{
  if (!msg) {
    return;
  }
  // close_cmd_1
  // close_cmd_2
  // close_cmd_3
  // close_cmd_4
  // close_cmd_5
  // close_cmd_6
  // close_cmd_7
  // close_cmd_8
  // close_cmd_9
  // close_cmd_10
  // close_cmd_11
  // close_cmd_12
}

bool
motor_interfaces__msg__MotorPowerCmd__are_equal(const motor_interfaces__msg__MotorPowerCmd * lhs, const motor_interfaces__msg__MotorPowerCmd * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // close_cmd_1
  if (lhs->close_cmd_1 != rhs->close_cmd_1) {
    return false;
  }
  // close_cmd_2
  if (lhs->close_cmd_2 != rhs->close_cmd_2) {
    return false;
  }
  // close_cmd_3
  if (lhs->close_cmd_3 != rhs->close_cmd_3) {
    return false;
  }
  // close_cmd_4
  if (lhs->close_cmd_4 != rhs->close_cmd_4) {
    return false;
  }
  // close_cmd_5
  if (lhs->close_cmd_5 != rhs->close_cmd_5) {
    return false;
  }
  // close_cmd_6
  if (lhs->close_cmd_6 != rhs->close_cmd_6) {
    return false;
  }
  // close_cmd_7
  if (lhs->close_cmd_7 != rhs->close_cmd_7) {
    return false;
  }
  // close_cmd_8
  if (lhs->close_cmd_8 != rhs->close_cmd_8) {
    return false;
  }
  // close_cmd_9
  if (lhs->close_cmd_9 != rhs->close_cmd_9) {
    return false;
  }
  // close_cmd_10
  if (lhs->close_cmd_10 != rhs->close_cmd_10) {
    return false;
  }
  // close_cmd_11
  if (lhs->close_cmd_11 != rhs->close_cmd_11) {
    return false;
  }
  // close_cmd_12
  if (lhs->close_cmd_12 != rhs->close_cmd_12) {
    return false;
  }
  return true;
}

bool
motor_interfaces__msg__MotorPowerCmd__copy(
  const motor_interfaces__msg__MotorPowerCmd * input,
  motor_interfaces__msg__MotorPowerCmd * output)
{
  if (!input || !output) {
    return false;
  }
  // close_cmd_1
  output->close_cmd_1 = input->close_cmd_1;
  // close_cmd_2
  output->close_cmd_2 = input->close_cmd_2;
  // close_cmd_3
  output->close_cmd_3 = input->close_cmd_3;
  // close_cmd_4
  output->close_cmd_4 = input->close_cmd_4;
  // close_cmd_5
  output->close_cmd_5 = input->close_cmd_5;
  // close_cmd_6
  output->close_cmd_6 = input->close_cmd_6;
  // close_cmd_7
  output->close_cmd_7 = input->close_cmd_7;
  // close_cmd_8
  output->close_cmd_8 = input->close_cmd_8;
  // close_cmd_9
  output->close_cmd_9 = input->close_cmd_9;
  // close_cmd_10
  output->close_cmd_10 = input->close_cmd_10;
  // close_cmd_11
  output->close_cmd_11 = input->close_cmd_11;
  // close_cmd_12
  output->close_cmd_12 = input->close_cmd_12;
  return true;
}

motor_interfaces__msg__MotorPowerCmd *
motor_interfaces__msg__MotorPowerCmd__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  motor_interfaces__msg__MotorPowerCmd * msg = (motor_interfaces__msg__MotorPowerCmd *)allocator.allocate(sizeof(motor_interfaces__msg__MotorPowerCmd), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(motor_interfaces__msg__MotorPowerCmd));
  bool success = motor_interfaces__msg__MotorPowerCmd__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
motor_interfaces__msg__MotorPowerCmd__destroy(motor_interfaces__msg__MotorPowerCmd * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    motor_interfaces__msg__MotorPowerCmd__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
motor_interfaces__msg__MotorPowerCmd__Sequence__init(motor_interfaces__msg__MotorPowerCmd__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  motor_interfaces__msg__MotorPowerCmd * data = NULL;

  if (size) {
    data = (motor_interfaces__msg__MotorPowerCmd *)allocator.zero_allocate(size, sizeof(motor_interfaces__msg__MotorPowerCmd), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = motor_interfaces__msg__MotorPowerCmd__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        motor_interfaces__msg__MotorPowerCmd__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
motor_interfaces__msg__MotorPowerCmd__Sequence__fini(motor_interfaces__msg__MotorPowerCmd__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      motor_interfaces__msg__MotorPowerCmd__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

motor_interfaces__msg__MotorPowerCmd__Sequence *
motor_interfaces__msg__MotorPowerCmd__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  motor_interfaces__msg__MotorPowerCmd__Sequence * array = (motor_interfaces__msg__MotorPowerCmd__Sequence *)allocator.allocate(sizeof(motor_interfaces__msg__MotorPowerCmd__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = motor_interfaces__msg__MotorPowerCmd__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
motor_interfaces__msg__MotorPowerCmd__Sequence__destroy(motor_interfaces__msg__MotorPowerCmd__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    motor_interfaces__msg__MotorPowerCmd__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
motor_interfaces__msg__MotorPowerCmd__Sequence__are_equal(const motor_interfaces__msg__MotorPowerCmd__Sequence * lhs, const motor_interfaces__msg__MotorPowerCmd__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!motor_interfaces__msg__MotorPowerCmd__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
motor_interfaces__msg__MotorPowerCmd__Sequence__copy(
  const motor_interfaces__msg__MotorPowerCmd__Sequence * input,
  motor_interfaces__msg__MotorPowerCmd__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(motor_interfaces__msg__MotorPowerCmd);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    motor_interfaces__msg__MotorPowerCmd * data =
      (motor_interfaces__msg__MotorPowerCmd *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!motor_interfaces__msg__MotorPowerCmd__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          motor_interfaces__msg__MotorPowerCmd__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!motor_interfaces__msg__MotorPowerCmd__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}
