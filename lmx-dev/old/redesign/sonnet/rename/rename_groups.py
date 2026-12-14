#!/usr/bin/env python3
"""Apply the accepted group-name table (Haiku v2, GROUP-NAMES.md rules 1-9) to the kernel draft and its tests.

The compiler's own resolver decides what every written path refers to, so a call, a pointer value, a type
and a `Name :: @group` typedef are renamed where they stand, and only when they really name a renamed group or
method. Nothing is guessed from text. A relative spelling stays relative unless the new first name would be
shadowed by a visible variable or by another member; then it is written with its module.

    rename_groups.py [--apply] [--root DIR] [--report FILE]

Without --apply nothing is written. The merge of identical groups (rule 3) moves the methods of the merged
groups into the target group and removes the merged header and DATA lines.
"""
import argparse
import csv
import json
import os
import re
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]          # lmx-dev/redesign/sonnet/rename/rename_groups.py
sys.setrecursionlimit(100000)


def setup_paths(boot: Path):
    sys.path.insert(0, str(boot))


DEFAULT_ROOT = REPO / "lmx-dev/kernel-draft"
DEFAULT_BOOT = REPO / "lmx-dev/bootstrap"
DEFAULT_TABLE = REPO / "lmx-dev/redesign/haiku/group-names-table-20261206-v2.tsv"


def tup(path: str) -> tuple:
    return tuple(path.split("\\"))


def load_sources(root: Path):
    files = sorted(list((root / "kernel").glob("*.lm2")) + list((root / "tests").glob("*.lm2")))
    common = Path(os.path.commonpath([p.parent for p in files]))
    return common, files


class Plan:
    """Old path -> new path for groups and methods, derived from the table plus the groups new since it was built."""

    def __init__(self, table: Path, scopes_by_path: dict, notes: list):
        self.rows = list(csv.DictReader(open(table, encoding="utf-8"), delimiter="\t"))
        self.group_new = {}
        self.merged_into = {}
        self.mname = {}
        self.notes = notes
        by_old = {r["old_path"]: r for r in self.rows}
        for r in self.rows:
            old = tup(r["old_path"])
            if r["merge_target"]:
                self.merged_into[old] = tup(r["merge_target"])
            else:
                self.group_new[old] = tup(r["proposed_path"])
        # groups new since the table: their names by the same rules (listed in the report)
        self.patch(scopes_by_path)
        self.distinct_from_parent_data(scopes_by_path, by_old)
        self.rebase_children()
        for source, target in self.merged_into.items():
            self.group_new[source] = self.group_new[target]
        self.build_method_names(scopes_by_path)

    def rebase_children(self):
        """A nested group keeps its own new name but sits under the new path of its parent, whatever patched the parent."""
        for old in sorted(self.group_new, key=len):
            if len(old) < 2 or old in self.merged_into:
                continue
            parent_old = old[:-1]
            parent_new = self.group_new.get(parent_old, parent_old)
            if parent_old in self.merged_into:
                parent_new = self.group_new.get(self.merged_into[parent_old], parent_new)
            new = self.group_new[old]
            if new[:-1] != parent_new:
                self.group_new[old] = parent_new + (new[-1],)

    @staticmethod
    def type_word(result: str) -> str:
        """The spelling of a result type inside a group name, as the author writes it (rule 4): @c:lmx -> ref_lmx, scalar:int -> int."""
        if not result:
            return ""
        pointer = 0
        while result.startswith("@"):
            pointer += 1
            result = result[1:]
        kind, _, name = result.partition(":")
        base = name if kind in ("scalar", "c", "signature") else name or kind
        return "_".join(["ref"] * pointer + [base])

    def distinct_from_parent_data(self, scopes, by_old):
        """A group name that equals a DATA name of its parent would declare the name twice: rule 4 adds the result type."""
        for old, new in list(self.group_new.items()):
            if old == new or old in self.merged_into:
                continue
            parent = scopes.get(old[:-1])
            if parent is None or new[-1] not in parent.fields:
                continue
            row = by_old.get("\\".join(old))
            word = self.type_word(row["result"]) if row else ""
            if not word:
                raise SystemExit(f"{old}: the new name {new[-1]!r} is a DATA name of its parent and the group has no result to tell them apart")
            fixed = new[:-1] + (f"{new[-1]}_to_{word}",)
            self.group_new[old] = fixed
            self.notes.append(("\\".join(old), "rule 4", f"the name {new[-1]!r} is a DATA name of the parent {'\\'.join(old[:-1])}: {fixed[-1]}"))

    def patch(self, scopes):
        """Groups whose inputs changed since the table, and groups added after it."""
        child = tup("Child\\reservation")
        if child in self.group_new and child in scopes:
            names = list(scopes[child].fields.keys())
            self.group_new[child] = child[:-1] + ("_".join(names),)
            self.notes.append(("Child\\reservation", "rule 2", "the input `registry` is gone: " + "_".join(names)))
        cycle = tup("Executor\\cycle")
        if cycle in self.group_new and cycle in scopes:
            names = list(scopes[cycle].fields.keys())
            self.group_new[cycle] = cycle[:-1] + ("_".join(names),)
            self.notes.append(("Executor\\cycle", "rule 2", "the input `ticks` was added: " + "_".join(names)))
        # test groups added to OwnershipCheck after the table: the same input, the same result, one group (C11, rule 3)
        target = tup("OwnershipCheck\\merge")
        if target in self.group_new:
            known = {p for p in self.group_new if p[:1] == ("OwnershipCheck",)} | set(self.merged_into)
            for path, scope in scopes.items():
                if len(path) == 2 and path[0] == "OwnershipCheck" and path not in known and not scope.is_method and \
                        list(scope.fields.keys()) == ["canonical"] and scope.children and all(
                            c.path not in self.group_new for c in scope.children.values()):
                    self.merged_into[path] = target
                    self.notes.append(("\\".join(path), "rule 3 (C11)", "same input `canonical` and result `int`: merged into OwnershipCheck\\canonical_to_int"))

    def groups_of_merge(self, target):
        return [target] + [s for s, t in self.merged_into.items() if t == target]

    def build_method_names(self, scopes):
        targets = {t for t in self.merged_into.values()}
        for target in sorted(targets):
            origins = self.groups_of_merge(target)
            owners = defaultdict(list)
            for origin in origins:
                scope = scopes.get(origin)
                if scope is None:
                    continue
                for name, child in scope.children.items():
                    if child.path not in self.group_new and child.path not in self.merged_into:
                        owners[name].append(origin)
            for name, group_list in owners.items():
                if len(group_list) > 1:
                    for origin in group_list:
                        self.mname[(origin, name)] = f"{name}_{origin[-1]}"

    def rename(self, path: tuple) -> tuple:
        if path in self.group_new:
            return self.group_new[path]
        if len(path) >= 2 and path[:-1] in self.group_new:
            return self.group_new[path[:-1]] + (self.mname.get((path[:-1], path[-1]), path[-1]),)
        return path


