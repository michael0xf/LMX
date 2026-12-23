#!/usr/bin/env python3
"""make_before1.py (helper, 22 December 2026): the reader `before` is answered from the list of the places (step 4, WALK-ONE-QUESTION).

`before(state container cell size)` of group state_container_cell_size_to_int enumerates the places of container in their order
(size[0] counts them; the want fields are written for the place at want_at; 1 where cell is met). The list (state_places_ensure)
holds the same places in the same order, so the enumeration becomes a scan of the entries (`answer`), the want fields are copied
from the entry with the restore group (its want_on is kept), and the walk writes nothing else. The callers stay as they are.

Product (no argument): `before` = `answer`. Nothing else of the old enumeration is kept.
Check build (`--check`): `before` runs the hook (state\\places_mode from LMX_PLACES_CHECK; state_places_check\\run asks the old
enumeration, now `before_old`, for every position once per container), then `state_places_before\\check` asks the old enumeration
`before_old` and `answer` for the same call with the same state; the answers, the sizes and the want fields are compared and each
difference is printed whole (state_places_answer, counted in places_answer_diffs); the list's state is left.

usage: make_before1.py WALK OUT_FOLDER [--check]
  WALK        the walk of the places chain (unmarked, kernel-3/kernel/walk.lm2 of the readers step, named0 included)
  OUT_FOLDER  writes OUT_FOLDER/kernel-3/kernel/walk.lm2 (the layout is the one of the chain: copy it beside)
"""
import os
import sys


def load(path):
    with open(path, 'rb') as f:
        return f.read().decode('utf-8').replace('\r\n', '\n')


def only(text, anchor, label):
    found = text.count(anchor)
    if found != 1:
        sys.exit('%s: expected one occurrence, found %d: %r' % (label, found, anchor[:70]))
    return text.index(anchor)


def replace_once(text, old, new, label):
    at = only(text, old, label)
    return text[:at] + new + text[at + len(old):]


# the method before of its group: from its head to the fence that ends the group (the fence is kept)
BEFORE_HEAD = '        before:\n'
GROUP_FENCE = '\n    ---\n'
RECURSION = 'Walk\\state_container_cell_size_to_int\\before(state block cell size)'
RUN_CALL = 'Walk\\state_container_cell_size_to_int\\before(state container 0 @total)'

# answer: the scan of the entries of the list of container, in their order; the places of the old enumeration, one each
ANSWER_METHOD = r'''        answer:
            places_list :@PlaceList Walk\state_places_ensure\ensure(state container)
            if: places_list = 0
                return: 0
            index :size_t 0U
            while: index < places_list\count
                place_entry :@PlaceEntry (places_list\entries + index)
                if: place_entry\cell = cell
                    return: 1
                if: state\want_on != 0 && size[0] = state\want_at
                    kept_on :int state\want_on
                    Walk\state_places_restore\restore(state places_list index)
                    state\want_on := kept_on
                size[0] := size[0] + 1U
                index := index + 1U
            return: 0
'''

# the product: before is answer
PRODUCT_METHODS = r'''        before:
            if: container = 0
                return: 0
            return: Walk\state_container_cell_size_to_int\answer(state container cell size)
''' + ANSWER_METHOD

# the check build: the hook of the environment and the per-container check, then the per-call comparison
CHECK_METHODS = r'''        before:
            if: container = 0
                return: 0
            if: state\places_mode = 0
                state\places_mode := 1
                if: Platform\name\environment("LMX_PLACES_CHECK") != 0
                    state\places_mode := 2
            if: state\places_mode = 2
                Walk\state_places_check\run(state container)
                return: Walk\state_places_before\check(state container cell size)
            return: Walk\state_container_cell_size_to_int\answer(state container cell size)
''' + ANSWER_METHOD

# the hook that make_places1 puts at the head of before in the check build (the environment, then the check of the container)
HOOK_OLD = (
    "            if: state\\places_mode = 0\n"
    "                state\\places_mode := 1\n"
    "                if: Platform\\name\\environment(\"LMX_PLACES_CHECK\") != 0\n"
    "                    state\\places_mode := 2\n"
    "            if: state\\places_mode = 2\n"
    "                Walk\\state_places_check\\run(state container)\n")

