# apply_acceptance.py TREE: the note of an acceptance row may name a package and a library together, `packages: fx; library: FOLDER; ...`. A note that
# begins `packages:` or `library:` is read as before. tools/ is laid by the lead.
import pathlib, sys

p = pathlib.Path(sys.argv[1]) / 'tools/lmx_dev/acceptance_by_tool_wsl.sh'
old = 'case "${5:-}" in "library: "*";"*) LMX_CASE_LIBRARY=${5#library: }; LMX_CASE_LIBRARY=${LMX_CASE_LIBRARY%%;*} ;; esac'
new = 'case "${5:-}" in "library: "*";"*|*"; library: "*";"*) LMX_CASE_LIBRARY=${5#*library: }; LMX_CASE_LIBRARY=${LMX_CASE_LIBRARY%%;*} ;; esac'
s = p.read_text(encoding='utf-8')
if new not in s:
    if s.count(old) != 1:
        sys.exit('acceptance_by_tool_wsl.sh: %d places, 1 expected' % s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')
print('acceptance note laid')
