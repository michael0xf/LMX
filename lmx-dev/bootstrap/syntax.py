"""Source-preserving syntax for the temporary LMX bootstrap translator.

This module constructs syntax; it never executes source or resolves a name.  The
bootstrap's supported semantic subset is checked by its consumer.  In particular,
an unsupported valid LMX form is not silently reinterpreted as Python or C.
"""

from __future__ import annotations

from dataclasses import dataclass, field, replace
import re
from typing import Any, Iterable

# the primitive TYPE names; a head of one of them, or of a prefix @ or [, is a TYPE
SCALARS = frozenset({
    "bool", "char", "schar", "uchar", "byte", "sbyte", "short", "ushort",
    "int", "uint", "long", "ulong", "longlong", "ulonglong", "float", "double",
    "ldouble", "size_t", "ssize_t", "ptrdiff_t", "intptr_t", "uintptr_t", "wchar_t",
    "int8_t", "uint8_t", "int16_t", "uint16_t", "int32_t", "uint32_t", "int64_t", "uint64_t",
})


@dataclass(frozen=True)
class Number:
    """One numeric literal, read once while lexing (C99 6.4.4); every later stage reads these facts."""
    spelling: str
    floating: bool
    hexadecimal: bool
    octal: bool
    suffix: str          # integer suffix, lower case, canonical order: "", "u", "l", "ul", "ll", "ull"
    float_suffix: str    # "", "f" or "l" for a floating literal
    value: int | None    # the integer value; None for a floating literal


@dataclass(frozen=True)
class Token:
    kind: str
    text: str
    line: int
    column: int
    source: str = "<input>"
    number: Number | None = None


@dataclass(frozen=True)
class SourceComment:
    """A retained line comment, with a UTF-8 byte offset in its document."""

    text: str
    source: str
    line: int
    column: int
    offset: int


@dataclass
class Statement:
    tokens: list[Token]
    children: list["Statement"]
    source: str
    line: int
    column: int
    raw: str = ""
    trailers: list[Token] = field(default_factory=list)
    leading_comments: list[str] = field(default_factory=list)
    level: int = 0
    block: int = 0
    # const: (model.expand_const): the analysis reads the declarations a written const: qualifies in its place, while the
    # clean graph keeps what is written
    const: bool = False                                  # a declaration qualified by a written const:
    written_children: list["Statement"] | None = None    # the written body, where children is the analysed one
    ordinal: int | None = None                           # the written position in the list, where analysed ones differ
    grouped: bool = False                                # a segment of a `;`-divided line with no short form


@dataclass
class Expr:
    kind: str
    value: Any = None
    args: list["Expr"] = field(default_factory=list)
    token: Token | None = None
    written: list[Token] | None = None   # a call: the written region of its actuals


class ExprCache(dict):
    """Expression occurrences indexed by both endpoints and their first token."""

    def __init__(self):
        super().__init__()
        # Most starts have exactly one end. A per-start dict for that common
        # case multiplies heap use over a large source closure.
        self.by_start: dict[int, tuple[int, Expr] | dict[int, Expr]] = {}

    def __setitem__(self, key: tuple[int, int], value: Expr) -> None:
        super().__setitem__(key, value)
        previous = self.by_start.get(key[0])
        if previous is None:
            self.by_start[key[0]] = (key[1], value)
        elif isinstance(previous, tuple):
            self.by_start[key[0]] = ((key[1], value) if previous[0] == key[1]
                                     else {previous[0]: previous[1], key[1]: value})
        else:
            previous[key[1]] = value

    def setdefault(self, key: tuple[int, int], value: Expr) -> Expr:
        existing = self.get(key)
        if existing is not None:
            return existing
        self[key] = value
        return value


class BootstrapError(Exception):
    def __init__(self, message: str, token: Token | None = None,
                 source: str | None = None, line: int = 1, column: int = 1):
        self.message = message
        self.source = source or (token.source if token else "<input>")
        self.line = token.line if token else line
        self.column = token.column if token else column
        super().__init__(f"{self.source}:{self.line}:{self.column}: {message}")


_DECIMAL_FLOAT = re.compile(r"(?:(?:[0-9]+\.[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?|[0-9]+[eE][+-]?[0-9]+)([fFlL]?)\Z")
_HEX_FLOAT = re.compile(r"0[xX](?:[0-9a-fA-F]+(?:\.[0-9a-fA-F]*)?|\.[0-9a-fA-F]+)[pP][+-]?[0-9]+([fFlL]?)\Z")
_INTEGER = re.compile(r"(0[xX][0-9a-fA-F]+|[0-9]+)([uUlL]*)\Z")


def read_number(spelling: str) -> Number:
    """The only reader of a numeric spelling; the lexer calls it once per literal."""
    floating = _HEX_FLOAT.fullmatch(spelling) or _DECIMAL_FLOAT.fullmatch(spelling)
    if floating:
        return Number(spelling, True, spelling.lower().startswith("0x"), False, "", floating.group(1).lower(), None)
    match = _INTEGER.fullmatch(spelling)
    if match is None:
        raise BootstrapError(f"invalid C99 numeric literal {spelling!r}")
    digits, suffix = match.groups()
    suffix = suffix.lower()
    if suffix not in ("", "u", "l", "ul", "lu", "ll", "ull", "llu"):
        raise BootstrapError(f"invalid C99 integer suffix in {spelling!r}")
    suffix = {"lu": "ul", "llu": "ull"}.get(suffix, suffix)
    hexadecimal = digits.lower().startswith("0x")
    octal = not hexadecimal and len(digits) > 1 and digits.startswith("0")
    if octal and any(c in "89" for c in digits):
        raise BootstrapError(f"invalid C99 octal literal {spelling!r}")
    value = int(digits, 16 if hexadecimal else 8 if octal else 10)
    return Number(spelling, False, hexadecimal, octal, suffix, "", value)


