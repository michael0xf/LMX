"""Plan a short s5 build from a full build, or retry Graph after the four upstream phases passed.

lw_build.sh calls this after verifying the fresh candidate stage. Decisions go to
stdout, source differences and SHA-256 pins to stderr (quick-plan.log).
"""
import argparse
import hashlib
import re
import sys
from pathlib import Path


HASH = r"[0-9a-f]{64}"
RECORD_PIN = re.compile(rf"  (in|out) ({HASH}) (.+)|({HASH})  (.+)")


def manifest(stage):
    entries = {}
    for line in (stage / "inputs.sha256").read_text(encoding="utf-8").splitlines():
        digest, name = line.split("  ", 1)
        if name in entries or not re.fullmatch(HASH, digest):
            raise ValueError(f"invalid manifest entry in {stage}: {name}")
        entries[name] = digest
    return entries


def read_record(record, stage, sources, pins, host_compilers):
    """Record direct inputs of this recipe and the final bytes at each staged path."""
    used = set()
    compiler = None
    for line in record.read_text(encoding="utf-8").splitlines():
        if line.startswith("$ "):
            executable = (re.match(r"\$ (.+?\.exe)(?: |$)", line, re.IGNORECASE) or
                      re.match(r"\$ (\S*/gcc)(?: |$)", line))   # Linux: /usr/bin/gcc has no .exe
            path = Path(executable[1]) if executable else None
            compiler = path if path and path.name.lower() in ("gcc.exe", "gcc") else None
        elif compiler is not None and line.startswith("  exe "):
            host_compilers.setdefault(compiler, set()).add(line.removeprefix("  exe "))
        match = RECORD_PIN.fullmatch(line)
        if not match:
            continue
        kind, digest, name, final_digest, final_name = match.groups()
        path = Path(name or final_name)
        if not path.is_relative_to(stage):
            continue
        relative = path.relative_to(stage)
        if ".." in relative.parts:
            raise ValueError(f"{record}: unexpected staged path {path}")
        rel = relative.as_posix()
        pins[rel] = digest or final_digest
        if kind == "in" and rel in sources:
            if digest != sources[rel]:
                raise ValueError(f"{record}: input disagrees with the reference manifest: {rel}")
            used.add(rel)
    return used


def checked_copy(source, destination, digest):
    data = source.read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"reference file differs from its build record: {source}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(data)
    # coder, 2026-12-04: a reused executable must stay executable -- lw_build.sh asks `-x` of the copied tool, and on
    # POSIX a file written anew has no execute bit (linux-s5-06 stopped with "no new tool" after "quick reuse reuse
    # reuse"). On Windows the mode carries nothing.
    destination.chmod(source.stat().st_mode & 0o777)


def phase_exit(directory, label, phase):
    guard = directory / label / f"build-{phase}.log.guard"
    if not guard.is_file():
        return None
    match = re.search(r"^exit (\d+) at [^\n]+\s*\Z", guard.read_text(encoding="utf-8-sig"), re.MULTILINE)
    return int(match[1]) if match else None


def completed_full_build(directory, label):
    summary = directory / f"{label}-build.out"
    if summary.is_file():
        return re.search(r"^LW-BUILT ", summary.read_text(encoding="utf-8"), re.MULTILINE) is not None
    # Direct runs may send stdout to a terminal.
    return all(phase_exit(directory, label, phase) == 0 for phase in ("self", "rt01", "feh01", "rt02", "graph02"))


def stopped_at_graph(directory, label):
    summary = directory / f"{label}-build.out"
    if summary.is_file() and not re.search(r"^LW-STOPPED at build-graph ", summary.read_text(encoding="utf-8"), re.MULTILINE):
        return False
    graph_exit = phase_exit(directory, label, "graph02")
    return graph_exit is not None and graph_exit > 0 and all(
        phase_exit(directory, label, phase) == 0 for phase in ("self", "rt01", "feh01", "rt02")
    )


