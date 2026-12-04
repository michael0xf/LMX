#!/usr/bin/env python3
"""The seed of the L2 build chain: refresh it from an accepted stage, verify it, assemble the base stage from it.

The author's rule of 4 Dec 2026: the C snapshot of the kernel that the self-build needs is in git, nothing else of
build2/ is, and no development work lives in build2/. This file is the helper of tools/seed_refresh.sh and
tools/build_from_seed.sh; seed/README.md explains the whole.

    python -I -B tools/seed_tool.py refresh LABEL [--stage DIR] [--base-stage DIR]
    python -I -B tools/seed_tool.py verify
    python -I -B tools/seed_tool.py base OUT_DIR
    python -I -B tools/seed_tool.py compare OUT_DIR
    python -I -B tools/seed_tool.py hash

Nothing under build2/ is written, moved or deleted by this file; `refresh` rewrites seed/ and only seed/.
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
import os
# The seed of the Windows target is seed/ itself; another target (LMX_SEED_TARGET=linux) is the folder seed/TARGET with
# its own manifest. Each target has its own base stage: seed/base (win), seed/<target>/base (another target, made by
# refresh_probe) — a base stage of another generation does not fit the target's runtime.
TARGET = os.environ.get("LMX_SEED_TARGET", "win")
SEED_ALL = ROOT / "seed"
SEED = SEED_ALL if TARGET == "win" else SEED_ALL / TARGET
MANIFEST = SEED / "MANIFEST.tsv"
TARGET_FOLDERS = {"linux"}
NOT_LISTED = {"MANIFEST.tsv", "README.md"}  # the manifest cannot list itself; the README is prose
# The extra overlay of start_pf_s5.sh on another host (kept in sync with its LW_EXTRA_OVERLAY default): the files of
# the target's delivery that the build overlay holds at HEAD, so the seed's base does not store them (HELD.txt).
EXTRA_OVERLAY_ROOTS = {"linux": ("dev/linux_bootstrap/sonnet/astra_port",)}

# Where each generated C file of a stage lives, and where the seed keeps it. The five C files are every C file the
# four recipes (tool, frontend bundle, runtime objects) compile; graph_trans.c is not here because nothing that
# lw_build.sh or start_pf_s5.sh takes from build2/ is a graph product.
C_FILES = [
    ("opus-{L}-feh01/l2trans.c", "c/l2trans.c"),
    ("opus-{L}-feh01/backend.c", "c/backend.c"),
    ("opus-{L}-feh01/l2_libc.c", "c/l2_libc.c"),
    ("opus-{L}-rt01/driver.c", "c/driver.c"),
    ("opus-{L}-tool01/lmxtool.c", "c/lmxtool.c"),
]
# Products of the accepted stage that the seed build must reproduce: (stage file, file name in the seed build).
PRODUCTS = [
    ("opus-{L}-feh01/l2_libc.o", "opus-seed-feh01/l2_libc.o"),
    ("opus-{L}-feh01/l2trans.o", "opus-seed-feh01/l2trans.o"),
    ("opus-{L}-feh01/l1trans.exe", "opus-seed-feh01/l1trans.exe"),
    ("opus-{L}-feh01/l2trans.exe", "opus-seed-feh01/l2trans.exe"),
    ("opus-{L}-feh01/launch.txt", "opus-seed-feh01/launch.txt"),
    ("opus-{L}-rt02/driver.o", "opus-seed-rt02/driver.o"),
    ("opus-{L}-rt02/driver-observe.o", "opus-seed-rt02/driver-observe.o"),
]
# Not compared: the accepted tool01 was compiled against the headers of the base stage (s3-01) and linked with the
# runtime of s2k04 rt02. The seed holds the headers and the runtime of the one stage it is made from, so the tool it
# builds is the same lmxtool.c made with those: another object (+624 bytes), the same program.
BASE_LABEL = "s3-01"
# The runtime object RT0 that lw_build.sh links into the new tool is of the base stage's own generation: the tool is compiled
# against the base stage's headers, and a newer runtime does not fit them (the tool hangs). That is s2k04's rt02.
RT0_STAGE = "build2/opus-s2/stage-s2k04"
RT0_LABEL = "s2k04"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pe_normalized(data):
    """The bytes of a PE image with its link time stamp and the checksum that depends on it zeroed: two links of the
    same objects differ only there (ld writes the time of the link)."""
    if data[:2] != b"MZ" or len(data) < 0x40:
        return data
    pe = int.from_bytes(data[0x3C:0x40], "little")
    if data[pe:pe + 4] != b"PE\0\0":
        return data
    stamp, checksum = pe + 8, pe + 0x58
    data = data[:stamp] + b"\0\0\0\0" + data[stamp + 4:]
    return data[:checksum] + b"\0\0\0\0" + data[checksum + 4:]


def rel_to_root(path):
    try:
        return Path(path).resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return Path(path).as_posix()


def tracked_files():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return [p.decode("utf-8") for p in out.split(b"\0") if p]


def overlay_held(tracked, extra_roots=()):
    """Tree-relative paths that start_pf_s5.sh's overlay holds at HEAD: tree1c (the base tree), the executors' folders,
    and, on another target, its delivery folder (EXTRA_OVERLAY_ROOTS)."""
    roots = ["dev/leaf_writer/opus/l1/tree1c"]
    for e in ("sonnet", "helper", "haiku"):
        roots += ["dev/leaf_writer/%s/l1_3" % e, "dev/pointer_forms/%s/src" % e, "dev/pointer_forms/%s/tools" % e,
                  "dev/pointer_forms/%s/s5" % e]
    roots += list(extra_roots)
    held = set()
    for p in tracked:
        for r in roots:
            if p.startswith(r + "/"):
                rel = p[len(r) + 1:]
                if r.startswith("dev/pointer_forms/") and not r.endswith("/s5"):
                    rel = r.rsplit("/", 1)[1] + "/" + rel  # src/... or tools/...
                if "/" in rel:
                    held.add(rel)
    return held


def base_rows(base_stage):
    rows = []
    for line in (base_stage / "inputs.sha256").read_text(encoding="utf-8").splitlines():
        if line.strip():
            digest, rel = line.split("  ", 1)
            rows.append((digest, rel))
    return rows


def include_closure(sources, header_root):
    """The files under header_root that the C sources include, transitively (quoted #include lines only)."""
    found, pending = set(), list(sources)
    include = re.compile(rb'^[ \t]*#[ \t]*include[ \t]+"([^"]+)"', re.MULTILINE)
    while pending:
        for name in include.findall(pending.pop()):
            rel = name.decode("utf-8").replace("\\", "/")
            f = header_root / rel
            if rel not in found and f.is_file():
                found.add(rel)
                pending.append(f.read_bytes())
            elif not f.is_file():
                sys.exit("SEED-REFRESH-REFUSED: an #include \"%s\" is not under %s" % (rel, header_root))
    return found


def refresh(label, stage, base_stage, rt0_stage):
    stage = Path(stage or ROOT / "build2" / "opus-lw" / ("stage-" + label))
    base_stage = Path(base_stage or ROOT / "build2" / "opus-s3" / ("stage-" + BASE_LABEL))
    rt0_stage = Path(rt0_stage or ROOT / RT0_STAGE)
    if not stage.is_dir() or not base_stage.is_dir() or not rt0_stage.is_dir():
        sys.exit("SEED-REFRESH-REFUSED: stage, base stage or RT0 stage missing: %s, %s, %s" % (stage, base_stage, rt0_stage))
    stage_text = stage.resolve().as_posix()
    plan = {}  # seed path -> (bytes, source, label)

    def add(seed_path, data, source, lab):
        plan[seed_path] = (data, source, lab)

    for src, dst in C_FILES:
        f = stage / src.format(L=label)
        if not f.is_file():
            sys.exit("SEED-REFRESH-REFUSED: missing %s" % f)
        add(dst, f.read_bytes(), rel_to_root(f), label)
    rt02 = stage / ("opus-%s-rt02/driver.c" % label)
    if rt02.is_file() and rt02.read_bytes() != plan["c/driver.c"][0]:
        sys.exit("SEED-REFRESH-REFUSED: rt01 and rt02 driver.c differ; the seed holds one")

    # The stage headers the C files include, transitively: the textual closure of their quoted #include lines (a
    # superset of what any one gcc -H run reads, whatever the -D flags select), resolved against stage/headers.
    headers = include_closure([data for path, (data, _s, _l) in plan.items() if path.startswith("c/")], stage / "headers")
    for h in sorted(headers):
        f = stage / "headers" / h
        add("headers/" + h, f.read_bytes(), rel_to_root(f), label)
    # RT0, the runtime object that lw_build.sh links into the new tool: the base stage's own generation (see RT0_STAGE).
    rt0_driver = rt0_stage / ("opus-%s-rt02/driver.c" % RT0_LABEL)
    if not rt0_driver.is_file():
        sys.exit("SEED-REFRESH-REFUSED: missing %s" % rt0_driver)
    add("rt0/driver.c", rt0_driver.read_bytes(), rel_to_root(rt0_driver), RT0_LABEL)
    for h in sorted(include_closure([plan["rt0/driver.c"][0]], rt0_stage / "headers")):
        f = rt0_stage / "headers" / h
        add("rt0/headers/" + h, f.read_bytes(), rel_to_root(f), RT0_LABEL)

    rows = ["product\tsha256\tnormalized_sha256\tbytes"]
    for src, dst in PRODUCTS:
        f = stage / src.format(L=label)
        if not f.is_file():
            sys.exit("SEED-REFRESH-REFUSED: missing product %s" % f)
        data = f.read_bytes()
        rows.append("%s\t%s\t%s\t%d" % (dst, sha(data), sha(pe_normalized(data)), len(data)))
    rt0_o = (rt0_stage / ("opus-%s-rt02/driver.o" % RT0_LABEL)).read_bytes()
    rows.append("opus-seed-rt0/driver.o\t%s\t%s\t%d" % (sha(rt0_o), sha(rt0_o), len(rt0_o)))
    add("PRODUCTS.tsv", ("\n".join(rows) + "\n").encode("utf-8"), rel_to_root(stage), label)

    tracked = tracked_files()
    held = overlay_held(tracked)
    inputs = base_rows(base_stage)
    stored, skipped_git, skipped_held, missing_held = 0, 0, 0, []
    for digest, rel in inputs:
        f = base_stage / rel
        if not f.is_file() or sha(f.read_bytes()) != digest:
            sys.exit("SEED-REFRESH-REFUSED: the base stage file %s is not what its inputs.sha256 says" % f)
        sb = ROOT / "selfbuild" / rel
        if sb.is_file() and sha(sb.read_bytes()) == digest:
            skipped_git += 1
        elif rel in held:
            skipped_held += 1
            missing_held.append(rel)
        else:
            add("base/" + rel, f.read_bytes(), rel_to_root(f), BASE_LABEL)
            stored += 1
    add("base/inputs.sha256", (base_stage / "inputs.sha256").read_bytes(), rel_to_root(base_stage / "inputs.sha256"), BASE_LABEL)
    # The generated files of the base stage that the build reads before it writes them anew: the L1 headers that the
    # translations import (`predef:`) and the C headers the tool's own compilation includes. They are no inputs of the stage
    # (not in inputs.sha256), so their own list pins them; a file equal to selfbuild/ is not stored.
    listed = {rel for _, rel in inputs}
    extras = []
    for sub in ("src", "headers"):
        for f in sorted((base_stage / sub).rglob("*")):
            rel = f.relative_to(base_stage).as_posix()
            if f.is_file() and rel not in listed and not f.name.startswith("lmx_unit_") and (sub == "headers" or rel.endswith(".h.lm1")):
                data = f.read_bytes()
                extras.append("%s  %s" % (sha(data), rel))
                sb = ROOT / "selfbuild" / rel
                if not (sb.is_file() and sha(sb.read_bytes()) == sha(data)):
                    add("base/" + rel, data, rel_to_root(f), BASE_LABEL)
                    stored += 1
    add("base/EXTRAS.sha256", ("\n".join(extras) + "\n").encode("utf-8"), rel_to_root(base_stage), BASE_LABEL)
    listing = (base_stage / "inputs.list").read_bytes()
    derived = ("\n".join(rel for _, rel in inputs) + "\n").encode("utf-8")
    if listing != derived:
        add("base/inputs.list", listing, rel_to_root(base_stage / "inputs.list"), BASE_LABEL)
    add("base/HELD.txt", ("\n".join(sorted(missing_held)) + "\n").encode("utf-8") if missing_held else b"",
        "git ls-files at HEAD (start_pf_s5.sh overlay roots)", BASE_LABEL)

    # Everything is checked; only now is seed/ rewritten.
    for name in ("c", "headers", "base"):
        if (SEED / name).exists():
            shutil.rmtree(SEED / name)
    for name in ("PRODUCTS.tsv", "MANIFEST.tsv"):
        if (SEED / name).exists():
            (SEED / name).unlink()
    SEED.mkdir(exist_ok=True)
    manifest = ["path\tsha256\tbytes\tsource\tlabel"]
    for path in sorted(plan):
        data, source, lab = plan[path]
        (SEED / path).parent.mkdir(parents=True, exist_ok=True)
        (SEED / path).write_bytes(data)
        manifest.append("%s\t%s\t%d\t%s\t%s" % (path, sha(data), len(data), source, lab))
    MANIFEST.write_bytes(("\n".join(manifest) + "\n").encode("utf-8"))
    total = sum(len(v[0]) for v in plan.values())
    print("seed refreshed from stage %s (label %s): %d files, %d bytes" % (stage, label, len(plan), total))
    print("  C files %d, headers %d, base files stored %d (equal to selfbuild/ in git: %d, held by the overlay: %d)"
          % (len(C_FILES), len(headers), stored, skipped_git, skipped_held))
    return 0


def read_manifest():
    if not MANIFEST.is_file():
        sys.exit("SEED-REFUSED: %s is missing" % MANIFEST)
    lines = MANIFEST.read_text(encoding="utf-8").splitlines()
    return [line.split("\t") for line in lines[1:] if line.strip()]


def verify():
    rows = read_manifest()
    listed = set()
    bad = []
    for path, digest, size, _src, _lab in rows:
        f = SEED / path
        listed.add(path)
        if not f.is_file():
            bad.append("missing " + path)
            continue
        data = f.read_bytes()
        if len(data) != int(size) or sha(data) != digest:
            bad.append("differs " + path)
    for f in SEED.rglob("*"):
        if f.is_file():
            rel = f.relative_to(SEED).as_posix()
            if TARGET == "win" and rel.split("/")[0] in TARGET_FOLDERS:
                continue   # the seed of another target has its own manifest
            if rel not in listed and rel not in NOT_LISTED:
                bad.append("not in the manifest " + rel)
    if bad:
        print("SEED-VERIFY-FAILED: %d problems" % len(bad), file=sys.stderr)
        for line in bad[:30]:
            print("  " + line, file=sys.stderr)
        return 1
    print("seed verified: %d files" % len(rows))
    return 0


def assemble_base(out):
    """The base stage of lw_build.sh (src, tools, tests, inputs.*): the seed's base/ plus the files git holds unchanged.
    Each target assembles its own base: the win seed from seed/base, another target from seed/<target>/base (a base of
    another generation does not fit the target's runtime, see refresh_probe)."""
    out = Path(out)
    base_seed = SEED_ALL / "base" if TARGET == "win" else SEED / "base"
    if not (base_seed / "inputs.sha256").is_file():
        sys.exit("SEED-BASE-REFUSED: the %s seed holds no base stage of its own (run refresh-probe again on the machine"
                 " that holds the probe stage)" % TARGET)
    inputs = base_rows(base_seed)
    extras = [tuple(l.split("  ", 1)) for l in (base_seed / "EXTRAS.sha256").read_text(encoding="utf-8").splitlines() if l.strip()]
    held = {l for l in (base_seed / "HELD.txt").read_text(encoding="utf-8").splitlines() if l}
    out.mkdir(parents=True, exist_ok=True)
    unresolved = []
    for digest, rel in inputs + extras:
        for origin in (base_seed / rel, ROOT / "selfbuild" / rel):
            if origin.is_file() and sha(origin.read_bytes()) == digest:
                (out / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(origin, out / rel)
                break
        else:
            if rel not in held:
                unresolved.append(rel)
    if unresolved:
        print("SEED-BASE-FAILED: %d base files are neither in the %s seed's base nor unchanged in selfbuild/ (git moved on):"
              % (len(unresolved), base_seed.relative_to(ROOT).as_posix()), file=sys.stderr)
        for rel in unresolved[:20]:
            print("  " + rel, file=sys.stderr)
        print("  run tools/seed_refresh.sh (or, for another target, seed_tool.py refresh-probe) from a machine that holds"
              " the stage", file=sys.stderr)
        return 1
    shutil.copyfile(base_seed / "inputs.sha256", out / "inputs.sha256")
    listing = base_seed / "inputs.list"
    if listing.is_file():
        shutil.copyfile(listing, out / "inputs.list")
    else:
        (out / "inputs.list").write_bytes(("\n".join(rel for _, rel in inputs) + "\n").encode("utf-8"))
    print("base stage assembled: %d inputs, %d left to the overlay" % (len(inputs), len(held)))
    return 0


def compare(out):
    out = Path(out)
    if not (SEED / "PRODUCTS.tsv").is_file():
        print("no PRODUCTS.tsv for the %s seed: nothing accepted to compare with" % TARGET)
        return 0
    rows = [l.split("\t") for l in (SEED / "PRODUCTS.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    worst = 0
    for product, digest, norm, size in rows:
        f = out / product
        if not f.is_file():
            print("MISSING  %s" % product)
            worst = 1
            continue
        data = f.read_bytes()
        if sha(data) == digest:
            print("EQUAL    %s (%d bytes)" % (product, len(data)))
        elif sha(pe_normalized(data)) == norm:
            print("EQUAL-EXCEPT-LINK-TIME-STAMP  %s (%d bytes)" % (product, len(data)))
        else:
            print("DIFFERS  %s (%d bytes, the accepted one %s bytes)" % (product, len(data), size))
            worst = 1
    return worst


def refresh_probe(stage, suffix, label):
    """A seed of another target (LMX_SEED_TARGET=linux: seed/linux) from the folders that the cross-target probe left in a stage:
    the C that the Windows chain generated with L2_OS_TARGET=default (dev/linux_bootstrap/sonnet/WSL-BUILD.md). Its runtime is
    its own RT0 (no older runtime), and there are no accepted products to compare with.
    The stage itself is also the material of the target's own base stage (helper, 4 Dec 2026): its headers/ and *.h.lm1 are of
    the generation the seed C was compiled against, and a build from this seed must compile the new tool against them — a base
    stage of the win generation under a runtime of this generation is the mismatch that aborts the tool in build-runtime (the
    rule of `refresh`: a newer runtime does not fit the base stage's headers; on Linux it is an instant `lmx: walk error:
    INVALID`). The files that the overlay holds at HEAD (the executors' folders, and EXTRA_OVERLAY_ROOTS on this target) are
    not stored; base/HELD.txt lists them. base/inputs.sha256 and base/inputs.list come from the stage as they are."""
    if TARGET == "win":
        sys.exit("SEED-REFRESH-REFUSED: refresh-probe makes the seed of another target; set LMX_SEED_TARGET=linux")
    stage = Path(stage)
    pick = [("opus-lnx-feh%s/l2trans.c" % suffix, "c/l2trans.c"), ("opus-lnx-feh%s/backend.c" % suffix, "c/backend.c"),
            ("opus-lnx-feh%s/l2_libc.c" % suffix, "c/l2_libc.c"), ("opus-lnx-rt%s/driver.c" % suffix, "c/driver.c"),
            ("opus-lnx-tool%s/lmxtool.c" % suffix, "c/lmxtool.c")]
    plan = {}
    for src, dst in pick:
        f = stage / src
        if not f.is_file():
            sys.exit("SEED-REFRESH-REFUSED: missing %s" % f)
        plan[dst] = (f.read_bytes(), rel_to_root(f), label)
    for h in sorted(include_closure([v[0] for v in plan.values()], stage / "headers")):
        f = stage / "headers" / h
        plan["headers/" + h] = (f.read_bytes(), rel_to_root(f), label)
    # base/ (the same rule as refresh, over the probe stage; no RT0 stage and no products on another target).
    # The probe stage may hold files its inputs.sha256 does not describe any more (the delivery merge rewrote them after
    # the stage was copied): a held file is the overlay's, never stored, and is not checked; a file that is stored must
    # be the input the list declares.
    held = overlay_held(tracked_files(), EXTRA_OVERLAY_ROOTS.get(TARGET, ()))
    held_left = []
    inputs = base_rows(stage)
    listed = {rel for _d, rel in inputs}
    stored = 0
    for digest, rel in inputs:
        if rel in held:
            held_left.append(rel)
            continue   # the overlay of start_pf_s5.sh provides it
        f = stage / rel
        if not f.is_file():
            sys.exit("SEED-REFRESH-REFUSED: the probe stage lacks the input %s" % f)
        data = f.read_bytes()
        sb = ROOT / "selfbuild" / rel
        if sb.is_file() and sha(sb.read_bytes()) == digest:
            continue   # git holds it unchanged
        if sha(data) != digest:
            sys.exit("SEED-REFRESH-REFUSED: the probe stage file %s is not what its inputs.sha256 says" % f)
        plan["base/" + rel] = (data, rel_to_root(f), label)
        stored += 1
    plan["base/inputs.sha256"] = ((stage / "inputs.sha256").read_bytes(), rel_to_root(stage / "inputs.sha256"), label)
    extras = []
    for sub in ("src", "headers"):
        for f in sorted((stage / sub).rglob("*")):
            rel = f.relative_to(stage).as_posix()
            if f.is_file() and rel not in listed and not f.name.startswith("lmx_unit_") and (sub == "headers" or rel.endswith(".h.lm1")):
                data = f.read_bytes()
                extras.append("%s  %s" % (sha(data), rel))
                sb = ROOT / "selfbuild" / rel
                if not (sb.is_file() and sha(sb.read_bytes()) == sha(data)):
                    plan["base/" + rel] = (data, rel_to_root(f), label)
                    stored += 1
    plan["base/EXTRAS.sha256"] = (("\n".join(extras) + "\n").encode("utf-8"), rel_to_root(stage), label)
    listing = (stage / "inputs.list").read_bytes()
    derived = ("\n".join(rel for _d, rel in inputs) + "\n").encode("utf-8")
    if listing != derived:
        plan["base/inputs.list"] = (listing, rel_to_root(stage / "inputs.list"), label)
    plan["base/HELD.txt"] = (("\n".join(sorted(held_left)) + "\n").encode("utf-8") if held_left else b"",
                             "git ls-files at HEAD (start_pf_s5.sh overlay roots)", label)
    for name in ("c", "headers", "rt0", "base"):
        if (SEED / name).exists():
            shutil.rmtree(SEED / name)
    SEED.mkdir(parents=True, exist_ok=True)
    manifest = ["path\tsha256\tbytes\tsource\tlabel"]
    for path in sorted(plan):
        data, source, lab = plan[path]
        (SEED / path).parent.mkdir(parents=True, exist_ok=True)
        (SEED / path).write_bytes(data)
        manifest.append("%s\t%s\t%d\t%s\t%s" % (path, sha(data), len(data), source, lab))
    MANIFEST.write_bytes(("\n".join(manifest) + "\n").encode("utf-8"))
    print("seed/%s refreshed from %s (suffix %s): %d files, %d bytes" % (TARGET, stage, suffix, len(plan), sum(len(v[0]) for v in plan.values())))
    print("  base: %d files stored (equal to selfbuild/ in git and held by the overlay are not), %d held, %d extras"
          % (stored, len(held_left), len(extras)))
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("refresh")
    r.add_argument("label")
    r.add_argument("--stage")
    r.add_argument("--base-stage")
    r.add_argument("--rt0-stage")
    rp = sub.add_parser("refresh-probe")
    rp.add_argument("stage")
    rp.add_argument("suffix")
    rp.add_argument("label")
    sub.add_parser("verify")
    sub.add_parser("hash")
    for name in ("base", "compare"):
        sub.add_parser(name).add_argument("out")
    args = ap.parse_args()
    if args.cmd == "refresh":
        return refresh(args.label, args.stage, args.base_stage, args.rt0_stage)
    if args.cmd == "refresh-probe":
        return refresh_probe(args.stage, args.suffix, args.label)
    if args.cmd == "verify":
        return verify()
    if args.cmd == "hash":
        print(sha(MANIFEST.read_bytes())[:12])
        return 0
    if args.cmd == "base":
        return assemble_base(args.out)
    return compare(args.out)


if __name__ == "__main__":
    sys.exit(main())
