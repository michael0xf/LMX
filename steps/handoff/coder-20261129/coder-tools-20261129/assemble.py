"""Assemble the manifests of the two coder packages of step 21.7 (hash-guarded). Writes only inside the two package folders.

    python assemble.py            # both packages
    python assemble.py p          # the producer package only
    python assemble.py sums       # SHA256SUMS of both only

K = w21-7-structural-result-coder : revision 5 of two reference fixtures (explicit node\\p), final state and sums.
P = w21-7-return-at-producer-coder : four sources of design 296, six new rows, final state and sums.
The steps are idempotent: a second run finds the revision applied and only refreshes the manifests and the sums.
"""
import difflib
import hashlib
import os
import sys

TZ = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
K = TZ + "/w21-7-structural-result-coder"
P = TZ + "/w21-7-return-at-producer-coder"


def read(path):
    with open(path, "rb") as handle:
        return handle.read()


def write(path, data):
    folder = os.path.dirname(path)
    if not os.path.isdir(folder):
        os.makedirs(folder)
    with open(path, "wb") as handle:
        handle.write(data)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def lf(data):
    if b"\r" in data:
        raise SystemExit("CR found")
    if not data.endswith(b"\n"):
        raise SystemExit("no final LF: %r" % data[-24:])
    if data.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("BOM found")
    return data


def udiff(old, new, a, b):
    lines = difflib.unified_diff(old.decode("utf-8").splitlines(keepends=True), new.decode("utf-8").splitlines(keepends=True), fromfile=a, tofile=b, n=3)
    return "".join(lines).encode("utf-8")


def tsv(path):
    rows = []
    for line in read(path).decode("utf-8").split("\n"):
        if line:
            parts = line.split("\t")
            if len(parts) != 3:
                raise SystemExit("%s: %r" % (path, line))
            rows.append(tuple(parts))
    return rows


def sums(root):
    rows = []
    for folder, _, files in os.walk(root):
        for name in files:
            full = os.path.join(folder, name)
            rel = os.path.relpath(full, root).replace(os.sep, "/")
            if rel != "SHA256SUMS":
                rows.append((rel, sha(read(full))))
    rows.sort()
    write(root + "/SHA256SUMS", "".join("%s  %s\n" % (digest, rel) for rel, digest in rows).encode("ascii"))
    return len(rows)


def graph_files(root):
    return sorted(n for n in os.listdir(root + "/out/selfbuild/tests/graph") if n.startswith("sc_result_"))


def kernel_package():
    # Revision 5: four fixture files. The revision folder keeps the state before it was copied into out/.
    revision = []
    patch = b""
    for name in ("sc_result_reference_identity", "sc_result_contract_parent"):
        for extension in ("lm3", "expected"):
            rel = "selfbuild/tests/graph/%s.%s" % (name, extension)
            new = lf(read(K + "/rev5/out/" + rel))
            current = lf(read(K + "/out/" + rel))
            if current == new:
                # Already applied: the base is the one the manifest of the revision names.
                base = [row for row in tsv(K + "/rev5/files.tsv") if row[0] == rel]
                if len(base) != 1:
                    raise SystemExit("revision applied without its manifest: " + rel)
                revision.append((rel, base[0][1], sha(new)))
                continue
            if os.path.exists(K + "/rev5/files.tsv"):
                raise SystemExit("out/ is neither the state of revision 4 nor of revision 5: " + rel)
            patch += udiff(current, new, "a/" + rel, "b/" + rel)
            revision.append((rel, sha(current), sha(new)))
            write(K + "/out/" + rel, new)
    if patch:
        write(K + "/rev5/diff/fixtures-rev4-to-rev5.patch", patch)
        write(K + "/rev5/files.tsv", "".join("%s\t%s\t%s\n" % row for row in revision).encode("ascii"))
    changed = dict((rel, digest) for rel, _, digest in revision)
    # The final manifest of the package: the new column of the four rows.
    lines = []
    for rel, base, digest in tsv(K + "/files.tsv"):
        if rel in changed:
            digest = changed[rel]
        lines.append("%s\t%s\t%s\n" % (rel, base, digest))
    write(K + "/files.tsv", "".join(lines).encode("utf-8"))
    # The rows: the two reference rows name the explicit path now.
    rows = []
    for line in read(K + "/rows.tsv").decode("utf-8").split("\n"):
        if not line:
            continue
        parts = line.split("\t")
        if parts[0] in ("sc_result_reference_identity", "sc_result_contract_parent") and "explicit path" not in parts[6]:
            parts[6] += "; the root place p is written and read by its explicit path node\\p"
        rows.append("\t".join(parts) + "\n")
    text = "".join(rows).encode("utf-8")
    write(K + "/rows.tsv", text)
    write(K + "/rev5/rows.tsv", text)
    fixtures = b""
    for name in graph_files(K):
        rel = "selfbuild/tests/graph/" + name
        fixtures += udiff(b"", lf(read(K + "/out/" + rel)), "/dev/null", "b/" + rel)
    write(K + "/diff/0002-fixtures-sc_result.patch", fixtures)
    print("K: revision rows %d; fixture files %d; sums %d" % (len(revision), len(graph_files(K)), sums(K)))


