r"""The test sources of the old parsers, read by the former P0 and by the new parser, judged by the documented changes
(design/stage-2-parser/PARSER-LEVELS.md, the tests section). A development script.

usage: python -I -B level_tests.py PROBE_EXE WORKDIR CORPUS [-v] [-n N] [--show CLASS]

The former tree is converted as the author's set converts its records (parser_set_samples.tree: the spellings the graph does not keep,
a string as its value, a square as a Square), and its `Tail cutter trailer` is written as the Frame the new parser reads, a sibling after
what it closed. Then each source falls in a class: SAME; a class of the documented changes -- the former tree has an ASSIGN short form
(`:=` is an atom now), the former parser refuses a decrease across levels (13) or an unterminated disabled block (22, 21) which the new
one accepts, the source holds a comma (the layer on top of the base: the comma and the splitting of expressions into Structures);
or UNEXPLAINED, which is what to read.
"""
import collections
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import level_compare as lc  # noqa: E402
import level_corpora as corpora  # noqa: E402
import parser_set_samples as conv  # noqa: E402

TRAILER = re.compile(r'^( *)Tail cutter trailer spelling="([^"]*)" fields=(\d+)$')


def structure_nodes(lines):
    """The lines of a tree as nodes by their indents; the trailer lines are nodes too."""
    roots, stack = [], []
    for line in lines:
        found = conv.LINE.match(line) or TRAILER.match(line)
        if found is None:
            stack[-1].text += "\n" + line
            continue
        indent = len(found[1])
        node = conv.Node(indent // 2, line[indent:])
        while stack and stack[-1].depth >= node.depth:
            stack.pop()
        (stack[-1].children if stack else roots).append(node)
        stack.append(node)
    return roots


def is_trailer(node):
    return node.text.startswith("Tail cutter trailer")


def counted(node):
    return re.search(r"fields=\d+$", node.text) is not None and not node.text.startswith(("atom", "comment"))


def with_trailers_as_frames(node):
    """A trailer the former P0 hung on a Frame or a Structure is the Frame of its spelling that follows what it closed (the new parser
    reads end, until and return as ordinary Frames at their written level); the counts of the fields follow."""
    kept = []
    for child in node.children:
        with_trailers_as_frames(child)
        kept.append(child)
        for trailer in [c for c in child.children if is_trailer(c)]:
            found = TRAILER.match(" " * (trailer.depth * 2) + trailer.text)
            frame = conv.Node(child.depth, f'frame head="{found[2]}" body=structure fields={len(trailer.children)}')
            frame.children = trailer.children
            kept.append(frame)
        child.children = [c for c in child.children if not is_trailer(c)]
        if counted(child):
            child.text = re.sub(r"fields=\d+$", f"fields={len(child.children)}", child.text)
    node.children = kept
    if counted(node):
        node.text = re.sub(r"fields=\d+$", f"fields={len(node.children)}", node.text)


TAILED = re.compile(r'^( *)(.*?) ## (.*)$')
HEAD_WORDS = re.compile(r'[A-Za-z_][A-Za-z0-9_]*|\\|\.')


def assign_as_atoms(flags_text):
    """The former tree (printed with its flags) where a short form after `:=` -- a Frame flagged ASSIGN -- is written as the atoms the new parser
    reads: the words of its head, the atom `:=`, and the fields of its body, in the place of the Frame. A head with a byte besides words, the
    path step and the dot is left as it is. The tails are then dropped, as for any tree of the set."""
    lines = flags_text.replace("\r\n", "\n").split("\n")
    nodes = []
    for line in lines:
        if not line.strip() or line.startswith(("l2_eternal_driver", "WAIT", "PARTS")):
            continue
        found = re.match(r"^( *)(.*)$", line)
        nodes.append((len(found[1]) // 2, found[2]))
    roots = []
    stack = []
    for depth, text in nodes:
        node = conv.Node(depth, text)
        while stack and stack[-1].depth >= depth:
            stack.pop()
        (stack[-1].children if stack else roots).append(node)
        stack.append(node)

    def convert(node):
        out = []
        for child in node.children:
            convert(child)
            head = re.match(r'^frame head="((?:[^"\\]|\\.)*)" body=structure fields=\d+ ## .*\bASSIGN\b', child.text)
            if head and re.fullmatch(r"(?:[A-Za-z_][A-Za-z0-9_]*|\\|\.)+", head[1].replace("\\\\", "\\")):
                for word in HEAD_WORDS.findall(head[1].replace("\\\\", "\\")):
                    out.append(conv.Node(child.depth, f'atom "{word.replace(chr(92), chr(92) * 2) if False else word}" ##'))
                out.append(conv.Node(child.depth, 'atom ":=" ##'))
                out.extend(child.children)
            else:
                out.append(child)
        node.children = out
        node.text = re.sub(r"fields=\d+( ##.*)?$", lambda m: f"fields={len(node.children)}" + (m[1] or ""), node.text) if re.search(r"fields=\d+", node.text) and not node.text.startswith(("atom", "comment", "frame head", "Postfix")) else (
            re.sub(r"body=structure fields=\d+", f"body=structure fields={len(node.children)}", node.text) if node.text.startswith("frame head") else node.text)

    for root in roots:
        convert(root)
    return "\n".join(line for root in roots for line in root.lines(0)) + "\n"


HEAD_SQUARE = re.compile(r'^frame head="(.*)\[" body=structure fields=(\d+)$')


def unglued(lines):
    """The new tree with each glued square (a Frame headed `word[`, grammar 2.5: the bracket enters the name) written as the word and a Square
    after it, as the former P0 printed it: the representation differs, the structure is the same."""
    roots = structure_nodes(lines)

    def walk(node):
        out = []
        for child in node.children:
            walk(child)
            found = HEAD_SQUARE.match(child.text)
            if found:
                word = conv.Node(child.depth, f'atom "{found[1]}"')
                square = conv.Node(child.depth, f"Square structure fields={found[2]}")
                square.children = child.children
                out.extend([word, square])
            else:
                out.append(child)
        node.children = out
        if counted(node):
            node.text = re.sub(r"fields=\d+$", f"fields={len(node.children)}", node.text)

    for root in roots:
        walk(root)
    return [line for root in roots for line in root.lines(0)]


def loose(text):
    """Both trees as the structure alone: a Square or a glued square is the flat atoms [ ... ], a composite head is its letters. What this makes
    equal is a matter of how the graph writes squares and heads (grammar 2.5, the author's rulings of 8 December), not of levels."""
    if text.startswith("REFUSED") or "<<" in text:
        return text
    lines = text.split("\n")
    roots = structure_nodes(lines)

    def walk(node):
        out = []
        for child in node.children:
            walk(child)
            found = HEAD_SQUARE.match(child.text)
            if found:
                out.append(conv.Node(child.depth, f'atom "{found[1]}"'))
                out.append(conv.Node(child.depth, 'atom "["'))
                out.extend(child.children)
                out.append(conv.Node(child.depth, 'atom "]"'))
            elif child.text.startswith("Square structure"):
                out.append(conv.Node(child.depth, 'atom "["'))
                out.extend(child.children)
                out.append(conv.Node(child.depth, 'atom "]"'))
            else:
                head = re.match(r'^frame head="([^"]*)" body=structure fields=\d+$', child.text)
                if head and head[1].startswith("["):
                    letters = re.sub(r"[^A-Za-z0-9_@]", "", head[1])
                    child.text = f'frame head="{letters}" body=structure fields=0'
                out.append(child)
        node.children = out
        if counted(node):
            node.text = re.sub(r"fields=\d+$", f"fields={len(node.children)}", node.text)

    for root in roots:
        walk(root)
    return "\n".join(line for root in roots for line in root.lines(0))


def converted(old_text):
    """The former tree as the new parser should print it, or the refusal normalised."""
    if "P0 parse error" in old_text:
        return lc.normal(old_text)
    text = old_text if old_text.endswith("\n") else old_text + "\n"
    try:
        lines = conv.tree(text).split("\n")[:-1]
    except ValueError:
        # an open flat square the author's conversion cannot close: the tree without that step, the squares left flat
        kept = conv.detached
        conv.detached = lambda found: found
        try:
            lines = conv.tree(text).split("\n")[:-1]
        finally:
            conv.detached = kept
    if any("Tail cutter trailer" in line for line in lines):
        roots = structure_nodes(lines)
        for root in roots:
            with_trailers_as_frames(root)
        lines = [line for root in roots for line in root.lines(0)]
    return "\n".join(lines)


def write_cut(workdir, name, cut):
    path = pathlib.Path(workdir) / f"{name}.cut.lmx"
    path.write_bytes(cut.encode("utf-8"))
    return path


def run(probe, workdir, corpus, verbose, limit, show, dump=(), tsv=None):
    sources = {}
    for name in corpus:
        sources.update(getattr(corpora, name)())
    names = lc.write_sources(workdir, sources)
    news = lc.new_trees(probe, workdir, names)
    classes = collections.defaultdict(list)
    detail = {}
    rows = []
    for name, file in zip(sources, names):
        path = pathlib.Path(workdir) / file
        old_plain = lc.old_tree(lc.OLD, path)
        old_flags = lc.old_tree(lc.OLD, path, flags=True)
        new = lc.normal(news.get(file, "<<no output>>"))
        old = converted(old_plain)
        plain_new = new
        if not new.startswith("REFUSED") and "<<" not in new:
            try:
                new = "\n".join(unglued(new.split("\n")))
            except (IndexError, AttributeError):
                new = plain_new
        text = sources[name]
        cut = corpora.cut_glued_marks(text)
        if old == new:
            kind = "SAME"
        elif cut != text and converted(lc.old_tree(lc.OLD, write_cut(workdir, name, cut))) == new:
            # the author, 10 December: a Mix mark inside a word is cut out of it; the former P0 reads the source without the mark as the new parser reads the source
            kind = "documented: a Mix mark inside a word is cut out of it (the former tree of the source without the mark equals the new tree)"
        elif "{ASSIGN" in old_flags or re.search(r"\bASSIGN\b", old_flags):
            kind = "documented: := is an atom"
            try:
                derived = converted(assign_as_atoms(old_flags))
                if derived == new:
                    kind = "documented: := is an atom (the former tree with the short form after := written as atoms equals the new tree)"
            except Exception:
                pass
        elif re.search(r"P0 parse error (13|21|22) ", old_plain):
            kind = "documented: refusal of a decrease or a disabled block, accepted now"
        elif old.startswith("REFUSED 8 ") and not new.startswith("REFUSED 8 "):
            kind = "documented: a marker one level below the deepest open level (grammar 2.6.1), refused by the former P0 outside the root"
        elif "," in text:
            kind = "layer: comma"
        elif loose(old) == loose(new):
            kind = "representation: squares, composite heads"
        else:
            kind = "UNEXPLAINED"
        classes[kind].append(name)
        detail[name] = (text, old, new)
        rows.append((name, len(text.encode('utf-8')), len(old.encode('utf-8')), kind))
        if name in dump:
            (pathlib.Path(workdir) / f"{name}.old").write_text(old + "\n", encoding="utf-8", newline="\n")
            (pathlib.Path(workdir) / f"{name}.new").write_text(new + "\n", encoding="utf-8", newline="\n")
    for kind, names_ in sorted(classes.items()):
        print(f"{len(names_):5d}  {kind}: {', '.join(names_[:4])}{' ...' if len(names_) > 4 else ''}")
    print(f"{len(sources)} sources")
    if tsv:
        pathlib.Path(tsv).write_text("source\tbytes\ttree bytes\tclass\n" + "".join(f"{n}\t{b}\t{o}\t{k}\n" for n, b, o, k in rows), encoding="utf-8", newline="\n")
    wanted = show or ("UNEXPLAINED" if verbose else None)
    if wanted:
        for name in classes.get(wanted, [])[:limit]:
            text, old, new = detail[name]
            print(f"##### {name}")
            lc.show(name, text, (old, new))


def main():
    probe, workdir = sys.argv[1], sys.argv[2]
    corpus = []
    verbose, limit, show, dump, tsv = False, 10, None, [], None
    args = sys.argv[3:]
    while args:
        word = args.pop(0)
        if word == "-v":
            verbose = True
        elif word == "-n":
            limit = int(args.pop(0))
        elif word == "--show":
            show = args.pop(0)
        elif word == "--dump":
            dump.append(args.pop(0))
        elif word == "--tsv":
            tsv = args.pop(0)
        else:
            corpus.append(word)
    run(probe, workdir, corpus, verbose, limit, show, tuple(dump), tsv)


if __name__ == "__main__":
    main()
