#!/usr/bin/env python3
"""Build and link the Linux or macOS native Full image from tools/full."""
import argparse
from pathlib import Path
import shlex
import subprocess
import sys


def cache_entries(build):
    values = {}
    for line in (build / 'CMakeCache.txt').read_text().splitlines():
        if line.startswith('CMAKE_') and '=' in line:
            name, value = line.split('=', 1)
            values[name.partition(':')[0]] = value
    return values


def link_inputs(build, cache):
    # Ask Ninja for CMake's evaluated link line, including imported libraries.
    # Never glob the build tree: that would pick up tests, duplicate copies of
    # external projects and archives from previous configurations.
    command = subprocess.check_output(
        [cache['CMAKE_MAKE_PROGRAM'], '-t', 'commands', '-s', 'full_inventory'],
        text=True, cwd=build)
    archives, system = {}, []
    tokens = iter(shlex.split(command))
    for token in tokens:
        if token in ('-arch', '-isysroot', '-framework', '-weak_framework'):
            value = next(tokens)
            if value == '-Xlinker':
                # CMake emits -Xlinker -weak_framework -Xlinker Name for
                # optional Cocoa frameworks. Preserve both forwarded args.
                system.extend(['-Xlinker', token, '-Xlinker', next(tokens)])
            else:
                system.extend([token, value])
        elif token.startswith(('-framework ', '-weak_framework ')):
            system.extend(shlex.split(token))
        elif token in ('-lz', '-lzstd') or Path(token).name in (
                'libz.so', 'libzstd.so', 'libz.dylib', 'libzstd.dylib'):
            # The collection supplies both implementations.
            continue
        elif token.endswith('.a'):
            path = (build / token).resolve(strict=True)
            if build in path.parents:
                archives[path] = None
            elif path.name not in ('libz.a', 'libzstd.a'):
                # For instance glibc's librt.a. Never force-load system SDKs.
                system.append(token)
        elif (token.startswith(('-l', '-L', '-F', '-mmacosx-version-min=',
                               '-Wl,-framework,', '-Wl,-weak_framework,')) or
              token.endswith(('.so', '.dylib', '.tbd')) or '.so.' in token):
            system.append(token)
    return list(archives), system


def link_command(compiler, binary, ports, archives, system):
    command = [compiler, '-o', str(binary), *map(str, ports)]
    if sys.platform == 'darwin':
        command.extend(['-dynamiclib', '-Wl,-install_name,@rpath/' + binary.name,
                        '-Wl,-undefined,error', '-Wl,-map,native/LINK.map'])
        # Resolve MPI next to the library or from its native SDK directory.
        command.append('-Wl,-rpath,@loader_path')
        for directory in dict.fromkeys(str(Path(f).parent) for f in system
                                       if Path(f).name.startswith('libmpi') and f.endswith('.dylib')):
            command.extend(['-Xlinker', '-rpath', '-Xlinker', directory])
        for archive in archives:
            command.extend(['-Xlinker', '-force_load', '-Xlinker', str(archive)])
    else:
        command.extend(['-shared', '-Wl,-soname,' + binary.name, '-Wl,-z,defs',
                        '-Wl,--no-gc-sections', '-Wl,-Map,native/LINK.map',
                        '-Wl,--whole-archive', *map(str, archives),
                        '-Wl,--no-whole-archive'])
    return [*command, *system, '-lm', '-ldl', '-pthread']


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('build', type=Path, help='Ninja build directory')
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--no-build', action='store_true',
                        help='reuse completed full_inventory and lmx_full_ports targets')
    parser.add_argument('--adapter', type=Path, action='append', default=[],
                        help='additional PIC adapter object to embed and audit')
    args = parser.parse_args()
    build = args.build.resolve(strict=True)
    cache = cache_entries(build)
    if cache['CMAKE_GENERATOR'] != 'Ninja':
        parser.error('configure with -G Ninja')
    if not args.no_build:
        subprocess.run([cache['CMAKE_COMMAND'], '--build', str(build), '--parallel',
                        str(args.jobs), '--target', 'full_inventory', 'lmx_full_ports'],
                       check=True)
    native = build / 'native'
    binary = native / ('liblmx_full.dylib' if sys.platform == 'darwin' else 'liblmx_full.so')
    archives, system = link_inputs(build, cache)
    ports = [Path(line).resolve(strict=True)
             for line in (native / 'ports.txt').read_text().splitlines()]
    ports.extend(path.resolve(strict=True) for path in args.adapter)
    required = {'libssl.a', 'libcrypto.a', 'libz.a', 'liblmx_arc_zstd.a'}
    missing = required.difference(path.name for path in archives)
    if len(archives) != 198 or missing:
        parser.error(f'expected 196 archives plus OpenSSL, got {len(archives)}, missing {sorted(missing)}')
    inputs = [*archives, *ports]
    (native / 'inputs.txt').write_text(''.join(f'{path}\n' for path in inputs))
    # The application entry point is deliberately absent. LMX adapters may
    # need symbols which are not reachable from any statically known caller.
    command = link_command(cache['CMAKE_C_COMPILER'], binary, ports, archives, system)
    (native / 'link.txt').write_text(shlex.join(command) + '\n')
    result = subprocess.run(command, cwd=build)
    if result.returncode:
        raise SystemExit(result.returncode)
    print(f'{binary}: {len(archives)} archives and {len(ports)} extra objects')


if __name__ == '__main__':
    main()
