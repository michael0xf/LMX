import os
import re
import sys
import collections

ROOT = 'C:/Nyasha_Planet/LMX'
OUT = ROOT + '/dev/linux_bootstrap/sonnet/notes/win32-in-seed.md'
COLLAPSE = 40

FILES = ['seed/c/driver.c', 'seed/c/lmxtool.c', 'seed/c/l2trans.c', 'seed/c/backend.c', 'seed/c/l2_libc.c',
         'seed/rt0/driver.c']
for base in ('seed/headers', 'seed/rt0/headers'):
    for dp, dn, fn in os.walk(os.path.join(ROOT, base)):
        for f in fn:
            FILES.append(os.path.relpath(os.path.join(dp, f), ROOT).replace('\\', '/'))

SYMBOLS = [
    ('windows.h', r'windows\.h'), ('_WIN32', r'\b_WIN32\b'), ('WIN32', r'(?<![A-Za-z0-9_])WIN32(?![A-Za-z0-9_])'),
    ('__MINGW*', r'__MINGW\w*'), ('__declspec', r'__declspec'), ('<io.h>', r'<io\.h>'),
    ('<direct.h>', r'<direct\.h>'), ('<process.h>', r'<process\.h>'), ('_mkdir', r'\b_mkdir\b'),
    ('_stat', r'\b_stat\w*'), ('_fullpath', r'\b_fullpath\b'), ('_wfopen', r'\b_wfopen\b'),
    ('_wopen', r'\b_wopen\b'), ('CreateFile', r'\bCreateFile\w*'), ('CreateProcess', r'\bCreateProcess\w*'),
    ('GetTickCount', r'\bGetTickCount\w*'), ('QueryPerformance', r'\bQueryPerformance\w*'),
    ('GetModuleFileName', r'\bGetModuleFileName\w*'), ('GetCurrentProcess', r'\bGetCurrentProcess\b'),
    ('GetEnvironmentVariable', r'\bGetEnvironmentVariable\w*'), ('SetEnvironmentVariable', r'\bSetEnvironmentVariable\w*'),
    ('LoadLibrary', r'\bLoadLibrary\w*'), ('GetProcAddress', r'\bGetProcAddress\b'),
    ('WaitForSingleObject', r'\bWaitForSingleObject\b'), ('Sleep(', r'\bSleep\('), ('BCrypt', r'\bBCrypt\w*'),
    ('shell32', r'shell32'), ('CommandLineToArgv', r'CommandLineToArgv\w*'), ('_beginthread', r'\b_beginthread\w*'),
    ('CRITICAL_SECTION', r'\bCRITICAL_SECTION\b'), ('InitializeCriticalSection', r'\bInitializeCriticalSection\b'),
    ('HANDLE', r'\bHANDLE\b'), ('DWORD', r'\bDWORD\b'), ('wchar_t', r'\bwchar_t\b'),
    ('MultiByteToWideChar', r'\bMultiByteToWideChar\b'), ('WideCharToMultiByte', r'\bWideCharToMultiByte\b'),
    ('\\\\?\\ prefix', re.escape('\\\\?\\')), ('"C:/"', re.escape('"C:/"')), ('.exe', re.escape('.exe')),
    ('__int64', r'\b__int64\b'), ('_setmode', r'\b_setmode\b'), ('O_BINARY', r'\bO_BINARY\b'),
    ('_O_BINARY', r'\b_O_BINARY\b'), ('PATH_MAX', r'\bPATH_MAX\b'), ('MAX_PATH', r'\bMAX_PATH\b'),
    ('mingw (any case)', r'mingw'), ('pthread', r'pthread'), ('unistd.h', r'unistd\.h'),
    ('clock_gettime', r'\bclock_gettime\b'), ('nanosleep', r'\bnanosleep\b'), ('__linux__', r'\b__linux__\b'),
    ('__unix__', r'\b__unix__\b'), ('__APPLE__', r'\b__APPLE__\b'), ('_POSIX', r'_POSIX\w*'),
]
COMPILED = [(name, re.compile(pat, re.I if name.startswith('mingw') else 0)) for name, pat in SYMBOLS]

