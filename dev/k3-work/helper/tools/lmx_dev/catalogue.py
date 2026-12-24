"""The catalogue of source graphs: the rows the kernel prints, stored and queried.

The producer is one native program of the kernel, lmx-dev/kernel-3/tests/catalogue_rows.lm2: the Reader reads a file, the
Builder's pass makes the graph clean, graph_walk gives the cells and the Printer writes names, TYPEs and values. It is built
and trusted as the syntax checker is (native_syntax.py). This module reads no LMX: it runs the producer, stores what it
printed in build/lmx_dev/catalogue/catalogue.sqlite and answers from those rows, comparing strings and numbers only.

The calls are a second producer, lmx-dev/kernel-3/tests/catalogue_calls.lm2: it runs the kernel's walk by reach over the one
graph of a program and prints the methods the walk reached and who calls whom. They belong to an entry, not to a file.

What a row is true of: the clean graph of one file. It keeps no line or column (a `diag` row does: the Reader names them
for a refusal). `definition` answers what declares a name and `references` the other places that spell it, by spelling: each
row has resolved=false, but for a reference that the last walk and the graph bind to one declaration (class Walked).
The graph does not mark CODE from DATA: a block that holds a declaration or a `return` declares for sure; a block without
one may be a call, and its row comes last in its file and says so.

The tool writes the rows of the two producers in one file, `lmx.rows`, beside a product (kernel/catalogue.lm2): read_rows
reads it, build_application stores it beside the product (`<product>.catalogue.sqlite`), query_beside answers from that
database by the same queries as query, and compare sets two databases side by side, table by table.
"""
from __future__ import annotations

import hashlib
import json
import re
import sqlite3
import subprocess
import time
import zlib
from pathlib import Path

from . import host, native_syntax, new_sources

ENTRY = "lmx-dev/kernel-3/tests/catalogue_rows.lm2"
PROGRAM = "CatalogueRows.launched\\run(Thread.item_to_ref_lmx\\launch(Thread.ref_lmx\\current()))"
PRODUCER = "kernel-3 reader, builder and printer (native)"
CALLS_ENTRY = "lmx-dev/kernel-3/tests/catalogue_calls.lm2"
CALLS_PROGRAM = ("CatalogueCalls.launched\\run(Thread.item_to_ref_KernelArena\\arena(Thread.ref_lmx\\current()) "
                 "Thread.item_to_ref_lmx\\launch(Thread.ref_lmx\\current()))")
CALLS_PRODUCER = "kernel-3 walk by reach (native)"
PROGRAM_FILE, RECIPE_FILE = "tool-program.lm2", "recipe.lm2"  # of a tree: the entry of the kernel itself, as the generations have it
CALL_QUERIES = ("callers", "callees")
MODIFIERS = ("const", "context", "required", "immutable", "independent", "uninit")  # kernel/modifiers.lm2: not names of a path
LEVELS = {1: "input", 2: "group", 4: "local"}  # where the walk says a variable stands (its rows B); 3, the module, is left unresolved
CALLS_LIMITS = ("the walk records no call by the code of the root of a program or by an entry's own stub, and counts an address "
                "taken as a call; only what the entries reach is walked")
DATABASE = "build/lmx_dev/catalogue/catalogue.sqlite"
SUFFIXES = (".lm2", ".lm3", ".lmx")
BATCH = 100
TIMEOUT = 600.0
NEEDS_WALK = "phase is syntax (the rows of files) or static (those and the calls of an entry); entry goes with static"
DECLARING = ("record", "declaration")  # `name :TYPE` declares wherever it stands; a `frame` (`name:`) only by its place
OPERANDS = ("if", "while", "return")  # heads whose own list is an expression, not statements; so is an operator's
STATEMENTS = ("return", "if", "while", "else")  # no argument of a call is one of these: what holds one is a body
UNSURE = "a call or a declaration: the graph alone does not tell"
ROWS = "lmx.rows"  # the file the tool writes beside a product whose recipe asks `catalogue: "lmx.rows"` (kernel/catalogue.lm2)
APPLICATION = ".catalogue.sqlite"  # the database of one application: beside its product, `<product>.catalogue.sqlite`
FORMAT = 5  # the number of the tables below (PRAGMA user_version): change it with them (5: walk_source has its number, and walk_listing, walk_recipe)
HASH_TEXT = re.compile(r"[0-9a-f]{8}")  # a hash of a row S: the CRC-32 of its bytes, 8 lowercase hex digits

SCHEMA = """
CREATE TABLE IF NOT EXISTS file(id INTEGER PRIMARY KEY, path TEXT NOT NULL UNIQUE, hash TEXT, length INTEGER, producer TEXT NOT NULL,
    code INTEGER NOT NULL, nodes INTEGER NOT NULL, indexedAt TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS node(file INTEGER NOT NULL REFERENCES file(id) ON DELETE CASCADE, id INTEGER NOT NULL,
    parent INTEGER NOT NULL, idx INTEGER NOT NULL, kind TEXT NOT NULL, number INTEGER NOT NULL, ref INTEGER NOT NULL,
    name TEXT NOT NULL, type TEXT NOT NULL, value TEXT NOT NULL, PRIMARY KEY(file, id));
CREATE TABLE IF NOT EXISTS diag(file INTEGER NOT NULL REFERENCES file(id) ON DELETE CASCADE, line INTEGER NOT NULL,
    col INTEGER NOT NULL, message TEXT NOT NULL);
CREATE INDEX IF NOT EXISTS node_name ON node(name, kind);
CREATE INDEX IF NOT EXISTS node_parent ON node(file, parent, idx);
CREATE TABLE IF NOT EXISTS walk(id INTEGER PRIMARY KEY CHECK(id = 1), tree TEXT NOT NULL, producer TEXT NOT NULL, hash TEXT NOT NULL,
    entries TEXT NOT NULL, outcome INTEGER NOT NULL, errors INTEGER NOT NULL, unwritten INTEGER NOT NULL, unknown TEXT NOT NULL,
    indexedAt TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS method(number INTEGER PRIMARY KEY, path TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS call(caller INTEGER NOT NULL, callee INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS binding(module TEXT NOT NULL, holder TEXT NOT NULL, method TEXT NOT NULL, name TEXT NOT NULL,
    level INTEGER NOT NULL, idx INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS binding_name ON binding(module, holder, method, name);
CREATE INDEX IF NOT EXISTS method_path ON method(path);
CREATE INDEX IF NOT EXISTS call_callee ON call(callee);
CREATE INDEX IF NOT EXISTS call_caller ON call(caller);
CREATE TABLE IF NOT EXISTS kernel_call(caller INTEGER NOT NULL, path TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS walk_source(number INTEGER NOT NULL, path TEXT PRIMARY KEY, hash TEXT, length INTEGER);
CREATE TABLE IF NOT EXISTS walk_listing(path TEXT PRIMARY KEY);
CREATE TABLE IF NOT EXISTS walk_recipe(path TEXT NOT NULL, hash TEXT NOT NULL, length INTEGER NOT NULL);
"""


