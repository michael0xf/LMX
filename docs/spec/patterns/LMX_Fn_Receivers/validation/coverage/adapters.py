"""Run ID-labelled parts of tests/adapter_semantics.lmx on both book roots."""
import argparse
import re
import sys

from demand import BOOKS, TESTS, read_json

sys.path.insert(0, str(TESTS.parent / "validation"))
from receivers import TEXT, closure, code, probe


CASES = {row["id"]: row for row in read_json(TESTS / "adapter_acceptance.json")["cases"]}
SOURCE = (TESTS / "adapter_semantics.lmx").read_text(encoding="utf-8")
FIXTURES, MAIN = SOURCE.split("FxAdapterExamples:\n")
DECLARATIONS = {m[1]: m[0].rstrip() for m in re.finditer(
    r"^(FxAdapter\w+)[ \t]*:.*?(?=^FxAdapter|\Z)", FIXTURES, re.S | re.M)}
HEAD, STEPS = MAIN.split("        # A01", 1)
STEPS = ("        # A01" + STEPS).removesuffix("        return: 1\n")
BLOCKS = {}
for part in re.split(r"(?=^        # [AB]\d\d\b)", STEPS, flags=re.M):
    if part:
        ids = tuple(re.findall(r"\b[AB]\d\d\b", part.splitlines()[0]))
        BLOCKS[ids] = part
SUPPORTED = {key for ids in BLOCKS for key in ids}
if not SUPPORTED <= CASES.keys() or len(SUPPORTED) != 18:
    raise ValueError("Check adapter fixture IDs against adapter_acceptance.json")


def dependencies(test):
    """Keep original fixture declaration order, adding only reached library groups."""
    used = set()
    while True:
        names = set(re.findall(r"\bFxAdapter\w+\b", code(test))) & DECLARATIONS.keys()
        if names <= used:
            break
        test += "\n" + "\n".join(DECLARATIONS[n] for n in names - used)
        used |= names
    fixture = "".join(text + "\n\n" for n, text in DECLARATIONS.items() if n in used)
    roots = re.findall(r"\b([FR]x\w+)\\", code(test))
    groups = dict.fromkeys(g for n in roots if n in TEXT for g in closure(n))
    return "".join(TEXT[g] + "\n\n" for g in groups) + fixture


def program(wanted):
    selected = [ids for ids in BLOCKS if set(ids) & wanted]
    ids = [key for group in selected for key in group]
    body = "".join(BLOCKS[group] for group in selected)
    if "A01" not in ids:
        body = "        x :int 50\n" + body  # retained caller of A09/A11
    if "A19" in ids and "A16" not in ids:
        body = body.replace("        before := ", "        before :int ")
    # Keep the fixture's own throws and every assertion. Map its declared
    # failures to distinct non-success answers before the top-level post.
    failures = re.findall(r"^            (\w+)$", HEAD, flags=re.M)
    driver = [r"return: FxAdapterExamples\run()", "catch:"]
    for i, failure in enumerate(failures, 10):
        driver += [f"    {failure}:", f"        return: {i}"]
    source = "FxAdapterExamples:\n" + HEAD + body + "        return: 1\n"
    program_text = dependencies(source) + source + "\n" + probe(driver)
    if set(ids) == SUPPORTED and (MAIN not in program_text or
                                 SOURCE.count("sys.assert(") != program_text.count("sys.assert(")):
        raise ValueError("The generated program must retain all fixture assertions")
    return ids, program_text, "1"


def control(key):
    """Direct calls to the same fixture, isolating receiver defaults from partial."""
    expression, expected = {
        "A01": (r"FxAdapterOwnDefault\value()", "7"),
        "A11": (r"FxAdapterDependent\value(5)", "6"),
    }[key]
    if f"= {expected})" not in next(v for k, v in BLOCKS.items() if key in k):
        raise ValueError(f"Revisit the reference answer for {key}")
    return ["control/" + key], dependencies(expression) + probe(
        ["x :int 50", "return: " + expression]), expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="one or more scenario IDs, grouped as in the fixture")
    parser.add_argument("--control", choices=("A01", "A11"), help="run ordinary reference call only")
    parser.add_argument("--emit", action="store_true", help="print the combined program without running")
    parser.add_argument("--list", action="store_true", help="show JSON expectations for each scenario")
    args = parser.parse_args()
    unknown = set(args.ids) - SUPPORTED
    if unknown:
        parser.error("unavailable IDs: " + ", ".join(sorted(unknown)))
    if args.control and args.ids:
        parser.error("select either a control or scenarios")
    ids, source, expected = control(args.control) if args.control else program(set(args.ids) or SUPPORTED)
    if args.list:
        for key in ids:
            case = CASES[key.removeprefix("control/")]
            print(key, case["scenario"], case["expected"], sep="\t")
        return
    if args.emit:
        print(source, end="")
        return
    sys.path.insert(0, str(BOOKS))
    import check
    if sys.platform == "linux":
        import resource
        _, hard = resource.getrlimit(resource.RLIMIT_CORE)
        resource.setrlimit(resource.RLIMIT_CORE, (0, hard))
    package = "number" if "bigint" in code(source) else ""
    passed = True
    for route, root in (("direct", check.DIRECT), ("letter", check.LETTER)):
        actual = check.run_one(source, root, False, package)
        print(",".join(ids), route, expected, actual, sep="\t", flush=True)
        passed &= actual == expected
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