HINTS = {
    'stdint.h': r'\b(u?int(8|16|32|64)_t|u?intptr_t|INT(8|16|32|64)_MAX|UINT(8|16|32|64)_MAX|SIZE_MAX)\b',
    'stddef.h': r'\b(size_t|ptrdiff_t|offsetof|wchar_t|NULL)\b',
    'stdlib.h': r'\b(malloc|calloc|realloc|free|exit|abort|getenv|strtol|strtoul|strtoull|qsort|atoi|system)\b',
    'string.h': r'\b(memcpy|memmove|memset|memcmp|strlen|strcmp|strncmp|strcpy|strncpy|strchr|strstr|strerror|strrchr)\b',
    'stdio.h': r'\b(printf|fprintf|fputs|fputc|fopen|fclose|fread|fwrite|fgets|fflush|snprintf|sprintf|stderr|stdout|stdin|fseek|ftell|remove|rename)\b',
    'limits.h': r'\b(INT_MAX|INT_MIN|UINT_MAX|LONG_MAX|LONG_MIN|CHAR_BIT|LLONG_MAX|ULLONG_MAX|PATH_MAX)\b',
    'errno.h': r'\b(errno|EINVAL|ENOENT|ERANGE|ENOMEM|EEXIST|EACCES)\b',
    'direct.h': r'\b_(mkdir|getcwd|chdir|rmdir)\b',
    'unistd.h': r'\b(read|write|close|getcwd|access|unlink|rmdir|usleep|isatty|getpid)\s*\(',
    'bcrypt.h': r'\bBCrypt\w*',
    'winioctl.h': r'\b(DeviceIoControl|IOCTL_\w+)\b',
    'windows.h': r'\b(HANDLE|DWORD|MAX_PATH|Create\w+|Get\w+Process\w*|LoadLibrary\w*|WaitFor\w+|Sleep)\b',
    'ctype.h': r'\b(isdigit|isalpha|isspace|isalnum|toupper|tolower)\s*\(',
    'float.h': r'\b(DBL_MAX|FLT_MAX|DBL_EPSILON|DBL_MIN)\b',
}
INCLUDE = re.compile(r'^\s*#\s*include\s*<([^>]+)>')


def read_lines(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8', errors='replace') as f:
        return f.read().split('\n')


def main():
    matrix = collections.OrderedDict()
    detail = collections.OrderedDict()
    includes = collections.OrderedDict()
    total_lines = 0
    for rel in FILES:
        lines = read_lines(rel)
        total_lines += len(lines)
        counts = collections.Counter()
        hits = collections.defaultdict(list)
        incl = collections.Counter()
        usage = collections.Counter()
        for ln, text in enumerate(lines, 1):
            m = INCLUDE.match(text)
            if m:
                incl[m.group(1)] += 1
            for name, rx in COMPILED:
                if rx.search(text):
                    counts[name] += 1
                    hits[name].append((ln, text))
            for h, pat in HINTS.items():
                if not INCLUDE.match(text):
                    usage[h] += len(re.findall(pat, text))
        matrix[rel] = counts
        detail[rel] = hits
        includes[rel] = (incl, usage)
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('# Привязка сида к Windows: совпадения в C-файлах сида\n\n')
        f.write('Request ID: SONNET-HAIKU-WSL-20261204-01, задание A. Только чтение, `grep`-подобный поиск по '
                'файлам сида (`seed/c`, `seed/rt0`, `seed/headers`, `seed/rt0/headers`). Файлы: %d, строк: %d.\n\n'
                % (len(FILES), total_lines))
        f.write('Правило свёртки: если символ встречается больше %d раз в файле, в полном списке показаны первые 5 '
                'строк и общее число.\n\n' % COLLAPSE)
        f.write('## 1. Число совпадений по символам (файл → символ: число)\n\n')
        f.write('| файл | символы (ненулевые) | всего |\n| --- | --- | ---: |\n')
        for rel, counts in matrix.items():
            nz = ', '.join('%s: %d' % (k, v) for k, v in counts.items() if v)
            f.write('| %s | %s | %d |\n' % (rel, nz or '—', sum(counts.values())))
        f.write('\n## 2. Системные #include и число использований\n\n')
        f.write('Число использований — сумма совпадений по заранее заданному словарю имён для заголовка (строки '
                '#include не считаются). Словарь не полный, это ориентир.\n\n')
        for rel, (incl, usage) in includes.items():
            if not incl and not any(usage.values()):
                continue
            f.write('### %s\n\n| заголовок | строк #include | ориентировочно использований |\n| --- | ---: | ---: |\n' % rel)
            for h in sorted(set(incl) | set(usage)):
                if h in HINTS or h in incl:
                    f.write('| <%s> | %d | %d |\n' % (h, incl.get(h, 0), usage.get(h, 0)) if h in incl else
                            '| (словарь %s, без #include) | 0 | %d |\n' % (h, usage.get(h, 0)))
            f.write('\n')
        f.write('## 3. Полный список совпадений (файл:строка | символ | 100 символов контекста)\n\n')
        for rel, hits in detail.items():
            if not any(hits.values()):
                continue
            f.write('### %s\n\n' % rel)
            for name, items in hits.items():
                f.write('#### %s — %d\n\n' % (name, len(items)))
                if len(items) > COLLAPSE:
                    f.write('(свёрнуто: показаны первые 5 из %d)\n\n' % len(items))
                    items = items[:5]
                f.write('| файл:строка | символ | контекст |\n| --- | --- | --- |\n')
                for ln, text in items:
                    ctx = text.strip().replace('|', '\\|')[:100]
                    f.write('| %s:%d | %s | %s |\n' % (rel, ln, name, ctx))
                f.write('\n')
    print('files', len(FILES), 'lines', total_lines, 'written', OUT)
    for rel, counts in matrix.items():
        print(rel, sum(counts.values()))


if __name__ == '__main__':
    sys.exit(main())