def product() -> native_syntax.Product:
    folder = native_syntax.BINARY.rsplit("/", 1)[0]
    return native_syntax.Product(ENTRY, "CatalogueRows\\run", PROGRAM, PRODUCER, folder + "/catalogue_rows_kernel3",
                                 "catalogue_rows_kernel3.pin.json", "catalogue-build", "catalogue-rows-build.lock.d")


def calls_product() -> native_syntax.Product:
    folder = native_syntax.BINARY.rsplit("/", 1)[0]
    return native_syntax.Product(CALLS_ENTRY, "CatalogueCalls\\run", CALLS_PROGRAM, CALLS_PRODUCER, folder + "/catalogue_calls_kernel3",
                                 "catalogue_calls_kernel3.pin.json", "catalogue-calls-build", "catalogue-calls-build.lock.d")


def database(root: Path) -> Path:
    return root / DATABASE


def format_of(connection) -> int:
    return connection.execute("PRAGMA user_version").fetchone()[0]


def connect(root: Path, write: bool = True) -> sqlite3.Connection:
    """To write: a database with tables and another number, or none, is made anew; it is only build output."""
    return connect_at(database(root), write)


def connect_at(path: Path, write: bool = True) -> sqlite3.Connection:
    """The same rules for the database at `path`, of the repository or of one application beside its product."""
    if write:
        path.parent.mkdir(parents=True, exist_ok=True)
        connection = sqlite3.connect(path, timeout=30)
        if format_of(connection) != FORMAT:
            if connection.execute("SELECT count(*) FROM sqlite_master").fetchone()[0]:
                connection.close()
                for suffix in ("", "-wal", "-shm", "-journal"):  # a journal of the old file must not reach the new one
                    path.with_name(path.name + suffix).unlink(missing_ok=True)
                connection = sqlite3.connect(path, timeout=30)
            connection.executescript(SCHEMA + f"PRAGMA user_version = {FORMAT};")
        else:
            connection.executescript(SCHEMA)  # a table this format gained since (walk_source) is made in an older file of it too
    else:
        connection = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True, timeout=5)
    connection.execute("PRAGMA foreign_keys=ON")
    return connection


def sources(root: Path, scope) -> tuple[list[Path], list[Path]]:
    """The files of a scope and the folders it names. A name is a path from the root of the repository."""
    files, folders = set(), []
    for item in [scope] if isinstance(scope, str) else list(scope or []):
        found = (root / item).resolve()
        if not found.exists() or not found.is_relative_to(root):
            raise ValueError(f"not a file or folder of the repository (a path from its root): {item}")
        if found.is_dir():
            folders.append(found)
            files.update(path for path in found.rglob("*") if path.suffix.lower() in SUFFIXES and path.is_file())
        elif found.suffix.lower() in SUFFIXES:
            files.add(found)
        else:
            raise ValueError(f"the producer reads .lm2, .lm3 and .lmx sources only: {item}")
    if not files:
        raise ValueError("the scope names no source")
    return sorted(files), folders


def unescape(field: str) -> str:
    if "\\" not in field:
        return field
    out, at = [], 0
    while at < len(field):
        if field[at] == "\\" and at + 1 < len(field):
            out.append({"t": "\t", "n": "\n", "r": "\r"}.get(field[at + 1], field[at + 1]))
            at += 2
        else:
            out.append(field[at])
            at += 1
    return "".join(out)


def crc_text(data: bytes) -> str:
    """The CRC-32 of the bytes, as zlib computes it (reflected polynomial 0xEDB88320, initial value and final XOR 0xFFFFFFFF), as 8
    lowercase hex digits. The one hash of the importer: the hash of a source (its row S) and the freshness of a file use it."""
    return f"{zlib.crc32(data) & 0xFFFFFFFF:08x}"


def fresh(path: Path, stored_hash: str | None, stored_length: int | None) -> bool:
    """Whether the file on disk is the one the rows hold: the same length and the same CRC-32 of its bytes now. A missing file, or a
    row with no hash (NULL), is never fresh. Asked at query time; build asks it too, before its producer, to choose the files to read."""
    if stored_hash is None or stored_length is None or not path.is_file():
        return False
    data = path.read_bytes()
    return len(data) == stored_length and crc_text(data) == stored_hash


def source_row(line: str) -> tuple[int, str | None, int | None, str]:
    """A row S: `S<TAB><number><TAB><hash><TAB><length><TAB><path>`, the path last so that it may hold spaces. An old row of two
    fields, `S<TAB><number><TAB><path>`, gives no hash and no length (None): its file is never fresh."""
    fields = line.split("\t", 4)
    if len(fields) == 5:
        _, number, digest, length, path = fields
        if not (number.isdigit() and HASH_TEXT.fullmatch(digest) and length.isdigit()):
            raise ValueError(f"a row S is a number, 8 lowercase hex digits, a length and a path: {line[:200]}")
        return int(number), digest, int(length), path
    fields = line.split("\t", 2)
    if len(fields) != 3 or not fields[1].isdigit():
        raise ValueError(f"a row S is a number and a path, once for each file: {line[:200]}")
    return int(fields[1]), None, None, fields[2]


def parse(text: str, count: int) -> list[dict]:
    """What the producer printed for `count` files, in their order. A row S, in any place of the text, gives a file's hash, length
    and path; a file with no row S has none (None). A file without its F line, or without its end, raises."""
    sources, files = {}, [None] * count
    for line in text.split("\n"):
        if line.startswith("S\t"):
            number, digest, length, path = source_row(line)
            if not 1 <= number <= count or number in sources:
                raise ValueError(f"a row S names one of the {count} files, once: {line[:200]}")
            sources[number] = (digest, length, path)
        elif line.startswith("F "):
            _, number, code = line.split()
            files[int(number) - 1] = {"code": int(code), "nodes": [], "diag": []}
        elif line.startswith(("N\t", "D\t")):
            fields = line.split("\t")
            file = files[int(fields[1]) - 1]
            if line.startswith("N\t"):
                if len(fields) != 11:
                    raise ValueError(f"a row of the producer has {len(fields)} fields: {line[:200]}")
                file["nodes"].append((int(fields[2]), int(fields[3]), int(fields[4]), fields[5], int(fields[6]), int(fields[7]),
                                      unescape(fields[8]), unescape(fields[9]), unescape(fields[10])))
            else:
                file["diag"].append((int(fields[2]), int(fields[3]), unescape("\t".join(fields[4:]))))
    if any(file is None for file in files):
        raise ValueError(f"the producer answered for {sum(1 for file in files if file)} of {count} files")
    for number, file in enumerate(files, 1):
        file["hash"], file["length"], file["path"] = sources.get(number, (None, None, None))
    return files