_NUMBER = re.compile(
    r"(?:0[xX](?:[0-9a-fA-F]+(?:\.[0-9a-fA-F]*)?|\.[0-9a-fA-F]+)"
    r"[pP][+-]?[0-9]+[fFlL]?"
    r"|0[xX][0-9a-fA-F]+(?:[uU](?:ll|LL|[lL])?|(?:ll|LL|[lL])[uU]?)?"
    r"|(?:(?:[0-9]+\.[0-9]*|\.[0-9]+)(?:[eE][+-]?[0-9]+)?"
    r"|[0-9]+[eE][+-]?[0-9]+)[fFlL]?"
    r"|[0-9]+(?:[uU](?:ll|LL|[lL])?|(?:ll|LL|[lL])[uU]?)?)"
)
_OPERATORS = tuple(sorted((
    ">>=", "<<=", ":=", "::", ".:", "->", "++", "--", "**",
    "<=", ">=", "!=", "==", "&&", "||", "<<", ">>", "+=", "-=",
    "*=", "/=", "%=", "&=", "|=", "^=",
    "(", ")", "[", "]", "{", "}", ":", ";", ",", "\\", ".", "@",
    "+", "-", "*", "/", "%", "=", "<", ">", "!", "~", "&", "|", "^", "?",
), key=len, reverse=True))
_OPEN = {"(": ")", "[": "]", "{": "}"}
_CLOSE = {v: k for k, v in _OPEN.items()}


def lex(text: str, source: str = "<input>", *,
        comments: list[SourceComment] | None = None) -> list[Token]:
    """Return exact-spelling tokens, optionally retaining comments separately.

    Both token and comment consumers use this scanner's shielding rules.  The
    annotation consumer never searches for ``#`` in already-decoded literals.
    """
    result: list[Token] = []
    pos, line, column, byte_offset = 0, 1, 1, 0

    def advance(piece: str) -> None:
        nonlocal pos, line, column, byte_offset
        pos += len(piece)
        byte_offset += len(piece.encode('utf-8'))
        physical_lines = re.split(r"\r\n|\r|\n", piece)
        if len(physical_lines) > 1:
            line += len(physical_lines) - 1
            column = len(physical_lines[-1]) + 1
        else:
            column += len(piece)

    while pos < len(text):
        ch = text[pos]
        if ch.isspace():
            advance("\r\n" if text.startswith("\r\n", pos) else ch)
            continue
        if ch == "#":
            # a comment # has a space, a tab or the line end after it; any other # disables a Structure or is an error
            if text[pos + 1:pos + 2] not in ("", " ", "\t", "\r", "\n"):
                raise BootstrapError("a # without a space after it is outside the bootstrap subset: a comment is # "
                                     "and a space", Token("op", ch, line, column, source))
            ending = re.search(r"[\r\n]", text[pos:])
            end = len(text) if ending is None else pos + ending.start()
            if comments is not None:
                comments.append(SourceComment(text[pos:end], source, line, column, byte_offset))
            advance(text[pos:end])
            continue
        start, start_line, start_column = pos, line, column
        location = Token("op", ch, line, column, source)
        if column == 1 and ch == '*' and re.match(r'\*{3,80}[ \t]*(?:\r\n|\r|\n|$)', text[pos:]):
            raise BootstrapError("raw file comments are outside the bootstrap subset", location)
        if ch == "\0":
            raise BootstrapError("NUL outside a text literal", location)
        if ch == "`":
            end = pos + 1
            while end < len(text):
                if text[end] == "\0":
                    raise BootstrapError("NUL in an exact identifier", location)
                if text[end] == "`":
                    if end + 1 < len(text) and text[end + 1] == "`":
                        end += 2
                        continue
                    end += 1
                    break
                end += 1
            else:
                raise BootstrapError("unterminated exact identifier", location)
            # Two backticks name the empty exact identifier, not a raw quote.
            piece = text[start:end]
            result.append(Token("name", piece, start_line, start_column, source))
            advance(piece)
            continue
        wide = ch == "L" and pos + 1 < len(text) and text[pos + 1] in "\"'"
        if ch in "\"'" or wide:
            quote_pos = pos + int(wide)
            quote = text[quote_pos]
            if text.startswith(quote * 3, quote_pos):
                raise BootstrapError("raw quoted text is outside the bootstrap subset", location)
            end = quote_pos + 1
            while end < len(text):
                current = text[end]
                if current == quote:
                    end += 1
                    break
                if current in "\r\n":
                    raise BootstrapError("unescaped physical newline in an ordinary literal", location)
                if current == "\\":
                    end += 1
                    if end >= len(text):
                        raise BootstrapError("unterminated escape in a literal", location)
                    if text[end] == "\r" and end + 1 < len(text) and text[end + 1] == "\n":
                        end += 1
                end += 1
            else:
                raise BootstrapError("unterminated ordinary literal", location)
            if end < len(text) and (text[end].isalnum() or text[end] in "_`\"'"):
                raise BootstrapError("an ordinary literal needs a field boundary", location)
            piece = text[start:end]
            result.append(Token("string" if quote == '"' else "char", piece,
                                start_line, start_column, source))
            advance(piece)
            continue
        if ch.isdigit() or (ch == "." and pos + 1 < len(text) and text[pos + 1].isdigit()):
            match = _NUMBER.match(text, pos)
            if match is None:
                raise BootstrapError("invalid C99 numeric literal", location)
            piece = match.group()
            # 1.(2) starts an operation modifier, not the floating literal 1.
            if piece.endswith(".") and text.startswith("(", pos + len(piece)):
                piece = piece[:-1]
            end = pos + len(piece)
            if end < len(text) and (text[end].isalnum() or text[end] == "_"):
                raise BootstrapError("invalid C99 numeric literal or missing field boundary", location)
            try:
                fact = read_number(piece)
            except BootstrapError as error:
                raise BootstrapError(error.message, location) from None
            result.append(Token("number", piece, line, column, source, fact))
            advance(piece)
            continue
        if ch.isalpha() or ch == "_":
            door = re.match(r"(?:c|py)\.[A-Za-z_][A-Za-z_0-9]*(?:(?:\.|->)[A-Za-z_][A-Za-z_0-9]*)*", text[pos:])
            if door:
                piece = door.group()
                result.append(Token("name", piece, line, column, source))
                advance(piece)
                continue
            end = pos + 1
            while end < len(text) and (text[end].isalnum() or text[end] == "_"):
                end += 1
            piece = text[pos:end]
            result.append(Token("name", piece, line, column, source))
            advance(piece)
            continue
        if ch == "." and re.match(r"\.\s*[A-Za-z_`]", text[pos:]):
            service_entry = (bool(result) and result[-1].kind == "name"
                             and result[-1].text in STANDARD_NAMESPACES
                             and _touches(result[-1], location))
            if not service_entry:
                raise BootstrapError("unexpected dot before a designator; native fields use a backslash", location)
        op = next((op for op in _OPERATORS if text.startswith(op, pos)), None)
        if op is None:
            raise BootstrapError(f"unsupported source character {ch!r}", location)
        if op == "==":
            raise BootstrapError("`==` is not an LMX operation; equality is `=`", location)
        result.append(Token("op", op, line, column, source))
        advance(op)
    return result


