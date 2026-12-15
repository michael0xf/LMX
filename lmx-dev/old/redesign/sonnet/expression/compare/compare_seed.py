r"""The groupings of the draft's expressions against the expression parser of the seed (stage 3, phase P4f). A development script, outside
the acceptance: it judges nothing by itself, it shows where the two groupings differ, and the divergences are judged by the norms
(design/stage-3-translator/P4-EXPRESSIONS.md, [grammar 3.4], [EXPRESSION_ALGORITHM]), never by which side wrote them.

usage: python -I -B compare_seed.py DUMP [--examples N] [--classes N] [--control]

DUMP is what expression_dump.lm2 (in this directory) writes: the gate of Expression in its mode 2, for the first target (win). It is not a
module of the draft's manifest: translate the draft with it as one more source and run the executable with the draft's modules named, e.g.
    python lmx-dev/bootstrap/bootstrap.py lmx-dev/kernel-draft/kernel lmx-dev/kernel-draft/tests \
        lmx-dev/redesign/sonnet/expression/compare/expression_dump.lm2 --entry ExpressionDumpCheck\run \
        --data-model llp64 --target-os win -o dump.c
    (gcc, then run with LMX_KERNEL_TEST_ROOT the checkout and LMX_KERNEL_TEST_MODULES the kernel/*.lm2 and tests/*.lm2 of the draft joined by ;)
and the output, as lines
  M module Structure method            a method grouped
  L index opening squared class operation members coded    a list of fields that Binding read, as the log has it
  F at kind class opens [text]         a field of it: Printer field kind, Operand class or Binding fields, the list it opens plus one,
                                       the text of an atom or a literal, or the name of a field that opens a list
  R (form flags field children...)     a root of its expressions, a tree of nodes: form o operand, i infix, p prefix, s suffix, u subscript,
                                       c conditional, : separator, h head, flags m (a free square names the operation) and d (a depth
                                       modifier), field the number of the field of the list the node comes from.
Of each list that holds expressions the script writes the fields as the text of one written sequence of expressions, a field that opens a
list as a name made of its kind and the list (G a group, S a square, F a Frame, so the lists are compared each by itself), and gives it to the
seed's `_sequence`, which reads fields the way the seed always did (a value right after a value begins the next expression, priorities by
the C table of the seed). Both groupings are then written the same way, fully parenthesized, and compared per list. A list the seed cannot
read as a sequence, or whose text depends on what the graph does not keep (a depth modifier, the words of an operation path, the colons of a
slice), is counted and left out; the rest is compared whole.
"""
import collections
import pathlib
import re
import sys

BOOT = pathlib.Path(__file__).resolve().parents[4] / "bootstrap"
sys.path.insert(0, str(BOOT))
import syntax  # noqa: E402  (the seed's lexer and expression parser)

# Printer field kinds, Operand classes and Binding fields as the dump writes them
ATOM, LITERAL, SKIP, COMMENT, RECORD, GROUP, SQUARE, FRAME = 0, 1, 2, 3, 4, 5, 6, 13
SKIPPED, DEPTH, QUALIFIER = 4, 5, 6
ARGS = 5
LETTER = {GROUP: "G", SQUARE: "S", FRAME: "F"}


class Field:
    __slots__ = ("at", "kind", "cls", "opens", "text")

    def __init__(self, at, kind, cls, opens, text):
        self.at, self.kind, self.cls, self.opens, self.text = at, kind, cls, opens, text


class Lst:
    __slots__ = ("index", "opening", "squared", "cls", "operation", "members", "coded", "fields", "roots", "method")

    def __init__(self, index, opening, squared, cls, operation, members, coded, method):
        self.index, self.opening, self.squared, self.cls = index, opening, squared, cls
        self.operation, self.members, self.coded, self.method = operation, members, coded, method
        self.fields = []
        self.roots = []


def read_dump(path):
    lists = []
    method = None
    current = None
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.rstrip("\n")
            if line.startswith("M "):
                method = line[2:]
            elif line.startswith("L "):
                parts = line.split(" ")
                current = Lst(*(int(x) for x in parts[1:8]), method)
                lists.append(current)
            elif line.startswith("F "):
                parts = line.split(" ", 5)
                current.fields.append(Field(int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4]), parts[5] if len(parts) > 5 else ""))
            elif line.startswith("R "):
                current.roots.append(line[2:])
    return lists


