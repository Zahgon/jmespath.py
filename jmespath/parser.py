"""Top down operator precedence parser.

This is an implementation of Vaughan R. Pratt's
"Top Down Operator Precedence" parser.
(http://dl.acm.org/citation.cfm?doid=512927.512931).

These are some additional resources that help explain the
general idea behind a Pratt parser:

* http://effbot.org/zone/simple-top-down-parsing.htm
* http://javascript.crockford.com/tdop/tdop.html

A few notes on the implementation.

* All the nud/led tokens are on the Parser class itself, and are dispatched
  using getattr().  This keeps all the parsing logic contained to a single
  class.
* We use two passes through the data.  One to create a list of token,
  then one pass through the tokens to create the AST.  While the lexer actually
  yields tokens, we convert it to a list so we can easily implement two tokens
  of lookahead.  A previous implementation used a fixed circular buffer, but it
  was significantly slower.  Also, the average jmespath expression typically
  does not have a large amount of token so this is not an issue.  And
  interestingly enough, creating a token list first is actually faster than
  consuming from the token iterator one token at a time.

"""
from jmespath import lexer
from jmespath.compat import with_repr_method
from jmespath import ast
from jmespath import exceptions
from jmespath import visitor


class Parser(object):
    BINDING_POWER = {
        'eof': 0,
        'unquoted_identifier': 0,
        'quoted_identifier': 0,
        'literal': 0,
        'rbracket': 0,
        'rparen': 0,
        'comma': 0,
        'rbrace': 0,
        'number': 0,
        'current': 0,
        'expref': 0,
        'colon': 0,
        'pipe': 1,
        'or': 2,
        'and': 3,
        'eq': 5,
        'gt': 5,
        'lt': 5,
        'gte': 5,
        'lte': 5,
        'ne': 5,
        'flatten': 9,
        # Everything above stops a projection.
        'star': 20,
        'filter': 21,
        'dot': 40,
        'not': 45,
        'lbrace': 50,
        'lbracket': 55,
        'lparen': 60,
    }
    # The maximum binding power for a token that can stop
    # a projection.
    _PROJECTION_STOP = 10
    # The _MAX_SIZE most recent expressions are cached in
    # _CACHE dict.
    _CACHE = {}
    _MAX_SIZE = 512

    def __init__(self, lookahead=2):
        self.tokenizer = None
        self._tokens = [None] * lookahead
        self._buffer_size = lookahead
        self._index = 0

    def parse(self, expression):
        pass

    def _do_parse(self, expression):
        pass

    def _parse(self, expression):
        pass

    def _expression(self, binding_power=0):
        pass

    def _token_nud_literal(self, token):
        pass

    def _token_nud_unquoted_identifier(self, token):
        pass

    def _token_nud_quoted_identifier(self, token):
        pass

    def _token_nud_star(self, token):
        pass

    def _token_nud_filter(self, token):
        pass

    def _token_nud_lbrace(self, token):
        pass

    def _token_nud_lparen(self, token):
        pass

    def _token_nud_flatten(self, token):
        pass

    def _token_nud_not(self, token):
        pass

    def _token_nud_lbracket(self, token):
        pass

    def _parse_index_expression(self):
        # We're here:
        # [<current>
        #  ^
        #  | current token
        pass

    def _parse_slice_expression(self):
        # [start:end:step]
        # Where start, end, and step are optional.
        # The last colon is optional as well.
        pass

    def _token_nud_current(self, token):
        pass

    def _token_nud_expref(self, token):
        pass

    def _token_led_dot(self, left):
        pass

    def _token_led_pipe(self, left):
        pass

    def _token_led_or(self, left):
        pass

    def _token_led_and(self, left):
        pass

    def _token_led_lparen(self, left):
        pass

    def _token_led_filter(self, left):
        # Filters are projections.
        pass

    def _token_led_eq(self, left):
        pass

    def _token_led_ne(self, left):
        pass

    def _token_led_gt(self, left):
        pass

    def _token_led_gte(self, left):
        pass

    def _token_led_lt(self, left):
        pass

    def _token_led_lte(self, left):
        pass

    def _token_led_flatten(self, left):
        pass

    def _token_led_lbracket(self, left):
        pass

    def _project_if_slice(self, left, right):
        pass

    def _parse_comparator(self, left, comparator):
        pass

    def _parse_multi_select_list(self):
        pass

    def _parse_multi_select_hash(self):
        pass

    def _parse_projection_rhs(self, binding_power):
        # Parse the right hand side of the projection.
        pass

    def _parse_dot_rhs(self, binding_power):
        # From the grammar:
        # expression '.' ( identifier /
        #                  multi-select-list /
        #                  multi-select-hash /
        #                  function-expression /
        #                  *
        # In terms of tokens that means that after a '.',
        # you can have:
        pass

    def _error_nud_token(self, token):
        pass

    def _error_led_token(self, token):
        pass

    def _match(self, token_type=None):
        # inline'd self._current_token()
        pass

    def _match_multiple_tokens(self, token_types):
        pass

    def _advance(self):
        pass

    def _current_token(self):
        pass

    def _lookahead(self, number):
        pass

    def _lookahead_token(self, number):
        pass

    def _raise_parse_error_for_token(self, token, reason):
        pass

    def _raise_parse_error_maybe_eof(self, expected_type, token):
        pass

    @classmethod
    def purge(cls):
        """Clear the expression compilation cache."""
        pass


@with_repr_method
class ParsedResult(object):
    def __init__(self, expression, parsed):
        self.expression = expression
        self.parsed = parsed

    def search(self, value, options=None):
        pass

    def _render_dot_file(self):
        """Render the parsed AST as a dot file.

        Note that this is marked as an internal method because
        the AST is an implementation detail and is subject
        to change.  This method can be used to help troubleshoot
        or for development purposes, but is not considered part
        of the public supported API.  Use at your own risk.

        """
        pass

    def __repr__(self):
        return repr(self.parsed)
