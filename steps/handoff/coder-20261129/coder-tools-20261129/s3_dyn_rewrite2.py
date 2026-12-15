# coder: put the program of the dynamic test into the vertical form the model tests resolve names in: the places and
# the callables in DATA, each call record the single statement of a Structure Phase1..Phase4 (found by name at the
# root, as graph_call_frames finds its parts).
#   python -I s3_dyn_rewrite2.py TEST_FILE
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding='utf-8', newline='').read()
assert '\r' not in text

a = text.index('    if: c.fputs("')
b = text.index('", file) < 0 || c.fclose(file) != 0', a) + len('", file) < 0 || c.fclose(file) != 0')
program = (
    'Counter:\\n    int: entered 0\\n    int: loops 0\\n    int: seen 0\\nend: Counter\\n\\n'
    'fn: probe () int\\n    return: 1\\nend: probe\\n\\n'
    'Host:\\n    int: a 1\\n    return: int\\n    add:\\n        probe()\\n        Counter\\\\seen := a\\n        return: a\\n    end: add\\n'
    '    Solo:\\n        int: hits 0\\n    end: Solo\\nend: Host\\n\\n'
    'Pick:\\n    return: @\\n    Args:\\n        int: a 7\\n    end: Args\\n'
    '    PickCode:\\n        int: ignored probe()\\n        return: Host\\\\add\\n    end: PickCode\\n'
    '    PickArgs:\\n        int: ignored probe()\\n        return: node\\\\Args\\n    end: PickArgs\\nend: Pick\\n\\n'
    'Phase1:\\n    call(args := Pick\\\\Args; code := Pick\\\\PickCode())\\nend: Phase1\\n\\n'
    'Phase2:\\n    call(code := Host\\\\add; args := Pick\\\\PickArgs())\\nend: Phase2\\n\\n'
    'Phase3:\\n    call(code := Host\\\\Solo)\\nend: Phase3\\n\\n'
    'Phase4:\\n    int: r 0\\n    r := call(code := Host\\\\Solo)\\nend: Phase4\\n'
)
new_program = '    if: c.fputs("' + program + '", file) < 0 || c.fclose(file) != 0'
text = text[:a] + new_program + text[b:]
io.open(path, 'w', encoding='utf-8', newline='').write(text)
blob = text.encode('utf-8')
print('program %d chars; file %d bytes; control bytes %d; CR %d; longest line %d' % (len(program), len(blob), sum(1 for c in blob if c < 32 and c not in (9, 10)), blob.count(b'\r'), max(len(l) for l in blob.split(b'\n'))))
