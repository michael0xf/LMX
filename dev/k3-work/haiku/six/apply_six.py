# apply_six.py (haiku, 24 December 2026): fable_pc's five edits of the kernel's sources for «a reference to a method holds the Structure's
# address» (the design note, COMPILED-CODE-AND-THE-GRAPH-20261224.md, section «The kernel's entry places»), on the base f15eab394.
# Reads the base files with git show, writes the edited files under dev/k3-work/haiku/lmx-dev/kernel-3/ of the shared checkout (my folder only),
# and asserts the number of replacements in each file. Code lines only: a line whose first character is # is a comment and is left alone.
# The sixth edit (ThreadMail_ReceiveAdmit) is not made here: its places are listed in SIXTH-PLACES.txt.
import re, subprocess, sys, os
from pathlib import Path

BASE = "f15eab394"
REPO = Path("C:/Nyasha_Planet/LMX")
OUT = REPO / "dev/k3-work/haiku/lmx-dev/kernel-3"

def git_show(path):
    data = subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:{path}"], check=True, capture_output=True).stdout
    return data.decode("utf-8")

def code_sub(text, pattern, repl, expect, label):
    out, count = [], 0
    for line in text.split("\n"):
        if line.lstrip().startswith("#"):
            out.append(line)
            continue
        new, n = re.subn(pattern, repl, line)
        count += n
        out.append(new)
    if count != expect:
        sys.exit(f"{label}: {pattern!r} replaced {count}, expected {expect}")
    return "\n".join(out)

def exact(text, old, new, expect, label):
    count = text.count(old)
    if count != expect:
        sys.exit(f"{label}: {old[:60]!r} found {count}, expected {expect}")
    return text.replace(old, new)

LAYOUT_BLOCK = (
    "        # the function TYPEs a method reference is given to (the share of fable_pc's design, 24 December): a place of one of these\n"
    "        # TYPES holds machine code, and a method is given to it by its row; these were the aliases Calls\\Body, Calls\\Host,\n"
    "        # Thread\\Enter and Exchange\\Turned\n"
    "        Calls_Body :: @(Calls\\body_data)\n"
    "        Calls_Host :: @(Calls\\host_data)\n"
    "        Thread_Enter :: @(Thread\\payload)\n"
    "        Exchange_Turned :: @(Exchange\\item_end)\n"
)

EDITS = {
    "lmx-dev/kernel-3/kernel/calls.lm2": [
        ("exact", "        Body :: @(Calls\\body_data)\n", "", 1),
        ("exact", "        Host :: @(Calls\\host_data)\n", "", 1),
        ("code", r":@Body\b", ":@Calls_Body", 2),
        ("code", r"\(@Body\)", "(@Calls_Body)", 1),
        ("code", r":@Host\b", ":@Calls_Host", 1),
    ],
    "lmx-dev/kernel-3/kernel/thread.lm2": [
        ("exact", "        Enter :: @(Thread\\payload)\n", "", 1),
        ("exact", "arena\\exchange := (cast: (@) @(Exchange\\item_end\\turned))", "arena\\exchange := @(Exchange\\item_end\\turned)", 1),
        ("exact", "(cast: (@Calls\\Body) body)", "(cast: (@Calls_Body) body)", 1),
        ("exact", "target :@Enter @(payload\\run)", "target :@Thread_Enter @(payload\\run)", 1),
        ("code", r"@Calls\\Host\b", "@Calls_Host", 5),
    ],
    "lmx-dev/kernel-3/kernel/exchange.lm2": [
        ("exact", "        Turned :: @(Exchange\\item_end)\n", "", 1),
        ("exact", "arena\\exchange := (cast: (@) @(Exchange\\item_end\\turned))", "arena\\exchange := @(Exchange\\item_end\\turned)", 1),
    ],
    "lmx-dev/kernel-3/kernel/executor.lm2": [
        ("code", r"@Calls\\Host\b", "@Calls_Host", 2),
    ],
    "lmx-dev/kernel-3/kernel/settle.lm2": [
        ("code", r"@Exchange\\Turned\b", "@Exchange_Turned", 2),
    ],
    "lmx-dev/kernel-3/kernel/stub.lm2": [
        ("code", r"@Exchange\\Turned\b", "@Exchange_Turned", 4),
    ],
    "lmx-dev/kernel-3/kernel/layout.lm2": [
        ("exact", "        Callback_Entry :: @(Callback\\arguments)\n", "        Callback_Entry :: @(Callback\\arguments)\n" + LAYOUT_BLOCK, 1),
        ("exact", "            exchange :@\n", "            exchange :@Exchange_Turned\n", 1),
    ],
    "lmx-dev/kernel-3/tests/exchange_loop.lm2": [("code", r":@Calls\\Body\b", ":@Calls_Body", 3)],
    "lmx-dev/kernel-3/tests/executor_mail.lm2": [("code", r":@Calls\\Body\b", ":@Calls_Body", 1)],
    "lmx-dev/kernel-3/tests/running.lm2": [("code", r":@Calls\\Body\b", ":@Calls_Body", 1)],
    "lmx-dev/kernel-3/tests/turn_lent.lm2": [("code", r":@Calls\\Body\b", ":@Calls_Body", 3)],
    "lmx-dev/kernel-3/tests/turn_lent_ground.lm2": [("code", r":@Calls\\Body\b", ":@Calls_Body", 3)],
    "lmx-dev/kernel-3/tests/turn_lent_root.lm2": [("code", r":@Calls\\Body\b", ":@Calls_Body", 2)],
}

def main():
    for rel, edits in EDITS.items():
        text = git_show(f"{rel}")
        if "\r\n" in text:
            sys.exit(f"{rel}: CRLF line endings; the script expects LF")
        label = os.path.basename(rel)
        for kind, a, b, n in edits:
            if kind == "exact":
                text = exact(text, a, b, n, label)
            else:
                text = code_sub(text, a, b, n, label)
        dest = OUT / rel.split("lmx-dev/kernel-3/", 1)[1]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding="utf-8", newline="\n")
        print(f"wrote {dest.relative_to(REPO)} ({len(edits)} edit groups)")

if __name__ == "__main__":
    main()
