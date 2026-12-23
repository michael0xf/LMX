#!/usr/bin/env python3
# walk_exits.py IN_C OUT_C (helper, 23 December 2026; a test tool for the report, not the translator).
#
# Makes a copy of the translator's generated C in which the EXITS of the walk's writers are counted, without any edit of the
# kernel's sources. A writer is a function of kernel/walk.lm2 whose parameters include a slot (`void **`) and the text it writes
# into (`LowerText *`) and the walk's state (Fable, 23 December: the writers are told by their own signature). At every exit:
#   taken = the writer returned 0 for the slot; a cell is taken when ANY writer returned 0 for it;
#   noted = a note or a refusal was set during the call (state->form changed).
# The method of a walk is `state->method` at an exit. When the walk is released, every method of that walk is checked by a plain
# walk of its cells: a CODE cell neither taken nor noted is printed as UNTAKEN with its method, its kind (field), its name and the
# writer that took its parent form. Passed over by rule: comments, Mix marks, disabled Structures (fields 2, 3, 7-11), and DATA
# declarations (14) and records (4); a nested method is its own count (a Frame that is a method).
# The writers keep their names and are called as before: each definition is renamed `<name>_raw`, and a wrapper of the same name
# counts the exit and calls the original.
import re
import sys

def parse_params(text):
    items = []
    for part in text.split(','):
        part = part.strip()
        if not part:
            continue
        m = re.search(r'(\w+)\s*$', part)
        if not m:
            return None
        items.append((part, m.group(1)))
    return items

def find_one(pattern, text):
    m = re.search(pattern, text)
    if not m:
        raise SystemExit('not found in the C: %s' % pattern)
    return m.group(0)