def build(root: Path, scope, tree_root: str, runner=subprocess.run, config: Path | None = None) -> dict:
    """Read what changed of the scope and store its rows. Rows of another producer are removed: two are never answered."""
    started = time.monotonic()
    files, folders = sources(root, scope)
    made = product()
    state = native_syntax.ensure(root, runner, made)
    if state["state"] != "fresh":
        return {"execution": "unavailable", "result": "notRun", "message": f"the producer is not there ({state['state']}): {state['reason']}"}
    producer = state["binarySha256"]
    with new_sources.native_slot(config or root / "build/lmx_dev/config.json", root, "catalogue_build", f"{len(files)} files"):
        connection = connect(root)
        try:
            with connection:
                connection.execute("DELETE FROM file WHERE producer != ?", (producer,))
                for folder in folders:  # what left a folder of the scope leaves the catalogue
                    prefix = folder.relative_to(root).as_posix() + "/"
                    present = {path.relative_to(root).as_posix() for path in files}
                    for (name,) in connection.execute("SELECT path FROM file WHERE substr(path, 1, ?) = ?", (len(prefix), prefix)).fetchall():
                        if name not in present:
                            connection.execute("DELETE FROM file WHERE path = ?", (name,))
            stored = {name: (digest, length) for name, digest, length in connection.execute("SELECT path, hash, length FROM file")}
            # the one read of source bytes at build: it chooses the files the producer must read (no row is read at import)
            changed = [path for path in files if not fresh(path, *stored.get(path.relative_to(root).as_posix(), (None, None)))]
            for at in range(0, len(changed), BATCH):
                batch = changed[at:at + BATCH]
                argv = host.command(made.binary, *[host.path(path) for path in batch])
                done = runner(argv, capture_output=True, timeout=TIMEOUT, check=False)
                output = native_syntax._text(done.stdout)
                if done.returncode != 0:
                    raise RuntimeError(f"the producer ended with {done.returncode}: {(native_syntax._text(done.stderr) or output)[-400:]}")
                with connection:
                    for path, rows in zip(batch, parse(output, len(batch))):
                        name = path.relative_to(root).as_posix()
                        connection.execute("DELETE FROM file WHERE path = ?", (name,))
                        key = connection.execute("INSERT INTO file(path, hash, length, producer, code, nodes, indexedAt) VALUES(?,?,?,?,?,?,?)",
                                                 (name, rows["hash"], rows["length"], producer, rows["code"], len(rows["nodes"]),
                                                  time.strftime("%Y-%m-%dT%H:%M:%S"))).lastrowid
                        connection.executemany("INSERT INTO node VALUES(?,?,?,?,?,?,?,?,?,?)", [(key, *row) for row in rows["nodes"]])
                        connection.executemany("INSERT INTO diag VALUES(?,?,?,?)", [(key, *row) for row in rows["diag"]])
            names = [path.relative_to(root).as_posix() for path in files]
            refused, nodes = [], 0
            for name in names:
                code, count = connection.execute("SELECT code, nodes FROM file WHERE path = ?", (name,)).fetchone()
                nodes += count
                if code:
                    refused.append({"file": name, "code": code})
        finally:
            connection.close()
    return {"execution": "completed", "result": "passed", "producer": PRODUCER, "producerSha256": producer, "files": len(files),
            "read": len(changed), "unchanged": len(files) - len(changed), "nodes": nodes, "refused": refused,
            "database": DATABASE, "executesProgram": False, "durationSeconds": round(time.monotonic() - started, 3)}


def tree_digest_of(pairs) -> str:
    """The digest of a walk's sources: SHA-256 of the UTF-8 text with one line for each source, `path TAB hash NEWLINE` (the hash is
    empty where there is none), the lines in the order of their paths. It is made of the rows alone: nothing is read here."""
    text = "".join(f"{path}\t{found or ''}\n" for path, found in sorted(pairs, key=lambda pair: pair[0]))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def walk_listing_now(root: Path, tree: str) -> list[str]:
    """The names of the sources a walk of this tree reads, as the tree holds them now: every source file under the tree but its tests/
    folder and its recipe (the recipe is an input of the walk, not one of its sources). Repository-relative and sorted. No bytes are read."""
    top = root / tree
    names = []
    for path in top.rglob("*"):
        name = path.relative_to(top).as_posix()
        if path.suffix.lower() in SUFFIXES and path.is_file() and not name.startswith("tests/") and name != RECIPE_FILE:
            names.append(path.relative_to(root).as_posix())
    return sorted(names)


def recipe_row(root: Path, tree: str) -> tuple[str, str, int] | None:
    """The recipe of a tree as a row: its repository-relative path, the CRC-32 and the length of its bytes now; None where the tree has no
    recipe. The walk takes the recipe as an input, not as a source: its bytes are read here once, to be compared later, never parsed."""
    path = root / tree / RECIPE_FILE
    if not path.is_file():
        return None
    data = path.read_bytes()
    return path.relative_to(root).as_posix(), crc_text(data), len(data)


def walk_fresh(root: Path, connection) -> bool:
    """Whether the stored walk still holds as it is now: the walk row exists and it has rows S; the sources the tree holds are the names the
    walk listed (none added, none gone); the recipe is the same file by its CRC-32 and length (or there is none in either); and every row S
    of the walk is the file it names now, by its CRC-32 and length. The files are read here, once, to compare; nothing is parsed."""
    walk = connection.execute("SELECT tree FROM walk").fetchone()
    if walk is None:
        return False
    stored = connection.execute("SELECT path, hash, length FROM walk_source").fetchall()
    if not stored:  # a walk with no row S says nothing of its sources: it is no answer
        return False
    listed = sorted(path for (path,) in connection.execute("SELECT path FROM walk_listing"))
    recipe = connection.execute("SELECT path, hash, length FROM walk_recipe").fetchone()
    try:
        if listed != walk_listing_now(root, walk[0]):
            return False
        if (recipe is None) != (not (root / walk[0] / RECIPE_FILE).is_file()):
            return False
        if recipe is not None and not fresh(root / recipe[0], recipe[1], recipe[2]):
            return False
        return all(fresh(root / path, found, length) for path, found, length in stored)
    except OSError:
        return False


def current_digest(root: Path, connection) -> str | None:
    """The digest of the walk as it stands now: the digest of its rows S when walk_fresh says the walk still holds, and None when it does
    not, whatever the stored digest says (a source added, changed or gone, or a changed recipe). Asked at query time only."""
    if not walk_fresh(root, connection):
        return None
    return tree_digest_of(connection.execute("SELECT path, hash FROM walk_source").fetchall())


