// generated from rosidl_generator_py/resource/_idl_support.c.em
// with input from motor_interfaces:msg/MotorPowerCmd.idl
// generated code does not contain a copyright notice
#define NPY_NO_DEPRECATED_API NPY_1_7_API_VERSION
#include <Python.h>
#include <stdbool.h>
#ifndef _WIN32
# pragma GCC diagnostic push
# pragma GCC diagnostic ignored "-Wunused-function"
#endif
#include "numpy/ndarrayobject.h"
#ifndef _WIN32
# pragma GCC diagnostic pop
#endif
#include "rosidl_runtime_c/visibility_control.h"
#include "motor_interfaces/msg/detail/motor_power_cmd__struct.h"
#include "motor_interfaces/msg/detail/motor_power_cmd__functions.h"


ROSIDL_GENERATOR_C_EXPORT
bool motor_interfaces__msg__motor_power_cmd__convert_from_py(PyObject * _pymsg, void * _ros_message)
{
  // check that the passed message is of the expected Python class
  {
    char full_classname_dest[52];
    {
      char * class_name = NULL;
      char * module_name = NULL;
      {
        PyObject * class_attr = PyObject_GetAttrString(_pymsg, "__class__");
        if (class_attr) {
          PyObject * name_attr = PyObject_GetAttrString(class_attr, "__name__");
          if (name_attr) {
            class_name = (char *)PyUnicode_1BYTE_DATA(name_attr);
            Py_DECREF(name_attr);
          }
          PyObject * module_attr = PyObject_GetAttrString(class_attr, "__module__");
          if (module_attr) {
            module_name = (char *)PyUnicode_1BYTE_DATA(module_attr);
            Py_DECREF(module_attr);
          }
          Py_DECREF(class_attr);
        }
      }
      if (!class_name || !module_name) {
        return false;
      }
      snprintf(full_classname_dest, sizeof(full_classname_dest), "%s.%s", module_name, class_name);
    }
    assert(strncmp("motor_interfaces.msg._motor_power_cmd.MotorPowerCmd", full_classname_dest, 51) == 0);
  }
  motor_interfaces__msg__MotorPowerCmd * ros_message = _ros_message;
  {  // close_cmd_1
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_1");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_1 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_2
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_2");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_2 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_3
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_3");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_3 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_4
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_4");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_4 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_5
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_5");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_5 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_6
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_6");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_6 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_7
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_7");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_7 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_8
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_8");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_8 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_9
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_9");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_9 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_10
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_10");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_10 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_11
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_11");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_11 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }
  {  // close_cmd_12
    PyObject * field = PyObject_GetAttrString(_pymsg, "close_cmd_12");
    if (!field) {
      return false;
    }
    assert(PyLong_Check(field));
    ros_message->close_cmd_12 = (uint16_t)PyLong_AsUnsignedLong(field);
    Py_DECREF(field);
  }

  return true;
}

ROSIDL_GENERATOR_C_EXPORT
PyObject * motor_interfaces__msg__motor_power_cmd__convert_to_py(void * raw_ros_message)
{
  /* NOTE(esteve): Call constructor of MotorPowerCmd */
  PyObject * _pymessage = NULL;
  {
    PyObject * pymessage_module = PyImport_ImportModule("motor_interfaces.msg._motor_power_cmd");
    assert(pymessage_module);
    PyObject * pymessage_class = PyObject_GetAttrString(pymessage_module, "MotorPowerCmd");
    assert(pymessage_class);
    Py_DECREF(pymessage_module);
    _pymessage = PyObject_CallObject(pymessage_class, NULL);
    Py_DECREF(pymessage_class);
    if (!_pymessage) {
      return NULL;
    }
  }
  motor_interfaces__msg__MotorPowerCmd * ros_message = (motor_interfaces__msg__MotorPowerCmd *)raw_ros_message;
  {  // close_cmd_1
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_1);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_1", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_2
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_2);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_2", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_3
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_3);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_3", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_4
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_4);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_4", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_5
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_5);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_5", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_6
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_6);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_6", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_7
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_7);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_7", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_8
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_8);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_8", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_9
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_9);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_9", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_10
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_10);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_10", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_11
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_11);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_11", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }
  {  // close_cmd_12
    PyObject * field = NULL;
    field = PyLong_FromUnsignedLong(ros_message->close_cmd_12);
    {
      int rc = PyObject_SetAttrString(_pymessage, "close_cmd_12", field);
      Py_DECREF(field);
      if (rc) {
        return NULL;
      }
    }
  }

  // ownership of _pymessage is transferred to the caller
  return _pymessage;
}
