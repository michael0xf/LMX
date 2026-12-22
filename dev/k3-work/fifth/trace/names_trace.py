"""Instrument a copy of a kernel C for the printer fault: log every bind of the name `@` with the line of its caller, and where the printer check finds two graphs
different, print the rows of the names relation for the addresses of the first field of each graph, of its name and of the name's parts (usage: names_trace.py IN OUT)."""
import io
import re
import sys

src = io.open(sys.argv[1], encoding='utf-8', newline='').read()
bind = re.search(r'l_Names_arena_address_record_bind_[0-9a-f]+', src).group(0)
lookup = re.search(r'l_Names_arena_address_lookup_[0-9a-f]+', src).group(0)

proto = 'static int %s(KernelArena * arena, void * address, KernelLmx * record);\n' % bind
assert proto in src
src = src.replace(proto, proto + 'static int fifth_site;\nstatic void * fifth_address[400000];\nstatic int fifth_line[400000];\nstatic size_t fifth_count;\n#define %s(a, b, c) (fifth_site = __LINE__, (%s)(a, b, c))\n' % (bind, bind))

head = 'static int %s(KernelArena * arena, void * address, KernelLmx * record)\n{' % bind
assert head in src
src = src.replace(head, '''static int (%s)(KernelArena * arena, void * address, KernelLmx * record)
{
    if (record != 0 && record->length == 1 && record->storage != 0 && ((char *)record->storage)[0] == '@' && fifth_count < 400000) {
        fifth_address[fifth_count] = address;
        fifth_line[fifth_count] = fifth_site;
        fifth_count++;
    }''' % bind)

report = '''static void fifth_rows(KernelArena * arena, const char * what, void * address)
{
    KernelRootFields * roots = (KernelRootFields *)arena->root->storage;
    KernelLmx * row = (KernelLmx *)*(void **)roots->names;
    size_t age = 0, i;
    int shown = 0;
    fprintf(stderr, "%%s %%p\\n", what, address);
    while (row != 0) {
        KernelAssociationFields * f = (KernelAssociationFields *)row->storage;
        if (*(void **)f->key == address && shown < 6) {
            KernelLmx * v = (KernelLmx *)f->value;
            fprintf(stderr, "  row %%zu from the newest: value %%p len %%zu first byte %%c\\n", age, (void *)v, v ? v->length : 0, v && v->storage && v->length ? *(char *)v->storage : '?');
            shown++;
        }
        row = (KernelLmx *)*(void **)f->next;
        age++;
    }
    fprintf(stderr, "  rows walked %%zu; lookup says %%p\\n", age, (void *)%s(arena, address));
    for (i = 0; i < fifth_count; i++) {
        if (fifth_address[i] == address) fprintf(stderr, "  @ bound here by line %%d (bind %%zu of %%zu)\\n", fifth_line[i], i, fifth_count);
    }
}
static void fifth_report(KernelArena * arena, KernelLmx * graph, const char * what)
{
    void * first = ((void **)graph->storage)[0];
    KernelLmx * name = %s(arena, first);
    size_t k;
    fprintf(stderr, "== %%s: graph %%p fields %%zu\\n", what, (void *)graph, graph->length);
    fifth_rows(arena, "first field", first);
    if (name != 0) {
        fprintf(stderr, "its name %%p length %%zu\\n", (void *)name, name->length);
        fifth_rows(arena, "the name", name);
        for (k = 0; k < name->length && k < 4 && name->storage; k++) {
            void * part = ((void **)name->storage)[k];
            fifth_rows(arena, "a part of the name", part);
        }
    }
}
''' % (lookup, lookup)

at = src.index('the written text reads back into another graph:");')
start = src.rfind('\nstatic ', 0, at) + 1
src = src[:start] + report + src[start:]
mark = 'the written text reads back into another graph:");\n'
assert mark in src
src = src.replace(mark, mark + '    fifth_report(arena, graph, "the graph");\n    fifth_report(arena, again, "read again");\n')
if '#include <stdio.h>' not in src:
    src = '#include <stdio.h>\n' + src
io.open(sys.argv[2], 'w', encoding='utf-8', newline='').write(src)
print('ok', bind, lookup)
