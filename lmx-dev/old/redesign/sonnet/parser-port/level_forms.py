r"""The graph holds one tree for a short form and for the compact form of the same Frame, and the layers after the tree read the tree alone (the
author, 10 December 2026: «а зачем группировщику знать форму записи если он знает дерево структур???? У нас группировщик не отличает "скобки" от
"блочной" или "короткой"»). A development script, outside the acceptance: it writes random items twice, a Frame that holds the rest of its item
as `head: fields` and as `head(fields)`, with signs, commas and further lines at the level of the item, reads both with the new parser and
reports each pair whose trees differ. It needs no former parser: the two readings of one source are compared with each other.

usage: python -I -B level_forms.py PROBE_EXE WORKDIR [COUNT]
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import level_compare  # noqa: E402
import level_corpora  # noqa: E402


def sources(count, seed=88172645463325252 + 31 * 7919):
    numbers = level_corpora.stream(seed)

    def pick(limit):
        return next(numbers) % limit

    def fields(depth, tail_ok):
        """the fields of an item as a list of tokens, and a Frame that closes the item as ('frame', head, fields)"""
        out = []
        for _ in range(1 + pick(4)):
            kind = pick(10)
            if kind < 3:
                out.append(["a", "b", "c", "1"][pick(4)])
            elif kind == 3:
                out.append(["+", "-", "\\", ":=", "*"][pick(5)])
            elif kind == 4:
                out.append(",")
            elif kind == 5 and depth < 2:
                out.append(("call", ["f", "g"][pick(2)], fields(depth + 1, False)))
            elif kind == 6 and depth < 2:
                out.append(("group", fields(depth + 1, False)))
            elif kind >= 7 and tail_ok and depth < 2:
                out.append(("frame", ["f", "g", "int"][pick(3)], fields(depth + 1, True)))
                break
            else:
                out.append("c")
        return out

    def render(items, compact):
        parts = []
        for item in items:
            if isinstance(item, str):
                parts.append(item)
            elif item[0] == "call":
                parts.append(item[1] + "(" + render(item[2], compact) + ")")
            elif item[0] == "group":
                parts.append("(" + render(item[1], compact) + ")")
            elif compact:
                parts.append(item[1] + "(" + render(item[2], compact) + ")")
            else:
                parts.append(item[1] + ": " + render(item[2], compact))
        return " ".join(parts)

    cases = {}
    for index in range(count):
        lines = [fields(0, True) for _ in range(1 + pick(3))]
        # a following line at the level of the item, the case that matters: the short form ends there; a line deeper than a compact form would
        # be inside the form or refused, so none is written
        for compact in (False, True):
            text = "\n".join(render(line, compact) for line in lines) + "\n"
            cases[f"form_{index:05d}_{'compact' if compact else 'colon'}"] = text
    return cases


def main(argv):
    probe, workdir = argv[0], argv[1]
    count = int(argv[2]) if len(argv) > 2 else 3000
    cases = sources(count)
    names = level_compare.write_sources(workdir, cases)
    trees = level_compare.new_trees(probe, workdir, names)
    same = differ = 0
    shown = 0
    for index in range(count):
        colon_file, compact_file = f"form_{index:05d}_colon.lmx", f"form_{index:05d}_compact.lmx"
        one, two = trees.get(colon_file), trees.get(compact_file)
        if one == two:
            same += 1
            continue
        differ += 1
        if shown < 8:
            shown += 1
            print("== DIFFERENT:", index)
            print((pathlib.Path(workdir) / colon_file).read_text(), end="")
            print("-- compact:")
            print((pathlib.Path(workdir) / compact_file).read_text(), end="")
            print("-- colon tree:\n" + str(one))
            print("-- compact tree:\n" + str(two))
    print(f"{count} sources, the same tree for both writings: {same}, different: {differ}")
    return 0 if differ == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
