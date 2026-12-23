#!/usr/bin/env python3
# walk_exits2.py IN_C OUT_C (helper, 23 December 2026; a test tool for the rule-3 report, not the translator).
#
# A copy of the translator's generated C in which the exits of the WRITERS are counted; no source of the kernel is edited.
# A writer is a function of the walk (kernel/walk.lm2: any function with the walk's state) or of the unit modules (unit.lm2,
# unit_declarations.lm2) whose parameters hand it the text it writes into (LowerText *) and a cell in one of two spellings:
#   - SLOT: `void ** name`  (the cell itself; the key is the slot's address);
#   - NODE: `KernelLmx * name` (the cell as a node; the key is the node's address; `lm0_graph` and `state` are not cells).
# Both keys go into ONE table, keyed by address. A cell c (slot s, content x = *s) is TAKEN when the table holds s with a
# return 0 of a writer, or, for a cell whose content is a node or a name (every field the walk counts), when it holds x with a
# return 0. A cell is NOTED when a note or a refusal was set during a call that handed the cell (walk writers only).
# The writer named for a taken cell is the LAST writer that returned 0 for it (typed, a check, takes a form first; the writer that
# writes the form's text takes it after). The method of a walk is `state->method` at an exit; when the walk is released, each recorded method's cells are walked and
# every CODE cell neither taken nor noted is printed as UNTAKEN with its method, its field, its name, its depth and the writer of
# its nearest taken ancestor. Passed over by rule: comments, Mix marks, disabled Structures (fields 2, 3, 7-11), DATA (4, 14), records.
#
# A writer keeps its name and is called as before: each definition is renamed `<name>_raw`; a wrapper of the same name counts the
# exit and calls the original. Writers with two or more NODE parameters are listed on stderr (their wrappers mark every node).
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

SLOT = re.compile(r'void\s*\*\*\s*(\w+)$')
NODE = re.compile(r'KernelLmx\s*\*\s*(\w+)$')
TEXT = re.compile(r'LowerText\s*\*\s*(\w+)$')
STATE = re.compile(r'WalkState\s*\*\s*state$')

def classify(items):
    """Return (kind, slot_names, node_names, has_state) or None when the function is not a writer."""
    has_text = any(TEXT.search(t) for t, _ in items)
    if not has_text:
        return None
    slots = [n for t, n in items if SLOT.search(t)]
    nodes = [n for t, n in items if NODE.search(t) and n not in ('lm0_graph', 'state')]
    has_state = any(STATE.search(t) for t, _ in items)
    if not slots and not nodes:
        return None
    return (slots, nodes, has_state)

