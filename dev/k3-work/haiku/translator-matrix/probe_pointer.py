# dev/k3-work/haiku/translator-matrix/probe_pointer.py (haiku, 22 December 2026): probes for the column of a field behind a
# pointer in the translator matrix. Each probe is one small program in its own folder, with the same scaffolding as the cells,
# and prints `matrix value N` (the expected value is 6). They separate the form the translator refuses in the matrix
# (`a form is not written yet: name Cell`, from a declaration `pa :@int @Cell\holder\fa`) from the forms around it.
# Usage: python -I -B probe_pointer.py <folder for the probes> <manifest folder>
import io
import os
import sys

HEADER = [
    'Cell:', '    import: @layout', '    return: int',
    '    holder:', '        fa :int 6', '        fb :int 4', '        fc :int 3', '        fi :int 2',
    '    getA:', '        return: int', '        value:', '            return: 6',
    '    id:', '        ida :int', '        return: int', '        form:', '            return: ida',
]

PROBES = [
    # name, extra group-level DATA lines in Cell, declaration lines of calc, body lines of calc
    ('P1_decl_path_head_cell', [], ['pa :@int @Cell\\holder\\fa'], ['return: 6']),
    ('P2_decl_address_of_local', [], ['x :int 6', 'pa :@int @x'], ['return: pa@']),
    ('P3_decl_path_relative', [], ['pa :@int @holder\\fa'], ['return: 6']),
    ('P4_decl_direct_field_of_cell', ['fz :int 6'], ['pa :@int @Cell\\fz'], ['return: pa@']),
    ('P5_assign_address_of_path', [], ['pa :@int 0', 'pa := @Cell\\holder\\fa'], ['return: 6']),
    ('P6_decl_path_and_deref_read', [], ['pa :@int @Cell\\holder\\fa'], ['return: pa@']),
]

def probe_text(extra, decls, body):
    lines = ['# probe of the pointer column (haiku, probe_pointer.py); the expected value is 6']
    lines += HEADER[:]
    lines += ['    ' + e for e in extra]
    lines += ['    calc:']
    lines += ['        ' + d for d in decls]
    lines += ['        ' + b for b in body]
    lines += ['    run:', '        value :int Cell\\calc()',
              '        Platform\\text_code\\line("matrix value" value)', '        return: 0', '']
    return '\n'.join(lines)

def main():
    out_dir, man_dir = sys.argv[1], sys.argv[2]
    rows = ['row|column|expected|file|state']
    for name, extra, decls, body in PROBES:
        sub = name
        os.makedirs(os.path.join(out_dir, sub), exist_ok=True)
        io.open(os.path.join(out_dir, sub, 'cell.lm2'), 'w', encoding='utf-8', newline='\n').write(probe_text(extra, decls, body))
        rows.append('%s|P|6|%s/cell.lm2|RUN' % (name, sub))
    os.makedirs(man_dir, exist_ok=True)
    io.open(os.path.join(man_dir, 'probes.psv'), 'w', encoding='utf-8', newline='\n').write('\n'.join(rows) + '\n')
    print('probes written:', len(PROBES))

if __name__ == '__main__':
    main()
