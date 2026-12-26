"""Static index of book sites and acceptance cases. Does not invoke LMX."""
import argparse
from collections import Counter, defaultdict
import csv
from io import StringIO
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
PACKAGE = HERE.parents[1]
BOOKS = PACKAGE.parents[3] / "dev/k3-work/astra-web/books"
TESTS = PACKAGE / "tests"


sys.path.insert(0, str(HERE.parent))
from receivers import TEXT, closure, code


# Observations for the 218 sources, including callbacks outside lexical reach.
INDEPENDENT = {
    name: note
    for names, note in [
        ("identity record orElse type", "проверены значения двумя путями"),
        ("defaults derive some none ok err done matchedSpan", "merge"),
        ("types", "sys.resize и type(source[i]@)"),
        ("diff", "merge, copy, sys.resize"),
        ("patch", "copy, sys.resize"),
        ("bindFields composeData", "parent(code), sys.indexof, merge"),
        ("matchedValue", "вызов slice через поле профиля"),
        ("between", "length(bounds) и сравнение через @"),
        ("flattenOption", "приём ссылки в @FxMaybe"),
        ("min max clamp", "сравнение через @"),
        ("minMax", "сравнение через @, copy, sys.resize"),
        ("sign", "разность сравнений через @"),
        ("gcd lcm", "групповое объявление bigint"),
        ("divMod", "групповое объявление bigint и результат из двух чисел")
    ] for name in names.split()
}


def requirements(name, api):
    groups = closure(api.split("\\")[0])
    calls = sorted(set(re.findall(r"\bFxKernel\\(\w+)\(", code("\n".join(TEXT[g] for g in groups)))))
    if bool(calls) == (name in INDEPENDENT):
        raise ValueError("review 218 dependencies for " + api)
    return len(groups), " ".join(calls) or "-", INDEPENDENT.get(name, "FxKernel")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


catalog = read_json(PACKAGE / "catalog.json")
variants = {(n["name"], v["family"]): v for n in catalog for v in n["variants"]}
families = {n["name"]: [v["family"] for v in n["variants"]] for n in catalog}


def variant(label):
    name, _, family = label.partition("/")
    if not family:
        family, = families[name]  # never guess an overloaded family
    if (name, family) not in variants:
        raise ValueError(label)
    return name, family


# Restricted to the reviewed syntax of these book excerpts, not an LMX parser.
# Keep offsets while suppressing quoted literals, comments and unrelated signs.
IGNORE = re.compile(r'''"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*'|`(?!->`)[^`]*`|#.*''')
SITE = re.compile(r"(?<![\w.$\\])(?:(?P<call>graph\.names|[A-Za-z_]\w*|`->`)\s*\("
                  r"|(?P<throws>graph\.names|\w+)\\throws\b)|(?P<sign>->)")
REVIEWED = {"partial", "splice", "replaceRange", "hasPrefix", "hasSuffix",
            "optional", "scanl", "foldl", "types", "graph.names", "slice", "->"}


def book_rows():
    for table in ("STATEMENTS.tsv", "OPERATORS-218.tsv"):
        with (BOOKS / table).open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream, delimiter="\t"):
                path = row["program"]
                if path == "-":
                    continue
                lines = (BOOKS / path).read_text(encoding="utf-8").splitlines()
                for number, line in enumerate(lines, 1):
                    code = IGNORE.sub(lambda m: " " * len(m[0]), line)
                    for m in SITE.finditer(code):
                        kind = m.lastgroup
                        spelling = m[kind].strip("`")
                        if spelling == "graph.names":
                            name = "names"
                            if kind == "call":
                                kind = "qualified"
                        elif spelling in families and spelling != "type":
                            name = spelling
                        else:
                            continue
                        if spelling not in REVIEWED:
                            raise ValueError(f"Review {path}:{number} {spelling}")
                        first = f"yet. {spelling} in " in row["translator"]
                        yield (*variant(name), path, number, m.start() + 1, kind,
                               row["expected"], row["verdict"], int(first),
                               table, row["rule"], row["source"], row["line"])


