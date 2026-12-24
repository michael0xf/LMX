#!/usr/bin/env python3
# helper, 24 December 2026: the walk asks the word of a step twice. The caller of passed_over (walk.lm2 ~9768) has just asked the word of the
# same slot (above_word); passed_over asks it again (its `name`), and held and branched ask it again on every call. The group
# state_step_modified_to_int takes the word as its input `word` instead of the slot `step`; the callers pass the word they hold.
# Every anchor must match exactly once; the result is written to dev/k3-work/helper/ask-word/kernel-3/kernel/walk.lm2 (LF, as the blob).
import re
import sys

BASE = "C:/Nyasha_Planet/LMX/dev/k3-work/helper/run/ask-word/walk-base.lm2"
OUT = "C:/Nyasha_Planet/LMX/dev/k3-work/helper/ask-word/kernel-3/kernel/walk.lm2"

with open(BASE, encoding="utf-8", newline="") as f:
    text = f.read()


def once(old, new, label):
    global text
    n = text.count(old)
    if n != 1:
        sys.exit("anchor %s matches %d times" % (label, n))
    text = text.replace(old, new)


# 1. the group's inputs: `step` becomes `word`
once(
    "        state_step_modified_to_int:\n"
    "            state :@WalkState\n"
    "            holder :@KernelLmx\n"
    "            step :@@\n"
    "            return: int\n",
    "        state_step_modified_to_int:\n"
    "            state :@WalkState\n"
    "            holder :@KernelLmx\n"
    "            word :@KernelLmx\n"
    "            return: int\n",
    "group head",
)

# 2. passed_over: the word is the input, not asked again
once(
    "            passed_over:\n"
    "                arena :@KernelArena state\\arena\n"
    "                name :@KernelLmx Names\\arena_slot\\lookup(arena step)\n"
    "                if: name = 0\n"
    "                    return: 0\n",
    "            passed_over:\n"
    "                arena :@KernelArena state\\arena\n"
    "                if: word = 0\n"
    "                    return: 0\n",
    "passed_over head",
)
once(
    "                    if: label = name\n"
    "                        return: 0\n",
    "                    if: label = word\n"
    "                        return: 0\n",
    "passed_over label test",
)
once(
    "                        if: Walk\\state_step_modified_to_int\\held(state (cast: (@KernelLmx) (cells + at)@) step) != 0\n"
    "                            beneath := 1\n",
    "                        if: Walk\\state_step_modified_to_int\\held(state (cast: (@KernelLmx) (cells + at)@) word) != 0\n"
    "                            beneath := 1\n",
    "passed_over held call",
)
once(
    "                        if: Walk\\state_step_modified_to_int\\branched(state (cast: (@KernelLmx) (cells + at)@) step) != 0\n",
    "                        if: Walk\\state_step_modified_to_int\\branched(state (cast: (@KernelLmx) (cells + at)@) word) != 0\n",
    "passed_over branched call",
)

# 3. branched: no ask of the word
once(
    "            branched:\n"
    "                arena :@KernelArena state\\arena\n"
    "                name :@KernelLmx Names\\arena_slot\\lookup(arena step)\n"
    "                cells :@@ (cast: (@@) holder\\storage)\n"
    "                at :size_t 0U\n"
    "                while: at < length(holder)\n"
    "                    if: Names\\arena_slot\\lookup(arena cells + at) = name && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame\n",
    "            branched:\n"
    "                arena :@KernelArena state\\arena\n"
    "                cells :@@ (cast: (@@) holder\\storage)\n"
    "                at :size_t 0U\n"
    "                while: at < length(holder)\n"
    "                    if: Names\\arena_slot\\lookup(arena cells + at) = word && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame\n",
    "branched body",
)

# 4. held: no ask of the word; its recursive call passes the word
once(
    "            held:\n"
    "                arena :@KernelArena state\\arena\n"
    "                name :@KernelLmx Names\\arena_slot\\lookup(arena step)\n"
    "                cells :@@ (cast: (@@) holder\\storage)\n"
    "                at :size_t 0U\n"
    "                while: at < length(holder)\n"
    "                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)\n"
    "                    if: label = name\n"
    "                        return: 1\n"
    "                    if: label != 0 && Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame\n"
    "                        if: Walk\\state_step_modified_to_int\\held(state (cast: (@KernelLmx) (cells + at)@) step) != 0\n"
    "                            return: 1\n",
    "            held:\n"
    "                arena :@KernelArena state\\arena\n"
    "                cells :@@ (cast: (@@) holder\\storage)\n"
    "                at :size_t 0U\n"
    "                while: at < length(holder)\n"
    "                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)\n"
    "                    if: label = word\n"
    "                        return: 1\n"
    "                    if: label != 0 && Modifiers\\arena_name_to_int\\modifier(arena label) != 0 && Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame\n"
    "                        if: Walk\\state_step_modified_to_int\\held(state (cast: (@KernelLmx) (cells + at)@) word) != 0\n"
    "                            return: 1\n",
    "held body",
)

# 5. the callers: the word they hold (above_word is the word of `operands`, asked a few lines above; the other call asks the word of its step)
once(
    "                    if: Walk\\state_step_modified_to_int\\passed_over(state out\\container operands) != 0\n",
    "                    if: Walk\\state_step_modified_to_int\\passed_over(state out\\container above_word) != 0\n",
    "caller with a leading backslash",
)
once(
    "                    if: out\\container != 0 && Walk\\state_step_modified_to_int\\passed_over(state out\\container operands + at) != 0\n",
    "                    if: out\\container != 0 && Walk\\state_step_modified_to_int\\passed_over(state out\\container Names\\arena_slot\\lookup(arena operands + at)) != 0\n",
    "caller in the loop",
)

# the group no longer has a `step`: nothing in its methods names it
block = re.search(r"        state_step_modified_to_int:\n.*?\n        ---\n", text, re.S).group(0)
leftover = [l for l in block.splitlines() if re.search(r"\bstep\b", l) and "#" not in l.split("step")[0]]
if leftover:
    sys.exit("the group still names step: " + repr(leftover[:3]))

with open(OUT, "w", encoding="utf-8", newline="") as f:
    f.write(text)
print("written:", OUT, len(text), "bytes")