def parse_walk(text: str) -> dict:
    """The tabbed rows of the calls producer among the lines the walk prints of itself. No R row, no answer, and no row S either. Of the
    walk's own lines the rows of the names are read: `B|module|group|method|name|1|level|place;...`, one row of four fields for a variable.
    A row S gives a source the walk read: its number, its hash and length (none, for an old row of two fields) and its path. The rows S
    are numbered from 1 to their count, each once, and come in the order of their numbers."""
    found = {"methods": [], "calls": [], "unknown": [], "names": set(), "sources": [], "end": None}
    for line in text.split("\n"):
        fields = line.split("\t")
        if line.startswith("B|"):
            head = line.split("|", 4)
            for one in head[4].split(";") if len(head) == 5 else []:
                row = one.split("|")
                if len(row) == 4 and row[1] == "1" and row[2].isdigit() and row[3].isdigit() and int(row[3]) < 1 << 31:  # else no place was found
                    found["names"].add((head[1], head[2], head[3], row[0], int(row[2]), int(row[3])))
        elif fields[0] == "S":
            found["sources"].append(source_row(line))
        elif fields[0] == "Q" and len(fields) == 3:
            found["methods"].append((int(fields[1]), fields[2]))
        elif fields[0] == "C" and len(fields) == 3:
            found["calls"].append((int(fields[1]), int(fields[2])))
        elif fields[0] == "E" and len(fields) == 2:
            found["unknown"].append(fields[1])
        elif fields[0] == "R" and len(fields) == 6:
            found["end"] = [int(value) for value in fields[1:]]
    numbers = sorted(row[0] for row in found["sources"])
    if not numbers:
        raise ValueError("the walk printed no row S: there is no source to take its digest from")
    if numbers != list(range(1, len(numbers) + 1)):
        raise ValueError("the rows S of the walk are numbered from 1 to their count, each once")
    found["sources"].sort(key=lambda row: row[0])
    end = found["end"]
    if end is None or (end[3], end[4]) != (len(found["methods"]), len(found["calls"])):
        raise ValueError("the walk did not end with the rows it counts")
    return found


def build_calls(root: Path, tree_root: str, entry: str = "", runner=subprocess.run, config: Path | None = None) -> dict:
    """The calls of the program of a tree from its root and from the methods `entry` names (`Group\\method`, spaced). The base holds the walk
    it stored last: its rows S (walk_source: number, path, CRC-32 and length), the names of the sources the tree held then (walk_listing) and
    the recipe (walk_recipe). When the walk is of this tree, producer and entries, and walk_fresh says it still holds, the producer is not run
    and nothing is stored. Otherwise the producer runs, the digest of the walk is made of the rows S it prints (never of the disk), and the
    walk is stored again; `walked` says whether it was."""
    started = time.monotonic()
    top = (root / tree_root).resolve()
    if not top.is_relative_to(root) or not all((top / name).is_file() for name in (RECIPE_FILE, PROGRAM_FILE)):
        raise ValueError(f"not a tree with {RECIPE_FILE} and {PROGRAM_FILE} (a path from the root of the repository): {tree_root}")
    tree = top.relative_to(root).as_posix()
    made = calls_product()
    state = native_syntax.ensure(root, runner, made)
    if state["state"] != "fresh":
        return {"execution": "unavailable", "result": "notRun", "message": f"the producer of calls is not there ({state['state']}): {state['reason']}"}
    producer, entries = state["binarySha256"], " ".join(sorted(set(entry.split())))
    with new_sources.native_slot(config or root / "build/lmx_dev/config.json", root, "catalogue_build", f"walk of {tree}"):
        connection = connect(root)
        try:
            known = connection.execute("SELECT tree, producer, hash, entries FROM walk").fetchone()
            walked = False
            if not (known is not None and known[:2] == (tree, producer) and known[3] == entries and walk_fresh(root, connection)):
                argv = host.command(made.binary, host.path(top / RECIPE_FILE), host.path(top), host.path(top / PROGRAM_FILE), *entries.split())
                done = runner(argv, capture_output=True, timeout=TIMEOUT, check=False)
                output = native_syntax._text(done.stdout)
                if done.returncode != 0:
                    raise RuntimeError(f"the producer of calls ended with {done.returncode}: {(native_syntax._text(done.stderr) or output)[-400:]}")
                rows = parse_walk(output)
                for _, _, _, path in rows["sources"]:
                    if not (path.startswith("/") or (len(path) > 2 and path[1] == ":")):
                        raise ValueError(f"a row S names a relative path, and the producer prints the paths of its sources whole: {path[:200]}")
                names = repository_names(root, [path for _, _, _, path in rows["sources"]], root)
                sources = [(number, name, found, length) for name, (number, found, length, _) in zip(names, rows["sources"])]
                digest = tree_digest_of([(name, found) for _, name, found, _ in sources])
                listing = walk_listing_now(root, tree)
                recipe = recipe_row(root, tree)
                with connection:
                    for table in ("walk", "walk_source", "walk_listing", "walk_recipe", "method", "call", "binding"):
                        connection.execute(f"DELETE FROM {table}")
                    connection.execute("INSERT INTO walk VALUES(1,?,?,?,?,?,?,?,?,?)",
                                       (tree, producer, digest, entries, *rows["end"][:3], " ".join(rows["unknown"]),
                                        time.strftime("%Y-%m-%dT%H:%M:%S")))
                    connection.executemany("INSERT INTO walk_source VALUES(?,?,?,?)", sources)
                    connection.executemany("INSERT INTO walk_listing VALUES(?)", [(name,) for name in listing])
                    if recipe is not None:
                        connection.execute("INSERT INTO walk_recipe VALUES(?,?,?)", recipe)
                    connection.executemany("INSERT INTO method VALUES(?,?)", rows["methods"])
                    connection.executemany("INSERT INTO call VALUES(?,?)", rows["calls"])
                    connection.executemany("INSERT INTO binding VALUES(?,?,?,?,?,?)", sorted(rows["names"]))
                walked = True
            outcome, errors, unwritten, unknown = connection.execute("SELECT outcome, errors, unwritten, unknown FROM walk").fetchone()
            methods = connection.execute("SELECT count(*) FROM method").fetchone()[0]
            calls = connection.execute("SELECT count(*) FROM call").fetchone()[0]
        finally:
            connection.close()
    return {"tree": tree, "entries": entries.split(), "unknownEntries": unknown.split(), "walked": walked, "methods": methods,
            "calls": calls, "outcome": outcome, "refusedByWalk": errors + unwritten, "producerSha256": producer,
            "durationSeconds": round(time.monotonic() - started, 3)}


