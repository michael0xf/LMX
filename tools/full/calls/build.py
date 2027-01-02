"""Build one C program with a separately compiled entry point per Full archive."""
import concurrent.futures
import json
from pathlib import Path
import shlex
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
from identifiers import canonical, exact
DOS = HERE.parent / 'dos/clients'
COLLECTION = ROOT / 'third_party/lmx_c99_compact'
VENDOR = COLLECTION / 'vendor'

# Keep one set of expected outputs. Override only the tests whose operations
# differ from the ones in the DJGPP edition.
EXPECTED = {
    'liblmx_extras_whereami.a': 'calls.exe',
    'liblmx_graphics_sokol.a': '42 42000',
    'liblmx_storage_fatfs.a': 'Full',
    'libmbedtls.a': '1',
    'libpnetcdf.a': '1 2 5',
}
DOS_FLAGS = {
    '-D_STRUCT_TIMESPEC', '-DWATT32', '-Dsuseconds_t=long',
    '-DLMX_DOS_FULL_THREADS=1', '-DMBEDTLS_USER_CONFIG_FILE="tls.h"',
    '-DCUTE_NET_NO_IPV6', '-DQCBOR_DISABLE_FLOAT_HW_USE',
}


def clients():
    names = canonical()
    tests = {}
    for row in (DOS / 'cases.tsv').read_text(encoding='utf8').splitlines():
        name, expected, options = row.split('\t')
        if name in tests:
            raise ValueError(f'Duplicate client {name}')
        source = HERE / 'cases' / (Path(name).stem + '.c')
        if not source.is_file():
            source = DOS / 'cases' / source.name
        flags = []
        for item in options.split():
            if item == '-' or item in DOS_FLAGS:
                continue
            flags.append(item if item.startswith('-D') else '-I' + str(VENDOR / item))
        tests[name] = (source.resolve(strict=True), EXPECTED.get(name, json.loads(expected)), flags)
    exact(list(tests), "clients")
    if not set(EXPECTED) <= set(tests):
        raise ValueError('Client list differs from tools/full/archives.txt')
    return {name: tests[name] for name in names}


def compile_command(cmd, folder, log):
    result = subprocess.run(cmd, cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log.write_bytes((shlex.join(map(str, cmd)) + '\n').encode() + result.stdout)
    return result.returncode == 0


def build(args, image, cases):
    out = args.output
    win = args.target.startswith('windows-')
    mac = args.target.startswith('macos-')
    android = args.target.startswith('android-')
    compiler = shlex.split(args.cc)
    includes = [HERE / 'include', DOS, COLLECTION, VENDOR, COLLECTION / 'include',
                ROOT / 'tools/embedded/wasi', VENDOR / 'cute_headers', VENDOR / 'tinycbor/src',
                COLLECTION / 'extensions/graphics/include']
    common = ['-std=gnu99', '-O0', '-fno-builtin', '-Werror=implicit-function-declaration',
              '-Werror=incompatible-pointer-types', '-Werror=int-conversion']
    if win:
        common.append('-D__USE_MINGW_ANSI_STDIO=1')
    common.extend('-I' + str(folder) for folder in includes)
    objects = out / 'objects'
    objects.mkdir(exist_ok=True)

    def compile_one(pair):
        i, name = pair
        source, _, flags = cases[name]
        cmd = [*compiler, *common, *flags, f'-Dmain=run_{i}', '-c', source, '-o', f'{i}.o']
        if not compile_command(cmd, objects, objects / (name + '.log')):
            return name

    with concurrent.futures.ThreadPoolExecutor(args.jobs) as pool:
        failed = [n for n in pool.map(compile_one, enumerate(cases)) if n]
    if failed:
        raise RuntimeError('Compilation failed, see objects/*.log: ' + ', '.join(failed))

    declarations = ''.join(f'extern int run_{i}(void);\n' for i in range(len(cases)))
    entries = ',\n    '.join(f'run_{i}' for i in range(len(cases)))
    (objects / 'entries.h').write_text(declarations + 'static int (*const tests[])(void) = {\n    ' +
                                      entries + '\n};\n')
    options = ['-lm']
    if win:
        options += ['-static-libgcc', '-Wl,--stack,8388608']
    elif mac:
        options += ['-Wl,-rpath,@executable_path']
    else:
        options += ['-Wl,-rpath,$ORIGIN']
        if args.target not in ('linux-riscv64-musl', 'android-arm64', 'android-x86_64'):
            options += ['-Wl,-rpath-link,..']
        if android:
            options += ['-Wl,--allow-shlib-undefined']
    files = [f'{i}.o' for i in range(len(cases))]
    cmd = [*compiler, '-std=gnu99', '-I.', HERE / 'main.c', *files, '../' + image.name,
           *options, '-o', '../calls.exe']
    if not compile_command(cmd, objects, out / 'link.log'):
        raise RuntimeError(f'Link failed, see {out / "link.log"}')
