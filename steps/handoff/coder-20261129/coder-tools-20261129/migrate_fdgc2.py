# coder: migrate the machine row dyn/frame_description_gc.lm2 from the removed receiver form `call(source; body)` to
# the structural link by the decision of Sol and Astra (CODER-K2-S3-STATE-E-20261126-01-SOL-ASTRA): Code is written
# directly in Inputs; main selects it as `source\Code` (the alias `body`) and calls it twice by `call(code := body)`.
# The description keeps no separate root; the body of Code is as it was; the assertions of the owner are not touched.
#   python -I migrate_fdgc2.py TEST_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text

OLD_HEAD = (
    '# A selected computed description survives replacing its source and an explicit execution-root sweep.\n'
    '# Collect is called normally from the interpreted body before the first bare x read.\n'
)
NEW_HEAD = (
    '# A selected computed description survives replacing its source and an explicit execution-root sweep.\n'
    '# Collect is called normally from the interpreted body before the first bare x read.\n'
    '# The code runs over its data by the structural link (step 21.7 K2, S3: no form of call supplies a data): Code is\n'
    '# written directly in Inputs, main selects it as source\\Code (the alias body) and calls it twice by\n'
    '# `call(code := body)`, over parent(Code). The former records `call(source; body)` are no form; the assertions of\n'
    '# this owner are those they were.\n'
)
assert text.count(OLD_HEAD) == 1
text = text.replace(OLD_HEAD, NEW_HEAD)

NEW_PROGRAM = (
    '(\n'
    '    Observed:\n'
    '        int: ticks 0\n'
    '        int: first 0\n'
    '        int: second 0\n'
    '        int: source 0\n'
    '        int: collected 0\n'
    '    Inputs:\n'
    '        int: x tick()\n'
    '        Code:\n'
    '            source\\\\x := 9\n'
    '            int: ignored Collect()\n'
    '            int: total x + x\n'
    '            if: observed\\\\first = 0\n'
    '                observed\\\\first := total\n'
    '            else:\n'
    '                observed\\\\second := total\n'
    ')\n'
    'fn: tick () int\n'
    '    @: shared node[0]\n'
    '    shared\\\\Observed\\\\ticks := shared\\\\Observed\\\\ticks + 1\n'
    '    return: 40\n'
    'fn: Collect () int\n'
    '    return: 1\n'
    'sub: main ()\n'
    '    @: shared node[0]\n'
    '    @: source shared\\\\Inputs\n'
    '    @: observed shared\\\\Observed\n'
    '    @: body source\\\\Code\n'
    '    call(code := body)\n'
    '    call(code := body)\n'
    '    observed\\\\source := source\\\\x\n'
)
start = text.index('    if: c.fputs("(\\n    Observed:\\n')
stop = text.index('", file) < 0 || c.fclose(file) != 0', start)
old_region = text[start:stop]
assert old_region.endswith('\\n') and 'call(source; body)' in old_region, 'not the expected program'
assert NEW_PROGRAM.endswith('\n') and '\r' not in NEW_PROGRAM
literal = NEW_PROGRAM.replace('\n', '\\n')
assert '\n' not in literal
text = text[:start] + '    if: c.fputs("' + literal + text[stop:]
io.open(path, 'w', encoding='utf-8', newline='').write(text)
blob = text.encode('utf-8')
print('migrated: %d bytes; lines %d; control bytes %d; CR %d; old form left (the comment) %d' % (len(blob), text.count('\n'), sum(1 for c in blob if c < 32 and c not in (9, 10)), blob.count(b'\r'), text.count('call(source; body)')))