def source_comments(text: str, source: str = "<input>") -> list[SourceComment]:
    """Collect all comments, including those without a following statement."""
    comments: list[SourceComment] = []
    lex(text, source, comments=comments)
    return comments


def _balanced(tokens: Iterable[Token], *, incomplete: bool = False) -> list[Token]:
    opened: list[Token] = []
    for token in tokens:
        if token.text in _OPEN:
            opened.append(token)
        elif token.text in _CLOSE:
            if not opened or opened[-1].text != _CLOSE[token.text]:
                raise BootstrapError(f"unmatched closing {token.text!r}", token)
            opened.pop()
    if opened and not incomplete:
        raise BootstrapError(f"missing {_OPEN[opened[-1].text]!r}", opened[-1])
    return opened


def split_top_level(tokens: list[Token], separators: set[str] | frozenset[str] = frozenset({";"})) -> list[list[Token]]:
    """Split only at the current region; empty positions are retained."""
    _balanced(tokens)
    pieces: list[list[Token]] = [[]]
    depth = 0
    for token in tokens:
        if depth == 0 and token.text in separators:
            pieces.append([])
            continue
        pieces[-1].append(token)
        if token.text in _OPEN:
            depth += 1
        elif token.text in _CLOSE:
            depth -= 1
    return pieces


def _segment_end(tokens: list[Token], start: int) -> tuple[int, bool]:
    """Where the segment starting at `start` ends, a `;` of its depth or the end, and whether it opens a short form."""
    index, pending = start, 0   # pending: questions whose colon has not come (grammar 3.5)
    while index < len(tokens):
        text = tokens[index].text
        if text in _OPEN:
            index = closing(tokens, index) + 1
            continue
        if text == ";":
            return index, False
        if text == "?":
            pending += 1
        elif text == ":" and pending:
            pending -= 1
        elif text == ":" and (index == 0 or _touches(tokens[index - 1], tokens[index])):
            return short_body(tokens, index + 1)[1], True
        index += 1
    return index, False


def short_body(tokens: list[Token], start: int) -> tuple[list[list[Token]], int]:
    """The segments of the short form whose body starts at `start`, and where that form ends: its `;` or len(tokens).

    A `;` terminates the current short form and exposes the following segment at the surrounding scan depth (grammar
    24): the `;` of a form opened inside this one closes that one, and this one goes on with the next segment.
    """
    found: list[list[Token]] = []
    index = start
    while True:
        end, nested = _segment_end(tokens, index)
        found.append(tokens[index:end])
        if end >= len(tokens) or not nested:
            return found, end
        index = end + 1
        if index >= len(tokens):
            return found, index


def _segments(tokens: list[Token]) -> list[tuple[list[Token], bool, bool]]:
    """Each segment of a body, whether it opens a short form, and whether a `;` ends it."""
    found: list[tuple[list[Token], bool, bool]] = []
    index = 0
    while index < len(tokens):
        end, short = _segment_end(tokens, index)
        found.append((tokens[index:end], short, end < len(tokens)))
        index = end + 1
    return found


def divides(tokens: list[Token]) -> bool:
    """Whether a `;` that closes no short form divides the body holding these tokens."""
    return any(ended and not short for _, short, ended in _segments(tokens))


def _headless(tokens: list[Token]) -> bool:
    """Whether a segment starts with no head of its own and no bracket."""
    end = head_end(tokens, 0)
    return tokens[0].text != "(" and not (0 < end < len(tokens) and tokens[end].text == "(")


def region_segments(tokens: list[Token], divided: bool = False, line: bool = False) -> list[tuple[list[Token], bool]]:
    """The segments of a bounded or vertical body, each with whether it becomes an anonymous Structure (grammar 2.3).

    A `;` that ends an open short form belongs to that form.  Any other `;` divides the body (`divided`: another line of
    it holds one), and then every segment but a form closed by its own `;` becomes a Structure.  On a line, so does a
    headless segment after such a form.  The `;` ending a segment belongs to none, so a trailing one gives none.
    """
    divided = divided or divides(tokens)
    found: list[tuple[list[Token], bool]] = []
    closed = False   # the previous segment is a form its `;` closed
    for part, short, ended in _segments(tokens):
        tail = line and closed and not short and bool(part) and _headless(part)
        closed = short and ended
        found.append((part, tail or divided and not closed))
    return found