class Walked:
    """What the last walk says of the atoms of the files it read. Only a walk of the pinned producer over the sources as they
    are now speaks, and only of a file whose rows are of the text on disk."""

    def __init__(self, root: Path, connection, producer: str | None = None):
        self.root, self.connection, self.methods, self.files, self.tree = root, connection, set(), {}, None
        pin = root / native_syntax.BUILD_DIR / calls_product().pin
        known = connection.execute("SELECT tree, producer, hash FROM walk").fetchone()
        if producer is None and pin.is_file():
            producer = json.loads(pin.read_text(encoding="utf-8"))["binarySha256"]
        if known and producer is not None and producer == known[1] and current_digest(root, connection) == known[2]:
            self.tree = known[0]
            self.methods = {path for (path,) in connection.execute("SELECT path FROM method")}

    def _file(self, file: int):
        """The cells of a file the walk speaks of: id -> (parent, idx, kind, name), and the declaring cells by name. None for
        another file. Read once: a query asks of many atoms of one file."""
        if file not in self.files:
            path, stored_hash, stored_length = self.connection.execute("SELECT path, hash, length FROM file WHERE id = ?", (file,)).fetchone()
            here, read = self.root / path, None
            if (self.tree and path.startswith(self.tree + "/") and not path.startswith(self.tree + "/tests/")
                    and fresh(here, stored_hash, stored_length)):
                cells, declaring = {}, {}
                for key, parent, index, kind, name in self.connection.execute(
                        "SELECT id, parent, idx, kind, name FROM node WHERE file = ?", (file,)):
                    cells[key] = (parent, index, kind, name)
                    if kind in DECLARING:
                        declaring.setdefault(name, []).append(key)
                read = cells, declaring
            self.files[file] = read
        return self.files[file]

    def declaration(self, file: int, node: int) -> tuple[int, str] | None:
        """The cell that declares the variable this atom reads, with its level; None where the walk and the graph do not give
        one answer. A later step of a path, and the name of a named actual, are no variables."""
        read = self._file(file)
        if read is None:
            return None
        cells, declaring = read
        chain, at = [], node
        while at:
            chain.append(at)
            at = cells[at][0]
        rows = [cells[key] for key in chain]
        index_, name, up = rows[0][1], rows[0][3], rows[1:]
        if up and up[0][3] == "\\" and index_ > 0:
            return None
        method = None
        for place_, row in enumerate(up):
            if row[2] == "frame" and row[3] not in MODIFIERS:
                path = [one[3] for one in reversed(up[place_:]) if one[3] not in MODIFIERS]
                if "\\".join(path) in self.methods:
                    method, names = chain[place_ + 1], path
                    break
        if method is None or len(names) < 3:
            return None
        if up[0][3] == ":=" and index_ == 0:
            # `x := e` among statements assigns x; among the arguments of a call it names the formal of the called
            holder = up[1]
            body = chain[2] == method or holder[3] in ("if", "while", "else") or (holder[2] == "group" and up[2][3] in ("if", "while"))
            if not body:
                return None
        answers = self.connection.execute("SELECT DISTINCT level, idx FROM binding WHERE module = ? AND holder = ? AND method = ? AND name = ?",
                                          (names[0], names[-2], names[-1], name)).fetchall()
        if len(answers) != 1 or answers[0][0] not in LEVELS:
            return None
        level, index = answers[0]

        def holds(key):  # the Structure a cell stands in: a modifier (`const:`) is not one
            key = cells[key][0]
            while key and cells[key][3] in MODIFIERS:
                key = cells[key][0]
            return key

        declared = []  # the declarations of the name under the method
        for key in declaring.get(name, ()):
            at = key
            while at and at != method:
                at = cells[at][0]
            if at:
                declared.append(key)
        if level == 4:
            if len(declared) != 1 or cells[declared[0]][1] != index:
                return None
            return declared[0], LEVELS[level]
        # a place of the method's group, where its inputs stand (1), or of a Structure further out (2): the method must not declare the name itself
        if declared:
            return None
        outer = [holds(method)]
        if level == 2:
            at, outer = holds(outer[0]) if outer[0] else 0, []
            while at:
                outer.append(at)
                at = holds(at)
        found = [key for key in declaring.get(name, ()) if holds(key) in outer and holds(key) and cells[key][1] == index]
        return (found[0], LEVELS[level]) if len(found) == 1 else None


def query_calls(root: Path, connection, name: str, parameters: dict, offset: int, limit: int, producer: str | None = None) -> dict:
    """callers or callees of the methods whose path is `name` or ends with its names. Its walk is of `producer`; none means the pin."""
    if set(parameters) != {"name"} or not parameters["name"]:
        raise ValueError(f"{name} takes ['name']: a method, or its path `Group\\method`")
    pin = root / native_syntax.BUILD_DIR / calls_product().pin
    known = connection.execute("SELECT tree, producer, hash, entries, errors + unwritten FROM walk").fetchone()
    if producer is None and pin.is_file():
        producer = json.loads(pin.read_text(encoding="utf-8"))["binarySha256"]
    if not known or producer is None or producer != known[1]:
        return {"execution": "unavailable", "result": "notRun", "message": "there are no calls of this producer yet: run catalogue_build with phase=static"}
    tree, producer, digest, entries, refused = known
    wanted = parameters["name"]
    matched = [path for (path,) in connection.execute("SELECT DISTINCT path FROM method ORDER BY path")
               if path == wanted or path.endswith("\\" + wanted)]
    mine, other, word = ("callee", "caller", "caller") if name == "callers" else ("caller", "callee", "callee")
    items = []
    if matched:
        marks = ",".join("?" * len(matched))
        items = [{"method": own, word: path, "sites": sites} for own, path, sites in connection.execute(
            f"SELECT m.path, o.path, count(*) FROM call c JOIN method m ON m.number = c.{mine} JOIN method o ON o.number = c.{other} "
            f"WHERE m.path IN ({marks}) GROUP BY m.path, o.path ORDER BY m.path, o.path LIMIT ? OFFSET ?", [*matched, limit + 1, offset])]
    return {"execution": "completed", "result": "passed", "answers": WORDS[name], "producerSha256": producer, "tree": tree,
            "entries": entries.split(), "stale": current_digest(root, connection) != digest, "refusedByWalk": refused, "matched": matched,
            "limits": CALLS_LIMITS, "items": items[:limit], "offset": offset,
            "nextOffset": offset + limit if len(items) > limit else None}