# the group that compares the old enumeration with the list, call by call (check build only)
CHECK_GROUP = r'''    state_places_before:
        state :@WalkState
        container :@KernelLmx
        cell :@@
        size :@size_t
        return: int
        # the check build of before, call by call (LMX_PLACES_CHECK): the old enumeration (before_old) and the list (answer) are asked
        # for the same call with the same state; the answer, the size they count and the want fields they write are compared, and a
        # difference is printed whole (state_places_answer). The walk goes on with the list's state
        check:
            saved_size :size_t size[0]
            saved_cell :@@ state\want_cell
            saved_holder :@KernelLmx state\want_holder
            saved_name :@KernelLmx state\want_name
            saved_required :int state\want_required
            saved_const :int state\want_const
            saved_context :int state\want_context
            saved_head :@KernelLmx state\want_head
            saved_levels :size_t state\want_levels
            old_return :int Walk\state_container_cell_size_to_int\before_old(state container cell size)
            old_size :size_t size[0]
            old_cell :@@ state\want_cell
            old_holder :@KernelLmx state\want_holder
            old_name :@KernelLmx state\want_name
            old_required :int state\want_required
            old_const :int state\want_const
            old_context :int state\want_context
            old_head :@KernelLmx state\want_head
            old_levels :size_t state\want_levels
            size[0] := saved_size
            state\want_cell := saved_cell
            state\want_holder := saved_holder
            state\want_name := saved_name
            state\want_required := saved_required
            state\want_const := saved_const
            state\want_context := saved_context
            state\want_head := saved_head
            state\want_levels := saved_levels
            new_return :int Walk\state_container_cell_size_to_int\answer(state container cell size)
            new_size :size_t size[0]
            new_cell :@@ state\want_cell
            new_holder :@KernelLmx state\want_holder
            new_name :@KernelLmx state\want_name
            new_required :int state\want_required
            new_const :int state\want_const
            new_context :int state\want_context
            new_head :@KernelLmx state\want_head
            new_levels :size_t state\want_levels
            if: old_return != new_return
                Walk\state_places_answer\note(state container saved_size "the return of before" 0 0 (cast: (size_t) old_return) (cast: (size_t) new_return))
            if: old_size != new_size
                Walk\state_places_answer\note(state container saved_size "the size counted by before" 0 0 old_size new_size)
            if: old_cell != new_cell
                Walk\state_places_answer\note(state container saved_size "the cell of the wanted place" 0 0 (cast: (size_t) (cast: (uintptr_t) old_cell)) (cast: (size_t) (cast: (uintptr_t) new_cell)))
            if: old_holder != new_holder
                Walk\state_places_answer\note(state container saved_size "the holder of the wanted place" old_holder new_holder 0 0)
            if: old_name != new_name
                Walk\state_places_answer\note(state container saved_size "the name of the wanted place" old_name new_name 0 0)
            if: old_head != new_head
                Walk\state_places_answer\note(state container saved_size "the head of the wanted place" old_head new_head 0 0)
            if: old_required != new_required
                Walk\state_places_answer\note(state container saved_size "the required flag of the wanted place" 0 0 (cast: (size_t) old_required) (cast: (size_t) new_required))
            if: old_const != new_const
                Walk\state_places_answer\note(state container saved_size "the const flag of the wanted place" 0 0 (cast: (size_t) old_const) (cast: (size_t) new_const))
            if: old_context != new_context
                Walk\state_places_answer\note(state container saved_size "the context flag of the wanted place" 0 0 (cast: (size_t) old_context) (cast: (size_t) new_context))
            if: old_levels != new_levels
                Walk\state_places_answer\note(state container saved_size "the levels of the wanted place" 0 0 old_levels new_levels)
            return: new_return
'''


def main():
    walk_path, out = sys.argv[1], sys.argv[2]
    check = '--check' in sys.argv[3:]
    text = load(walk_path)
    start = only(text, BEFORE_HEAD, 'the method before')
    end = text.index(GROUP_FENCE, start) + 1
    old_method = text[start:end]
    if old_method.count(RECURSION) != 1:
        sys.exit('before must recurse exactly once through the old enumeration')
    if '        answer:\n' in text:
        sys.exit('answer already exists: the walk is a product of this step')
    if check:
        # the old enumeration as it was: without the hook of the check build that makes_places put at its head
        before_old = replace_once(old_method, HOOK_OLD, '', 'the hook of the check build in the old enumeration')
        before_old = before_old.replace(BEFORE_HEAD, '        before_old:\n', 1)
        before_old = before_old.replace(RECURSION, RECURSION.replace('\\before(', '\\before_old('), 1)
        methods = CHECK_METHODS + before_old
        text = text[:start] + methods + text[end:]
        text = replace_once(text, RUN_CALL,
                            RUN_CALL.replace('\\before(', '\\before_old('), 'the check asks the old enumeration')
        group_at = only(text, '    state_places_answer:\n', 'the answer group of the check build')
        text = text[:group_at] + CHECK_GROUP + text[group_at:]
    else:
        text = text[:start] + PRODUCT_METHODS + text[end:]
    target = os.path.join(out, 'kernel-3', 'kernel')
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, 'walk.lm2'), 'wb') as f:
        f.write(text.encode('utf-8'))
    print('written: %s (%s, walk %d lines)' % (target, 'check' if check else 'product', text.count('\n')))


if __name__ == '__main__':
    main()
