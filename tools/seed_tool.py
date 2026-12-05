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
# its own manifest. Each target has its own base stage: seed/base (win), seed/<target>/base; a base stage of another
# generation does not fit the target's runtime.
# One entry for both targets (K19): the acceptance machine is the Linux host -- there the default target is the
# linux seed; LMX_SEED_TARGET overrides. Darwin uses the same POSIX (linux) seed as Linux (5 Dec 2026).
def _default_seed_target():
    if sys.platform.startswith("linux") or sys.platform == "darwin":
        return "linux"
    return "win"


TARGET = os.environ.get("LMX_SEED_TARGET", _default_seed_target())
SEED_ALL = ROOT / "seed"
SEED = SEED_ALL if TARGET == "win" else SEED_ALL / TARGET
MANIFEST = SEED / "MANIFEST.tsv"
TARGET_FOLDERS = {"linux"}
NOT_LISTED = {"MANIFEST.tsv", "README.md"}  # the manifest cannot list itself; the README is prose
# The extra overlay of start_pf_s5.sh on another host (kept in sync with its LW_EXTRA_OVERLAY default): the files of
# the target's delivery that the build overlay holds at HEAD, so the seed's base does not store them (HELD.txt).
# 17.6 (5 Dec 2026): the Astra delivery merged into the line; the extra overlay roots list is empty
EXTRA_OVERLAY_ROOTS = {}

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