def _path(connection, cache: dict, file: int, node: int) -> tuple[list[str], list[int]]:
    """The names of the cells from the root of the file to this one, and their places: a `node` row is found by them. A list,
    not one string: a name may itself hold a backslash. A cell with no name stands as its kind in brackets."""
    names, places = [], []
    while node:
        if (file, node) not in cache:
            cache[(file, node)] = connection.execute("SELECT parent, idx, name, kind FROM node WHERE file = ? AND id = ?", (file, node)).fetchone()
        parent, index, name, kind = cache[(file, node)]
        names.append(name or f"({kind})")
        places.append(index)
        node = parent
    return names[::-1], places[::-1]


def _named(query: str, parameters: dict) -> tuple[str, list]:
    wanted = {"definition": ({"name"}, {"file"}), "references": ({"name"}, {"file"}),
              "forms": ({"head"}, {"parentHead", "prevSiblingHead", "file"}), "diagnostics": (set(), {"file"})}[query]
    missing, unknown = wanted[0] - set(parameters), set(parameters) - wanted[0] - wanted[1]
    if missing or unknown:
        raise ValueError(f"{query} takes {sorted(wanted[0])} and may take {sorted(wanted[1])}")
    where, values = ["f.producer = ?"], []
    if parameters.get("file"):
        where.append("f.path = ?")
        values.append(parameters["file"])
    if query == "diagnostics":
        return ("SELECT f.path, d.line, d.col, d.message FROM diag d JOIN file f ON f.id = d.file WHERE " + " AND ".join(where)
                + " ORDER BY f.path, d.line", values)
    join = ""
    if query in ("definition", "references"):
        where += ["n.name = ?", "n.kind IN ('record', 'declaration', 'frame', 'atom')"]
        values += [parameters["name"]]
    else:
        where.append("n.name = ?")
        values.append(parameters["head"])
        if parameters.get("parentHead") is not None:
            join += " JOIN node p ON p.file = n.file AND p.id = n.parent"
            where.append("p.name = ?")
            values.append(parameters["parentHead"])
        if parameters.get("prevSiblingHead") is not None:
            join += " JOIN node s ON s.file = n.file AND s.parent = n.parent AND s.idx = n.idx - 1"
            where.append("s.name = ?")
            values.append(parameters["prevSiblingHead"])
    return (f"SELECT f.path, n.file, n.id, n.kind, n.name, n.type, n.value, n.parent FROM node n JOIN file f ON f.id = n.file{join} WHERE "
            + " AND ".join(where) + " ORDER BY f.path, n.id", values)


def _holds_declaration(connection, file: int, node: int) -> bool:
    """A declaration or a statement somewhere under this cell: the arguments of a call hold neither, so it is a body."""
    below = [node]
    while below:
        at = below.pop()
        for key, kind, name in connection.execute("SELECT id, kind, name FROM node WHERE file = ? AND parent = ?", (file, at)):
            if kind in DECLARING or (kind == "frame" and name in STATEMENTS):
                return True
            below.append(key)
    return False


def _is_expression(connection, file: int, parent: int, index: int) -> bool:
    """Whether what stands at `index` of the cell `parent` is inside an expression and not a member of a list of statements.
    A `group` is the body of an `if` or a `while`, after its condition; anywhere else it is parentheses."""
    if not parent:
        return False
    kind, head, above, at = connection.execute("SELECT kind, name, parent, idx FROM node WHERE file = ? AND id = ?",
                                               (file, parent)).fetchone()
    if kind == "group":
        holder = connection.execute("SELECT kind, name FROM node WHERE file = ? AND id = ?", (file, above)).fetchone()
        return not (holder and holder[0] == "frame" and holder[1] in ("if", "while") and at > 0)
    if kind != "frame":
        return True  # the value of a declaration or an index
    if head in ("if", "while"):
        return index == 0  # the condition; what follows it is the body
    return head in OPERANDS or not any(one.isalnum() or one == "_" for one in head)


def place(connection, file: int, node: int, kind: str, parent: int) -> str:
    """What a row that spells a name is: "declares", "unsure" or "spells"."""
    if kind in DECLARING:
        return "declares"
    if kind == "atom":
        return "spells"
    index = connection.execute("SELECT idx FROM node WHERE file = ? AND id = ?", (file, node)).fetchone()[0]
    if _is_expression(connection, file, parent, index):
        return "spells"  # a step of a path, an operand, a condition, a returned value, the value of a declaration
    return "declares" if _holds_declaration(connection, file, node) else "unsure"


def chosen(connection, query: str, rows: list) -> list:
    """The rows of `definition` or `references` with their place; a file's unsure declarations after its sure ones, each
    group in the order of the source."""
    kept = []
    for row in rows:
        path, file, node, kind, _, _, _, parent = row
        what = place(connection, file, node, kind, parent)
        if (what == "spells") == (query == "references"):
            kept.append((path, what == "unsure", node, row[:7], what))
    return [(row, what) for *_, row, what in sorted(kept)]


WORDS = {"definition": "declared under this name", "references": "atoms that spell this name",
         "forms": "cells with this name where it stands", "diagnostics": "what the Reader refused",
         "callers": "methods whose walked text calls the name", "callees": "methods the walked text of the name calls"}


def stale_files(root: Path, connection, producer: str) -> int:
    """The files of the producer's rows that are not fresh: missing, with no hash, or with another length or hash on disk now."""
    return sum(not fresh(root / name, stored_hash, stored_length) for name, stored_hash, stored_length in
               connection.execute("SELECT path, hash, length FROM file WHERE producer = ?", (producer,)))


def _arguments(name: str, sql: str, offset: int, limit: int) -> None:
    if bool(name) == bool(sql):
        raise ValueError("give a named query or sql, one of the two")
    if type(offset) is not int or type(limit) is not int or offset < 0 or not 1 <= limit <= 1000:
        raise ValueError("offset is at least 0 and limit from 1 to 1000")


def query(root: Path, name: str, parameters: dict | None, sql: str, offset: int, limit: int, timeout_ms: int) -> dict:
    """A named query or one SELECT over the rows of the producer the pin names now."""
    _arguments(name, sql, offset, limit)
    pin = root / native_syntax.BUILD_DIR / product().pin
    if not database(root).is_file() or not pin.is_file():
        return {"execution": "unavailable", "result": "notRun", "message": "there is no catalogue yet: run catalogue_build"}
    producer = json.loads(pin.read_text(encoding="utf-8"))["binarySha256"]
    return _answer(root, database(root), producer, name, parameters, sql, offset, limit, timeout_ms)


