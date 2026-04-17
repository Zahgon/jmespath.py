# AST nodes have this structure:
# {"type": <node type>", children: [], "value": ""}


def comparator(name, first, second):
    pass


def current_node():
    pass


def expref(expression):
    pass


def function_expression(name, args):
    pass


def field(name):
    pass


def filter_projection(left, right, comparator):
    pass


def flatten(node):
    pass


def identity():
    pass


def index(index):
    pass


def index_expression(children):
    pass


def key_val_pair(key_name, node):
    pass


def literal(literal_value):
    pass


def multi_select_dict(nodes):
    pass


def multi_select_list(nodes):
    pass


def or_expression(left, right):
    pass


def and_expression(left, right):
    pass


def not_expression(expr):
    pass


def pipe(left, right):
    pass


def projection(left, right):
    pass


def subexpression(children):
    pass


def slice(start, end, step):
    pass


def value_projection(left, right):
    pass
