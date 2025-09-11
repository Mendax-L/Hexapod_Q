# generated from rosidl_generator_py/resource/_idl.py.em
# with input from motor_interfaces:msg/MotorPowerCmd.idl
# generated code does not contain a copyright notice


# Import statements for member types

import builtins  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_MotorPowerCmd(type):
    """Metaclass of message 'MotorPowerCmd'."""

    _CREATE_ROS_MESSAGE = None
    _CONVERT_FROM_PY = None
    _CONVERT_TO_PY = None
    _DESTROY_ROS_MESSAGE = None
    _TYPE_SUPPORT = None

    __constants = {
    }

    @classmethod
    def __import_type_support__(cls):
        try:
            from rosidl_generator_py import import_type_support
            module = import_type_support('motor_interfaces')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'motor_interfaces.msg.MotorPowerCmd')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__motor_power_cmd
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__motor_power_cmd
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__motor_power_cmd
            cls._TYPE_SUPPORT = module.type_support_msg__msg__motor_power_cmd
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__motor_power_cmd

    @classmethod
    def __prepare__(cls, name, bases, **kwargs):
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class MotorPowerCmd(metaclass=Metaclass_MotorPowerCmd):
    """Message class 'MotorPowerCmd'."""

    __slots__ = [
        '_close_cmd_1',
        '_close_cmd_2',
        '_close_cmd_3',
        '_close_cmd_4',
        '_close_cmd_5',
        '_close_cmd_6',
        '_close_cmd_7',
        '_close_cmd_8',
        '_close_cmd_9',
        '_close_cmd_10',
        '_close_cmd_11',
        '_close_cmd_12',
    ]

    _fields_and_field_types = {
        'close_cmd_1': 'uint16',
        'close_cmd_2': 'uint16',
        'close_cmd_3': 'uint16',
        'close_cmd_4': 'uint16',
        'close_cmd_5': 'uint16',
        'close_cmd_6': 'uint16',
        'close_cmd_7': 'uint16',
        'close_cmd_8': 'uint16',
        'close_cmd_9': 'uint16',
        'close_cmd_10': 'uint16',
        'close_cmd_11': 'uint16',
        'close_cmd_12': 'uint16',
    }

    SLOT_TYPES = (
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
        rosidl_parser.definition.BasicType('uint16'),  # noqa: E501
    )

    def __init__(self, **kwargs):
        assert all('_' + key in self.__slots__ for key in kwargs.keys()), \
            'Invalid arguments passed to constructor: %s' % \
            ', '.join(sorted(k for k in kwargs.keys() if '_' + k not in self.__slots__))
        self.close_cmd_1 = kwargs.get('close_cmd_1', int())
        self.close_cmd_2 = kwargs.get('close_cmd_2', int())
        self.close_cmd_3 = kwargs.get('close_cmd_3', int())
        self.close_cmd_4 = kwargs.get('close_cmd_4', int())
        self.close_cmd_5 = kwargs.get('close_cmd_5', int())
        self.close_cmd_6 = kwargs.get('close_cmd_6', int())
        self.close_cmd_7 = kwargs.get('close_cmd_7', int())
        self.close_cmd_8 = kwargs.get('close_cmd_8', int())
        self.close_cmd_9 = kwargs.get('close_cmd_9', int())
        self.close_cmd_10 = kwargs.get('close_cmd_10', int())
        self.close_cmd_11 = kwargs.get('close_cmd_11', int())
        self.close_cmd_12 = kwargs.get('close_cmd_12', int())

    def __repr__(self):
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args = []
        for s, t in zip(self.__slots__, self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    assert fieldstr.startswith('array(')
                    prefix = "array('X', "
                    suffix = ')'
                    fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s[1:] + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other):
        if not isinstance(other, self.__class__):
            return False
        if self.close_cmd_1 != other.close_cmd_1:
            return False
        if self.close_cmd_2 != other.close_cmd_2:
            return False
        if self.close_cmd_3 != other.close_cmd_3:
            return False
        if self.close_cmd_4 != other.close_cmd_4:
            return False
        if self.close_cmd_5 != other.close_cmd_5:
            return False
        if self.close_cmd_6 != other.close_cmd_6:
            return False
        if self.close_cmd_7 != other.close_cmd_7:
            return False
        if self.close_cmd_8 != other.close_cmd_8:
            return False
        if self.close_cmd_9 != other.close_cmd_9:
            return False
        if self.close_cmd_10 != other.close_cmd_10:
            return False
        if self.close_cmd_11 != other.close_cmd_11:
            return False
        if self.close_cmd_12 != other.close_cmd_12:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls):
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def close_cmd_1(self):
        """Message field 'close_cmd_1'."""
        return self._close_cmd_1

    @close_cmd_1.setter
    def close_cmd_1(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_1' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_1' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_1 = value

    @builtins.property
    def close_cmd_2(self):
        """Message field 'close_cmd_2'."""
        return self._close_cmd_2

    @close_cmd_2.setter
    def close_cmd_2(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_2' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_2' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_2 = value

    @builtins.property
    def close_cmd_3(self):
        """Message field 'close_cmd_3'."""
        return self._close_cmd_3

    @close_cmd_3.setter
    def close_cmd_3(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_3' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_3' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_3 = value

    @builtins.property
    def close_cmd_4(self):
        """Message field 'close_cmd_4'."""
        return self._close_cmd_4

    @close_cmd_4.setter
    def close_cmd_4(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_4' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_4' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_4 = value

    @builtins.property
    def close_cmd_5(self):
        """Message field 'close_cmd_5'."""
        return self._close_cmd_5

    @close_cmd_5.setter
    def close_cmd_5(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_5' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_5' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_5 = value

    @builtins.property
    def close_cmd_6(self):
        """Message field 'close_cmd_6'."""
        return self._close_cmd_6

    @close_cmd_6.setter
    def close_cmd_6(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_6' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_6' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_6 = value

    @builtins.property
    def close_cmd_7(self):
        """Message field 'close_cmd_7'."""
        return self._close_cmd_7

    @close_cmd_7.setter
    def close_cmd_7(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_7' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_7' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_7 = value

    @builtins.property
    def close_cmd_8(self):
        """Message field 'close_cmd_8'."""
        return self._close_cmd_8

    @close_cmd_8.setter
    def close_cmd_8(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_8' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_8' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_8 = value

    @builtins.property
    def close_cmd_9(self):
        """Message field 'close_cmd_9'."""
        return self._close_cmd_9

    @close_cmd_9.setter
    def close_cmd_9(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_9' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_9' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_9 = value

    @builtins.property
    def close_cmd_10(self):
        """Message field 'close_cmd_10'."""
        return self._close_cmd_10

    @close_cmd_10.setter
    def close_cmd_10(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_10' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_10' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_10 = value

    @builtins.property
    def close_cmd_11(self):
        """Message field 'close_cmd_11'."""
        return self._close_cmd_11

    @close_cmd_11.setter
    def close_cmd_11(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_11' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_11' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_11 = value

    @builtins.property
    def close_cmd_12(self):
        """Message field 'close_cmd_12'."""
        return self._close_cmd_12

    @close_cmd_12.setter
    def close_cmd_12(self, value):
        if __debug__:
            assert \
                isinstance(value, int), \
                "The 'close_cmd_12' field must be of type 'int'"
            assert value >= 0 and value < 65536, \
                "The 'close_cmd_12' field must be an unsigned integer in [0, 65535]"
        self._close_cmd_12 = value