def closing(tokens: list[Token], start: int) -> int:
    """The index of the delimiter that closes the one at `start`."""
    pairs = {"(": ")", "[": "]", "{": "}"}
    stack = [pairs[tokens[start].text]]
    for index in range(start + 1, len(tokens)):
        spelling = tokens[index].text
        if spelling in pairs:
            stack.append(pairs[spelling])
        elif spelling in pairs.values():
            if spelling != stack[-1]:
                raise BootstrapError("mismatched source region", tokens[index])
            stack.pop()
            if not stack:
                return index
    raise BootstrapError("unfinished source region", tokens[start])


def _touches(left: Token, right: Token) -> bool:
    """Nothing is written between the two tokens: `right` is attached to `left`."""
    return left.line == right.line and left.column + len(left.text) == right.column


def single_declaration(tokens: list[Token]):
    """Read ``name :TYPE [initializer]`` without rewriting its written tokens.

    The space before the colon and adjacency after it distinguish this
    expression operator from an ordinary ``head:`` Structure/call.
    """
    if (len(tokens) < 3 or tokens[0].kind != "name" or tokens[1].text != ":"
            or _touches(tokens[0], tokens[1]) or not _touches(tokens[1], tokens[2])):
        return None
    end = head_end(tokens, 2)
    if end == 2:
        raise BootstrapError("a single declaration needs a TYPE after ':'", tokens[1])
    return tokens[0], tokens[2:end], tokens[end:]


def declaration_type_tokens(tokens: list[Token]) -> list[Token]:
    single = single_declaration(tokens)
    return single[1] if single is not None else tokens[:head_colon(tokens)]


def head_end(tokens: list[Token], start: int) -> int:
    """The end of the head that starts at `start` (grammar 4.1: its attached prefixes and base); `start`
    where no head starts."""
    if tokens[start].text == "(":
        close = closing(tokens, start)
        if close + 1 < len(tokens) and tokens[close + 1].text == ":":
            return close + 1   # a bounded base is a head, as in (Model): p (grammar 4.1)
    index = start
    while index < len(tokens) and tokens[index].text in ("@", "["):
        if index > start and not _touches(tokens[index - 1], tokens[index]):
            return index
        if tokens[index].text == "[":
            index = closing(tokens, index) + 1
        else:
            index += 1
        if (index < len(tokens) and tokens[index].text == "("
                and _touches(tokens[index - 1], tokens[index])):
            index = closing(tokens, index) + 1
    if index > start and index < len(tokens) and not _touches(tokens[index - 1], tokens[index]):
        return index
    if index >= len(tokens) or tokens[index].kind != "name":
        # Prefix-only heads are ordinary written heads: @: p and []: value.
        return index if index > start else start
    index += 1
    while index < len(tokens):
        if (tokens[index].text in ("\\", ".") and index + 1 < len(tokens) and tokens[index + 1].kind == "name"
                and _touches(tokens[index - 1], tokens[index]) and _touches(tokens[index], tokens[index + 1])):
            index += 2
        elif tokens[index].text == "[" and _touches(tokens[index - 1], tokens[index]):
            index = closing(tokens, index) + 1
        else:
            break
    return index


def head_colon(tokens: list[Token]) -> int | None:
    """The colon of a statement written head: body, right after the head that starts it (grammar 4.1); a colon further
    on belongs to a Frame inside the statement's expression."""
    end = head_end(tokens, 0) if tokens else 0
    return end if 0 < end < len(tokens) and tokens[end].text == ":" else None


def _statement_head(statement: Statement) -> list[str] | None:
    colon = head_colon(statement.tokens)
    return None if colon is None else [token.text for token in statement.tokens[:colon]]


