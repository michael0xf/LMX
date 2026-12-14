r"""Random flat expressions grouped by the seed's expression parser, written as the cases of tests/expression.lm2 (stage 3, phase P4f).
A development script, outside the acceptance: the expected text of each case is what the seed makes of the expression, so that a case
that fails is a divergence between the seed and the grouping of Expression, to be judged by the norms, never by which side wrote it.

usage: python -I -B random_seed_cases.py OUT_FILE [COUNT [SEED]] [--control]

The expressions are flat (no group, no call: those open lists of their own, which the comparison of compare_seed.py reads on the draft):
words and numbers, the binary signs the two groupings share, the prefix signs, a postfix sign and the conditional. Assignments are only
written as `v := expression`, the one place where the destination of the seed and the left side by priorities are the same group. OUT_FILE
is read by tests/expression.lm2 as its reference (run the translated case against a root whose reference it is).
"""
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[0]))
sys.path.insert(0, str(HERE.parents[3] / "bootstrap"))
import expression_samples  # noqa: E402  (the DATA of the probe and the shape of a case)
import syntax  # noqa: E402

WORDS = ["a", "b", "c", "d", "e", "v", "w", "x", "y"]
NUMBERS = ["1", "2", "3", "7", "10"]
BINARY = ["||", "&&", "|", "^", "&", "=", "!=", "<", "<=", ">", ">=", "<<", ">>", "+", "-", "*", "/", "%"]
PREFIX = ["-", "!", "~", "+"]


def operand(rng):
    tokens = []
    while rng.random() < 0.25:
        tokens.append(rng.choice(PREFIX))
    tokens.append(rng.choice(WORDS if rng.random() < 0.7 else NUMBERS))
    if rng.random() < 0.04:
        tokens.append(rng.choice(["++", "--"]))
    return tokens


def chain(rng, depth):
    tokens = operand(rng)
    for _ in range(rng.randint(0, 4)):
        tokens.append(rng.choice(BINARY))
        tokens += operand(rng)
    if depth > 0 and rng.random() < 0.3:
        tokens += ["?"] + chain(rng, depth - 1) + [":"] + chain(rng, depth - 1)
    return tokens


def printed(node):
    """An expression of the seed as the test of Expression writes a tree."""
    kind = node.kind
    if kind in ("number", "name"):
        return str(node.value)
    if kind == "unary":
        return f"(pre {node.value} {printed(node.args[0])})"
    if kind == "postfix":
        return f"(post {node.value} {printed(node.args[0])})"
    if kind == "binary":
        return f"({node.value} {printed(node.args[0])} {printed(node.args[1])})"
    if kind == "conditional":
        return f"(? {printed(node.args[0])} {printed(node.args[1])} {printed(node.args[2])})"
    raise ValueError(kind)


def main(argv):
    if "--control" in argv:
        # the control: the seed made to bind the product as weakly as the sum, which the cases must show
        argv.remove("--control")
        syntax._BINARY["*"] = (110, 111)
    out = argv[0]
    count = int(argv[1]) if len(argv) > 1 else 3000
    rng = random.Random(int(argv[2]) if len(argv) > 2 else 1)
    parts = []
    made = 0
    seen = set()
    while made < count:
        tokens = chain(rng, 2)
        if rng.random() < 0.15:
            tokens = [rng.choice(WORDS), ":="] + tokens
        text = " ".join(tokens)
        if text in seen:
            continue
        try:
            trees = syntax._sequence(syntax.lex(text, "<random>"))
            expected = "list code\n" + "".join(f"  {printed(tree)}\n" for tree in trees)
        except (syntax.BootstrapError, ValueError):
            continue
        seen.add(text)
        source, _ = expression_samples.case(text, "")
        data = source.encode("utf-8")
        tree = expected.encode("utf-8")
        parts.append(f"== random_{made:05d} {len(data)} {len(tree)}\n".encode("ascii") + data + tree)
        made += 1
    pathlib.Path(out).write_bytes(b"".join(parts))
    print(f"{made} cases")


if __name__ == "__main__":
    main(sys.argv[1:])
