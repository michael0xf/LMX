#!/usr/bin/env python3
# dev/k3-work/mac-haiku/routes/make_route_batches.py (mac-haiku, 23 December 2026, for mac's route matrix): writes the 92 programs
# of routes.tsv into five batches, one translation each. For batch k it writes <out>/b<k>/batch_<k>.lm2: the modules of its programs
# one after another, one include line of each distinct include, and a driver unit RouteDriver<k> whose run calls each program's run
# and prints the program's name and the number it returns; the driver returns how many differ. It also writes <out>/b<k>/manifest.tsv
# (program, entry, driver entry). Nothing is translated or run here. The programs themselves are not changed.
#   python3 -B dev/k3-work/mac-haiku/routes/make_route_batches.py <out folder, absolute>
import pathlib
import re
import sys

ROUTES = pathlib.Path(__file__).resolve().parent
UNIT = re.compile(r"^([A-Z][A-Za-z0-9_]*):\s*$")
RUN = re.compile(r"^    run:\s*$")
INCLUDE = re.compile(r'^include:\s*"[^"]+"\s*$')
BATCHES = 5
PROGRAMS = 92


def read_program(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    starts = []
    for i, line in enumerate(lines):
        match = UNIT.match(line)
        if match:
            starts.append((match.group(1), i))
    entries = []
    for n, (name, start) in enumerate(starts):
        end = starts[n + 1][1] if n + 1 < len(starts) else len(lines)
        if any(RUN.match(line) for line in lines[start:end]):
            entries.append(name)
    if len(entries) != 1:
        raise SystemExit(f"{path.name}: {len(entries)} units with a run method, expected 1")
    includes = [line for line in lines if INCLUDE.match(line)]
    body = "\n".join(line for line in lines if not INCLUDE.match(line)).strip("\n")
    return f"{entries[0]}\\run", [name for name, _ in starts], includes, body


def batch_text(k, group):
    driver = f"RouteDriver{k}"
    includes = []
    for _, _, _, incs, _ in group:
        for inc in incs:
            if inc not in includes:
                includes.append(inc)
    out = includes + [""] if includes else []
    out += [
        f"# {driver} (mac-haiku, 23 December 2026): batch {k} of the route matrix, its programs one after another. Each prints its name",
        "# and the number its run returns (0 holds); the driver returns how many of them differ.",
        "",
    ]
    for stem, _, _, _, body in group:
        out += [f"# ---- {stem}", body, ""]
    out += [
        f"{driver}:",
        "    import: @layout",
        "    return: int",
        "    run:",
        "        differs :int 0",
        "        code :int 0",
    ]
    for stem, entry, _, _, _ in group:
        out += [
            f"        code := {entry}()",
            f'        Platform\\text_code\\line("{stem} " (cast: (int) (code)))',
            "        if: code != 0",
            "            differs := differs + 1",
        ]
    out.append("        return: differs")
    return "\n".join(out) + "\n"


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: make_route_batches.py <out folder, absolute>")
    out = pathlib.Path(sys.argv[1])
    rows = (ROUTES / "routes.tsv").read_text(encoding="utf-8").splitlines()[1:]
    names = [row.split("\t")[0] for row in rows if row.strip()]
    if len(names) != PROGRAMS:
        raise SystemExit(f"routes.tsv names {len(names)} programs, expected {PROGRAMS}")
    programs = []
    all_units = []
    for name in names:
        entry, units, includes, body = read_program(ROUTES / name)
        programs.append((pathlib.Path(name).stem, entry, units, includes, body))
        all_units += units
    if len(set(all_units)) != len(all_units):
        raise SystemExit("unit names are not unique across the programs")
    for k in range(BATCHES):
        start = k * PROGRAMS // BATCHES
        stop = (k + 1) * PROGRAMS // BATCHES
        group = [(stem, entry, units, incs, body) for stem, entry, units, incs, body in programs[start:stop]]
        folder = out / f"b{k}"
        folder.mkdir(parents=True, exist_ok=True)
        text = batch_text(k, group)
        for stem, entry, _, _, _ in group:
            if f"code := {entry}()" not in text:
                raise SystemExit(f"{stem}: the driver does not call {entry}")
        (folder / f"batch_{k}.lm2").write_text(text, encoding="utf-8")
        with (folder / "manifest.tsv").open("w", encoding="utf-8") as handle:
            handle.write("program\tentry\tdriver\n")
            for stem, entry, _, _, _ in group:
                handle.write(f"{stem}\t{entry}\tRouteDriver{k}\\run\n")
        print(f"batch {k}: {len(group)} programs -> {folder / f'batch_{k}.lm2'}")


if __name__ == "__main__":
    main()
