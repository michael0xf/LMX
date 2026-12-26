"""Check book answers with the real library source, or original bare names."""
import argparse
from collections import defaultdict
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from demand import BOOKS, book_rows, variants

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from receivers import closure, code, TEXT


def with_paths(path, sites):
    """Qualify only the recorded sites. No changes to the book or library."""
    lines = (BOOKS / path).read_text(encoding="utf-8").splitlines(keepends=True)
    groups = {}
    for name, family, _, row, col, kind, *_ in sorted(sites, key=lambda r: r[3:5], reverse=True):
        if kind == "sign":
            raise ValueError(f"{path} uses an infix operator, use --bare")
        api = variants[name, family]["api"]
        groups.update(dict.fromkeys(closure(api.split("\\")[0])))
        token = {"names": "graph.names", "->": "`->`"}.get(name, name)
        line = lines[row - 1]
        if not line.startswith(token, col - 1):
            raise ValueError(f"{path}:{row}:{col} expected {token}")
        lines[row - 1] = line[:col - 1] + api + line[col - 1 + len(token):]
    return "".join(TEXT[g] + "\n\n" for g in groups) + "".join(lines)


def controls():
    """Isolate direct invocation, taking an address and accepting the two actuals."""
    text = (BOOKS / "s2607/02a.lm2").read_text(encoding="utf-8")
    head, args = text.split("        throws: copy(@(partial\\throws))\n        f :@ partial(")
    args = args.split(")\n")[0]
    operation, prefix = args.split(", prefix := ")
    if operation != r"@(Calculator\value)" or prefix != "(4)":
        raise ValueError("Revisit controls for s2607/02a")
    receipt = "Receipt:\n    @: operation prefix\n    return: int\n    accept:\n        return: 7\n"
    call = head + f"        return: Receipt\\accept({args})\n"
    integer = head + f"        n :int 4\n        return: Receipt\\accept(@n, prefix := {prefix})\n"
    read_length = receipt.replace("return: 7", "return: length(prefix)")
    local = "Probe:\n    return: int\n    run:\n        values :[]int [4]\n"
    return {
        "direct": (head + "        return: Calculator\\value(4 3)\n", "43"),
        "method-only": (head + "        fn :@ @(Calculator\\value)\n        return: 7\n", "7"),
        "method": (receipt + call, "7"),
        "integer": (receipt + integer, "7"),
        "prefix-length": (read_length + integer, "1"),
        "array-length": (read_length + integer.replace("prefix := (4)", "prefix := [4]"), "1"),
        "local-array": (local + "        return: length(values) * 10 + values[0]\n", "14"),
        "ordinary": (receipt.replace("@: operation prefix", "operation :@\n    prefix :@") + call, "7"),
    }


def translate(check, source, package):
    """Show full diagnostics when translation exceeds the book runner's 65 s."""
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "examples").mkdir()
        (folder / "bin").mkdir()
        (folder / "examples/probe.lm2").write_text(source, encoding="utf-8")
        if package:
            check.prepare_packages(folder, package)
            src = folder / "src"
        else:
            src = folder
            (src / "recipe.lm2").write_text(check.RECIPE, encoding="utf-8")
        (src / "program.lm2").write_text(check.DIRECT, encoding="utf-8")
        cmd = [check.TOOL, src / "recipe.lm2", src, src / "program.lm2", folder / "bin"]
        return subprocess.run(cmd, cwd=folder, stdin=subprocess.DEVNULL, timeout=240).returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("program", nargs="*", help="path relative to books/")
    parser.add_argument("--name", help="select all book programs for this public name")
    parser.add_argument("--bare", action="store_true", help="run original spelling, no prepended library")
    parser.add_argument("--control", choices=controls(), help="run a diagnostic without the library")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--tool-log", action="store_true", help="direct translation only, with full diagnostics")
    mode.add_argument("--emit", action="store_true", help="print one assembled LMX program without running")
    args = parser.parse_args()
    programs = defaultdict(list)
    for site in book_rows():
        programs[site[2]].append(site)
    selected = set(args.program)
    if args.name:
        matches = {p for p, sites in programs.items() if any(r[0] == args.name for r in sites)}
        if not matches:
            parser.error("no matching book programs")
        selected.update(matches)
    if not selected:
        selected = {"s2607/02a.lm2"}
    if not selected <= programs.keys():
        parser.error("unknown programs: " + ", ".join(sorted(selected - programs.keys())))
    if args.control and (args.program or args.name or args.bare):
        parser.error("--control cannot be combined with book selections")
    if (args.emit or args.tool_log) and len(selected) != 1:
        parser.error("select just one program for this mode")
    if not args.emit:
        sys.path.insert(0, str(BOOKS))
        import check
        if sys.platform == "linux":
            import resource
            _, hard = resource.getrlimit(resource.RLIMIT_CORE)
            resource.setrlimit(resource.RLIMIT_CORE, (0, hard))
        if not args.tool_log:
            print("program", "expected", "translator", "interpreter", "comparison", sep="\t")
    status = 0
    for path in sorted(selected):
        sites = programs[path]
        expected, = {s[6] for s in sites}
        if args.control:
            source, expected = controls()[args.control]
            path = "control/" + args.control
        elif args.bare:
            source = (BOOKS / path).read_text(encoding="utf-8")
        else:
            try:
                source = with_paths(path, sites)
            except ValueError as exc:
                parser.error(str(exc))
        if args.emit:
            print(source, end="")
            return
        package = "number" if "bigint" in code(source) else check.PACKAGES.get(path, "")
        if args.tool_log:
            return translate(check, source, package)
        direct, letter = (check.run_one(source, root, expected.startswith("отказ "), package)
                          for root in (check.DIRECT, check.LETTER))
        if expected.startswith("отказ "):
            result = "review"
        elif direct == letter == expected:
            result = "match"
        else:
            result = "mismatch"
        print(path, expected, direct, letter, result, sep="\t", flush=True)
        status |= int(result != "match")
    return status


if __name__ == "__main__":
    sys.exit(main())