def block_ranges(lines):
    """No-op helper kept for symmetry with the merge pass."""
    return None


def find_resolving_ancestor(scope, first):
    anc = scope
    while anc is not None:
        cur = anc.fields.get(first) or anc.children.get(first) or anc.signatures.get(first)
        if cur is None and anc.name == first:
            cur = anc
        if cur is not None:
            return anc, cur
        anc = anc.parent
    return None, None


def run(args):
    setup_paths(args.boot)
    from compiler import analyze
    from numeric import NumericABI
    ABI = NumericABI.for_model("lp64")
    from model import Scope, Field, Signature, resolve, _top_index, CONTROL
    from syntax import BootstrapError

    root = args.root
    common, files = load_sources(root)
    texts = {p.relative_to(common).as_posix(): p.read_text(encoding="utf-8-sig") for p in files}
    sources = list(texts.items())

    programs = {}
    scopes_by_path = {}
    for target in ("linux", "win"):
        program = analyze(sources, abi=ABI, entry="DraftAcceptance\\run", target_os=target)
        programs[target] = program
        for scope in program.scopes:
            scopes_by_path.setdefault(scope.path, scope)

    notes = []
    plan = Plan(args.table, scopes_by_path, notes)

    edits = {}          # (source, line, col) -> (old, new)
    skipped = defaultdict(int)
    singles = []
    qualified = []      # spellings rewritten with their module because the short form would be shadowed
    relative_changed = 0

    def add_edit(source, line, col, old, new):
        key = (source, line, col)
        if key in edits:
            assert edits[key] == (old, new), (key, edits[key], (old, new))
        else:
            edits[key] = (old, new)

    for target, program in programs.items():
        def visit(statements, scope):
            for st in statements:
                own = program.by_node.get(id(st))
                if own is not None:
                    # the header of a merged group is removed by the merge pass; every other header takes its new name
                    if own.path not in plan.merged_into:
                        new_name = plan.rename(own.path)[-1]
                        if new_name != own.name:
                            token = st.tokens[0]
                            add_edit(token.source, token.line, token.column, own.name, new_name)
                    visit(st.children, own)
                    continue
                process(st, scope)
                if st.children:
                    visit(st.children, scope)

        local_cache = {}

        def last_line(statements):
            best = 0
            for stmt in statements:
                best = max(best, stmt.line, last_line(stmt.children))
            return best

        def local_decls(scope):
            """(name, line, column, block end) of every declaration in the statements of this scope, nested blocks included.

            A local hides a name only from its own declaration on and only inside its own block: a later local does not
            hide an already visible outer name (the resolver's rule), and the resolver itself sees the DATA of a scope only.
            """
            key = id(scope)
            if key in local_cache:
                return local_cache[key]
            decls = []

            def gather(statements):
                region_end = last_line(statements)
                for stmt in statements:
                    if id(stmt) in program.by_node:
                        continue
                    item = program.fields_by_node.get(id(stmt))
                    name = None
                    if item is not None:
                        name = item.name
                    else:
                        toks = stmt.tokens
                        colon = _top_index(toks, ":")
                        if colon is not None and colon >= 1 and toks[0].text not in CONTROL and colon + 1 < len(toks) \
                                and toks[colon + 1].kind == "name":
                            name = toks[colon + 1].text
                    if name is not None:
                        decls.append((name, stmt.line, stmt.column, region_end))
                    gather(stmt.children)

            gather(scope.statements)
            local_cache[key] = decls
            return decls

        def hidden_by_local(scope, name, token):
            for decl_name, line, column, end in local_decls(scope):
                if decl_name == name and (line, column) < (token.line, token.column) and token.line <= end:
                    return True
            return False

        def process(st, scope):
            tokens = st.tokens
            if scope is None or not tokens:
                return
            skip = set()
            if id(st) in program.fields_by_node:
                colon = _top_index(tokens, ":")
                if colon is not None and colon + 1 < len(tokens):
                    skip.add(colon + 1)
            sep = _top_index(tokens, "::")
            if sep is not None:
                skip.update(range(0, sep + 1))
            # c.offsetof(type; member): the member is the name of a C field, not a reference
            for at, token_ in enumerate(tokens):
                if token_.text == "c.offsetof" and at + 1 < len(tokens) and tokens[at + 1].text == "(":
                    depth, semicolon, close = 0, None, None
                    for scan in range(at + 1, len(tokens)):
                        text = tokens[scan].text
                        if text in ("(", "["):
                            depth += 1
                        elif text in (")", "]"):
                            depth -= 1
                            if depth == 0:
                                close = scan
                                break
                        elif text == ";" and depth == 1 and semicolon is None:
                            semicolon = scan
                    if semicolon is not None and close is not None:
                        skip.update(range(semicolon + 1, close))
            i = 0
            n = len(tokens)
            while i < n:
                tok = tokens[i]
                if tok.kind != "name" or i in skip:
                    i += 1
                    continue
                prev = tokens[i - 1] if i > 0 else None
                chain = [i]
                j = i
                while j + 2 < n and tokens[j + 1].text == "\\" and tokens[j + 2].kind == "name" and \
                        tokens[j + 1].line == tokens[j].line and tokens[j + 2].line == tokens[j].line:
                    chain.append(j + 2)
                    j += 2
                i = j + 1
                if prev is not None and prev.text in ("\\", ".") and prev.line == tok.line and prev.column + 1 == tok.column:
                    continue
                if any(c in skip for c in chain):
                    continue
                texts_ = [tokens[c].text for c in chain]
                if hidden_by_local(scope, texts_[0], tokens[chain[0]]):
                    skipped["local"] += 1
                    continue
                spelling = "\\".join(texts_)
                # CODE reads names by position (a local declared further down hides nothing); a group-level line (`::`, API, a
                # DATA head, a header) reads the complete DATA of its group, later siblings included: it is resolved as analyze does
                found = None
                for attempt in ([tokens[chain[0]]] if scope.is_method else []) + [None]:
                    try:
                        found = resolve(scope, spelling, program, token=attempt)
                        break
                    except (BootstrapError, KeyError, ValueError, AttributeError):
                        continue
                if found is None:
                    skipped["unresolved"] += 1
                    continue
                if isinstance(found, Scope):
                    path = found.path
                    new_path = plan.rename(path)
                elif isinstance(found, Field):
                    # a path to a DATA field written through its group: the group part is renamed, the field keeps its name
                    path = found.scope.path + (found.name,)
                    new_path = plan.rename(found.scope.path) + (found.name,)
                else:
                    skipped["not a scope"] += 1
                    continue
                k = len(texts_)
                if tuple(path[-k:]) != tuple(texts_):
                    skipped["alignment"] += 1
                    continue
                if new_path == path:
                    continue
                if len(new_path) != len(path):
                    raise SystemExit(f"depth change for {path} -> {new_path}")
                new_spelling = list(new_path[-k:])
                changed_first = new_spelling[0] != texts_[0]
                use_qualified = bool(changed_first and hidden_by_local(scope, new_spelling[0], tokens[chain[0]]))
                if changed_first and k < len(path) and not use_qualified:
                    anc, cur = find_resolving_ancestor(scope, texts_[0])
                    a = scope
                    while a is not None:
                        if new_spelling[0] in a.fields or new_spelling[0] in a.signatures:
                            use_qualified = True
                            break
                        sibling = a.children.get(new_spelling[0])
                        if sibling is not None and sibling.path != path[: len(path) - k + 1]:
                            use_qualified = True
                            break
                        if a is anc:
                            break
                        a = a.parent
                if use_qualified:
                    first_tok = tokens[chain[0]]
                    last_tok = tokens[chain[-1]]
                    old_text = spelling
                    new_text = "\\".join(new_path)
                    add_edit(first_tok.source, first_tok.line, first_tok.column, old_text, new_text)
                    qualified.append((first_tok.source, first_tok.line, old_text, new_text))
                else:
                    for c, new_seg in zip(chain, new_spelling):
                        if tokens[c].text != new_seg:
                            add_edit(tokens[c].source, tokens[c].line, tokens[c].column, tokens[c].text, new_seg)
                    if k == 1:
                        singles.append((tokens[chain[0]].source, tokens[chain[0]].line, tokens[chain[0]].column, spelling, new_spelling[0]))

        for source, statements in program.source_statements.items():
            visit(statements, None)

    run.singles = singles
    return programs, plan, edits, skipped, qualified, texts, notes


