"""What the unit of the tool reaches in the kernel, file by file (asked by fable_pc for the note BOOTSTRAP-LEAVES, 20 December).

The second argument is the product C the tool wrote, or — for a run that kept it — the unit text (unit.l1). A file of the kernel
holds a module (its head at column 0), or a registry (`prototype:` of atomic_doors.lm2), or both (layout.lm2: `layout:`), beside
`include:` and `os:` lines. A group of a source is a METHOD when CODE stands in it four spaces deeper than its head: a statement
(an assignment, a call, `return:` with a value), or nothing but fields and the TYPE of its result with a group `run:` under it —
then the method is the group `run` itself and the group above it is its DATA (kernel/stub.lm2). A field (`name :TYPE value`,
`size_t: count size`), a nested group, a comment and `return:` with a TYPE prove nothing.

  reached      one of the methods of the module is a function of the C, or a record the file declares is named in the C
  not reached  neither

The C name of a method is made as kernel/l1_cname.lm2 makes it (c_name below), so every function of the C is accounted for: the
ones no method of the kernel files names are listed apart (the root R0, the `main` of the seam, the operator `sys.compile`).

For a reached file of the old road (binding*, expression, typing, static, lower*, translation*, parser*, l1_callee) the methods of
the unit are listed with the lines of the kernel that call them (a line of any kernel file where the path of the module is
written before a bracket). A method with no line found is called from its own module by a short name, or by nobody (it is
reached as DATA).

Usage: python unit_reach.py <the kernel folder> <the product C | the kept unit> <the report to write>
"""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path
import re
import sys

HEAD = re.compile(r"^([A-Za-z_][A-Za-z_0-9]*):$")
GROUP = re.compile(r"^( +)([A-Za-z_][A-Za-z_0-9]*(?:\\[A-Za-z_][A-Za-z_0-9]*)*):$")  # a group's name may be a path
FIELD = re.compile(r"^ +[A-Za-z_][A-Za-z_0-9]* :")  # `name :TYPE value`
# `size_t: count size`: fields of one TYPE, the TYPE first (a word of a type: `@…`, a keyword, a name that begins with a capital)
TYPED = re.compile(r"^ +(?:@+\s*\(*|)(?:unsigned\s+|signed\s+|const\s+)*(?:u?int[A-Za-z_0-9]*|size_t|ssize_t|ptrdiff_t|char|short|long|double"
                   r"|float|void|_Bool|bool|[A-Z][A-Za-z_0-9]*)[\[\] *]*:\s+\S")
TYPE_WORD = re.compile(r"^(u?int|size_t|ssize_t|ptrdiff_t|char|short|long|unsigned|signed|void|double|float|_Bool|bool|[A-Z])[A-Za-z_0-9]*$")
NOT_A_STRUCTURE = {"include", "os", "end"}
FENCE = re.compile(r"-{3,}$")  # the closing marker of a group, optional (AGENT_RULES.md: a fence of 3–80 dashes)
REGISTRIES = {"prototype", "layout", "tls"}
OLD_ROAD = re.compile(r"^(binding|expression|typing|static|lower|translation|parser|l1_?callee)[a-z_0-9]*$", re.IGNORECASE)
CALL = re.compile(r"(?<![A-Za-z_0-9])((?:binding|expression|typing|static|lower|translation|parser|l1_?callee)[A-Za-z_0-9]*)\\"
                  r"((?:[A-Za-z_][A-Za-z_0-9]*\\)*[A-Za-z_][A-Za-z_0-9]*)\(", re.IGNORECASE)


def indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def is_type_return(text: str) -> bool:
    """`return: @`, `return: int`, `return: @KernelLmx`: the TYPE of the result, a line of DATA. `return: c.calloc(count size)`: a statement."""
    after = text[len("return:"):].strip()
    if "(" in after:
        return False
    if TYPE_WORD.match(after):
        return True  # one word: a keyword of a type, a name of stdint (`uint64_t`), or a name that begins with a capital
    first = after.split(" ")[0] if after else ""
    return not first or first[0] in "@["  # `@`, `@@char`, `@KernelLmx`, `[]int`