def mask_ident(data):
    """The text with the path identifiers masked: (L2S|l2_u)<16hex> -> prefix+X -- the same form
    c_modulo_cmp.sh applies (К22 rule 2; К29, coder 5 Dec 2026)."""
    return re.sub(rb"(L2S|l2_u)[0-9A-Fa-f]{16}", lambda m: m.group(1) + b"X", data)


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
    if TARGET == "win":
        base_stage = Path(base_stage or ROOT / "build2" / "opus-s3" / ("stage-" + BASE_LABEL))
        rt0_stage = Path(rt0_stage or ROOT / RT0_STAGE)
        if not stage.is_dir() or not base_stage.is_dir() or not rt0_stage.is_dir():
            sys.exit("SEED-REFRESH-REFUSED: stage, base stage or RT0 stage missing: %s, %s, %s" % (stage, base_stage, rt0_stage))
    else:
        # K19: the linux seed refreshes from the accepted FULL-build stage of its line -- the usual stage
        # names (opus-LABEL-{feh01,rt01,rt02,tool01}); the base stage and the products come from the same
        # stage (PRODUCTS.tsv is written); the linux seed holds no rt0/ and no rt0 products row.
        base_stage = stage
        if not stage.is_dir():
            sys.exit("SEED-REFRESH-REFUSED: stage missing: %s" % stage)
    stage_text = stage.resolve().as_posix()
    plan = {}  # seed path -> (bytes, source, label)

    def add(seed_path, data, source, lab):
        plan[seed_path] = (data, source, lab)

    for src, dst in C_FILES:
        f = stage / src.format(L=label)
        if not f.is_file():
            sys.exit("SEED-REFRESH-REFUSED: missing %s" % f)
        add(dst, f.read_bytes(), rel_to_root(f), label)
    # К29 (coder, 5 Dec 2026): the refresh guard compares the two runtime phases by К22 rule 2, not by
    # literal text equality: the objects byte-equal, the texts equal modulo the path identifiers
    # (L2S<16hex> / l2_u<16hex> -- the same masking c_modulo_cmp.sh applies). Literal equality stays the
    # ordinary case (one frontend for both phases) and returns after the fingerprint refresh. The seed
    # takes the rt02 texts (the line's own generation); the class and both texts' hashes go to
    # seed/c/driver.compare.tsv.
    for prod in ("driver.o", "driver-observe.o"):
        o1 = stage / ("opus-%s-rt01/%s" % (label, prod))
        o2 = stage / ("opus-%s-rt02/%s" % (label, prod))
        if o1.is_file() and o2.is_file() and o1.read_bytes() != o2.read_bytes():
            sys.exit("SEED-REFRESH-REFUSED: rt01 and rt02 %s differ" % prod)
    rt02 = stage / ("opus-%s-rt02/driver.c" % label)
    if rt02.is_file():
        rt01c = stage / ("opus-%s-rt01/driver.c" % label)
        c2 = rt02.read_bytes()
        if rt01c.is_file() and plan["c/driver.c"][0] != c2:
            c1 = plan["c/driver.c"][0]
            if mask_ident(c1) != mask_ident(c2):
                sys.exit("SEED-REFRESH-REFUSED: rt01 and rt02 driver.c differ beyond the path identifiers")
            compare_class = "equal modulo the stage-path identifiers (L2S/l2_u)"
            compare_rows = ["class\t%s" % compare_class,
                            "rt01-driver.c\t%s" % sha(c1),
                            "rt02-driver.c\t%s" % sha(c2)]
            add("c/driver.compare.tsv", ("\n".join(compare_rows) + "\n").encode("utf-8"),
                rel_to_root(stage), label)
            # The seed holds the line's own generation.
            plan["c/driver.c"] = (c2, rel_to_root(rt02), label)
        elif rt01c.is_file():
            compare_class = "equal literally"
            compare_rows = ["class\t%s" % compare_class,
                            "driver.c\t%s" % sha(c2)]
            add("c/driver.compare.tsv", ("\n".join(compare_rows) + "\n").encode("utf-8"),
                rel_to_root(rt02), label)
        else:
            # No rt01 text to compare: the record must not claim an equality that was not checked.
            compare_class = "rt02 only (no rt01 driver.c to compare)"
            compare_rows = ["class\t%s" % compare_class,
                            "rt02-driver.c\t%s" % sha(c2)]
            add("c/driver.compare.tsv", ("\n".join(compare_rows) + "\n").encode("utf-8"),
                rel_to_root(rt02), label)
        print("  driver.c compare: %s" % compare_class)

    # The stage headers the C files include, transitively: the textual closure of their quoted #include lines (a
    # superset of what any one gcc -H run reads, whatever the -D flags select), resolved against stage/headers.
    headers = include_closure([data for path, (data, _s, _l) in plan.items() if path.startswith("c/")], stage / "headers")
    for h in sorted(headers):
        f = stage / "headers" / h
        add("headers/" + h, f.read_bytes(), rel_to_root(f), label)
    # RT0 (the win seed only): the runtime object that lw_build.sh links into the new tool -- the base
    # stage's own generation (see RT0_STAGE). The linux seed holds no rt0/ (K19).
    if TARGET == "win":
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
    if TARGET == "win":
        rt0_o = (rt0_stage / ("opus-%s-rt02/driver.o" % RT0_LABEL)).read_bytes()
        rows.append("opus-seed-rt0/driver.o\t%s\t%s\t%d" % (sha(rt0_o), sha(rt0_o), len(rt0_o)))
    add("PRODUCTS.tsv", ("\n".join(rows) + "\n").encode("utf-8"), rel_to_root(stage), label)

    tracked = tracked_files()
    # The overlay of start_pf_s5.sh holds these paths at HEAD (on another target: with the files of its delivery).
    # They are not stored; HELD.txt names the ones the seed leaves to the overlay.
    held = overlay_held(tracked, EXTRA_OVERLAY_ROOTS.get(TARGET, ()))
    # The label of the stage the base comes from: the base stage of the Windows chain, the accepted stage itself on
    # another target (K19).
    base_label = BASE_LABEL if TARGET == "win" else label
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
            add("base/" + rel, f.read_bytes(), rel_to_root(f), base_label)
            stored += 1
    add("base/inputs.sha256", (base_stage / "inputs.sha256").read_bytes(), rel_to_root(base_stage / "inputs.sha256"), base_label)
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
                    add("base/" + rel, data, rel_to_root(f), base_label)
                    stored += 1
    add("base/EXTRAS.sha256", ("\n".join(extras) + "\n").encode("utf-8"), rel_to_root(base_stage), base_label)
    listing = (base_stage / "inputs.list").read_bytes()
    derived = ("\n".join(rel for _, rel in inputs) + "\n").encode("utf-8")
    if listing != derived:
        add("base/inputs.list", listing, rel_to_root(base_stage / "inputs.list"), base_label)
    add("base/HELD.txt", ("\n".join(sorted(missing_held)) + "\n").encode("utf-8") if missing_held else b"",
        "git ls-files at HEAD (start_pf_s5.sh overlay roots)", base_label)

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
    another generation does not fit the target's runtime)."""
    out = Path(out)
    base_seed = SEED_ALL / "base" if TARGET == "win" else SEED / "base"
    if not (base_seed / "inputs.sha256").is_file():
        sys.exit("SEED-BASE-REFUSED: the %s seed holds no base stage of its own (run the refresh on the machine"
                 " that holds the accepted stage)" % TARGET)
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
        print("  run tools/seed_refresh.sh from a machine that holds"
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("refresh")
    r.add_argument("label")
    r.add_argument("--stage")
    r.add_argument("--base-stage")
    r.add_argument("--rt0-stage")
    sub.add_parser("verify")
    sub.add_parser("hash")
    for name in ("base", "compare"):
        sub.add_parser(name).add_argument("out")
    args = ap.parse_args()
    if args.cmd == "refresh":
        return refresh(args.label, args.stage, args.base_stage, args.rt0_stage)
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