def main(src_path, out_path):
    text = open(src_path, encoding='utf-8', errors='replace').read()
    lines = text.split('\n')
    proto = re.compile(r'^static int (l_Walk_\w+)\((.*)\);$')
    defn = re.compile(r'^static int (l_Walk_\w+)\((.*)\)$')
    release_def = re.compile(r'^static int (l_Walk_state_to_int_release_[0-9a-f]+)\(WalkState \* state\)$')
    writers = {}
    skipped = []
    for line in lines:
        m = proto.match(line)
        if not m:
            continue
        name, params = m.group(1), m.group(2)
        items = parse_params(params)
        if items is None:
            continue
        has_slot = any(re.search(r'void\s*\*\*\s*\w+$', t) for t, _ in items)
        has_text = any(re.search(r'LowerText\s*\*\s*\w+$', t) for t, _ in items)
        has_state = any(re.search(r'WalkState\s*\*\s*state$', t) for t, _ in items)
        if has_slot and has_text:
            if not has_state:
                skipped.append(name)
                continue
            writers[name] = (items, params)
    release = None
    for line in lines:
        m = release_def.match(line)
        if m:
            release = m.group(1)
    if release is None:
        raise SystemExit('no release of WalkState found')
    slot_name = {}
    for name, (items, params) in writers.items():
        slot_name[name] = [n for t, n in items if re.search(r'void\s*\*\*', t)][0]
    names = {
        'lookup_slot': find_one(r'l_Names_arena_slot_lookup_[0-9a-f]+', text),
        'lookup_address': find_one(r'l_Names_arena_address_lookup_[0-9a-f]+', text),
        'place_field': find_one(r'l_Printer_arena_place_field_[0-9a-f]+', text),
        'is_method': find_one(r'l_UnitDeclarations_arena_slot_to_int_is_me[a-z_]*_[0-9a-f]+', text),
        # the Builder's reader of a declaration left as a Frame (`name :T value`): its head and its declared name
        'declared': find_one(r'l_Builder_arena_place_declared_to_ref_lmx_\w*_[0-9a-f]{16}(?=\(KernelArena \* arena, void \*\* place, KernelLmx \*\* declared\);)', text),
    }
    out = []
    renamed = set()
    for line in lines:
        m = defn.match(line)
        if m and (m.group(1) in writers or m.group(1) == release):
            name, params = m.group(1), m.group(2)
            out.append('static int %s_raw(%s);' % (name, params))
            out.append('static int %s_raw(%s)' % (name, params))
            renamed.add(name)
            continue
        out.append(line)
    missing = (set(writers) | {release}) - renamed
    if missing:
        raise SystemExit('definitions not found for: %s' % ', '.join(sorted(missing)[:5]))
    ids = {}
    order = ['-'] + sorted(writers)
    for i, name in enumerate(order):
        ids[name] = i
    tail = []
    tail.append('static const char * ct_writer_name[%d] = {\n' % len(order)
                + ''.join('    "%s",\n' % n for n in order) + '};\n')
    tail.append(RUNTIME % {
        'lookup_slot': names['lookup_slot'], 'lookup_address': names['lookup_address'],
        'place_field': names['place_field'], 'is_method': names['is_method'], 'declared': names['declared'],
    })
    for name in sorted(writers):
        items, params = writers[name]
        args = ', '.join(n for _, n in items)
        tail.append('static int %s(%s)\n{\n    int ct_rc;\n    char * ct_before = state->form;\n    ct_rc = %s_raw(%s);\n'
                    '    ct_exit(state, %s, ct_rc, %d, ct_before);\n    return ct_rc;\n}\n'
                    % (name, params, name, args, slot_name[name], ids[name]))
    tail.append('static int %s(WalkState * state)\n{\n    ct_check(state);\n    return %s_raw(state);\n}\n' % (release, release))
    open(out_path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n' + '\n'.join(tail))
    sys.stderr.write('writers counted: %d; skipped without state: %s; release: %s\n'
                     % (len(writers), ' '.join(skipped) or '-', release))

RUNTIME = r'''
/* ---- the count of the writers' exits (helper, 23 December 2026): a test tool, not the translator ---- */
#include <stdio.h>
#include <string.h>
#define CT_ROOM (1u << 22)
#define CT_MROOM (1u << 17)
typedef struct CtCell { void ** slot; int gen; int taken; int noted; int writer; WalkState * state; } CtCell;
typedef struct CtMethod { KernelLmx * method; int gen; WalkState * state; } CtMethod;
static CtCell ct_cells[CT_ROOM];
static CtMethod ct_methods[CT_MROOM];
static int ct_gen = 1;
static int ct_debug_left = 12;
static unsigned long ct_hash(const void * p)
{
    unsigned long x = (unsigned long) p;
    x ^= x >> 17;
    x *= 0x9E3779B97F4A7C15UL;
    return x;
}
static CtCell * ct_find(void ** slot, int make)
{
    unsigned long i = ct_hash(slot) & (CT_ROOM - 1u);
    unsigned long probes = 0;
    while (probes < CT_ROOM) {
        CtCell * c = &ct_cells[i];
        if (c->gen != ct_gen || c->slot == 0) {
            if (!make) return 0;
            c->slot = slot; c->gen = ct_gen; c->taken = 0; c->noted = 0; c->writer = 0; c->state = 0;
            return c;
        }
        if (c->slot == slot) return c;
        i = (i + 1u) & (CT_ROOM - 1u);
        probes++;
    }
    return 0;
}
static void ct_method_add(KernelLmx * m, WalkState * s)
{
    unsigned long i = ct_hash(m) & (CT_MROOM - 1u);
    unsigned long probes = 0;
    while (probes < CT_MROOM) {
        CtMethod * e = &ct_methods[i];
        if (e->gen != ct_gen || e->method == 0) { e->method = m; e->gen = ct_gen; e->state = s; return; }
        if (e->method == m && e->state == s) return;
        i = (i + 1u) & (CT_MROOM - 1u);
        probes++;
    }
}
static void ct_exit(WalkState * state, void ** slot, int rc, int id, char * before)
{
    CtCell * c = ct_find(slot, 1);
    if (c == 0) return;
    c->state = state;
    if (state->form != before) c->noted = 1;
    if (rc == 0) { c->taken = 1; if (c->writer == 0) c->writer = id; }
    if (state->method != 0) ct_method_add(state->method, state);
}
static void ct_name_text(KernelArena * arena, KernelLmx * name, char * text, size_t room)
{
    size_t n = 0;
    if (name == 0 || name->length == 0) { strcpy(text, "-"); return; }
    n = name->length < room - 1 ? name->length : room - 1;
    memcpy(text, name->storage, n);
    text[n] = 0;
    (void) arena;
}
static void ct_walk_cells(WalkState * state, char * method_text, KernelLmx * node, void ** parent, int depth, int * counts, int anc)
{
    KernelArena * arena = state->arena;
    void ** cells = (void **) node->storage;
    size_t i;
    for (i = 0; i < node->length; i++) {
        void ** slot = cells + i;
        int field = %(place_field)s(arena, slot);
        if (field == 2 || field == 3 || field == 7 || field == 8 || field == 9 || field == 10 || field == 11) { counts[0]++; continue; }
        if (field == 4 || field == 14) { counts[1]++; continue; }
        if (field == 13 && %(is_method)s(arena, slot) != 0) { counts[2]++; continue; }
        if (field == 13) {
            KernelLmx * declared_name = 0;
            KernelLmx * declared_head = %(declared)s(arena, slot, &declared_name);
            if (declared_head != 0 || declared_name != 0) { counts[1]++; continue; }
        }
        counts[3]++;
        {
            CtCell * c = ct_find(slot, 0);
            int here_taken = c != 0 && c->taken;
            int here_writer = c != 0 ? c->writer : 0;
            if (c == 0 || (!c->taken && !c->noted)) {
                char cell_text[64];
                KernelLmx * name = %(lookup_slot)s(arena, slot);
                ct_name_text(arena, name, cell_text, sizeof cell_text);
                printf("UNTAKEN method=%%s cell=%%s field=%%d depth=%%d ancestor_writer=%%s\n", method_text, cell_text, field, depth,
                    anc == 0 ? "method-body" : ct_writer_name[anc]);
                counts[4]++;
            } else if (c->taken) counts[5]++;
            else counts[6]++;
            if (field == 13) {
                KernelLmx * child = (KernelLmx *) *slot;
                if (child != 0) ct_walk_cells(state, method_text, child, slot, depth + 1, counts, here_taken ? here_writer : anc);
            }
        }
    }
}
static void ct_check(WalkState * state)
{
    size_t i;
    for (i = 0; i < CT_MROOM; i++) {
        CtMethod * e = &ct_methods[i];
        int counts[7] = {0, 0, 0, 0, 0, 0, 0};
        char method_text[200];
        char method_name[120];
        char group_name[80];
        KernelLmx * name;
        KernelLmx * group = 0;
        if (e->gen != ct_gen || e->method == 0 || e->state != state) continue;
        name = %(lookup_address)s(state->arena, (void *) e->method);
        ct_name_text(state->arena, name, method_name, sizeof method_name);
        group = e->method->parent;
        name = group != 0 ? %(lookup_address)s(state->arena, (void *) group) : 0;
        ct_name_text(state->arena, name, group_name, sizeof group_name);
        snprintf(method_text, sizeof method_text, "%%s\\%%s", group_name, method_name);
        ct_walk_cells(state, method_text, e->method, 0, 0, counts, 0);
        printf("METHOD method=%%s code=%%d passed=%%d data=%%d own=%%d code_taken=%%d code_noted=%%d untaken=%%d\n",
            method_text, counts[3], counts[0], counts[1], counts[2], counts[5], counts[6], counts[4]);
    }
    ct_gen++;
}
'''

if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('usage: walk_exits.py IN_C OUT_C')
    main(sys.argv[1], sys.argv[2])