_TREE = re.compile(r"\(([oipsuc:h])([md]*) (\d+)|\)")


def parse_tree(text):
    """The nested node of a tree written by the dump: (form, flags, field, [children])."""
    stack = []
    result = None
    for match in _TREE.finditer(text):
        if match.group(0) == ")":
            node = stack.pop()
            if stack:
                stack[-1][3].append(node)
            else:
                result = node
        else:
            stack.append((match.group(1), match.group(2), int(match.group(3)), []))
    return result


def glued(field):
    """Whether a field is a square glued to the word it takes an index of, which is one field of the graph: the word is its name."""
    return field.kind == SQUARE and field.opens != 0 and len(field.text) > 1 and field.text.endswith("[")


def name_of(field):
    """The one name the two groupings call a field by: its text where it is an atom or a literal, else made of its kind and the list;
    a glued square is the index of its word."""
    if field.kind in (ATOM, LITERAL) and field.opens == 0:
        return field.text
    if glued(field):
        return ("index", field.text[:-1], f"S{field.opens}")
    letter = LETTER.get(field.kind, "X")
    if field.opens:
        return f"{letter}{field.opens}"
    return f"{letter}z{field.at}"


def show(node):
    if isinstance(node, str):
        return node
    return "(" + " ".join(show(item) for item in node) + ")"


def prefixed(node, sign):
    """The sign glued to the leftmost word of a node: the graph writes @x as one word and the seed as the prefix @ of x."""
    if isinstance(node, str):
        return sign + node
    if node[0] in ("pre", "post"):
        return (node[0], node[1], prefixed(node[2], sign)) if node[0] == "post" else ("pre", sign, node)
    if node[0] == "?:":
        return node
    return (node[0], prefixed(node[1], sign)) + tuple(node[2:])


def normal(node):
    """The two groupings in one form: `@` before an operand is part of its first word, and the index of the word that a step selects
    (the graph glues the square to the word, a\\b[i]) is the index of the step, as the seed reads it."""
    if isinstance(node, str):
        return node
    node = tuple(normal(item) if isinstance(item, tuple) else item for item in node)
    if node[0] == "pre" and node[1] == "@":
        return prefixed(node[2], "@")
    if node[0] == "\\" and isinstance(node[2], tuple) and node[2][0] == "index":
        return ("index", ("\\", node[1], node[2][1]), node[2][2])
    return node


ABSENT, VALUE = 0, 3


def lowest(node):
    """The first field of the list that a tree is written from."""
    return min([node[2]] + [lowest(kid) for kid in node[3]])


def written(list_, before=0):
    """The text of the fields of a list as one sequence of expressions, and why it cannot be one (None where it can); the fields before
    `before` are the NAME a declaration begins with or the TYPE a cast takes, no part of the expressions the list holds. A receiver that
    gives no value (class absent) ends the expression it stands in, as the end of a line does: the graph keeps no line, so the text
    puts the comma that ends it in the place of the line (P4, 4.2; the seed has no such rule, it reads `\\` after a Frame as a step)."""
    pieces = []
    previous = None
    for field in list_.fields:
        if field.at < before:
            continue
        if field.cls == SKIPPED:
            continue
        if field.cls == DEPTH:
            return None, "a depth modifier"
        if field.cls == QUALIFIER:
            return None, "the words of an operation path"
        if field.kind in (ATOM, LITERAL) and field.opens == 0:
            if list_.squared and field.text == ":":
                return None, "the colon of a slice"
            pieces.append(field.text)
        elif glued(field):
            # a square glued to the word it takes an index of: the seed reads the word, then the index that touches it
            pieces.append(field.text + f"S{field.opens}]")
        elif field.kind == SQUARE and field.opens and previous is not None and previous.cls == VALUE and pieces and pieces[-1] != ",":
            # a square after a value: the graph keeps no space between the two, and the draft writes it touching, (x)[i], so the seed
            # reads it as the index it is
            pieces[-1] += f"[S{field.opens}]"
        else:
            pieces.append(name_of(field))
        previous = field
        if field.cls == ABSENT:
            pieces.append(",")
    return " ".join(pieces), None


