"""Scan lmx-dev/kernel-3/kernel/*.lm2 for memory taken outside an arena, lock pairs, and memory kept beyond a method.

Unit = the innermost header (a group `name:`) and its own lines (lines whose nearest enclosing header is it).
Kind 1: a unit with a take line and a later give-back line in the same unit.
Kind 2: a unit with a lock take (`enter`, `acquire`, `lock`) and a later release (`leave`, `release`, `unlock`) in the same unit.
Kind 3: a unit with a take and no give-back in the same unit (memory kept beyond its end), and where it goes (the line).
Between: a call (`name(` or `name\\name(`) or a loop word (`while:`, `each:`, `for:`, `until:`) on an own line strictly between the two.
Read only; writes three TSV files and prints counts.
"""
import os
import re

KERNEL = r"C:\Nyasha_Planet\LMX\lmx-dev\kernel-3\kernel"
OUT = r"C:\Nyasha_Planet\LMX\dev\k3-work\finder"

HEADER = re.compile(r"^(\s*)([A-Za-z_][A-Za-z0-9_]*)\s*:(?!:|=)(.*)$")
TAKE = re.compile(r"Memory\\count_size\\allocate|Memory\\bytes\\allocate|to_ref_text\\new\(\)|path_out_count\\read|c\.malloc|c\.calloc|c\.realloc")
GIVE = re.compile(r"Memory\\address\\free|text_to_int\\release|\\release\(|document\\close|\\close\(|c\.free|\bfree\(")
ENTER = re.compile(r"\\enter\(|\bacquire\(|\block\(|pthread_mutex_lock")
LEAVE = re.compile(r"\\leave\(|\brelease_lock\(|\bunlock\(|pthread_mutex_unlock")
CALL = re.compile(r"[A-Za-z_][A-Za-z0-9_]*(\\[A-Za-z_][A-Za-z0-9_]*)*\(")
LOOP = re.compile(r"^\s*(while|each|for|until)\s*:")


def strip(line):
    if line.lstrip().startswith("#"):
        return ""
    out = []
    q = False
    for i, c in enumerate(line):
        if c == '"' and (i == 0 or line[i - 1] != "\\"):
            q = not q
        if c == "#" and not q:
            break
        out.append(c)
    return "".join(out).rstrip()


recs = []  # (file, line_no, text, unit_id)
unit_info = {}  # unit_id -> (file, header name, header line)
for name in sorted(os.listdir(KERNEL)):
    if not name.endswith(".lm2"):
        continue
    with open(os.path.join(KERNEL, name), encoding="utf-8", errors="replace") as fh:
        raw = fh.read().split("\n")
    stack = []  # (indent, unit_id)
    uid_counter = 0
    for ln, rl in enumerate(raw, 1):
        t = strip(rl)
        if not t.strip():
            continue
        ind = len(t) - len(t.lstrip(" "))
        while stack and stack[-1][0] >= ind:
            stack.pop()
        m = HEADER.match(t)
        if m:
            # this header is a unit of its own; its own lines are the lines below it until a shallower line
            uid_counter += 1
            uid = f"{name}:{uid_counter}"
            unit_info[uid] = (name, m.group(2), ln)
            stack.append((ind, uid))
            # the header line itself may hold code (`return: take()`)
            owner = stack[-2][1] if len(stack) > 1 else None
            rest = m.group(3)
            if rest.strip():
                recs.append((name, ln, t.strip(), uid))
            continue
        if stack:
            recs.append((name, ln, t.strip(), stack[-1][1]))

# group records by unit preserving order
by_unit = {}
for rec in recs:
    by_unit.setdefault(rec[3], []).append(rec)

kind1, kind2, kind3 = [], [], []
for uid, rows in by_unit.items():
    fname, hname, hline = unit_info[uid]
    takes = [i for i, r in enumerate(rows) if TAKE.search(r[2])]
    gives = [i for i, r in enumerate(rows) if GIVE.search(r[2])]
    for ti in takes:
        later = [g for g in gives if g > ti]
        if later:
            gi = later[0]
            between = rows[ti + 1:gi]
            call = next((r for r in between if CALL.search(r[2])), None)
            loop = next((r for r in between if LOOP.search(r[2])), None)
            kind1.append((fname, hname, rows[ti][1], rows[ti][2][:160], rows[gi][1], rows[gi][2][:160],
                          "yes" if (call or loop) else "no",
                          (CALL.search(call[2]).group(0) if call else "") or ("loop" if loop else "")))
        else:
            kind3.append((fname, hname, rows[ti][1], rows[ti][2][:160], "", "", "", ""))
    enters = [i for i, r in enumerate(rows) if ENTER.search(r[2])]
    leaves = [i for i, r in enumerate(rows) if LEAVE.search(r[2])]
    for ei in enters:
        later = [l for l in leaves if l > ei]
        if later:
            li = later[0]
            between = rows[ei + 1:li]
            call = next((r for r in between if CALL.search(r[2])), None)
            loop = next((r for r in between if LOOP.search(r[2])), None)
            kind2.append((fname, hname, rows[ei][1], rows[ei][2][:160], rows[li][1], rows[li][2][:160],
                          "yes" if (call or loop) else "no",
                          (CALL.search(call[2]).group(0) if call else "") or ("loop" if loop else "")))

def write(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\t".join(header) + "\n")
        for r in rows:
            fh.write("\t".join(str(x).replace("\t", " ") for x in r) + "\n")

write(os.path.join(OUT, "OUTSIDE-ARENA-KIND1.tsv"),
      ["file", "method", "take_line", "take", "give_line", "give", "call_or_loop_between", "what"], kind1)
write(os.path.join(OUT, "OUTSIDE-ARENA-LOCK-PAIRS.tsv"),
      ["file", "method", "enter_line", "enter", "leave_line", "leave", "call_or_loop_between", "what"], kind2)
write(os.path.join(OUT, "OUTSIDE-ARENA-KIND3.tsv"),
      ["file", "method", "take_line", "take", "", "", "", ""], kind3)

both = sum(1 for r in kind1 if r[6] == "yes")
lock_both = sum(1 for r in kind2 if r[6] == "yes")
print("kind1 methods-with-take-and-give pairs:", len(kind1), "with call or loop between:", both)
print("kind2 lock pairs:", len(kind2), "with call or loop between:", lock_both)
print("kind3 takes without give-back in the same method:", len(kind3))