# The following prose cases were read by ID. Only map the operation under
# test, not every matching English or Russian word, input label or helper.
ADAPTERS = {
    "A01": "partial", "A02": "partial", "A05": "partial", "A06": "partial signature",
    "A07": "partial", "A08": "partial", "A09": "partial", "A11": "partial",
    "A16": "once", "A17": "guard", "A18": "trace", "A19": "memoize",
    "A20": "flip permute", **{f"B{i:02}": "uncurry" for i in range(1, 12)},
    "B10": "curry uncurry",
}
GENERIC = {
    **{f"EQ{i:03}": "unique" for i in range(1, 12)},
    "EQ013": "unique", "EQ021": "memoize mismatch",
    **{f"MON{i:03}": "some ok err done" for i in range(1, 13)},
    "MON013": "err", "MON014": "none err bind/Maybe bind/Result",
    "MON015": "bind/Maybe bind/Result bind/Array", "MON016": "bind/Maybe",
    "MON017": "bind/Array", "MON018": "bind/Array",
    **{f"PAT{i:03}": "arrayView" for i in range(1, 7)},
    "PAT007": "utf8Text byteText", "PAT008": "literal element", "PAT009": "within",
    "PAT010": "satisfy boundaryOf", "PAT011": "then", "PAT012": "sameAs",
    "PAT013": "matchedValue captureValue captureValues", "PAT015": "repeated split replace",
    "GEN001": "->", "GEN002": "type", "GEN003": "pipe", "GEN004": "pipe",
    "GEN005": "retry", "GEN006": "join/Array join/text", "GEN007": "cycle/default",
    "GEN008": "trim/default translate", "GEN009": "range/profile",
    "GEN010": "format/profile parse/profile",
}
SEQUENCES = {
    "E06": "map", "E09": "range/default", "E10": "range/default", "E11": "range/default",
    "S01": "slice", "S02": "slice", "S03": "concat", "S04": "reverse", "S05": "select",
    "S06": "omit reorder", "S07": "compress", "S08": "select slice", "S09": "select project",
    "S10": "replaceRange", "S11": "append insert deleteAt replaceRange", "S13": "append",
    "S16": "slice concat reverse", **{f"S{i}": "splice" for i in range(17, 24)},
    "C01": "map", "C02": "filter", "C03": "foldl scanl", "C04": "any all",
    "C05": "index", "C06": "count", "C12": "map", "G01": "select slice reverse concat",
    "G06": "project", "G07": "insert", "G08": "select project",
    "A01": "map", "A03": "zip zipWith", "A04": "bind/Array", "A05": "traverse",
    "A06": "groupBy", "A07": "transpose", "A08": "map filter foldl scanl",
    "A09": "range/default", "A12": "apply partial",
}
PATTERNS = {
    "01": "literal", "02": "then literal", "03": "literal", "04": "then literal",
    "05": "then", "06": "then", "07": "within times", "08": "times atMost",
    "09": "repeated", "10": "atomic literal", "11": "times atLeast", "12": "eachMatch",
    "13": "eachMatch", "14": "replace", "15": "split", "16": "capture oneOf",
    "17": "capture", "18": "capture sameAs", "19": "ahead capture", "20": "behind",
    "21": "utf8Text byteText", "22": "utf8Text notAhead", "23": "then", "24": "replace",
    "25": "eachMatch", "26": "then", "28": "then choice", "29": "choice",
    "30": "then choice", "31": "choice", "32": "literal", "33": "choice",
    "34": "literal then choice", "35": "then choice", "36": "hasPrefix", "37": "hasSuffix",
    "38": "hasSuffix", "39": "hasPrefix hasSuffix", "40": "hasPrefix hasSuffix",
    "41": "hasPrefix hasSuffix",
}
PROSE = {
    "adapter_acceptance": ADAPTERS, "generic_operations_acceptance": GENERIC,
    "sequences": SEQUENCES, "patterns": PATTERNS, "types": {},
    "reentry_cases": {"RF01": "once", "RF02": "map", **{f"RB{i:02}": "bracket" for i in range(1, 7)}},
}


def targets(group, case):
    key = case.get("id", "")
    if group == "generic_operations_acceptance" and key.startswith("FORM"):
        name, family = case["scenario"].removesuffix(" ordinary versus operand").split(" / ")
        v = variants[name, family]
        if any(case["expected"][k] != v[k] for k in ("roles", "call", "operand")):
            raise ValueError(f"catalog disagrees with {key}")
        return "form", [name + "/" + family]
    if group in PROSE:
        return "review", PROSE[group].get(key, "").split()
    if group in ("operand_group_boundaries", "signature_operand_shapes"):
        return "source", ["->"] if "->" in case.get("source", "") else []
    op = case.get("function") or case["operation"]
    if op == "Expression":
        return "field", []
    composition = re.fullmatch(r"matches\((byteText|utf8Text)\(first\), second\)", op)
    if composition:
        return "field", ["matches", composition[1]]
    if op == "setProperty/removeProperty":
        return "field", op.split("/")
    if op == "join":
        op += "/Array" if group == "standard_functional_acceptance" else "/text"
    elif op in ("format", "parse") or (op == "cycle" and "items" in case["inputs"]):
        op += "/default"
    elif op in ("cycle", "trim", "trimStart", "trimEnd", "padLeft", "padRight"):
        op += "/text"
    return "field", [op]