def query_beside(root: Path, product_path: Path, name: str, parameters: dict | None, sql: str, offset: int, limit: int,
                 timeout_ms: int) -> dict:
    """The queries of query over the database of one application, beside its product (beside_database). Its rows and its walk
    are of the one producer that the rows name."""
    _arguments(name, sql, offset, limit)
    path = beside_database(product_path)
    if not path.is_file():
        return {"execution": "unavailable", "result": "notRun", "message": "there is no catalogue of this application yet: build_application"}
    connection = connect_at(path, write=False)
    try:
        if format_of(connection) != FORMAT:
            return {"execution": "unavailable", "result": "notRun", "message": "the database is of another format: build_application"}
        producers = [one for (one,) in connection.execute("SELECT DISTINCT producer FROM file")]
    finally:
        connection.close()
    if len(producers) != 1:
        return {"execution": "unavailable", "result": "notRun", "message": f"the rows name {len(producers)} producers: build_application again"}
    return _answer(root, path, producers[0], name, parameters, sql, offset, limit, timeout_ms, walk_producer=producers[0])


def _answer(root: Path, database_path: Path, producer: str, name: str, parameters: dict | None, sql: str, offset: int, limit: int,
            timeout_ms: int, walk_producer: str | None = None) -> dict:
    """One answer of query, over the database at database_path: the rows are of producer, the walk of walk_producer (none: the pin)."""
    if name == "symbol":
        return {"execution": "unavailable", "result": "notRun", "message": "needs the translator's C names: they are not rows of the catalogue"}
    if name and name not in WORDS:
        raise ValueError(f"the named queries are {', '.join(WORDS)}")
    connection = connect_at(database_path, write=False)
    try:
        if format_of(connection) != FORMAT:
            return {"execution": "unavailable", "result": "notRun", "message": "the database is of another format: run catalogue_build"}
        if name in CALL_QUERIES:
            return query_calls(root, connection, name, dict(parameters or {}), offset, limit, walk_producer)
        stale = stale_files(root, connection, producer)
        deadline = time.monotonic() + max(1, min(timeout_ms, 30000)) / 1000
        connection.set_progress_handler(lambda: int(time.monotonic() > deadline), 1000)
        if sql:
            allowed = (sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ, sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE)
            connection.set_authorizer(lambda action, *rest: sqlite3.SQLITE_OK if action in allowed else sqlite3.SQLITE_DENY)
            cursor = connection.execute(sql)
            columns = [column[0] for column in cursor.description or []]
            rows = cursor.fetchmany(offset + limit + 1)[offset:]
            items = [dict(zip(columns, row)) for row in rows[:limit]]
        else:
            text, values = _named(name, dict(parameters or {}))
            if name in ("definition", "references"):
                rows = chosen(connection, name, connection.execute(text, [producer, *values]).fetchall())[offset:offset + limit + 1]
            else:
                rows = [(row[:7], "") for row in
                        connection.execute(text + " LIMIT ? OFFSET ?", [producer, *values, limit + 1, offset]).fetchall()]
            items, cache = [], {}
            walked = Walked(root, connection, walk_producer) if name == "references" else None
            for row, what in rows[:limit]:
                if name == "diagnostics":
                    items.append(dict(zip(("file", "line", "column", "message"), row)))
                    continue
                file, key, node, kind, cell, type_, value = row
                path, places = _path(connection, cache, key, node)
                item = {"file": file, "path": path, "places": places, "kind": kind, "name": cell, "type": type_, "value": value}
                if name in ("definition", "references"):
                    item["resolved"] = False  # true where the last walk and the graph name one declaration
                found = walked.declaration(key, node) if walked and kind == "atom" else None
                if found:
                    declared, where_ = _path(connection, cache, key, found[0])
                    item["resolved"] = True
                    item["declaration"] = {"file": file, "path": declared, "places": where_, "level": found[1]}
                if what == "unsure":
                    item["unsure"] = UNSURE
                items.append(item)
    except sqlite3.DatabaseError as error:
        return {"execution": "completed", "result": "refused", "message": str(error)}
    finally:
        connection.close()
    answer = {"execution": "completed", "result": "passed", "producerSha256": producer, "staleFiles": stale, "items": items,
              "offset": offset, "nextOffset": offset + limit if len(rows) > limit else None}
    if name:
        answer["answers"] = WORDS[name]
    return answer


def rows_beside(product_path: Path) -> Path:
    """The file of the rows that the tool writes beside the product, as the recipe names it."""
    return product_path.parent / ROWS


def beside_database(product_path: Path) -> Path:
    """The database of one application: beside its product, `<product>.catalogue.sqlite`."""
    return product_path.with_name(product_path.name + APPLICATION)


def read_rows(text: str) -> dict:
    """What the tool wrote beside a product (kernel/catalogue.lm2), read whole, in any order of its lines: the files that `S`
    numbers, with their paths as the compiler had them (raw) and their hashes and lengths (the bytes the compiler read), what
    each holds as parse reads the producer's `F`, `D` and `N` rows, the walk as parse_walk reads the calls producer's rows (`B`,
    `Q`, `C`, `E`, `R`), and the calls into kernel methods whose C stands ready (`T`: the number of the caller and the method's
    path). A file without its S row, or a walk without its R row, raises."""
    lines = text.split("\n")
    named = {}
    for line in lines:
        if line.startswith("S\t"):
            number, _, _, path = source_row(line)
            if number in named:
                raise ValueError(f"a row S is a number and a path, once for each file: {line[:200]}")
            named[number] = path
    if sorted(named) != list(range(1, len(named) + 1)):
        raise ValueError("the files of the rows are numbered from 1 to their count: a row S is missing")
    try:
        files = parse(text, len(named))
    except IndexError as error:
        raise ValueError("a row names a file that has no row S") from error
    kernel = []
    for line in lines:
        if line.startswith("T\t"):
            fields = line.split("\t", 2)
            if len(fields) != 3 or not fields[1].isdigit():
                raise ValueError(f"a row T is a number and a path: {line[:200]}")
            kernel.append((int(fields[1]), fields[2]))
    return {"paths": [named[number] for number in range(1, len(named) + 1)], "files": files, "walk": parse_walk(text),
            "kernel": kernel}


def repository_names(root: Path, given: list[str], launched: Path) -> list[str]:
    """The names, from the root of the repository, of the files that the rows S of a producer give, each as the producer had it:
    absolute, or relative to the folder it was launched in (launched). Every file must be a file of the repository. Only the places
    are looked up here: no file's bytes are read."""
    root = root.resolve()
    names = []
    for text in given:
        path = Path(_windows_form(text))
        here = (path if path.is_absolute() else launched / path).resolve()
        if not here.is_relative_to(root) or not here.is_file():
            raise ValueError(f"a file of the rows is no source of the repository: {text}")
        names.append(here.relative_to(root).as_posix())
    if len(set(names)) != len(names):
        raise ValueError("a file of the rows is named twice: two row S give the same path")
    return names


