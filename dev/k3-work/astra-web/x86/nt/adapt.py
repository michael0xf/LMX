"""Select NT/x86 doors in a private C unit from the common ILP32 pass."""
from pathlib import Path
import re
import sys


def adapt(source):
    # Preserve string literals used by the host Tool to emit other targets.
    # Win64 used plain pointer stores and size_t for 8-byte values.
    # NT x86 uses the generated GCC atomic branch for the Memory methods.
    guard = '#if defined(_WIN32) && defined(__x86_64__)\n'
    out = []
    memory = False
    gates = 0
    for line in source.splitlines(keepends=True):
        if line.startswith('/*@ '):
            memory = line.startswith('/*@ definition l_Memory_') and 'long_parse_' not in line
        if line == guard and not memory:
            line = '#if defined(_WIN32) && defined(__i386__)\n'
            gates += 1
        out.append(line)
    if not gates:
        raise ValueError("NT platform sections not found")
    text = ''.join(out)

    for old, new in [('GetModuleFileNameA', 'lmx_nt_filename'), ('_getcwd', 'lmx_nt_cwd'), ('MoveFileExA', 'lmx_nt_replace')]:
        text = re.sub(r'\b' + old + r'\(', new + '(', text)

    # LMX native registration keeps its C calling convention. Only NT's
    # entry uses WINAPI (__stdcall on x86). Zero stack size uses the PE
    # reserve/commit, including on Windows versions older than XP.
    thread = re.compile(r'CreateThread\(NULL, 8388608U, &(l_Callback_thread_entry_to_ulong_win32_\w+), callback, STACK_SIZE_PARAM_IS_A_RESERVATION, NULL\)')
    matches = thread.findall(text)
    if len(matches) != 1:
        raise ValueError("Expected one native LMX thread door")
    callback = matches[0]
    declaration = f'static unsigned long {callback}(void * argument);'
    if text.count(declaration) != 1:
        raise ValueError("Cannot locate the native callback signature")
    adapter = '\nstatic DWORD WINAPI lmx_nt_entry(void *arg) { return ' + callback + '(arg); }\n'
    text = text.replace(declaration, declaration + adapter)
    return thread.sub('CreateThread(NULL, 0, lmx_nt_entry, callback, 0, NULL)', text)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit('usage: adapt.py INPUT_C OUTPUT_C')
    Path(sys.argv[2]).write_text(adapt(Path(sys.argv[1]).read_text()))
