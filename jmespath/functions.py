import math
import json

from jmespath import exceptions
from jmespath.compat import string_type as STRING_TYPE
from jmespath.compat import get_methods


# python types -> jmespath types
TYPES_MAP = {
    'bool': 'boolean',
    'list': 'array',
    'dict': 'object',
    'NoneType': 'null',
    'unicode': 'string',
    'str': 'string',
    'float': 'number',
    'int': 'number',
    'long': 'number',
    'OrderedDict': 'object',
    '_Projection': 'array',
    '_Expression': 'expref',
}


# jmespath types -> python types
REVERSE_TYPES_MAP = {
    'boolean': ('bool',),
    'array': ('list', '_Projection'),
    'object': ('dict', 'OrderedDict',),
    'null': ('NoneType',),
    'string': ('unicode', 'str'),
    'number': ('float', 'int', 'long'),
    'expref': ('_Expression',),
}


def signature(*arguments):
    def _record_signature(func):
        pass
    return _record_signature


class FunctionRegistry(type):
    def __init__(cls, name, bases, attrs):
        cls._populate_function_table()
        super(FunctionRegistry, cls).__init__(name, bases, attrs)

    def _populate_function_table(cls):
        pass


class Functions(metaclass=FunctionRegistry):

    FUNCTION_TABLE = {
    }

    def call_function(self, function_name, resolved_args):
        pass

    def _validate_arguments(self, args, signature, function_name):
        pass

    def _type_check(self, actual, signature, function_name):
        pass

    def _type_check_single(self, current, types, function_name):
        # Type checking involves checking the top level type,
        # and in the case of arrays, potentially checking the types
        # of each element.
        pass

    def _get_allowed_pytypes(self, types):
        pass

    def _subtype_check(self, current, allowed_subtypes, types, function_name):
        pass

    @signature({'types': ['number']})
    def _func_abs(self, arg):
        pass

    @signature({'types': ['array-number']})
    def _func_avg(self, arg):
        pass

    @signature({'types': [], 'variadic': True})
    def _func_not_null(self, *arguments):
        pass

    @signature({'types': []})
    def _func_to_array(self, arg):
        pass

    @signature({'types': []})
    def _func_to_string(self, arg):
        pass

    @signature({'types': []})
    def _func_to_number(self, arg):
        pass

    @signature({'types': ['array', 'string']}, {'types': []})
    def _func_contains(self, subject, search):
        pass

    @signature({'types': ['string', 'array', 'object']})
    def _func_length(self, arg):
        pass

    @signature({'types': ['string']}, {'types': ['string']})
    def _func_ends_with(self, search, suffix):
        pass

    @signature({'types': ['string']}, {'types': ['string']})
    def _func_starts_with(self, search, suffix):
        pass

    @signature({'types': ['array', 'string']})
    def _func_reverse(self, arg):
        pass

    @signature({"types": ['number']})
    def _func_ceil(self, arg):
        pass

    @signature({"types": ['number']})
    def _func_floor(self, arg):
        pass

    @signature({"types": ['string']}, {"types": ['array-string']})
    def _func_join(self, separator, array):
        pass

    @signature({'types': ['expref']}, {'types': ['array']})
    def _func_map(self, expref, arg):
        pass

    @signature({"types": ['array-number', 'array-string']})
    def _func_max(self, arg):
        pass

    @signature({"types": ["object"], "variadic": True})
    def _func_merge(self, *arguments):
        pass

    @signature({"types": ['array-number', 'array-string']})
    def _func_min(self, arg):
        pass

    @signature({"types": ['array-string', 'array-number']})
    def _func_sort(self, arg):
        pass

    @signature({"types": ['array-number']})
    def _func_sum(self, arg):
        pass

    @signature({"types": ['object']})
    def _func_keys(self, arg):
        # To be consistent with .values()
        # should we also return the indices of a list?
        pass

    @signature({"types": ['object']})
    def _func_values(self, arg):
        pass

    @signature({'types': []})
    def _func_type(self, arg):
        pass

    @signature({'types': ['array']}, {'types': ['expref']})
    def _func_sort_by(self, array, expref):
        pass

    @signature({'types': ['array']}, {'types': ['expref']})
    def _func_min_by(self, array, expref):
        pass

    @signature({'types': ['array']}, {'types': ['expref']})
    def _func_max_by(self, array, expref):
        pass

    def _create_key_func(self, expref, allowed_types, function_name):
        pass

    def _convert_to_jmespath_type(self, pyobject):
        pass