def apply_edits(texts, edits):
    by_file = defaultdict(list)
    for (source, line, col), (old, new) in edits.items():
        by_file[source].append((line, col, old, new))
    out = {}
    for source, text in texts.items():
        lines = text.split("\n")
        for line, col, old, new in sorted(by_file.get(source, []), reverse=True):
            current = lines[line - 1]
            assert current[col - 1: col - 1 + len(old)] == old, (source, line, col, old, current)
            lines[line - 1] = current[: col - 1] + new + current[col - 1 + len(old):]
        out[source] = "\n".join(lines)
    return out


def comment_start(lines, line_no):
    """First line of a statement including the comment lines directly above it (1-based)."""
    i = line_no - 1
    while i - 1 >= 0 and lines[i - 1].lstrip().startswith("#"):
        i -= 1
    return i + 1


def compute_extents(statements, parent_end, lines, out):
    count = len(statements)
    starts = [comment_start(lines, st.line) for st in statements]
    for index, st in enumerate(statements):
        following = starts[index + 1] if index + 1 < count else parent_end + 1
        end = following - 1
        while end > st.line and lines[end - 1].strip() == "":
            end -= 1
        out[id(st)] = (starts[index], end)
        compute_extents(st.children, end, lines, out)


def merge_pass(new_texts, plan, program):
    """Move the methods of every merged group into its target and delete the merged header and DATA lines (rule 3)."""
    targets = OrderedDict()
    for source, target in plan.merged_into.items():
        targets.setdefault(target, []).append(source)
    scopes = {}
    for scope in program.scopes:
        scopes.setdefault(scope.path, scope)
    plan_by_file = defaultdict(list)
    for target, sources in targets.items():
        plan_by_file[scopes[target].node.source].append((target, sources))
    row_by_old = {tup(r["old_path"]): r for r in plan.rows}
    out = dict(new_texts)
    report = []
    for source_file, merges in plan_by_file.items():
        lines = new_texts[source_file].split("\n")
        extents = {}
        compute_extents(program.source_statements[source_file], len(lines), lines, extents)
        delete = set()
        insert_after = defaultdict(list)
        for target, sources in merges:
            row = row_by_old.get(target)
            order = []
            if row is not None and row["merged_from"]:
                for name in [x.strip() for x in row["merged_from"].split(",")]:
                    order.append(target[:-1] + (name,))
            order += [s for s in sources if s not in order]
            order = [s for s in order if s in sources]
            target_node = scopes[target].node
            insertion = extents[id(target_node)][1]
            moved = []
            for source in order:
                node = scopes[source].node
                start, end = extents[id(node)]
                for child in node.children:
                    if id(child) in program.by_node:
                        a, b = extents[id(child)]
                        moved.extend(lines[a - 1:b])
                delete.update(range(start, end + 1))
            insert_after[insertion].extend(moved)
            report.append(("\\".join(target), ["\\".join(s) for s in order], len(moved)))
        assembled = []
        for number, text in enumerate(lines, start=1):
            if number not in delete:
                assembled.append(text)
            if number in insert_after:
                assembled.extend(insert_after[number])
        out[source_file] = "\n".join(assembled)
    return out, report