def seed_sx(node):
    kind = node.kind
    if kind in ("number", "string", "char", "name"):
        return str(node.value)
    if kind == "unary":
        return ("pre", node.value, seed_sx(node.args[0]))
    if kind == "postfix":
        return ("post", node.value, seed_sx(node.args[0]))
    if kind == "binary":
        return (node.value, seed_sx(node.args[0]), seed_sx(node.args[1]))
    if kind == "conditional":
        return ("?:", seed_sx(node.args[0]), seed_sx(node.args[1]), seed_sx(node.args[2]))
    if kind == "path":
        if node.token is not None and node.token.text == ".":
            return f"{seed_sx(node.args[0])}.{node.value}"
        return ("\\", seed_sx(node.args[0]), node.value)
    if kind == "index":
        return ("index", seed_sx(node.args[0]), seed_sx(node.args[1]))
    return f"<{kind}>"


def seed_trees(text):
    tokens = syntax.lex(text, "<list>")
    return [normal(seed_sx(node)) for node in syntax._sequence(tokens)]


def mine_sx(node, fields):
    form, flags, at, kids = node
    field = fields[at]
    if form == "o":
        return name_of(field)
    if form == ":":
        return ":"
    if form == "h":
        return f"<head {show(name_of(field))}>"
    sign = field.text
    parts = [mine_sx(kid, fields) for kid in kids]
    if form == "i":
        return (sign, parts[0], parts[1])
    if form == "p":
        return ("pre", sign, parts[0])
    if form == "s":
        return ("post", sign, parts[0])
    if form == "c":
        return ("?:", parts[0], parts[1], parts[2])
    if form == "u":
        return ("index", parts[0], name_of(field))
    return f"<{form}>"


def shape(node):
    """A tree with its atoms masked, so that the divergences can be counted by what differs, not by the words."""
    if isinstance(node, str):
        return "_"
    return "(" + " ".join(item if i == 0 or (i == 1 and node[0] in ("pre", "post")) else shape(item) for i, item in enumerate(node)) + ")"


def sign_of(node):
    """The sign that a node of a normal tree stands for, for the count of what the comparison covered."""
    if node[0] in ("pre", "post"):
        return node[0] + " " + node[1]
    return node[0]


def operations(node, parent=None, found=None):
    """The signs of a tree, and each sign under the sign that holds it, as the pairs of priorities that the comparison exercised."""
    if found is None:
        found = []
    if isinstance(node, str):
        return found
    sign = sign_of(node)
    found.append((parent, sign))
    for item in node[1:]:
        if isinstance(item, tuple):
            operations(item, sign, found)
    return found


OPERATORS = set(syntax._BINARY) | set(syntax.ASSIGNMENT_OPERATORS) | {"\\", "@", "!", "~", "++", "--", "+", "-", "*", "/", "%", "->", "**", "?"}