def parse_source(text: str, source: str = "<input>", *, comments: list[SourceComment] | None = None) -> list[Statement]:
    """Build the written indentation tree without interpreting closing words.

    Blank physical lines reset the document level even when later text retains
    its old indentation. Comments alone do not close a block. Every decrease to
    an established level is structural, including a decrease across many levels.
    return/end are ordinary names here. An optional end handler is semantic;
    no word is required for indentation to end a body.
    """
    # the comments of the same reading (the graph keeps them): `comments` is filled by this scan, not by a second one
    tokens = lex(text, source, comments=comments)
    lines = text.splitlines(keepends=True)
    by_line: dict[int, list[Token]] = {}
    for token in tokens:
        by_line.setdefault(token.line, []).append(token)
    roots: list[Statement] = []
    levels: list[int] = []
    lists: list[list[Statement]] = [roots]
    last_at: dict[int, Statement] = {}
    previous: Statement | None = None
    comments: list[str] = []
    pending: list[Token] = []
    first_line = 0
    first_indent = 0
    continuation_indent: int | None = None
    protected_until = 0
    block = 0

    def indent_of(raw: str, number: int) -> int:
        prefix = raw[:len(raw) - len(raw.lstrip(" \t"))]
        if " " in prefix and "\t" in prefix:
            raise BootstrapError("mixed spaces and tabs in indentation are outside the bootstrap subset",
                                 source=source, line=number, column=1)
        return len(prefix.expandtabs(8))

    def level_of(indent: int, token: Token, marker: bool) -> int:
        nonlocal levels, lists
        if not levels:
            levels = [indent]
            lists = [roots]
            return 0
        if indent in levels:
            level = levels.index(indent)
            return level
        if indent > levels[-1]:
            if marker:
                raise BootstrapError("an anonymous fence section is outside the bootstrap subset", token)
            if previous is None:
                raise BootstrapError("a deeper line has no open parent", token)
            if _statement_head(previous) is None:
                raise BootstrapError("a vertical anonymous field after a scalar is outside the bootstrap subset", token)
            levels.append(indent)
            lists.append(previous.children)
            return len(levels) - 1
        raise BootstrapError("dedent does not match an established indentation level", token)

    for number, raw in enumerate(lines, 1):
        physical = raw.rstrip("\r\n")
        current = by_line.get(number, [])
        inside_literal = number <= protected_until
        if not physical.strip(" \t") and not inside_literal:
            if pending:
                opened = _balanced(pending, incomplete=True)
                if opened:
                    raise BootstrapError("blank physical line closes a block with a missing bracket", opened[-1])
            levels, lists, last_at = [], [roots], {}
            previous = None
            block += 1
            comments = []
            continue
        if not current and not pending:
            if physical.lstrip().startswith("#"):
                comments.append(physical)
            continue
        if not current and inside_literal and number < protected_until:
            continue
        if not current and pending and not inside_literal:
            continue
        if not pending:
            first_line = number
            first_indent = indent_of(physical, number)
            continuation_indent = None
            if re.match(r"\s*\.(?:\s|\.)", physical):
                raise BootstrapError("dotted level notation is outside the bootstrap subset", current[0])
        elif not inside_literal:
            now_indent = indent_of(physical, number)
            if now_indent <= first_indent and current[0].text not in _CLOSE:
                raise BootstrapError("a continued bounded line must be deeper than its opening line", current[0])
            if current[0].text not in _CLOSE:
                if continuation_indent is None:
                    continuation_indent = now_indent
                elif now_indent != continuation_indent:
                    raise BootstrapError("nested vertical fields inside a bounded region are outside the bootstrap subset",
                                         current[0])
        pending.extend(current)
        protected_until = max([protected_until] + [t.line + len(re.findall(r"\r\n|\r|\n", t.text))
                                                   for t in current])
        opened = _balanced(pending, incomplete=True)
        if opened or number < protected_until:
            continue
        # One trailing separator is allowed (grammar 2.3): the comma that ends a line ends its expression. The bootstrap reads a
        # statement a line, so the statement holds the tokens before it; two commas keep a skipped position, which it does not read
        statement_tokens = pending
        if len(pending) > 1 and pending[-1].text == "," and pending[-2].text != ",":
            statement_tokens = pending[:-1]
        statement = Statement(statement_tokens, [], source, first_line, pending[0].column,
                              "".join(lines[first_line - 1:number]), leading_comments=comments)
        pending, comments = [], []
        stripped = statement.raw.strip().split("#", 1)[0].rstrip()
        is_fence = re.fullmatch(r"-{3,80}", stripped) is not None
        level = level_of(first_indent, statement.tokens[0], is_fence)
        statement.level, statement.block = level, block
        if is_fence:
            for depth in sorted(last_at, reverse=True):
                if depth >= level:
                    last_at[depth].trailers.extend(statement.tokens)
                    break
            levels, lists = levels[:level + 1], lists[:level + 1]
            last_at = {k: v for k, v in last_at.items() if k < level}
            previous = None
            continue
        levels, lists = levels[:level + 1], lists[:level + 1]
        lists[level].append(statement)
        last_at = {k: v for k, v in last_at.items() if k <= level}
        last_at[level] = statement
        previous = statement
    if pending:
        _balanced(pending)
        raise BootstrapError("unfinished source statement", pending[0])
    return _canonical_statements(roots)


def _canonical_statements(statements: list[Statement]) -> list[Statement]:
    """One statement for each field of the written lines: spellings leave no record (grammar 2.3, 7.2.1).

    A line of several segments gives one statement each, and the block belongs to the form the last one opens.  A `;`
    that closes no short form divides the lines of its body up to a blank one; the bootstrap then takes one segment a
    line. A vertical TYPE body keeps its written children and their boundaries.
    """
    divided = {statement.block for statement in statements if divides(statement.tokens)}
    result: list[Statement] = []
    for position, statement in enumerate(statements):
        statement.children = _canonical_statements(statement.children)
        here = statement.block in divided
        following = statements[position + 1:position + 2]
        if here and following and following[0].block == statement.block and statement.tokens[-1].text != ";":
            raise BootstrapError("a segment over several lines is outside the bootstrap subset", statement.tokens[0])
        parts = region_segments(statement.tokens, here, line=True)
        if len(parts) == 1 and single_declaration(statement.tokens) is not None:
            declarations = split_top_level(statement.tokens, {","})
            if len(declarations) > 1 and all(single_declaration(part) is not None for part in declarations):
                parts = [(part, False) for part in declarations]
        if any(not part for part, _ in parts):
            raise BootstrapError("skipped source fields are outside the bootstrap subset", statement.tokens[0])
        if statement.children and (here or len(parts) > 1 and head_colon(parts[-1][0]) is None):
            raise BootstrapError("a block under this line is outside the bootstrap subset", statement.tokens[0])
        if len(parts) == 1:
            statement.tokens, statement.grouped = parts[0]
            found = [statement]
        else:
            last = len(parts) - 1
            found = [Statement(part, statement.children if index == last else [], statement.source, part[0].line,
                               part[0].column, statement.raw, statement.trailers if index == last else [],
                               statement.leading_comments if index == 0 else [], statement.level, statement.block,
                               grouped=wrapped)
                     for index, (part, wrapped) in enumerate(parts)]
        for item in found:
            canonical_declaration(item)
        result.extend(found)
    return result


def canonical_declaration(statement: Statement) -> None:
    """Read a compact parenthesized TYPE head. A vertical body remains written children of that head."""
    tokens = statement.tokens
    end = head_end(tokens, 0) if tokens else 0
    if not 0 < end < len(tokens) or not (tokens[0].text in ("@", "[") or end == 1 and tokens[0].text in SCALARS):
        return
    if tokens[end].text == "(" and not statement.children and closing(tokens, end) == len(tokens) - 1:
        body = tokens[end + 1:-1]
    else:
        return
    if body and body[0].kind == "name" and region_segments(body) == [(body, False)]:
        statement.tokens = tokens[:end] + [replace(tokens[end], text=":")] + body
        statement.children = []


