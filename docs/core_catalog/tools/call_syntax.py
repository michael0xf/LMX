"""Format already separated LMX actuals without parsing or changing their values.

Simple names and literals can use whitespace. Expressions use commas so each
actual keeps its boundary. Semicolons inside a supplied value remain untouched.
"""
from __future__ import annotations

import re


_NAME = re.compile(r"[^\W\d]\w*(?:[.\\][^\W\d]\w*)*\Z", re.UNICODE)
_NUMBER = re.compile(
    r"(?:0[xX][0-9a-fA-F]+(?:\.[0-9a-fA-F]*)?(?:[pP][+-]?\d+)?"
    r"|0[bB][01]+|(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)"
    r"[uUlLfF]*\Z")
_QUOTED = re.compile(r'''(?:L)?(?:"(?:[^"\\\n]|\\.)*"|'(?:[^'\\\n]|\\.)*')\Z''')


def simple_actual(value):
    """A conservative formatting check, not a TYPE or Expression validator."""
    value = value.strip()
    return bool(_NAME.fullmatch(value) or _NUMBER.fullmatch(value) or _QUOTED.fullmatch(value))


def format_actuals(values):
    """Join simple actuals with spaces; keep expression boundaries with commas."""
    values = [value.strip() for value in values]
    separator = " " if all(simple_actual(value) for value in values) else ", "
    return separator.join(values)