def main(src_path, out_path):
    text = open(src_path, encoding='utf-8', errors='replace').read()
    lines = text.split('\n')
    proto = re.compile(r'^static int (l_(?:Walk|Unit\w*)_\w+)\((.*)\);$')
    defn = re.compile(r'^static int (l_(?:Walk|Unit\w*)_\w+)\((.*)\)$')
    release_def = re.compile(r'^static int (l_Walk_state_to_int_release_[0-9a-f]+)\(WalkState \* state\)$')
    writers = {}
    for line in lines:
        m = proto.match(line)
        if not m:
            continue
        name, params = m.group(1), m.group(2)
        items = parse_params(params)
        if items is None:
            continue
        c = classify(items)
        if c is None:
            continue
        writers[name] = (items, c)
    release = None
    for line in lines:
        m = release_def.match(line)
        if m:
            release = m.group(1)
    if release is None:
        raise SystemExit('no release of WalkState found')
    names = {
        'lookup_slot': find_one(r'l_Names_arena_slot_lookup_[0-9a-f]+', text),
        'lookup_address': find_one(r'l_Names_arena_address_lookup_[0-9a-f]+', text),
        'place_field': find_one(r'l_Printer_arena_place_field_[0-9a-f]+', text),
        'is_method': find_one(r'l_UnitDeclarations_arena_slot_to_int_is_me[a-z_]*_[0-9a-f]+', text),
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
    order = ['-'] + sorted(writers)
    ids = {name: i for i, name in enumerate(order)}
    tail = []
    tail.append('static const char * ct_writer_name[%d] = {\n' % len(order)
                + ''.join('    "%s",\n' % n for n in order) + '};\n')
    tail.append(RUNTIME % {
        'lookup_slot': names['lookup_slot'], 'lookup_address': names['lookup_address'],
        'place_field': names['place_field'], 'is_method': names['is_method'], 'declared': names['declared'],
    })
    n_slot = n_node = n_unit = 0
    multi = []
    for name in sorted(writers):
        items, (slots, nodes, has_state) = writers[name]
        params = ', '.join(p for p, _ in items)
        args = ', '.join(n for _, n in items)
        if not has_state:
            n_unit += 1
        if slots:
            n_slot += 1
        elif nodes:
            n_node += 1
        if len(nodes) >= 2 and not slots:
            multi.append(name)
        st = 'state' if has_state else '0'
        before = 'char * ct_before = state->form;' if has_state else 'char * ct_before = 0;'
        before_arg = 'ct_before' if has_state else '0'
        marks = []
        if slots:
            marks.append('ct_exit_key(%s, (void **) %s, ct_rc, %d, %s, %d);' % (st, slots[0], ids[name], before_arg, 0))
        else:
            for n in nodes:
                marks.append('ct_exit_key(%s, (void **) %s, ct_rc, %d, %s, %d);' % (st, n, ids[name], before_arg, 1))
        body = ('static int %s(%s)\n{\n    int ct_rc;\n    %s\n    ct_rc = %s_raw(%s);\n    %s\n    return ct_rc;\n}\n'
                % (name, params, before, name, args, '\n    '.join(marks)))
        tail.append(body)
    tail.append('static int %s(WalkState * state)\n{\n    ct_check(state);\n    return %s_raw(state);\n}\n' % (release, release))
    open(out_path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n' + '\n'.join(tail))
    sys.stderr.write('writers counted: %d (slot-keyed %d, node-keyed only %d, without state %d); release: %s\n'
                     % (len(writers), n_slot, n_node, n_unit, release))
    sys.stderr.write('writers with two or more node parameters (every node marked): %s\n' % (' '.join(multi) or '-'))

RUNTIME = r'''
/* ---- the count of the writers' exits, slot and node keys in one table (helper, 23 December 2026): a test tool, not the translator ---- */
#include <stdio.h>
#include <string.h>
#define CT_ROOM (1u << 22)
#define CT_MROOM (1u << 17)
typedef struct CtCell { void ** key; int gen; int taken; int noted; int writer; int by_node; WalkState * state; int trail[8]; int ntrail; } CtCell;
typedef struct CtMethod { KernelLmx * method; int gen; WalkState * state; } CtMethod;
static CtCell ct_cells[CT_ROOM];
static CtMethod ct_methods[CT_MROOM];
static int ct_gen = 1;
static unsigned long ct_hash(const void * p)
{
    unsigned long x = (unsigned long) p;
    x ^= x >> 17;
    x *= 0x9E3779B97F4A7C15UL;
    return x;
}
static CtCell * ct_find(void ** key, int make)
{
    unsigned long i = ct_hash(key) & (CT_ROOM - 1u);
    unsigned long probes = 0;
    if (key == 0) return 0;
    while (probes < CT_ROOM) {
        CtCell * c = &ct_cells[i];
        if (c->gen != ct_gen || c->key == 0) {
            if (!make) return 0;
            c->key = key; c->gen = ct_gen; c->taken = 0; c->noted = 0; c->writer = 0; c->by_node = 0; c->state = 0; c->ntrail = 0;
            return c;
        }
        if (c->key == key) return c;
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
static void ct_exit_key(WalkState * state, void ** key, int rc, int id, char * before, int by_node)
{
    CtCell * c = ct_find(key, 1);
    if (c == 0) return;
    if (state != 0) {
        c->state = state;
        if (state->form != before) c->noted = 1;
        if (state->method != 0) ct_method_add(state->method, state);
    }
    if (rc == 0) {
        int j, seen = 0;
        c->taken = 1; c->writer = id; if (by_node) c->by_node = 1;
        for (j = 0; j < c->ntrail; j++) if (c->trail[j] == id) seen = 1;
        if (!seen && c->ntrail < 8) c->trail[c->ntrail++] = id;
    }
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
static void ct_trail_text(CtCell * c, char * text, size_t room)
{
    size_t n = 0;
    int j;
    text[0] = 0;
    if (c == 0) { strcpy(text, "method-body"); return; }
    for (j = 0; j < c->ntrail; j++) {
        size_t len = strlen(ct_writer_name[c->trail[j]]);
        if (n + len + 2 >= room) break;
        if (j > 0) text[n++] = '>';
        memcpy(text + n, ct_writer_name[c->trail[j]], len);
        n += len;
        text[n] = 0;
    }
    if (n == 0) strcpy(text, "-");
}
static void ct_walk_cells(WalkState * state, char * method_text, KernelLmx * node, void ** parent, int depth, int * counts, CtCell * anc)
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
            CtCell * cs = ct_find(slot, 0);
            void * content = *slot;
            CtCell * cn = content != 0 ? ct_find((void **) content, 0) : 0;
            int here_taken = 0, here_noted = 0;
            CtCell * here = 0;
            if (cs != 0 && cs->taken) { here_taken = 1; here = cs; }
            if (cs != 0 && cs->noted) here_noted = 1;
            if (cn != 0 && cn->taken) {
                if (!here_taken) { here_taken = 1; here = cn; }
                counts[7]++;
            }
            if (cn != 0 && cn->noted) here_noted = 1;
            if (!here_taken && !here_noted) {
                char cell_text[64];
                KernelLmx * name = %(lookup_slot)s(arena, slot);
                if (field == 1 && *slot != 0) name = (KernelLmx *) *slot;
                ct_name_text(arena, name, cell_text, sizeof cell_text);
                char trail_text[600];
                ct_trail_text(anc, trail_text, sizeof trail_text);
                printf("UNTAKEN method=%%s cell=%%s field=%%d depth=%%d ancestor_writer=%%s\n", method_text, cell_text, field, depth, trail_text);
                counts[4]++;
            } else if (here_taken) counts[5]++;
            else counts[6]++;
            if (field == 13) {
                KernelLmx * child = (KernelLmx *) *slot;
                if (child != 0) ct_walk_cells(state, method_text, child, slot, depth + 1, counts, here_taken ? here : anc);
            }
        }
    }
}
static void ct_check(WalkState * state)
{
    size_t i;
    for (i = 0; i < CT_MROOM; i++) {
        CtMethod * e = &ct_methods[i];
        int counts[8] = {0, 0, 0, 0, 0, 0, 0, 0};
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
        printf("METHOD method=%%s code=%%d passed=%%d data=%%d own=%%d code_taken=%%d code_noted=%%d untaken=%%d taken_by_node=%%d\n",
            method_text, counts[3], counts[0], counts[1], counts[2], counts[5], counts[6], counts[4], counts[7]);
    }
    ct_gen++;
}
'''

if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('usage: walk_exits2.py IN_C OUT_C')
    main(sys.argv[1], sys.argv[2])