# C priorities, with '=' denoting LMX equality and ':=' assignment.
_BINARY = {
    ":=": (10, 10), "+=": (10, 10), "-=": (10, 10), "*=": (10, 10),
    "/=": (10, 10), "%=": (10, 10), "<<=": (10, 10), ">>=": (10, 10),
    "&=": (10, 10), "|=": (10, 10), "^=": (10, 10),
    "||": (30, 31), "&&": (40, 41), "|": (50, 51), "^": (60, 61),
    "&": (70, 71), "=": (80, 81), "!=": (80, 81),
    "<": (90, 91), "<=": (90, 91), ">": (90, 91), ">=": (90, 91),
    "<<": (100, 101), ">>": (100, 101), "+": (110, 111), "-": (110, 111),
    "*": (120, 121), "/": (120, 121), "%": (120, 121),
}
ASSIGNMENT_OPERATORS = frozenset((":=", "+=", "-=", "*=", "/=", "%=", "<<=", ">>=", "&=", "|=", "^="))


def bare(node: Expr) -> Expr:
    """The node inside groups of one expression: such a group is transparent."""
    while node.kind == "group" and len(node.args) == 1:
        node = node.args[0]
    return node


def is_destination(node: Expr) -> bool:
    """A written destination: a name, a member path, an index, or a \\ dereference, possibly grouped."""
    node = bare(node)
    return node.kind in ("name", "path", "index") or node.kind == "postfix" and node.value == "@"


def is_assignment(node: Expr) -> bool:
    """:= or a compound assignment; ++ and -- are updates, not assignments."""
    return node.kind == "binary" and node.value in ASSIGNMENT_OPERATORS


def destination_root(node: Expr) -> Expr:
    """The node a destination is written through: x in x, x\\a\\b, x[i], \\x and (x)."""
    while True:
        node = bare(node)
        if node.kind not in ("path", "index") and not (node.kind == "unary" and node.value == "\\"):
            return node
        node = node.args[0]


# The heads of the language's standard namespaces. A dot is written after them and after nothing else (the lexer admits no other
# dot before a designator); `c.` and `py.` are foreign doors, not namespaces.
STANDARD_NAMESPACES = frozenset({"sys", "math"})


def standard_path(text: str) -> str:
    """A written path with the dot after a standard-namespace head read as the backslash of an ordinary path: `sys.a\\b` is
    `sys\\a\\b` (01-LMX-rules section 12, the standard namespace is written with a dot). Every pass that reads or splits a path
    takes its parts from here, so that marking, framing and compiling agree on what `sys.fromLmx` names."""
    head, dot, rest = text.partition(".")
    if dot and head in STANDARD_NAMESPACES and rest[:1] and (rest[0].isalpha() or rest[0] in "_`"):
        return head + "\\" + rest
    return text


def expr_path(expr: Expr) -> str | None:
    """The written name or path of a node, with `\\` between its parts (the dot of a standard-namespace head is one); `@x` names x."""
    if expr.kind == "name":
        return expr.value
    if expr.kind == "path":
        prefix = expr_path(expr.args[0])
        if prefix is not None:
            separator = "." if expr.token and expr.token.text == "." else "\\"
            return standard_path(prefix + separator + expr.value)
    if expr.kind == "unary" and expr.value == "@":
        return expr_path(expr.args[0])
    return None


def literal_value(expr: Expr | None) -> bool:
    """A declaration value that is neither a call nor an expression, so the declaration is a {type value} record: a
    number, character or string literal, or one minus before a numeric literal; a group of one is transparent (the
    author, 29 November; semantics #primitive-declaration-is-the-element).  Any other value keeps its tree."""
    if expr is None:
        return False
    node = bare(expr)
    if node.kind == "unary" and node.value == "-":
        return bare(node.args[0]).kind == "number"
    return node.kind in ("number", "char", "string")


def application(callee: Expr, written: list[Token], token: Token, short: bool = False,
                cache: dict | None = None) -> Expr:
    """`callee(written)` or, short, `callee: written`: a call, which keeps the written region of its actuals.  The
    analysis decides what the callee is, and it may read the region as a TYPE.  A region that opens as a TYPE spelling
    (@ or [) and is no list of expressions leaves its error as the one actual, for the analysis to report where no TYPE
    is taken."""
    try:
        actuals = _actuals(written, short, cache)
    except BootstrapError as error:
        if written[0].text not in ("@", "["):
            raise
        actuals = [Expr("unread", error, [], written[0])]
    return Expr("call", None, [callee, *actuals], token, written)


def _is_head(node: Expr) -> bool:
    """What can head a colon receiver (grammar 4.1): a name, path, index or bounded group, possibly after @."""
    while node.kind == "unary" and node.value == "@":
        node = node.args[0]
    return node.kind in ("name", "path", "index", "group")


