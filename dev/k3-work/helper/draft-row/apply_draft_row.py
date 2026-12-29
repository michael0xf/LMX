"""apply_draft_row.py (helper, 28 December 2026; sonnet's choice (A)): the short branch `draft: FOLDER;` in the acceptance harness and the row that uses it,
applied to a COPY of a tree that already has the draft's patches (apply_state, apply_draft, apply_instances). Never run on the repository.
  1. tools/lmx_dev/prepare_case.sh: after the kernel's modules are copied, the draft's modules (*.lm2 and check/*.lm2, not program/recipe) and the emitter
     of the tree (tests/sljit_emit.lm2) are copied into the case's test folder, which the translator reads flat.
  2. tools/lmx_dev/acceptance_by_tool_wsl.sh: the note `draft: FOLDER;` sets LMX_CASE_DRAFT (the folder from the checkout root), as `library:` does.
  3. the row docs_runtime_server_sljit: the program programs/docs_runtime_server_sljit.lm2 (one root call), entry -, expected 0, note `draft: ...;`.
Usage: python3 apply_draft_row.py TREE"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1]).resolve()


def swap(rel, old, new):
    path = tree / rel
    text = path.read_bytes().decode('utf-8')
    crlf = '\r\n' in text
    text = text.replace('\r\n', '\n')
    if text.count(old) != 1:
        sys.exit(rel + ': the anchor is found %d times' % text.count(old))
    text = text.replace(old, new)
    path.write_bytes((text.replace('\n', '\r\n') if crlf else text).encode('utf-8'))
    print(rel, 'changed')


swap('tools/lmx_dev/prepare_case.sh',
     '    cp "$KERNEL3"/kernel/*.lm2 "$SOURCES/kernel/" || exit 2\n',
     '    cp "$KERNEL3"/kernel/*.lm2 "$SOURCES/kernel/" || exit 2\n'
     '# the draft of a check (the note `draft: FOLDER;`, 28 December, sonnet): its modules and its check modules, and the emitter of this tree, are read flat\n'
     '# beside the case, in its test folder (LMX_CASE_DRAFT)\n'
     'draft_dir=${LMX_CASE_DRAFT:-}\n'
     'if [ -n "$draft_dir" ]; then\n'
     '    [ -d "$draft_dir" ] || { echo "the case names the draft $draft_dir and there is no such folder" >&2; exit 2; }\n'
     '    mkdir -p "$SOURCES/test" || exit 2\n'
     '    for f in "$draft_dir"/*.lm2 "$draft_dir"/check/*.lm2; do\n'
     '        case "$f" in */program.lm2|*/recipe.lm2) ;; *) cp "$f" "$SOURCES/test/" || exit 2 ;; esac\n'
     '    done\n'
     '    cp "$KERNEL3/tests/sljit_emit.lm2" "$SOURCES/test/" || exit 2\n'
     'fi\n')

swap('tools/lmx_dev/acceptance_by_tool_wsl.sh',
     'export LMX_CASE_LIBRARY\n',
     'export LMX_CASE_LIBRARY\n'
     '# a row whose note begins `draft: FOLDER;` (28 December, sonnet): prepare_case.sh puts the draft beside the case (LMX_CASE_DRAFT, from the checkout root)\n'
     'LMX_CASE_DRAFT=\n'
     'case "${5:-}" in "draft: "*";"*) LMX_CASE_DRAFT=${5#draft: }; LMX_CASE_DRAFT=${LMX_CASE_DRAFT%%;*} ;; esac\n'
     'case "$LMX_CASE_DRAFT" in ""|/*) ;; *) LMX_CASE_DRAFT="$CHECKOUT/$LMX_CASE_DRAFT" ;; esac\n'
     'export LMX_CASE_DRAFT\n')

program = tree / 'lmx-dev/kernel-3/programs/docs_runtime_server_sljit.lm2'
program.write_bytes(b'RuntimeCheck.start\\run()\n')
table = tree / 'tools/lmx_dev/acceptance_cases.tsv'
data = table.read_bytes().decode('utf-8')
if 'docs_runtime_server_sljit\t' in data:
    sys.exit('the row is already in the table')
row = ('docs_runtime_server_sljit\t../programs/docs_runtime_server_sljit.lm2\t-\t0\t'
       'draft: docs/runtime_server/sljit; the check of the native runtime server draft: its root call ends with 0\n')
table.write_bytes((data if data.endswith('\n') else data + '\n').encode('utf-8') + row.encode('utf-8'))
print('the row is appended to tools/lmx_dev/acceptance_cases.tsv')
