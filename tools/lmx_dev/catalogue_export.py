"""Read source graph exports a file at a time for catalogue ingestion."""
from __future__ import annotations

from contextlib import contextmanager
import json
from pathlib import Path
import re
from typing import TextIO


FORMAT = "lmx-source-graph-1"
_CHUNK = 64 * 1024
_HEADER = re.compile(
    r'[ \t\r\n]*\{[ \t\r\n]*"format"[ \t\r\n]*:[ \t\r\n]*"lmx-source-graph-1"'
    r'[ \t\r\n]*,[ \t\r\n]*"files"[ \t\r\n]*:[ \t\r\n]*\['
)
_SPACE = re.compile(r'[ \t\r\n]*')
_OBJECT_TOKEN = re.compile(r'[{}"]')
_STRING_TOKEN = re.compile(r'["\\]')


class _FileArray:
    """Frame each JSON object before decoding it with the standard library."""

    def __init__(self, stream: TextIO, buffer: str, position: int):
        self.stream = stream
        self.buffer = buffer
        self.position = position

    def _read_chunk(self) -> bool:
        self.buffer = self.stream.read(_CHUNK)
        self.position = 0
        return bool(self.buffer)

    def _next_nonspace(self) -> str:
        while True:
            self.position = _SPACE.match(self.buffer, self.position).end()
            if self.position < len(self.buffer):
                return self.buffer[self.position]
            if not self._read_chunk():
                raise ValueError("Truncated source graph files array")

    def _object(self) -> dict:
        if self._next_nonspace() != "{":
            raise ValueError("Expected a source graph file object")
        parts = []
        depth = 0
        in_string = False
        start = self.position
        while True:
            tokens = _STRING_TOKEN if in_string else _OBJECT_TOKEN
            match = tokens.search(self.buffer, self.position)
            if match is None:
                parts.append(self.buffer[start:])
                if not self._read_chunk():
                    raise ValueError("Truncated source graph file object")
                start = 0
                continue
            self.position = match.end()
            token = match[0]
            if token == '"':
                in_string = not in_string
            elif token == "\\":
                if self.position == len(self.buffer):
                    parts.append(self.buffer[start:])
                    if not self._read_chunk():
                        raise ValueError("Truncated escape in source graph file object")
                    start = 0
                self.position += 1
            elif token == "{":
                depth += 1
            else:
                depth -= 1
                if depth == 0:
                    parts.append(self.buffer[start:self.position])
                    return json.loads("".join(parts))

    def files(self):
        if self._next_nonspace() != "]":
            while True:
                yield self._object()
                delimiter = self._next_nonspace()
                if delimiter == "]":
                    break
                if delimiter != ",":
                    raise ValueError("Expected a comma between source graph files")
                self.position += 1
        # Validate the closing object while the caller's transaction is active.
        trailing = (self.buffer[self.position + 1:] + self.stream.read()).strip(" \t\r\n")
        if trailing == "}":
            return
        if not trailing.startswith(","):
            raise ValueError("Expected the end of the source graph export")
        metadata = json.loads("{" + trailing[1:])
        if "files" in metadata or "format" in metadata:
            raise ValueError("Repeated source graph header")


@contextmanager
def open_export(path: Path):
    """Stream the format and files header emitted by the bootstrap producers."""
    with path.open(encoding="utf-8-sig") as stream:
        try:
            first = stream.read(_CHUNK)
        except UnicodeDecodeError:
            first = ""
        header = _HEADER.match(first)
        if header is not None:
            yield {"format": FORMAT, "files": _FileArray(stream, first, header.end()).files()}
        else:
            # Retain compatibility with older exports and alternative key orders.
            yield json.loads(path.read_bytes())
