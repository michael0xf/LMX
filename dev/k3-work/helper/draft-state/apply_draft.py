"""apply_draft.py (helper, 28 December 2026; sonnet's list): rewrites the runtime draft's state from the `[212]@` and `[10]size_t` arrays
to the SljitState cells and sizes of the 230 emitter (dev/k3-work/sonnet/apply_state.py). Part 1: runtime.lm2 (this file).
Usage: python3 apply_draft.py TREE   where TREE is a COPY of a checkout (the draft is TREE/docs/runtime_server/sljit).
Every changed line is checked against the text it had when read; a mismatch stops the run before anything is written.
Not done here yet: the `cells_sizes\\closed(s n)` before each return after the cells are opened (runtime.lm2 build\\compile), and links.lm2."""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1]).resolve()
draft = tree / 'docs/runtime_server/sljit'


def edit(name, changes):
    path = draft / name
    raw = path.read_bytes().decode('utf-8')
    crlf = '\r\n' in raw
    lines = raw.replace('\r\n', '\n').split('\n')
    for num, old, new in changes:
        if lines[num - 1].rstrip() != old:
            sys.exit(name + ':' + str(num) + ' differs from the text read: ' + repr(lines[num - 1].rstrip()))
    for num, old, new in sorted(changes, key=lambda c: c[0], reverse=True):
        if new is None:
            del lines[num - 1]
        else:
            lines[num - 1] = new
    path.write_bytes('\n'.join(lines).replace('\n', '\r\n' if crlf else '\n').encode('utf-8'))
    print(name, 'changed:', len(changes), 'line(s)')


edit('runtime.lm2', [
    # formal\bind: the name and the type of a formal go to the cells, by place
    (45, '            s[3U + n[0]] := (cast: (@) name)',
         '            SljitState\\place_name_type\\set(s n[0] (cast: (@KernelLmx) name) (cast: (@KernelLmx) type))'),
    (46, '            s[135U + n[0]] := (cast: (@) type)', None),
    # the two type places read by the check of the arguments
    (186, '                if: n[0] != 2U || s[135] != integer || s[136] != integer || result != integer',
          '                if: n[0] != 2U || SljitState\\place\\type(s 0U) != integer || SljitState\\place\\type(s 1U) != integer || result != integer'),
    (237, '                formal :@KernelLmx (cast: (@KernelLmx) s[135U + i])',
          '                formal :@KernelLmx (cast: (@KernelLmx) SljitState\\place\\type(s i))'),
    # build\compile: the local arrays become the emitter's cells and sizes; the calls pass them as they are
    (271, '            s :[212]@', '            s :@@ SljitState\\to_cells\\new()'),
    (272, '            n :[10]size_t',
          '            n :@size_t SljitState\\to_sizes\\new()\n            if: s = 0 || n = 0\n                return: 16'),
    (273, '            if: RuntimeSljit\\shape\\inspect(@s[0] @n[0] group method strict) != 0',
          '            if: RuntimeSljit\\shape\\inspect(s n group method strict) != 0'),
    # every return after the cells are open closes them first (the check at 272 returns before they are in use)
    (274, '                return: 15', '                SljitState\\cells_sizes\\closed(s n)\n                return: 15'),
    (285, '                return: 16', '                SljitState\\cells_sizes\\closed(s n)\n                return: 16'),
    (302, '                return: fault', '                SljitState\\cells_sizes\\closed(s n)\n                return: fault'),
    (315, '            return: 0', '            SljitState\\cells_sizes\\closed(s n)\n            return: 0'),
])
print('part 1 done: runtime.lm2 (links.lm2 and the closed calls are not in this file yet)')

