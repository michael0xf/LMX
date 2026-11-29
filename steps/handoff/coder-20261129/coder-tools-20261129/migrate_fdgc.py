# coder: migrate the machine row dyn/frame_description_gc.lm2 from the removed receiver form `call(source; body)` to
# the structural link (step 21.7 K2, S3): Code is written in Inputs and called by the one-argument form, over
# parent(Code). The assertions of the owner are not touched. The text is written from here (no shell escapes).
#   python -I migrate_fdgc.py TEST_FILE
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
    '# written in Inputs and called by the one-argument form, `call(code := Root\\Inputs\\Code)`, over parent(Code). The\n'
    '# former records `call(source; body)` are no form; the assertions of this owner are those they were.\n'
)
assert text.count(OLD_HEAD) == 1
text = text.replace(OLD_HEAD, NEW_HEAD)

OLD_PROGRAM = (
    '(\n'
    '    Observed:\n'
    '        int: ticks 0\n'
    '        int: first 0\n'
    '        int: second 0\n'
    '        int: source 0\n'
    '        int: collected 0\n'
    '    Inputs:\n'
    '        int: x tick()\n'
    '    Code:\n'
    '        source\\\\x := 9\n'
    '        int: ignored Collect()\n'
    '        int: total x + x\n'
    '        if: observed\\\\first = 0\n'
    '            observed\\\\first := total\n'
    '        else:\n'
    '            observed\\\\second := total\n'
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
    '    @: body shared\\\\Code\n'
    '    call(source; body)\n'
    '    call(source; body)\n'
    '    observed\\\\source := source\\\\x\n'
)
NEW_PROGRAM = (
    'Root:\n'
    '    Observed:\n'
    '        int: ticks 0\n'
    '        int: first 0\n'
    '        int: second 0\n'
    '        int: source 0\n'
    '        int: collected 0\n'
    '    end: Observed\n'
    '    Inputs:\n'
    '        int: x tick()\n'
    '        Code:\n'
    '            data\\\\x := 9\n'
    '            int: ignored Collect()\n'
    '            int: total x + x\n'
    '            if: Root\\\\Observed\\\\first = 0\n'
    '                Root\\\\Observed\\\\first := total\n'
    '            else:\n'
    '                Root\\\\Observed\\\\second := total\n'
    '        end: Code\n'
    '    end: Inputs\n'
    'end: Root\n'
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
    '    call(code := Root\\\\Inputs\\\\Code)\n'
    '    call(code := Root\\\\Inputs\\\\Code)\n'
    '    observed\\\\source := source\\\\x\n'
)
# the program is found by its ends, not by its whole text: from the opening of the string to the end of the call
start = text.index('    if: c.fputs("(\\n    Observed:\\n')
stop = text.index('", file) < 0 || c.fclose(file) != 0', start)
old_region = text[start:stop]
assert old_region.endswith('\\n'), repr(old_region[-40:])
assert 'call(source; body)' in old_region and '\\n    @: body shared\\\\Code\\n' in old_region, 'not the expected program'
# NEW_PROGRAM above holds real line breaks and the doubled backslashes of an LM2 string literal: a line break becomes
# the two characters \n of the literal; the doubled backslashes stay as they are.
assert '\r' not in NEW_PROGRAM and NEW_PROGRAM.endswith('\n')
literal = NEW_PROGRAM.replace('\n', '\\n')
assert '\n' not in literal
text = text[:start] + '    if: c.fputs("' + literal + text[stop:]
io.open(path, 'w', encoding='utf-8', newline='').write(text)
blob = text.encode('utf-8')
print('migrated: %d bytes; control bytes %d; CR %d; old form left %d' % (len(blob), sum(1 for c in blob if c < 32 and c not in (9, 10)), blob.count(b'\r'), text.count('call(source; body)')))