def is_method(lines: list[str], at: int, depth: int) -> bool:
    while at < len(lines):
        line = lines[at]
        if line.strip():
            here = indent(line)
            if here <= depth:
                break
            if here == depth + 4:
                text = line[depth + 4:]
                if text == "run:":
                    return False  # the group is the DATA of the method: the method is the group `run` under it
                if text.startswith("#") or FENCE.match(text) or GROUP.match(line) or FIELD.match(line) or TYPED.match(line):
                    pass  # a comment, a fence `---`, a nested group, a field: no proof of code
                elif text.startswith("return:"):
                    if not is_type_return(text):
                        return True
                elif text.startswith("foreign:") or text.startswith("context:"):
                    pass
                else:
                    return True
        at += 1
    return False


def module_has_top_data(lines: list[str], at: int) -> bool:
    """A module whose own DATA stands at four spaces under its head (the common header of its methods: `arena :@KernelArena`, `return: @char`).
    The unit prints such a module with a group of its own name between the head and the methods (unit.l1: `L1EmitDecl:` / `L1EmitDecl:` /
    `declaration_text:`), so the path of a method of it names the module twice."""
    while at < len(lines):
        line = lines[at]
        if line.strip():
            here = indent(line)
            if here == 0:
                return False
            if here == 4 and not line[4:].startswith(("#", "import:")) and not FENCE.match(line[4:]) and not GROUP.match(line):
                return True
        at += 1
    return False


def groups(lines: list[str]) -> list[tuple[str, str, list[str]]]:
    """The heads of the text: (kind, name, path), kind one of module, registry, method, group; the path by backslashes."""
    found: list[tuple[str, str, list[str]]] = []
    stack: list[tuple[int, list[str]]] = []  # (indent, path) of the groups open; `os` and `branch` mark a branch of the target
    top_data = False
    module = ""
    for number, line in enumerate(lines):
        head = HEAD.match(line)
        if head:
            stack = []
            module = head.group(1)
            if module in NOT_A_STRUCTURE:
                module = ""
                continue
            is_registry = module in REGISTRIES or module[0].islower()
            found.append(("registry" if is_registry else "module", module, [module]))
            stack.append((0, [module]))
            top_data = not is_registry and module_has_top_data(lines, number + 1)
            continue
        group = GROUP.match(line)
        if not group:
            continue
        depth, name = len(group.group(1)), group.group(2)
        while stack and stack[-1][0] >= depth:
            stack.pop()
        parent = stack[-1][1] if stack else []
        if name == "os" or parent == ["os"]:
            stack.append((depth, ["os" if name == "os" else "branch"]))
            continue
        # the nearest group open that is no branch of the target
        holder = next((held for _, held in reversed(stack) if held not in (["os"], ["branch"])), [])
        parts = name.split("\\")
        inside_registry = bool(stack) and stack[0][1][0] in REGISTRIES
        kind = "method" if is_method(lines, number + 1, depth) and not inside_registry else "group"
        if len(parts) > 1 and parts[0] == module:
            path = [module] + parts[1:]  # a head written from its module: `L1Headers\heads:` is the group `heads` of L1Headers
        else:
            path = holder + parts
            if top_data and kind == "method" and holder == [module]:
                path = [module, module] + parts  # a method whose inputs are the DATA of its module: the unit names the module twice
        if name != "else":
            found.append((kind, name, path))
        stack.append((depth, path))
    return found


def c_name(path: str) -> str:
    """The C name of a method (kernel/l1_cname.lm2): `l_`, the first forty bytes of its path (a byte that is no letter, digit or `_`
    is written `_`), `_`, and sixteen hex of FNV-1a over the bytes of the path."""
    readable = "".join(character if character.isascii() and (character.isalnum() or character == "_") else "_" for character in path[:40])
    value = 0xcbf29ce484222325
    for byte in path.encode("utf-8"):
        value = ((value ^ byte) * 0x100000001b3) % (1 << 64)
    return "l_%s_%016x" % (readable, value)


