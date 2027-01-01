"""Bind the server client ABI at run time on NT, beside the executable."""
from pathlib import Path
import re
import sys

base = Path(sys.argv[1])
print(r'''
#include <windows.h>
#include <string.h>
#include <stdio.h>
#include "lmx_clients.h"
#include "remote.h"
static FARPROC lookup(const char *name) {
    static HMODULE module;
    if (!module) {
        char path[MAX_PATH], *p;
        DWORD n = GetModuleFileNameA(NULL, path, sizeof path);
        if (!n || n >= sizeof path || !(p = strrchr(path, '\\')) ||
            (p - path) + sizeof("\\lmx_full.dll") > sizeof path) return NULL;
        strcpy(p, "\\lmx_full.dll");
        module = LoadLibraryA(path);
    }
    return module ? GetProcAddress(module, name) : NULL;
}
''')
for header in ('lmx_clients.h', 'remote.h'):
    src = (base / header).read_text()
    src = re.sub(r'/\*.*?\*/', ' ', src, flags=re.S)
    for ret, name, args in re.findall(r'^([\w *]+?)(lmx_\w+)\(([^;]+)\);', src, re.M):
        args = ' '.join(args.split())
        params = [] if args=='void' else args.split(', ')
        if header == 'lmx_clients.h':
            params = [f'{p} a{i}' for i, p in enumerate(params)]
        values = [re.search(r'\w+$', p)[0] for p in params]
        decl = ', '.join(params) or 'void'
        ret = ret.strip()
        print(f'{ret} {name}({decl}) {{')
        print(f'    typedef {ret} (*Call)({decl});')
        print(f'    Call call = (Call)lookup("{name}");')
        print(f'    if (call) return call({", ".join(values)});')
        if 'error' in values:
            print('    if (error && capacity > 0) snprintf(error, capacity, "Missing lmx_full.dll or %s", "' + name + '");')
        if ret != 'void':
            result = ('"lmx_full.dll unavailable"' if name.endswith('_version') or name=='lmx_db_error'
                      else 'NULL' if '*' in ret else '-1' if name in ('lmx_db_query','lmx_db_find') else '0')
            print(f'    return {result};')
        print('}')