def producer_package():
    sources = (("l2_graph_build.lm2", "0001-l2_graph_build.patch"), ("lmx_graph_run.lm2", "0002-lmx_graph_run.patch"), ("l2_graph_tool.lm2", "0003-l2_graph_tool.patch"), ("lmx_graph.lm2", "0004-lmx_graph.patch"))
    rows = []
    for name, patch_name in sources:
        rel = "selfbuild/src/l2src/" + name
        old = lf(read(P + "/base/" + name))
        new = lf(read(P + "/out/" + rel))
        if old == new:
            raise SystemExit("unchanged source " + name)
        write(P + "/diff/" + patch_name, udiff(old, new, "a/" + rel, "b/" + rel))
        rows.append((rel, sha(old), sha(new)))
    fixtures = b""
    count = 0
    for name in graph_files(P):
        rel = "selfbuild/tests/graph/" + name
        data = read(P + "/out/" + rel)
        if name.endswith(".expected"):
            if data and not data.endswith(b"\n"):
                raise SystemExit("expected without final LF: " + name)
        else:
            lf(data)
        fixtures += udiff(b"", data, "/dev/null", "b/" + rel)
        rows.append((rel, "-", sha(data)))
        count += 1
    write(P + "/diff/0005-fixtures-sc_result_at.patch", fixtures)
    write(P + "/files.tsv", "".join("%s\t%s\t%s\n" % row for row in rows).encode("ascii"))
    # The rows of the package, the columns of rows.tsv of the kernel package.
    routes = "interp, native (entry body by the interpreter), forced"
    table = [
        ("sc_result_return_at_code", "1 1 2 Main", 1, 1, 2, "Main", "D\\seen 1, r 0: `return: @` reached in a launch with a result is refused by its missing operand; the effect stands", routes),
        ("sc_result_return_at_skipped", "0 1 0 Main", 0, 1, 0, "Main", "r 5, D\\seen 1: the same record in a branch that is not reached refuses nothing", routes),
        ("sc_result_at_rhs", "2 1 2 Main", 2, 1, 2, "Main", "no graph: a lone @ as the right side of a write is refused by construction (answer 2); nothing runs", "the build of each of the three modes"),
        ("sc_result_at_place", "0 1 0 Main", 0, 1, 0, "Main", "`@: p 0`, D\\witness 1: an ordinary reference place is built as before; the launch runs to its end", routes),
        ("sc_result_at_name", "0 1 0 Main", 0, 1, 0, "Main", "r 3: the exact name `@` is a WORD; the return takes the value of that place", routes),
        ("sc_result_at_name_data", "1 1 5 Main", 1, 1, 5, "Main", "D\\seen 0, r 0: the WORD `@` in the return record of data is no contract; a value context answers 5 before any effect", routes),
    ]
    listed = set(n.rsplit(".", 1)[0] for n in graph_files(P))
    if listed != set(row[0] for row in table):
        raise SystemExit("rows and fixture files differ: %r" % sorted(listed ^ set(row[0] for row in table)))
    text = "row\tpin\texit\truns\tanswer\tentry\twhat is observed\troutes that really run the new code\n"
    text += "".join("%s\t%s\t%d\t%d\t%d\t%s\t%s\t%s\n" % row for row in table)
    write(P + "/rows.tsv", text.encode("utf-8"))
    # The same guarded apply script as the kernel package, its text naming this package.
    script = read(K + "/apply.py").decode("utf-8")
    pairs = (
        ('Apply or check the package "structural call with result" (step 21.7 K3) on an explicit root.', 'Apply or check the package "the record of `return: @`" (step 21.7 K3, design 296) on an explicit root.'),
        ("The base of a changed file is its content at commit 23b8a1f35 (selfbuild is byte-equal at 0c79ce0e3);", "The base of l2_graph_build.lm2, l2_graph_tool.lm2 and lmx_graph.lm2 is its content at commit 23b8a1f35\n(selfbuild is byte-equal at 0c79ce0e3); the base of lmx_graph_run.lm2 is revision 2 of the package\nw21-7-structural-result-coder (RT02), which this package follows;"),
        ('description="apply or check the 21.7 K3 package on an explicit root"', 'description="apply or check the 21.7 return-at package on an explicit root"'),
    )
    for old, new in pairs:
        if script.count(old) != 1:
            raise SystemExit("apply.py: text not found once: " + old[:50])
        script = script.replace(old, new)
    write(P + "/apply.py", script.encode("utf-8"))
    print("P: manifest rows %d (sources 4, fixture files %d); sums %d" % (len(rows), count, sums(P)))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("all", "k"):
        kernel_package()
    if mode in ("all", "p"):
        producer_package()
    if mode == "sums":
        print("sums: K %d, P %d" % (sums(K), sums(P)))