def spellings(parts: list[str]) -> list[str]:
    """The path of a method as the tool may spell it: `L1Headers\\heads\\same`; and, where a group without DATA of its own only nests the
    group under it, that group as ONE name (`L1Headers\\frame_name\\of` for `frame:` / `name:` / `of:`, `L1EmitFn\\record_add\\run`): the
    readable part of the C name is the same for every spelling, the hash tells which one the tool used."""
    if len(parts) == 1:
        return parts
    tails = spellings(parts[1:])
    return [parts[0] + "\\" + tail for tail in tails] + [parts[0] + "_" + tail for tail in tails]


class Unit:
    """What the unit holds: its functions by their C name (the product C), or its modules and methods (the kept unit text)."""

    def __init__(self, path: Path):
        self.modules: set[str] = set()
        self.methods: set[str] = set()  # the path by backslashes, the module first
        self.registry_groups: dict[str, set[str]] = defaultdict(set)
        text = path.read_text(encoding="utf-8", errors="replace")
        self.c = text if path.suffix == ".c" else ""
        if self.c:
            self.names = set(re.findall(r"\b(l_[A-Za-z_0-9]+_[0-9a-f]{16})\(", text))
            self.words = set(re.findall(r"[A-Za-z_][A-Za-z_0-9]*", text))
            return
        self.names = set()
        self.words = set()
        for kind, name, group_path in groups(text.split("\n")):
            if kind == "module":
                self.modules.add(name)
            elif kind == "registry":
                self.registry_groups[name]
            elif kind == "method":
                self.methods.add("\\".join(group_path))
            elif len(group_path) == 2 and group_path[0] in self.registry_groups:
                self.registry_groups[group_path[0]].add(name)

    def module(self, name: str) -> bool:
        """A module of the unit: one of its methods is a function of the C (`l_<module>_…`)."""
        if self.c:
            return any(function.startswith("l_" + name + "_") for function in self.names)
        return name in self.modules

    def method(self, module: str, method: str) -> bool:
        """A method of the unit: its function is in the C. The path of a method ends in `run` when its code stands in a `run:` group."""
        if self.c:
            return any(c_name(spelling) in self.names for spelling in spellings((module + "\\" + method).split("\\")))
        return module + "\\" + method in self.methods

    def record(self, name: str) -> bool:
        """A record the file declares (a group of its `layout:` or `prototype:` registry) is named in the C."""
        if self.c:
            return name in self.words
        return any(name in held for held in self.registry_groups.values())