def prepare(previous, stage, *, resume_graph=False):
    previous, stage = previous.resolve(), stage.resolve()
    old = previous.name.removeprefix("stage-")
    new = stage.name.removeprefix("stage-")
    if resume_graph:
        if not stopped_at_graph(previous.parent, old):
            raise ValueError(f"expected four successful phases and a stopped Graph build: {old}")
    elif not completed_full_build(previous.parent, old):
        raise ValueError(f"expected a completed full build for the reference: {old}")

    before, after = manifest(previous), manifest(stage)
    changes = {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}
    production = {p for p in changes if not p.startswith("tests/")}
    print(f"reference {previous}, {len(production)} changed producer inputs, "
          f"{len(changes - production)} changed test inputs", file=sys.stderr)
    for path in sorted(changes):
        print(f"{before.get(path, '-')} -> {after.get(path, '-')}  {path}", file=sys.stderr)

    pins, host_compilers = {}, {}
    upstream_versions, stopped_graph_pins = {}, {}

    def inputs(component, record="record.txt"):
        path = previous / f"opus-{old}-{component}" / record
        component_pins = {}
        used = read_record(path, previous, before, component_pins, host_compilers)
        pins.update(component_pins)
        if resume_graph:
            for rel, digest in component_pins.items():
                upstream_versions.setdefault(rel, set()).add(digest)
        return used

    # Same order as the full build. Some generated headers are written several times.
    tool = inputs("tool01")
    first_runtime = inputs("rt01")
    frontend = inputs("feh01") | inputs("feh01", "link-record.txt")
    runtime = inputs("rt02")
    requirements = [("tools/build.lm2", tool), ("tools/l2trans.lm2", frontend), ("src/l2src/l2_driver.lm2", runtime)]
    if resume_graph:
        requirements.append(("src/l2src/l2_driver.lm2", first_runtime))
        # Its record identifies Graph inputs already encountered. None of its outputs or generated
        # headers may be copied. The new Graph producer will create them in its own stage.
        record = previous / f"opus-{old}-graph02" / "record.txt"
        graph = read_record(record, previous, before, stopped_graph_pins, {}) if record.is_file() else set()
    else:
        graph = inputs("graph02")
        inputs("graph02", "headers/record.txt")
        requirements.append(("tools/graph_trans.lm2", graph))
    for required, used in requirements:
        if required not in used:
            raise ValueError(f"reference records missing the input {required}")

    # The driver, OS helpers and suite share functions with the actual build recipes.
    # Only the tool's documentation commands are isolated from downstream builds.
    producer_tool = {p for p in tool if not p.startswith("tools/docs_")}
    full = production & (frontend | producer_tool)
    # C includes can also be implicit in a compiler invocation.
    full |= {p for p in production if p.startswith("headers/") or p.endswith(".h")}
    full |= production - (tool | runtime | graph | frontend)
    if not host_compilers:
        raise ValueError("reference records missing the host C compiler")
    for path, digests in host_compilers.items():
        if {hashlib.sha256(path.read_bytes()).hexdigest()} != digests:
            full.add(str(path))
    products = {
        "tool01": ("lmxtool-tool.exe",),
        "feh01": ("l2trans.exe", "l1trans.exe", "l2_libc.o", "launch.txt"),
        "rt02": ("driver.o", "driver-observe.o"),
        "graph02": ("graph_trans-prod.exe",),
    }
    if previous == stage or any((stage / f"opus-{new}-{role}").exists() for role in products):
        raise ValueError(f"expected a fresh candidate stage: {stage}")
    # The seed frontend is used even when a new frontend must be built.
    for name in products["feh01"]:
        rel = f"opus-{old}-feh01/{name}"
        if hashlib.sha256((previous / rel).read_bytes()).hexdigest() != pins[rel]:
            raise ValueError(f"reference frontend bundle differs from its record: {rel}")
    if resume_graph or production & runtime:
        for name in products["rt02"]:
            if pins[f"opus-{old}-rt01/{name}"] != pins[f"opus-{old}-rt02/{name}"]:
                full.add(f"{name} differed between the two reference runtimes")
    if resume_graph:
        full |= production & (tool | runtime | first_runtime | frontend)
    if full:
        print("full producer chain required by " + ", ".join(sorted(full)), file=sys.stderr)
        return "full build build build"

    rebuild_tool = bool(production & tool)
    rebuild_runtime = bool(production & runtime)
    rebuild_graph = resume_graph or rebuild_runtime or bool(production & graph)
    actions = {"tool01": rebuild_tool, "feh01": False, "rt02": rebuild_runtime, "graph02": rebuild_graph}
    for component, rebuild in actions.items():
        if rebuild:
            continue
        for name in products[component]:
            rel = f"opus-{old}-{component}/{name}"
            checked_copy(previous / rel, stage / f"opus-{new}-{component}" / name, pins[rel])
            print(f"reuse {pins[rel]}  {previous / rel}", file=sys.stderr)

    # The graph and suite compile against generated L1 and C headers in the stage.
    # Restore only recorded inputs/products into this private stage. A changed L2
    # body gets its new L1 from the producer selected above.
    for rel, digest in pins.items():
        path = Path(rel)
        generated = ((rel.startswith("src/") and path.suffix == ".lm1") or
                     (rel.startswith("headers/") and path.suffix == ".h"))
        if generated and rel not in after and path.with_suffix(".lm2").as_posix() not in changes:
            if resume_graph:
                # Graph regenerates the frontend profile after rt02. A variant can be restored
                # only if an upstream successful recipe independently pins the same bytes.
                graph_digest = stopped_graph_pins.get(rel)
                if graph_digest in upstream_versions.get(rel, ()):
                    digest = graph_digest
            checked_copy(previous / rel, stage / rel, digest)
    return "quick " + " ".join("build" if x else "reuse" for x in (rebuild_tool, rebuild_runtime, rebuild_graph))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous", type=Path)
    parser.add_argument("stage", type=Path)
    parser.add_argument("--resume-graph", action="store_true")
    args = parser.parse_args()
    try:
        print(prepare(args.previous, args.stage, resume_graph=args.resume_graph))
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"QUICK-REFUSED: {error}")