def case_rows():
    fixtures = defaultdict(list)
    for entry in read_json(TESTS / "regex/fixtures.json")["fixtures"]:
        for key in entry["tz_cases"]:
            fixtures[key].append("regex/" + entry["source"])
    adapter_examples = set(re.findall(r"\b[AB]\d\d\b", (TESTS / "adapter_semantics.lmx").read_text(encoding="utf-8")))
    for path in sorted(TESTS.glob("*.json")):
        spec = read_json(path)
        if not isinstance(spec, dict):
            continue
        groups = [(path.stem, "", spec)]
        if path.stem == "uploaded_spec_acceptance":
            groups = [(k, "/specifications/" + k, v) for k, v in spec["specifications"].items()]
        for group, prefix, node in groups:
            cases = node.get("cases", [])
            unlinked = PROSE.get(group, {}).keys() - {c.get("id") for c in cases}
            if unlinked:
                raise ValueError((group, unlinked))
            for i, case in enumerate(cases):
                key = case.get("id", "-")
                kind, labels = targets(group, case)
                names = ["%s/%s" % variant(label) for label in labels]
                sources = fixtures[key] if group == "patterns" else []
                if group == "reentry_cases":
                    sources = [case["fixture"]]
                elif group == "adapter_acceptance" and key in adapter_examples:
                    sources = ["adapter_semantics.lmx"]
                elif group == "generic_operations_acceptance" and key in {
                    "EQ001", "EQ005", "EQ009", "MON013", "MON016", "PAT008", "PAT011", "PAT013"
                }:
                    sources = ["generic_operations.lmx"]
                for source in sources:
                    if not (TESTS / source).is_file():
                        raise FileNotFoundError(source)
                yield (f"{path.name}#{prefix}/cases/{i}", key, kind if names else "unassigned",
                       " ".join(names) or "-", " ".join(sources) or "-")


def check_publications():
    """Verify the catalog against the actual ordinary, family and sign rows."""
    src = PACKAGE / "src"
    def source(module):
        return (src / (module + ".lmx")).read_text(encoding="utf-8")

    public, family_rows = source("public"), source("public_families")
    direct, adapted, monads = map(source, ("public_registrations", "public_operands", "monadic_forms"))
    for item in catalog:
        name = "`->`" if item["name"] == "->" else item["name"]
        if f'        {name} :@ @({item["api"]})\n' not in public:
            raise ValueError(f"public.lmx: {name}")
        rows = family_rows.split(f"\n    {name}:\n")[1].split("    ---")[0]
        for v in item["variants"]:
            api, op, template = v["api"], v["operand"], v["operator_template"]
            target = op["target"]
            header = f'        {v["family"]}:\n            call :@ @({api})\n'
            if op["registration_phase"] == "after_role_preserving_profile_preparation":
                info = f"prepare :@ @({target})\n            template :lmx @({template})"
            elif op["route"] == "asOperand" or target == r"ArrayBinding\bind":
                info = f"operand :@ {target}"
                field = target.split("\\")[-1]
                line = f"{field} :@ FxAsOperand\\asOperand(@({api}), @({template}))"
                if line not in (adapted if op["route"] == "asOperand" else monads):
                    raise ValueError(line)
            else:
                info = f"operand :@ @({target})"
                line = f"FxRegisterOperator\\register(@({target}), @({template}))"
                if line not in direct:
                    raise ValueError(line)
            if header + "            " + info + "\n" not in rows:
                raise ValueError(f'public_families.lmx: {name}/{v["family"]}')


def by_variant(books, cases):
    forms, requests = Counter(), Counter()
    for _, _, kind, labels, _ in cases:
        if labels != "-":
            (forms if kind == "form" else requests).update(set(labels.split()))
    if forms != Counter("%s/%s" % k for k in variants):
        raise ValueError("Expected exactly one FORM per catalog variant")
    for (name, family), v in variants.items():
        sites = [row for row in books if row[:2] == (name, family)]
        calls = [r for r in sites if r[5] in ("call", "qualified", "sign")]
        label = name + "/" + family
        yield (name, family, len({r[2] for r in calls}), len(calls),
               len({r[2] for r in calls if r[8]}), len(sites) - len(calls),
               requests[label], forms[label], v["source"], v["api"],
               v["operand"]["route"], v["operand"]["target"], v["operator_template"],
               " ".join(v["roles"]), v["operand"]["registration_phase"], *requirements(name, v["api"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate TSV files instead of checking")
    args = parser.parse_args()
    check_publications()
    books = list(book_rows())
    cases = list(case_rows())
    tables = {
        "books": ("name family program line column kind expected verdict first table rule source source_line", books),
        "cases": ("test id kind variants fixtures", cases),
        "variants": ("name family programs sites first throws cases forms source call route operand template roles phase groups bridge need218",
                     list(by_variant(books, cases))),
    }
    for title, (header, rows) in tables.items():
        output = StringIO()
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(header.split())
        writer.writerows(rows)
        path = HERE / (title + ".tsv")
        if args.write:
            path.write_text(output.getvalue(), encoding="utf-8")
        elif path.read_text(encoding="utf-8") != output.getvalue():
            raise SystemExit(f"{path.name} differs, inspect changes before --write")
        print(path.name, len(rows))


if __name__ == "__main__":
    main()