def main() -> int:
    if len(sys.argv) < 4:
        print(__doc__.split("\n")[0])
        return 2
    kernel, unit_path, report_path = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    unit = Unit(unit_path)
    files = sorted(kernel.glob("*.lm2"))
    sources: dict[str, list[str]] = {file.name: file.read_text(encoding="utf-8", errors="replace").split("\n") for file in files}
    heads_of: dict[str, list[tuple[str, str, list[str]]]] = {name: groups(lines) for name, lines in sources.items()}
    # the calls of the old road's modules written in the kernel: path of the callee -> [(file, line, the module of the caller)]
    calls: dict[str, list[tuple[str, int, str]]] = defaultdict(list)
    for file in files:
        caller = ""
        for number, line in enumerate(sources[file.name], 1):
            if line.lstrip(" ").startswith("#"):
                continue
            head = HEAD.match(line)
            if head and head.group(1) not in NOT_A_STRUCTURE and head.group(1)[0].isupper():
                caller = head.group(1)
            for found in CALL.finditer(line):
                calls[(found.group(1) + found.group(2)).lower()].append((file.name, number, caller))

    # the calls a module makes to its own groups, written without the module's name (`rule\\no_name(...)` inside L1Callee)
    for file in files:
        heads = heads_of[file.name]
        modules = [name for kind, name, _ in heads if kind == "module"]
        if not modules:
            continue
        module = modules[0]
        own = ["\\".join(path[1:]) for kind, _, path in heads if kind == "method"]
        for method in own:
            if "\\" not in method:
                continue
            bare = re.compile(r"(?<![A-Za-z_0-9\\\\])" + re.escape(method) + r"\(")
            for number, line in enumerate(sources[file.name], 1):
                if line.lstrip(" ").startswith("#"):
                    continue
                if bare.search(line):
                    calls[(module + method).lower()].append((file.name, number, module))

    out: list[str] = []
    reached: list[str] = []
    not_reached: list[str] = []
    produced: set[str] = set()
    out.append("# What the unit of the tool reaches in the kernel")
    out.append("")
    out.append("The unit: `%s` (%s). The kernel: %d files." % (unit_path.name, "the product C" if unit.c else "the kept unit text", len(files)))
    out.append("")
    out.append("| file | module | in the unit | methods in the file | methods in the unit |")
    out.append("| --- | --- | --- | --- | --- |")
    total_files = total_unit = 0
    for file in files:
        heads = heads_of[file.name]
        modules = [name for kind, name, _ in heads if kind == "module"]
        registries = [name for kind, name, _ in heads if kind == "registry"]
        methods = ["\\".join(path[1:]) for kind, _, path in heads if kind == "method"]
        in_unit = any(unit.module(module) for module in modules) or any(
            unit.record(name) for kind, name, path in heads if kind in ("group", "method") and path[0] in registries and len(path) == 2)
        held_names: set[str] = set()  # the functions of the C that methods of the file name
        for module in modules:
            for method in methods:
                candidates = {c_name(spelling) for spelling in spellings((module + "\\" + method).split("\\"))}
                produced.update(candidates)
                held_names |= candidates & unit.names
        held = len(held_names)
        total_files += len(methods)
        total_unit += held
        (reached if in_unit else not_reached).append(file.name)
        out.append("| %s | %s | %s | %d | %d |" % (
            file.name, ", ".join(modules) or ("the registry " + ", ".join(registries) or "—"),
            "reached" if in_unit else "not reached", len(methods), held))
    out.append("")
    out.append("Reached %d files, not reached %d; methods %d in the files, %d in the unit." % (
        len(reached), len(not_reached), total_files, total_unit))
    if unit.c:
        rest = sorted(unit.names - produced)
        out.append("")
        out.append("The C names %d functions; %d of them are methods of the kernel files; the others (%d): %s." % (
            len(unit.names), len(unit.names) - len(rest), len(rest), ", ".join("`" + name + "`" for name in rest)))
    out.append("")
    out.append("## Not reached (%d files)" % len(not_reached))
    out.append("")
    out.append(", ".join("`" + name + "`" for name in not_reached))
    out.append("")
    out.append("## The old road: the methods the unit holds, and the lines of the kernel that call them")
    out.append("")
    for file in files:
        if not OLD_ROAD.match(file.stem):
            continue
        heads = heads_of[file.name]
        modules = [name for kind, name, _ in heads if kind == "module"]
        if not any(unit.module(module) for module in modules):
            continue
        for module in modules:
            file_methods = ["\\".join(path[1:]) for kind, _, path in heads if kind == "method"]
            held = [method for method in file_methods if unit.method(module, method)]
            out.append("### %s — `%s`: %d of its %d methods are in the unit" % (file.name, module, len(held), len(file_methods)))
            out.append("")
            if not held:
                continue
            out.append("| method in the unit | called from (file:line, in the module of the caller) |")
            out.append("| --- | --- |")
            for method in held:
                # a method written with its module at its head (L1Callee\text) is called by the path that the module writes once
                key_method = method[len(module) + 1:] if method.startswith(module + "\\") else method
                who = sorted(set(calls.get((module + key_method).lower(), [])))
                by_file: dict[str, list[int]] = defaultdict(list)
                for called_in, number, caller in who:
                    by_file["%s (%s)" % (called_in, caller)].append(number)
                places = "; ".join("%s: %s" % (place, ", ".join(str(number) for number in sorted(numbers)[:12]) + (" …" if len(numbers) > 12 else ""))
                                   for place, numbers in sorted(by_file.items(), key=lambda item: (item[0].startswith(file.name + " "), -len(item[1]))))
                out.append("| `%s` | %s |" % (method, places or "no line of the kernel calls it by its path"))
            out.append("")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("reached %d files, not reached %d; methods %d in the files, %d in the unit; the report: %s" % (
        len(reached), len(not_reached), total_files, total_unit, report_path))
    print("not reached:", ", ".join(not_reached))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