edit('links.lm2', [
    # init: the hook is the emitter's own link emitter type
    (29, '            hook :@Emitter @(RuntimeLinks\\dispatch\\emit)',
         '            hook :@SljitEmit\\LinkEmitter @(RuntimeLinks\\dispatch\\emit)'),
    # bind: the local array and its counters become the emitter's cells and sizes; the calls read them as they are
    (110, '            local :[212]@', '            local :@@ SljitState\\to_cells\\new()'),
    (111, '            counters :[10]size_t', '            counters :@size_t SljitState\\to_sizes\\new()'),
    (112, '            if: RuntimeSljit\\shape\\inspect(@local[0] @counters[0] group body 0) != 0',
          '            if: RuntimeSljit\\shape\\inspect(local counters group body 0) != 0'),
    (113, '                return: 15', '                SljitState\\cells_sizes\\closed(local counters)\n                return: 15'),
    (116, '                return: 16', '                SljitState\\cells_sizes\\closed(local counters)\n                return: 16'),
    (126, '                row[5U + i] := local[135U + i]', '                row[5U + i] := SljitState\\place\\type(local i)'),
    (134, '                return: 0', '                SljitState\\cells_sizes\\closed(local counters)\n                return: 0'),
    (138, '                return: 16', '                SljitState\\cells_sizes\\closed(local counters)\n                return: 16'),
    (143, '                return: outcome', '                SljitState\\cells_sizes\\closed(local counters)\n                return: outcome'),
    (145, '            return: 0', '            SljitState\\cells_sizes\\closed(local counters)\n            return: 0'),
    (140, '            outcome :int RuntimeSljit\\native\\emit(@local[0] @counters[0] body @signature[0] (row + 2))',
          '            outcome :int RuntimeSljit\\native\\emit(local counters body @signature[0] (row + 2))'),
    # candidate\accepts: the same pair, the inspect call, the place types of local and spec, closed before each return after the open
    (333, '            local :[212]@', '            local :@@ SljitState\\to_cells\\new()'),
    (334, '            counters :[10]size_t', '            counters :@size_t SljitState\\to_sizes\\new()'),
    (335, '            if: RuntimeSljit\\shape\\inspect(@local[0] @counters[0] body\\parent body 0) != 0',
          '            if: RuntimeSljit\\shape\\inspect(local counters body\\parent body 0) != 0'),
    (336, '                return: 0', '                SljitState\\cells_sizes\\closed(local counters)\n                return: 0'),
    (338, '                return: 0', '                SljitState\\cells_sizes\\closed(local counters)\n                return: 0'),
    (341, '                if: local[135U + i] != spec[135U + i]',
          '                if: SljitState\\place\\type(local i) != SljitState\\place\\type(spec i)'),
    (342, '                    return: 0', '                    SljitState\\cells_sizes\\closed(local counters)\n                    return: 0'),
    (344, '            return: 1', '            SljitState\\cells_sizes\\closed(local counters)\n            return: 1'),
    (480, '            spec :[212]@', '            spec :@@ SljitState\\to_cells\\new()'),
    (481, '            counts :[10]size_t', '            counts :@size_t SljitState\\to_sizes\\new()'),
    (482, '            if: RuntimeSljit\\shape\\inspect(@spec[0] @counts[0] body\\parent body 0) != 0 || RuntimeDynamic\\matches\\shape(contract @spec[0] counts[0]) = 0',
          '            if: RuntimeSljit\\shape\\inspect(spec counts body\\parent body 0) != 0 || RuntimeDynamic\\matches\\shape(contract spec counts[0]) = 0'),
    (483, '                return: 0', '                SljitState\\cells_sizes\\closed(spec counts)\n                return: 0'),
    (494, '                return: 0', '                SljitState\\cells_sizes\\closed(spec counts)\n                return: 0'),
    (499, '            return: row + 2', '            SljitState\\cells_sizes\\closed(spec counts)\n            return: row + 2'),
    (560, '            spec :[212]@', '            spec :@@ SljitState\\to_cells\\new()'),
    (561, '            counts :[10]size_t', '            counts :@size_t SljitState\\to_sizes\\new()'),
    (562, '            if: RuntimeSljit\\shape\\inspect(@spec[0] @counts[0] model 0 2) != 0', '            if: RuntimeSljit\\shape\\inspect(spec counts model 0 2) != 0'),
    (563, '                return: 15', '                SljitState\\cells_sizes\\closed(spec counts)\n                return: 15'),
    (566, '                    if: RuntimeDynamic\\member\\valid((cast: (@KernelLmx) unit[1]) literal) = 0 || RuntimeDynamic\\candidate\\accepts(@spec[0] counts[0] literal) = 0', '                    if: RuntimeDynamic\\member\\valid((cast: (@KernelLmx) unit[1]) literal) = 0 || RuntimeDynamic\\candidate\\accepts(spec counts[0] literal) = 0'),
    (567, '                        return: 15', '                        SljitState\\cells_sizes\\closed(spec counts)\n                        return: 15'),
    (570, '                    return: 0', '                    SljitState\\cells_sizes\\closed(spec counts)\n                    return: 0'),
    (571, '                contract :@@ (cast: (@@) RuntimeDynamic\\contract\\bind(unit model @spec[0] counts[0]))', '                contract :@@ (cast: (@@) RuntimeDynamic\\contract\\bind(unit model spec counts[0]))'),
    (573, '                    return: 16', '                    SljitState\\cells_sizes\\closed(spec counts)\n                    return: 16'),
    (574, '                return: RuntimeDynamic\\late\\emit(s n index contract (cast: (@KernelLmx) slot@) depth typed)', '                emitted :int RuntimeDynamic\\late\\emit(s n index contract (cast: (@KernelLmx) slot@) depth typed)\n                SljitState\\cells_sizes\\closed(spec counts)\n                return: emitted'),
    (589, '                if: RuntimeDynamic\\candidate\\accepts(@spec[0] counts[0] body) = 0', '                if: RuntimeDynamic\\candidate\\accepts(spec counts[0] body) = 0'),
    (594, '                    return: 0', '                    SljitState\\cells_sizes\\closed(spec counts)\n                    return: 0'),
    (597, '                    return: bound', '                    SljitState\\cells_sizes\\closed(spec counts)\n                    return: bound'),
    (602, '                    return: 16', '                    SljitState\\cells_sizes\\closed(spec counts)\n                    return: 16'),
    (606, '                return: 15', '                SljitState\\cells_sizes\\closed(spec counts)\n                return: 15'),
    (615, '            return: status', '            SljitState\\cells_sizes\\closed(spec counts)\n            return: status'),
    (356, '                if: spec[135U + i] != contract[5U + i]', '                if: SljitState\\place\\type(spec i) != contract[5U + i]'),
    (398, '                row[5U + i] := spec[135U + i]', '                row[5U + i] := SljitState\\place\\type(spec i)'),
    (555, '                ref := (cast: (@KernelLmx) s[135U + (cast: (size_t) index)])', '                ref := (cast: (@KernelLmx) SljitState\\place\\type(s (cast: (size_t) index)))'),
])
print('links.lm2 part: init hook, bind pair, place type, closed before the returns of bind')