def main():
    args = sys.argv[1:]
    examples = 3
    classes = 40
    if "--examples" in args:
        examples = int(args[args.index("--examples") + 1])
    if "--classes" in args:
        classes = int(args[args.index("--classes") + 1])
    lists = read_dump(args[0])
    skipped = collections.Counter()
    seed_refused = collections.Counter()
    seed_samples = {}
    seed_refused_all = []
    compared = same = 0
    roots_compared = roots_same = 0
    divergent = []
    signs = collections.Counter()
    pairs = collections.Counter()
    absent = collections.Counter()
    operations_compared = 0
    followed = collections.Counter()
    control = "--control" in args
    if control:
        # the control: the seed made to bind * as weakly as +; the comparison must see it
        syntax._BINARY["*"] = (110, 111)
    for list_ in lists:
        if list_.members:
            skipped["DATA of a method"] += 1
            continue
        if list_.operation or list_.cls == ARGS:
            skipped["the arguments of an operation"] += 1
            continue
        trees = [parse_tree(root) for root in list_.roots]
        before = 0
        if list_.cls in (2, 3):
            # the NAME of a declaration, the TYPE of a cast or a sizeof: the first expression, which the seed reads as the head of a statement
            if len(trees) < 2:
                skipped["only the NAME or the TYPE"] += 1
                continue
            before = lowest(trees[1])
            trees = trees[1:]
        text, why = written(list_, before)
        if text is None:
            skipped[why] += 1
            continue
        if not text:
            skipped["no field"] += 1
            continue
        try:
            theirs = seed_trees(text)
        except syntax.BootstrapError as error:
            key = re.sub(r"'[^']*'", "'_'", error.message)
            seed_refused[key] += 1
            seed_samples.setdefault(key, (list_, text))
            seed_refused_all.append((list_, text))
            continue
        mine = [normal(mine_sx(tree, list_.fields)) for tree in trees]
        live = [field for field in list_.fields if field.cls != SKIPPED and field.at >= before]
        for position, field in enumerate(live):
            if field.cls == ABSENT:
                absent[(field.kind, field.text.split(" ")[0] if field.opens == 0 or field.kind == FRAME else "")] += 1
                # where the seed reads a sign after it as one that joins it to what follows (a step, a minus), and the graph, which keeps no
                # line, reads it as the beginning of an expression: the sign it is
                if position + 1 < len(live) and live[position + 1].cls in (1, 3) and live[position + 1].kind == ATOM and live[position + 1].text in OPERATORS:
                    followed[live[position + 1].text] += 1
        compared += 1
        roots_compared += max(len(theirs), len(mine))
        if theirs == mine:
            same += 1
            roots_same += len(mine)
            for root in mine:
                for parent, sign in operations(root):
                    if isinstance(root, tuple):
                        signs[sign] += 1
                        if parent is not None:
                            pairs[(parent, sign)] += 1
                operations_compared += int(isinstance(root, tuple))
            continue
        divergent.append((list_, text, theirs, mine))
    print(f"lists {len(lists)}: compared {compared}, same {same}, different {len(divergent)}, seed refused {sum(seed_refused.values())}, left out {sum(skipped.values())}")
    print(f"expressions in the lists compared: {roots_compared}, same {roots_same}")
    print(f"expressions that are an operation, in the lists that agree: {operations_compared}; signs {len(signs)}, a sign under a sign {len(pairs)} kinds")
    print("signs: " + ", ".join(f"{sign} {count}" for sign, count in signs.most_common()))
    print("a sign under a sign (parent > child): " + ", ".join(f"{a} > {b} {count}" for (a, b), count in pairs.most_common()))
    print("fields of class absent, where the text puts the comma that ends an expression (Printer kind, first word): " + ", ".join(f"{kind}:{word} {count}" for (kind, word), count in absent.most_common(24)))
    print("lists in which a field that gives no value is followed by a sign, which the seed would join to it and the graph reads as the "
          "beginning of an expression: " + ", ".join(f"{sign} {count}" for sign, count in followed.most_common()))
    print("left out:")
    for why, count in skipped.most_common():
        print(f"  {count:7d}  {why}")
    print("the seed refuses:")
    for why, count in seed_refused.most_common():
        list_, text = seed_samples[why]
        print(f"  {count:7d}  {why}   e.g. {list_.method}: {text[:160]}")
    refused_texts = collections.Counter(text for _, text in seed_refused_all)
    print("  the texts it refuses, by count: " + " | ".join(f"{text[:40]} x{count}" for text, count in refused_texts.most_common(8)))
    # the divergences by what differs: the shapes of the two groupings of the first expression that differs
    groups = collections.defaultdict(list)
    for list_, text, theirs, mine in divergent:
        if len(theirs) != len(mine):
            key = ("the number of expressions", f"seed {len(theirs)}", f"mine {len(mine)}")
        else:
            pair = next((a, b) for a, b in zip(theirs, mine) if a != b)
            key = ("shape", shape(pair[0]), shape(pair[1]))
        groups[key].append((list_, text, theirs, mine))
    print(f"the divergences, by class ({len(groups)} classes):")
    for key, items in sorted(groups.items(), key=lambda item: -len(item[1]))[:classes]:
        print(f"  {len(items):7d}  {key[0]}: {key[1]}  vs  {key[2]}")
        for list_, text, theirs, mine in items[:examples]:
            print(f"             {list_.method} [list {list_.index}]  {text[:200]}")
            print(f"               seed: {' | '.join(show(x) for x in theirs)[:300]}")
            print(f"               mine: {' | '.join(show(x) for x in mine)[:300]}")


if __name__ == "__main__":
    main()
