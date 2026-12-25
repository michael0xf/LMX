#!/usr/bin/env python3
"""sqlite3_by_python.py: a stand-in for the sqlite3 command-line program.

It runs the SQL through Python's sqlite3 module and prints rows the way the
real program does in its default list mode.

Usage:
    sqlite3_by_python.py --sqlite-version
    sqlite3_by_python.py [-batch] [-bail] [-readonly] [-init FILE] [DATABASE [SQL ...]]

Options come before DATABASE, in any order. -batch and -bail are accepted and
change nothing else. -readonly opens a named DATABASE read-only, so a missing
file is an error and is not created; with ':memory:' it has no effect. A
missing DATABASE or ':memory:' is an in-memory database; without -readonly a
missing file is created. -init FILE runs the SQL of FILE first; /dev/null
gives nothing to run. Each SQL argument runs in order and the program exits;
without SQL arguments the SQL is read from standard input. Standard input and
-init files are read as UTF-8.

Output: each row is printed once, its fields joined with '|', a NULL field as
an empty string, other fields as str(value); there is no header. Float fields
print as Python prints them (repr), which may differ from the real program.

Limits: blob fields are refused; dot-commands are refused (a line starting
with '.' while no statement is pending); the first error stops the run. A
refusal or sqlite error prints 'Error: <message>' on stderr and exits 1; a bad
command line prints the usage line and exits 2.
"""

import io
import os
import sqlite3
import sys
import urllib.parse

USAGE = ("usage: sqlite3_by_python.py [-batch] [-bail] [-readonly] "
         "[-init FILE] [DATABASE [SQL ...]]")
WHITESPACE = " \t\r\n\f\v"
DEV_NULL = "/dev/null"


class Refusal(Exception):
    """A refusal or failure: the run stops and prints 'Error: <message>'."""


class UsageError(Exception):
    """A bad command line: the usage line goes to stderr and the status is 2."""


class Options(object):
    def __init__(self):
        self.version = False
        self.readonly = False
        self.init = None
        self.database = None
        self.sql = []


def write_stdout(text):
    sys.stdout.buffer.write(text.encode("utf-8") + b"\n")


def write_stderr(text):
    sys.stderr.buffer.write(text.encode("utf-8", "replace") + b"\n")


def parse_args(argv):
    """Options come first; the first other argument is DATABASE, the rest is SQL."""
    opts = Options()
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--sqlite-version":
            opts.version = True
            return opts
        if arg in ("-batch", "-bail"):
            pass
        elif arg == "-readonly":
            opts.readonly = True
        elif arg == "-init":
            if i + 1 >= len(argv):
                raise UsageError()
            opts.init = argv[i + 1]
            i += 1
        elif arg.startswith("-") and len(arg) > 1:
            raise UsageError()
        else:
            break
        i += 1
    if i < len(argv):
        opts.database = argv[i]
        opts.sql = argv[i + 1:]
    return opts


def has_tokens(text):
    """True when text holds SQL: not only whitespace, comments and ';'."""
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch in WHITESPACE or ch == ";":
            i += 1
        elif text.startswith("--", i):
            end = text.find("\n", i)
            if end < 0:
                return False
            i = end + 1
        elif text.startswith("/*", i):
            end = text.find("*/", i + 2)
            if end < 0:
                return False
            i = end + 2
        else:
            return True
    return False


def find_statement_end(buf):
    """Index of the first ';' at which sqlite3 calls the text so far complete, or -1."""
    pos = buf.find(";")
    while pos >= 0:
        if sqlite3.complete_statement(buf[:pos + 1]):
            return pos
        pos = buf.find(";", pos + 1)
    return -1


def run_statement(conn, sql):
    cur = conn.cursor()
    cur.execute(sql)
    if cur.description is None:
        return
    for row in cur:
        fields = []
        for value in row:
            if value is None:
                fields.append("")
            elif isinstance(value, bytes):
                raise Refusal("blob output is not supported by this stand-in")
            else:
                fields.append(str(value))
        write_stdout("|".join(fields))


def run_text(conn, lines):
    """Run the SQL read from lines (an iterable of text lines), in order."""
    pending = ""
    for line in lines:
        if not has_tokens(pending) and line.lstrip(WHITESPACE).startswith("."):
            raise Refusal("dot-commands are not supported by this stand-in: "
                          + line.strip())
        pending += line
        end = find_statement_end(pending)
        while end >= 0:
            sql = pending[:end + 1]
            pending = pending[end + 1:]
            if has_tokens(sql):
                run_statement(conn, sql)
            end = find_statement_end(pending)
    if has_tokens(pending):
        run_statement(conn, pending)


def read_init_file(path):
    if path == DEV_NULL or path == os.devnull:
        return ""
    try:
        with open(path, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        raise Refusal("cannot read -init file: %s" % exc)
    return data.decode("utf-8-sig")


def read_stdin():
    if sys.stdin is None:
        return ""
    return sys.stdin.buffer.read().decode("utf-8-sig")


def open_database(path, readonly):
    if path is None or path == ":memory:":
        return sqlite3.connect(":memory:", isolation_level=None)
    try:
        if readonly:
            uri = "file:" + urllib.parse.quote(os.path.abspath(path)) + "?mode=ro"
            return sqlite3.connect(uri, uri=True, isolation_level=None)
        return sqlite3.connect(path, isolation_level=None)
    except sqlite3.Error as exc:
        raise Refusal('unable to open database "%s": %s' % (path, exc))


def main(argv):
    try:
        opts = parse_args(argv)
    except UsageError:
        write_stderr(USAGE)
        return 2
    if opts.version:
        write_stdout(sqlite3.sqlite_version)
        return 0
    try:
        conn = open_database(opts.database, opts.readonly)
        if opts.init is not None:
            run_text(conn, io.StringIO(read_init_file(opts.init)))
        if opts.sql:
            for sql in opts.sql:
                run_text(conn, io.StringIO(sql))
        else:
            run_text(conn, io.StringIO(read_stdin()))
        conn.close()
    except (sqlite3.Error, Refusal, OSError, UnicodeError) as exc:
        write_stderr("Error: " + str(exc))
        return 1
    return 0


if __name__ == "__main__":
    status = main(sys.argv[1:])
    sys.stdout.flush()
    sys.stderr.flush()
    sys.exit(status)
