# apply.py (haiku; kernel 223, base commit b194e2387): the five atomic prototypes of kernel/atomic_doors.lm2 (not changed)
# are printed under a C condition. Two anchored blocks: a table of guarded prototypes in kernel/target.lm2 (a table of its
# own: the rows of row_column are the os: branches, and the walks count them) and the guard round each record written by
# prototypes\write in kernel/l1_emit_decl.lm2. Each old text must occur exactly once. A block whose new text is already
# present is skipped, so a second run changes nothing.
# Usage: python -I -B apply.py DIR   (DIR holds flat copies of target.lm2 and l1_emit_decl.lm2)
import os
import sys


def rows(*lines):
    return ''.join(line + '\n' for line in lines)


TARGET_OLD = rows(
    r'        ---',
    r'        os:',
)

TARGET_TABLE = rows(
    r'        # THE TABLE OF GUARDED PROTOTYPES: one row is the name of a prototype whose line the header writes under a C condition',
    r'        # (`#if` and `#endif` stand round it, L1EmitDecl prototypes). A name is listed once; 0 is returned past the last row. It is a table',
    r'        # of its own, not a row of row_column: those rows are the branches of `os:`, and the walks count and write every one of them',
    r'        # (walk.lm2 state_to_int, native_thunks.lm2, unit.lm2, unit_declarations.lm2). gcc holds these five names as built-ins with their',
    r'        # own types, so a declaration of ours beside SQLite __atomic_load_n is refused (-Werror=discarded-qualifiers); TinyCC defines no',
    r'        # __GNUC__, and clang has no sized built-in of these names: both keep the declarations (kernel/atomic_doors.lm2)',
    r'        guard_row_column:',
    r'            row :size_t',
    r'            column :int',
    r'            return: @char',
    r'            # column 0 is the name of the prototype, column 1 the condition it is printed under; 0 past the last row',
    r'            cell:',
    r'                if: row = 0U',
    r'                    if: column = 0',
    r'                        return: "__atomic_load_4"',
    r'                    return: "!defined(__GNUC__) || defined(__clang__)"',
    r'                if: row = 1U',
    r'                    if: column = 0',
    r'                        return: "__atomic_load_8"',
    r'                    return: "!defined(__GNUC__) || defined(__clang__)"',
    r'                if: row = 2U',
    r'                    if: column = 0',
    r'                        return: "__atomic_store_4"',
    r'                    return: "!defined(__GNUC__) || defined(__clang__)"',
    r'                if: row = 3U',
    r'                    if: column = 0',
    r'                        return: "__atomic_store_8"',
    r'                    return: "!defined(__GNUC__) || defined(__clang__)"',
    r'                if: row = 4U',
    r'                    if: column = 0',
    r'                        return: "__atomic_exchange_4"',
    r'                    return: "!defined(__GNUC__) || defined(__clang__)"',
    r'                return: 0',
    r'            ---',
    r'        ---',
    r'        # the condition of the prototype named; 0 where the table has no such row',
    r'        guard_name_count:',
    r'            name :@char',
    r'            count :size_t',
    r'            return: @char',
    r'            condition:',
    r'                row :size_t 0U',
    r'                at :@char Target\guard_row_column\cell(row 0)',
    r'                while: at != 0',
    r'                    if: count = Memory\text\measure(at) && Memory\left_right_count\compare(name at count) = 0',
    r'                        return: Target\guard_row_column\cell(row 1)',
    r'                    row := row + 1U',
    r'                    at := Target\guard_row_column\cell(row 0)',
    r'                return: 0',
    r'            ---',
    r'        ---',
)

TARGET_NEW = rows(r'        ---') + TARGET_TABLE + rows(r'        os:')

DECL_OLD = rows(
    r'                    if: element_cell = 0',
    r'                        return: refusal\refuse(rule\prototype(), 0)',
    r'                    if: prototype_def\write(arena element_cell) != 0',
    r'                        return: 1',
    r'                    i := L1Graph\first_active\index(arena elements i + 1U)',
)

DECL_NEW = rows(
    r'                    if: element_cell = 0',
    r'                        return: refusal\refuse(rule\prototype(), 0)',
    r'                    # the C condition of a prototype whose name the table of guarded prototypes gives (kernel/target.lm2, guard_name_count):',
    r'                    # the line stands between #if and #endif; a name with no row has no condition and is written as before',
    r'                    element_name :@KernelLmx L1Graph\cell_name\lookup(arena element_cell)',
    r'                    guard :@char 0',
    r'                    if: element_name != 0',
    r'                        guard := Target\guard_name_count\condition((cast: (@char) element_name\storage) length(element_name))',
    r'                    if: guard != 0 && (text_put\add("#if ") != 0 || text_put\add(guard) != 0 || text_put\add("\n") != 0)',
    r'                        return: refusal\refuse(0, element_name)',
    r'                    if: prototype_def\write(arena element_cell) != 0',
    r'                        return: 1',
    r'                    if: guard != 0 && text_put\add("#endif\n") != 0',
    r'                        return: refusal\refuse(0, element_name)',
    r'                    i := L1Graph\first_active\index(arena elements i + 1U)',
)

BLOCKS = [
    ('target.lm2', TARGET_OLD, TARGET_NEW),
    ('l1_emit_decl.lm2', DECL_OLD, DECL_NEW),
]


def main():
    directory = sys.argv[1]
    applied = 0
    for name, old, new in BLOCKS:
        path = os.path.join(directory, name)
        with open(path, encoding='utf-8', newline='') as handle:
            text = handle.read()
        if text.count(new) >= 1:
            continue
        count = text.count(old)
        assert count == 1, f'{name}: old text occurs {count} times, expected 1'
        text = text.replace(old, new)
        assert text.count(new) == 1, f'{name}: new text is not in place exactly once'
        with open(path, 'w', encoding='utf-8', newline='') as handle:
            handle.write(text)
        applied += 1
        print('applied', name)
    if applied == 0:
        print('already applied; nothing changed')
    else:
        print('applied', applied, 'of', len(BLOCKS), 'blocks')


main()