def validate(root, plan, old_scope_paths):
    from compiler import analyze
    from numeric import NumericABI
    ABI = NumericABI.for_model("lp64")
    common, files = load_sources(root)
    sources = [(p.relative_to(common).as_posix(), p.read_text(encoding="utf-8-sig")) for p in files]
    result = {}
    for target in ("linux", "win"):
        program = analyze(sources, abi=ABI, entry="DraftAcceptance\\run", target_os=target)
        result[target] = {s.path for s in program.scopes}
    expected = {plan.rename(p) for p in old_scope_paths if p not in plan.merged_into}
    now = result["linux"] | result["win"]
    return expected - now, now - expected


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--root", type=Path, default=DEFAULT_ROOT)
    ap.add_argument("--boot", type=Path, default=DEFAULT_BOOT)
    ap.add_argument("--table", type=Path, default=DEFAULT_TABLE)
    ap.add_argument("--report", type=Path)
    ap.add_argument("--audit", action="store_true")
    args = ap.parse_args()
    programs, plan, edits, skipped, qualified, texts, notes = run(args)
    print("edits:", len(edits), "| qualified spellings:", len(qualified), "| skipped:", dict(skipped))
    print("renamed groups:", sum(1 for k, v in plan.group_new.items() if k != v), "| merged sources:", len(plan.merged_into),
          "| method renames:", len(plan.mname))
    for note in notes:
        print("NOTE", note)
    if args.audit:
        seen = set()
        for source, line, col, old_, new_ in run.singles:
            if (source, line, col) in seen:
                continue
            seen.add((source, line, col))
            text = texts[source].split(chr(10))[line - 1].strip()
            print("SINGLE", source, line, old_, "->", new_, "|", text[:140])
    if args.report:
        args.report.write_text(json.dumps({
            "edits": [[s, l, c, o, n] for (s, l, c), (o, n) in sorted(edits.items())],
            "qualified": qualified, "notes": notes,
            "group_new": {"\\".join(k): "\\".join(v) for k, v in plan.group_new.items()},
            "merged_into": {"\\".join(k): "\\".join(v) for k, v in plan.merged_into.items()},
            "mname": {"\\".join(k[0]) + "::" + k[1]: v for k, v in plan.mname.items()},
        }, ensure_ascii=False, indent=1), encoding="utf-8")
    if not args.apply:
        return
    new_texts = apply_edits(texts, edits)
    merged_texts, merge_report = merge_pass(new_texts, plan, programs["linux"])
    for line in merge_report:
        print("MERGE", line[0], "<-", ", ".join(x.split("\\")[-1] for x in line[1]), "| lines moved:", line[2])
    common, files = load_sources(args.root)
    for path in files:
        key = path.relative_to(common).as_posix()
        if merged_texts[key] != texts[key]:
            path.write_bytes(merged_texts[key].encode("utf-8"))
    old_paths = set()
    for program in programs.values():
        old_paths.update(s.path for s in program.scopes)
    missing, extra = validate(args.root, plan, old_paths)
    print("validation: expected but absent:", len(missing), "| present but unexpected:", len(extra))
    for p in sorted(missing)[:20]:
        print("   absent  ", "\\".join(p))
    for p in sorted(extra)[:20]:
        print("   unexpected", "\\".join(p))


if __name__ == "__main__":
    main()
