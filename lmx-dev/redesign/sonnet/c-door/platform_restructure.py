#!/usr/bin/env python3
"""Rebuild kernel/platform.lm2: the portable groups once, the OS groups under an os receiver inside the package.

    platform_restructure.py PLATFORM.lm2 [--apply]

Before: `os:` at the root, each branch holding its includes and a whole `Platform:` package.
After:  the portable includes, one root `os:` that only selects the OS headers, and one `Platform:` package that holds the
portable groups and an inner `os:` with the groups of each branch. The OS groups keep their lines and their indentation.
"""
import sys
from pathlib import Path

PORTABLE = '''include: "<stdio.h>"
include: "<stdlib.h>"
include: "<limits.h>"
os:
    win:
        include: "<windows.h>"
        include: "<direct.h>"
    default:
        include: "<pthread.h>"
        include: "<sched.h>"
        include: "<time.h>"
        include: "<unistd.h>"

Platform:
    text:
        @char: text
        line:
            c.puts(text)
        abort:
            c.fputs(text c.stderr)
            c.fflush(c.NULL)
            c.abort()
    text_code:
        @char: text
        int: code
        line:
            c.printf("%s %d\\n" text code)
    code:
        int: code
        exit:
            c.exit(code)
    name:
        @char: name
        return: @char
        environment:
            return: c.getenv(name)
    uint:
        return: uint
        maximum:
            return: (cast: (uint) c.UINT_MAX)
    path_mode:
        @char: path
        @char: mode
        return: @
        open:
            return: c.fopen(path mode)
    stream:
        @: stream
        close:
            c.fclose(stream)
        rewind:
            c.rewind(stream)
    stream_bytes_count:
        @: stream
        @: bytes
        size_t: count
        return: size_t
        read:
            return: c.fread(bytes 1U count stream)
        write:
            return: c.fwrite(bytes 1U count stream)
    stream_text:
        @: stream
        @char: text
        return: int
        write:
            return: c.fputs(text stream)
    os:
'''


def main():
    path = Path(sys.argv[1])
    lines = path.read_text(encoding="utf-8").split("\n")
    assert lines[0] == "os:" and lines[1] == "    win:", lines[:2]
    win_head = next(i for i, line in enumerate(lines) if line == "        Platform:")
    default_at = next(i for i, line in enumerate(lines) if line == "    default:")
    default_head = next(i for i, line in enumerate(lines) if i > default_at and line == "        Platform:")
    win_groups = lines[win_head + 1:default_at]
    default_groups = lines[default_head + 1:]
    while default_groups and default_groups[-1] == "":
        default_groups.pop()
    text = PORTABLE + "        win:\n" + "\n".join(win_groups) + "\n        default:\n" + "\n".join(default_groups) + "\n"
    if "--apply" in sys.argv:
        path.write_bytes(text.encode("utf-8"))
        print("written", path)
    else:
        print(text[:1500])


if __name__ == "__main__":
    main()