def _windows_form(text: str) -> str:
    """On Windows the phases run in the WSL VM and print the VM's form of a path (host.path: /mnt/<drive>/...): it is read back to the
    Windows form here, so that it maps under the root. Any other text is as it is."""
    match = re.match(r"^/mnt/([a-z])/(.*)$", text) if host.windows() else None
    return f"{match.group(1).upper()}:/{match.group(2)}" if match else text


def build_rows(root: Path, text: str, database_path: Path, tree: str, producer: str | None = None, entries: str = "",
               launched_in: Path | None = None) -> dict:
    """Store what one rows file holds in the tables the two producers fill, in the database at database_path, which it replaces:
    the rows of one file are the whole catalogue it names, and the kernel's calls of `T` go to kernel_call. Each path of `S` is
    as the compiler had it: relative to the folder it was launched in (launched_in, the root by default) or absolute. Each
    path must be a file of the repository; each file's hash and length are the ones its row `S` gives, the bytes the compiler
    read, and are never taken from the disk here. The walk's digest is made of the paths and hashes of the S rows (walk_source), never
    of the disk. producer names the compiler (its binary's sha256); none means the hash of the rows."""
    started = time.monotonic()
    root = root.resolve()
    launched = (launched_in or root).resolve()
    rows = read_rows(text)
    producer = producer or hashlib.sha256(text.encode("utf-8")).hexdigest()
    top = (root / tree).resolve()
    if not top.is_relative_to(root) or not top.is_dir():
        raise ValueError(f"not a folder of the repository: {tree}")
    tree = top.relative_to(root).as_posix()
    names = repository_names(root, rows["paths"], launched)
    # translate walks the very files it read, so the S rows of this rows file are the walk's reads, and walk_source takes them.
    sources = [(number, name, file["hash"], file["length"])
               for number, (name, file) in enumerate(zip(names, rows["files"]), start=1)]
    digest, now = tree_digest_of([(name, found) for _, name, found, _ in sources]), time.strftime("%Y-%m-%dT%H:%M:%S")
    connection = connect_at(database_path, write=True)
    try:
        with connection:
            for table in ("kernel_call", "binding", "call", "method", "walk", "walk_source", "walk_listing", "walk_recipe", "file"):
                connection.execute(f"DELETE FROM {table}")
            nodes = 0
            for name, file in zip(names, rows["files"]):
                key = connection.execute("INSERT INTO file(path, hash, length, producer, code, nodes, indexedAt) VALUES(?,?,?,?,?,?,?)",
                                         (name, file["hash"], file["length"], producer, file["code"], len(file["nodes"]), now)).lastrowid
                connection.executemany("INSERT INTO node VALUES(?,?,?,?,?,?,?,?,?,?)", [(key, *row) for row in file["nodes"]])
                connection.executemany("INSERT INTO diag VALUES(?,?,?,?)", [(key, *row) for row in file["diag"]])
                nodes += len(file["nodes"])
            walk = rows["walk"]
            connection.execute("INSERT INTO walk VALUES(1,?,?,?,?,?,?,?,?,?)",
                               (tree, producer, digest, entries, *walk["end"][:3], " ".join(walk["unknown"]), now))
            connection.executemany("INSERT INTO walk_source VALUES(?,?,?,?)", sources)
            connection.executemany("INSERT INTO walk_listing VALUES(?)", [(name,) for name in walk_listing_now(root, tree)])
            recipe = recipe_row(root, tree)
            if recipe is not None:
                connection.execute("INSERT INTO walk_recipe VALUES(?,?,?)", recipe)
            connection.executemany("INSERT INTO method VALUES(?,?)", walk["methods"])
            connection.executemany("INSERT INTO call VALUES(?,?)", walk["calls"])
            connection.executemany("INSERT INTO binding VALUES(?,?,?,?,?,?)", sorted(walk["names"]))
            connection.executemany("INSERT INTO kernel_call VALUES(?,?)", rows["kernel"])
    finally:
        connection.close()
    where = database_path.resolve()
    return {"execution": "completed", "result": "passed", "producerSha256": producer, "tree": tree, "files": len(names),
            "nodes": nodes, "methods": len(walk["methods"]), "calls": len(walk["calls"]), "kernelCalls": len(rows["kernel"]),
            "database": where.relative_to(root).as_posix() if where.is_relative_to(root) else str(where),
            "executesProgram": False, "durationSeconds": round(time.monotonic() - started, 3)}


def build_application(root: Path, product_path: Path, tree: str, producer: str | None = None, entries: str = "",
                      rows: Path | None = None, launched_in: Path | None = None) -> dict:
    """The database of one application, beside its product (beside_database), from the rows the tool wrote beside the product
    (rows_beside, unless rows says where they are)."""
    source = rows or rows_beside(product_path)
    return build_rows(root, source.read_text(encoding="utf-8"), beside_database(product_path), tree, producer, entries, launched_in)


COMPARED = {  # the tables, each row as it stands in the order it was inserted: ids of files, the producers' identity and the times are left out
    "file": "SELECT path, hash, length, code, nodes FROM file ORDER BY id",
    "node": "SELECT f.path, n.id, n.parent, n.idx, n.kind, n.number, n.ref, n.name, n.type, n.value FROM node n "
            "JOIN file f ON f.id = n.file ORDER BY n.rowid",
    "diag": "SELECT f.path, d.line, d.col, d.message FROM diag d JOIN file f ON f.id = d.file ORDER BY d.rowid",
    "walk": "SELECT tree, entries, hash, outcome, errors, unwritten, unknown FROM walk ORDER BY id",
    "method": "SELECT number, path FROM method ORDER BY rowid",
    "call": "SELECT caller, callee FROM call ORDER BY rowid",
    "binding": "SELECT module, holder, method, name, level, idx FROM binding ORDER BY rowid",
    "kernel_call": "SELECT caller, path FROM kernel_call ORDER BY rowid",
    "walk_source": "SELECT number, path, hash, length FROM walk_source ORDER BY number",
    "walk_listing": "SELECT path FROM walk_listing ORDER BY path",
    "walk_recipe": "SELECT path, hash, length FROM walk_recipe ORDER BY path",
}


def compare(first: Path, second: Path, limit: int = 20) -> dict:
    """Table by table, the rows of two databases side by side (COMPARED). Each table maps to its row counts, whether the two
    agree row by row and in order, and the first rows where they differ (up to limit)."""
    stores = []
    for path in (first, second):
        connection = connect_at(path, write=False)
        try:
            stores.append({table: connection.execute(sql).fetchall() for table, sql in COMPARED.items()})
        finally:
            connection.close()
    result = {}
    for table in COMPARED:
        a, b = stores[0][table], stores[1][table]
        result[table] = {"first": len(a), "second": len(b), "same": a == b,
                         "differences": [(x, y) for x, y in zip(a, b) if x != y][:limit]}
    return result