class _ExpressionParser:
    def __init__(self, tokens: list[Token], cache: dict | None = None):
        self.tokens = tokens
        self.pos = 0
        self.cache = cache
        self.token_positions: dict[int, int] | None = None
        self.pending = 0   # questions of this region still awaiting their colon (grammar 3.5)
        self.arms = 0      # conditional arms around the position

    def peek(self) -> Token | None:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def take(self) -> Token:
        token = self.peek()
        if token is None:
            origin = self.tokens[-1] if self.tokens else None
            raise BootstrapError("expected an expression", origin)
        self.pos += 1
        return token

    def region(self, opener: Token) -> list[Token]:
        start = self.pos
        opened = [opener]
        while self.pos < len(self.tokens):
            token = self.take()
            if token.text in _OPEN:
                opened.append(token)
            elif token.text in _CLOSE:
                if opened[-1].text != _CLOSE[token.text]:
                    raise BootstrapError(f"unmatched closing {token.text!r}", token)
                opened.pop()
                if not opened:
                    return self.tokens[start:self.pos - 1]
        raise BootstrapError(f"missing {_OPEN[opener.text]!r}", opener)

    def expression(self, minimum: int = 0, dereferenced: bool = False, prefixed: bool = False) -> Expr:
        """One expression whose binary operators bind at `minimum` or more.  `dereferenced` reads the operand of a
        prefix \\, which is part of the destination that an assignment after it takes; `prefixed` reads the operand of
        a prefix @, which is part of the head that a colon after it takes."""
        # An indexed previously read complete occurrence can be reused at
        # an outer comma/end boundary. Tighter operands and conditional
        # contexts still go through the ordinary precedence parser.
        ordinary = (self.cache is not None and minimum <= 10 and not dereferenced and not prefixed
                    and not self.pending and not self.arms)
        start = self.pos
        if ordinary and self.pos < len(self.tokens):
            candidates = getattr(self.cache, "by_start", {}).get(id(self.tokens[self.pos]))
            if candidates:
                if self.token_positions is None:
                    self.token_positions = {id(token): i for i, token in enumerate(self.tokens)}
                entries = (candidates,) if isinstance(candidates, tuple) else candidates.items()
                for end_id, node in entries:
                    end = self.token_positions.get(end_id, -1) + 1
                    if end > self.pos and (end == len(self.tokens) or self.tokens[end].text == ","):
                        self.pos = end
                        return node
        token = self.take()
        if token.kind in {"number", "string", "char"}:
            left = Expr(token.kind, token.text, token=token)
        elif token.kind == "name":
            left = Expr("name", token.text, token=token)
        elif token.text == "\\":
            following = self.take()
            if following.kind != "name" or not _touches(token, following):
                raise BootstrapError("lexical path requires an attached name in the bootstrap subset", token)
            left = Expr("path", following.text, [Expr("lexical", "node", token=token)], token)
        elif token.text in {"+", "-", "!", "~", "@", "++", "--"}:
            if self.peek() is None or not _touches(token, self.peek()):
                raise BootstrapError("a unary operator must adjoin its operand", token)
            left = Expr("unary", token.text, [self.expression(170 if token.text == "@" else 130, False, token.text == "@")], token)
        elif token.text in {"(", "["}:
            inner = self.region(token)
            left = Expr("group" if token.text == "(" else "array", None,
                        _region_fields(inner, self.cache), token)
        else:
            raise BootstrapError(f"unsupported expression start {token.text!r}", token)
        while (following := self.peek()) is not None:
            op = following.text
            if op in {"(", "[", "\\", ".", "@", "++", "--"}:
                if op in {"(", "[", "@", "++", "--"} and not _touches(self.tokens[self.pos - 1], following):
                    # Only an attached group belongs to the item before it (grammar 2.2: bare f remains one atom;
                    # 5.5: an index is attached, as arr[k]); across a space it is the next field.
                    break
                if op in {"(", "["}:
                    binding = 180
                else:
                    binding = 160 if op == "@" else 150
                if binding < minimum:
                    break
                self.take()
                if op == "(":
                    left = application(left, self.region(following), following, cache=self.cache)
                elif op == "[":
                    inner = self.region(following)
                    if not inner:
                        raise BootstrapError("an index needs an expression", following)
                    left = Expr("index", None, [left, parse_expression(inner, self.cache)], following)
                elif op in {"\\", "."}:
                    if not _touches(self.tokens[self.pos - 2], following):
                        raise BootstrapError("a path separator must adjoin its operands", following)
                    name = self.take()
                    if not _touches(following, name):
                        raise BootstrapError("a path separator must adjoin its operands", following)
                    if name.kind != "name":
                        raise BootstrapError("a path step needs a name", name)
                    left = Expr("path", name.text, [left], following)
                else:
                    left = Expr("postfix", op, [left], following)
                continue
            if op == ":":
                # a colon receiver takes the head just before it and the rest of the region as its body
                if self.pending:
                    break                                   # the colon of the nearest waiting ?
                if self.arms:
                    raise BootstrapError("a colon receiver inside a conditional arm needs parentheses", following)
                if prefixed or not _is_head(left):
                    break
                colon = self.take()
                if left.kind == "name" and left.value == "cast":
                    opening = self.take()
                    if opening.text != "(":
                        raise BootstrapError("cast: expects a parenthesized TYPE", opening)
                    type_tokens = self.region(opening)
                    if not type_tokens:
                        raise BootstrapError("cast: needs a TYPE", opening)
                    left = Expr("cast", type_tokens, [self.expression(0)], left.token)
                else:
                    rest = self.tokens[self.pos:]
                    self.pos = len(self.tokens)
                    left = application(left, rest, colon, short=True, cache=self.cache)
                continue
            if op == "?":
                if 20 < minimum:
                    break
                self.take()
                self.pending += 1
                yes = self.expression(20)
                colon = self.take()
                if colon.text != ":":
                    raise BootstrapError("conditional expression needs ':'", colon)
                self.pending -= 1
                self.arms += 1
                no = self.expression(20)
                self.arms -= 1
                left = Expr("conditional", None, [left, yes, no], following)
                continue
            if op in _BINARY:
                before = self.tokens[self.pos - 1]
                after = self.tokens[self.pos + 1] if self.pos + 1 < len(self.tokens) else None
                if _touches(before, following):
                    raise BootstrapError("a binary operator needs spaces on both sides", following)
                if after is not None and _touches(following, after):
                    if op in ("+", "-"):
                        break  # The next storage item is an adjacent unary expression.
                    raise BootstrapError("a binary operator needs spaces on both sides", following)
            # an assignment binds to the destination immediately to its left, whatever binds around it (semantics 6.1.2);
            # its right side keeps the priority of assignment
            if op in ASSIGNMENT_OPERATORS and not dereferenced and is_destination(left):
                self.take()
                left = Expr("binary", op, [left, self.expression(_BINARY[op][1])], following)
                continue
            if op not in _BINARY:
                break
            lbp, rbp = _BINARY[op]
            if lbp < minimum:
                break
            self.take()
            left = Expr("binary", op, [left, self.expression(rbp)], following)
        if ordinary and self.pos > start:
            key = (id(self.tokens[start]), id(self.tokens[self.pos - 1]))
            left = self.cache.setdefault(key, left)
        return left


def _sequence(tokens: list[Token], cache: dict | None = None) -> list[Expr]:
    parser = _ExpressionParser(tokens, cache)
    fields: list[Expr] = []
    expect_field = True
    while parser.peek() is not None:
        if parser.peek().text == ",":
            comma = parser.take()
            if expect_field:
                raise BootstrapError("skipped field positions are outside the bootstrap subset", comma)
            expect_field = True
            continue
        fields.append(parser.expression())
        expect_field = False
    return fields


def _region_fields(tokens: list[Token], cache: dict | None = None) -> list[Expr]:
    """The fields of a bounded region in the segments grammar 2.3 divides it into."""
    segments = region_segments(tokens)
    if any(not part for part, _ in segments):
        raise BootstrapError("skipped segment positions are outside the bootstrap subset", tokens[0])
    fields: list[Expr] = []
    for part, wrapped in segments:
        if wrapped:
            fields.append(Expr("group", "segment", _sequence(part, cache), part[0]))
        else:
            fields.extend(_sequence(part, cache))
    return fields


def _named(field: Expr) -> Expr:
    """A whole actual of the assignment family whose destination is a bare name is named supply of that formal: := supplies
    its right side; a compound supplies its own value, which reads and writes the formal."""
    if is_assignment(field) and bare(field.args[0]).kind == "name":
        name = bare(field.args[0])
        return Expr("named", str(name.value), [field.args[1] if field.value == ":=" else field], name.token)
    return field


def _actuals(tokens: list[Token], short: bool = False, cache: dict | None = None) -> list[Expr]:
    """The actuals of a call.  An assignment to a bare name is named supply; any other assignment supplies nothing
    (model.match_actuals)."""
    return [_named(item) for item in written_actuals(tokens, short, cache)]


def written_actuals(tokens: list[Token], short: bool = False, cache: dict | None = None) -> list[Expr]:
    """The actuals of a region as written, no assignment read as named supply: the body of a short form (short) or a
    bounded region, in the segments grammar 2.3 divides it into."""
    if not tokens:
        return []
    if short:
        parts, end = short_body(tokens, 0)
        if end < len(tokens) - 1:
            raise BootstrapError("a segment after the end of a short form is outside the bootstrap subset", tokens[end])
        segments = [(part, False) for part in parts]
    else:
        segments = region_segments(tokens)
    if any(not part for part, _ in segments):
        raise BootstrapError("skipped actual positions are outside the bootstrap subset", tokens[0])
    actuals: list[Expr] = []
    for part, wrapped in segments:
        fields = _sequence(part, cache)
        # := is an assignment operator.  Space/comma boundaries separate complete Expressions; a segment that grammar
        # 2.3 makes a Structure can unwrap its single field during evaluation, and a multi-field one stays one actual.
        if wrapped and len(fields) != 1:
            raise BootstrapError("a multi-field semicolon actual segment is outside the bootstrap subset", part[0])
        actuals.extend(fields)
    return actuals


@dataclass(frozen=True)
class HeadField:
    """One written slot under a head, before its receiving role is decided.

    `owner` is the written head. `statement` is the original line which owns
    this occurrence; `tokens` are its original Token objects. `ordinal` is
    its order under the written head, not a resolved physical slot. A nested
    Frame or anonymous segment retains its Statement without an expression.
    """
    owner: Statement
    statement: Statement
    ordinal: int
    tokens: tuple[Token, ...]
    expression: Expr | None


def written_head_fields(statement: Statement, cache: dict | None = None) -> tuple[HeadField, ...]:
    """Read the immediate written fields of one colon head, without binding them.

    A bare `name := value` is still an ordinary assignment expression here. Its
    receiver decides whether the name declares a place, names an actual, or
    writes an existing place. The caller keeps and reuses the returned Exprs.
    """
    single = single_declaration(statement.tokens)
    if single is not None:
        name, type_tokens, value_tokens = single
        named = Expr("name", name.text, token=name)
        expression = (Expr("binary", ":=", [named, parse_expression(value_tokens, cache)], statement.tokens[1])
                      if value_tokens else named)
        return (HeadField(statement, statement, 0, tuple(statement.tokens), expression),)
    colon = head_colon(statement.tokens)
    if colon is None:
        raise BootstrapError("a written field list needs a colon head", statement.tokens[0] if statement.tokens else None)
    fields: list[HeadField] = []

    def append(source: Statement, tokens: list[Token]) -> None:
        if not tokens:
            return
        parser = _ExpressionParser(tokens, cache)
        expect_field = True
        while parser.peek() is not None:
            if parser.peek().text == ",":
                comma = parser.take()
                if expect_field:
                    raise BootstrapError("skipped field positions are outside the bootstrap subset", comma)
                expect_field = True
                continue
            start = parser.pos
            expression = parser.expression()
            fields.append(HeadField(statement, source, len(fields), tuple(tokens[start:parser.pos]), expression))
            expect_field = False

    append(statement, statement.tokens[colon + 1:])
    for child in statement.children:
        if child.children or child.grouped or head_colon(child.tokens) is not None:
            fields.append(HeadField(statement, child, len(fields), tuple(child.tokens), None))
        else:
            append(child, child.tokens)
    return tuple(fields)


def parse_expression(tokens: list[Token], cache: dict | None = None) -> Expr:
    """Parse one expression completely, preserving explicit group boundaries."""
    if not tokens:
        raise BootstrapError("expected an expression")
    _balanced(tokens)
    parser = _ExpressionParser(tokens, cache)
    expression = parser.expression()
    if parser.peek() is not None:
        raise BootstrapError(f"unexpected token {parser.peek().text!r} after expression", parser.peek())
    return expression
