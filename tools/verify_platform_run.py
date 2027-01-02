"""Check the exact platform job that produced each individually approved archive."""
import json
import os
import re
import subprocess
import sys

def producer(workflow, name):
    if workflow == 'arm-kits' and re.fullmatch(
            r'LMX-(?:(?:Compact-)?(?:Terminal-)?\d+-r\d+|Embedded-\d+-abi1-r\d+)-linux-arm64-gnu\.zip', name):
        return ['assemble']
    if workflow == 'release-kits':
        if re.fullmatch(r'LMX-Preview-\d+-r\d+-wasm-wasi-node-(?:portable-full|full198)\.zip', name):
            return ['bundle (wasm-wasi-node)', 'portable-smoke (windows-2025)', 'portable-smoke (macos-15)']
        if re.fullmatch(r'LMX-Preview-\d+-r\d+-wasm-wasi-node-(?:host-)?full\.zip', name):
            return ['bundle (wasm-wasi-node)']
        if re.fullmatch(r'LMX-(?:Terminal-)?\d+-r\d+-windows-nt4-x86-full198\.zip', name):
            return ['bundle (windows-nt4-x86)', 'nt-full']
        legacy = re.fullmatch(r'LMX-(?:Compact-)?(?:Terminal-)?\d+-r\d+-(freedos-x86|windows-nt4-x86)\.zip', name)
        if legacy and legacy[1] == 'freedos-x86':
            return ['bundle (freedos-x86)'] + [
                f'freedos-test ({variant}, {mode})'
                for variant in ('graphics', 'terminal') for mode in ('direct', 'fat16')]
        if legacy:
            return [f'bundle ({legacy[1]})']
        preview = re.fullmatch(r'LMX-Preview-\d+-r\d+-(linux-riscv64-musl-graphics|mir-linux-x86_64-(?:terminal|graphics)|wasm-wasi-node)\.zip', name)
        if preview:
            return ['bundle (linux-riscv64-musl)' if preview[1].startswith('linux-riscv64') else 'bundle (linux-x86_64)']
        m = re.fullmatch(r'LMX-(?:(?:Compact-)?Terminal-|Compact-|Embedded-)?\d+-(?:abi1-)?r\d+-(linux-x86_64|linux-riscv64-musl|windows-x64|macos-arm64|macos-x86_64|android(?:-arm64|-x86_64)?)\.zip', name)
        if not m:
            raise ValueError(name)
        platform = 'android-arm64' if m[1] == 'android' else m[1]
        return [f'bundle ({platform})'] + (['windows'] if platform == 'windows-x64' else [])
    match = re.fullmatch(r'LMX-(Embedded-|Terminal-|(?:Loader|Compact)-(?:Terminal-)?)?\d+-(?:abi1-)?r\d+-([a-z0-9_-]+)\.zip', name)
    if not match:
        raise ValueError('Unknown package name')
    product, platform = match.groups()
    bundled = ((product is None and platform in ('linux-x86_64', 'windows-x64', 'macos-arm64', 'macos-x86_64'))
               or (product == 'Terminal-' and platform == 'linux-x86_64'))
    if (workflow == 'compact-clients' and (bundled or product in ('Embedded-', 'Compact-', 'Compact-Terminal-'))
            and platform in ('linux-x86_64', 'windows-x64', 'macos-arm64', 'macos-x86_64', 'linux-riscv64-musl')):
        jobs = [f'clients ({platform})']
        if platform.startswith(('macos-', 'windows-')):
            jobs.append(f'test ({platform})')
        return jobs
    if workflow == 'platforms':
        if platform in ('freedos-x86','windows-nt4-x86') and product in (None, 'Terminal-', 'Loader-', 'Loader-Terminal-', 'Compact-', 'Compact-Terminal-'):
            return ['packages (freedos)' if platform == 'freedos-x86' else 'packages (nt4)']
        osname = {'windows-x64':'windows', 'linux-x86_64':'linux'}[platform]
        if product == 'Embedded-':
            osname += '-sdk'
        elif product and not (product == 'Terminal-' and osname == 'linux'):
            raise ValueError('Unexpected desktop product')
        return [f'packages ({osname})']
    if workflow == 'embedded-desktop' and product in (None, 'Embedded-'):
        arch = {'macos-arm64':'arm64', 'macos-x86_64':'x86_64'}[platform]
        mode = 'libraries' if product else 'commander'
        return [f'macos ({arch}, {mode})']
    if workflow == 'terminal-desktop' and product == 'Terminal-' and platform in ('windows-x64','macos-arm64','macos-x86_64'):
        return [f'build ({platform})', f'test ({platform})']
    if workflow == 'terminal-cross' and product == 'Terminal-' and platform in ('android-arm64','android-x86_64','linux-riscv64-musl'):
        return [f'terminal ({platform})']
    if workflow == 'android-release' and product == 'Compact-Terminal-' and platform in ('android-arm64','android-x86_64'):
        abi = 'arm64-v8a' if platform == 'android-arm64' else 'x86_64'
        return [f'native ({abi})']
    if workflow == 'embedded-cross' and product == 'Embedded-' and platform in ('android','linux-riscv64-musl'):
        return [f'package ({platform})']
    raise ValueError('Unexpected workflow for ' + name)

def verify(run, jobs, name, repo):
    if (repo != 'michael0xf/LMX' or run['repository']['full_name'] != repo or
            run['head_repository']['id'] != run['repository']['id'] or
            run['head_branch'] != 'main' or run['event'] not in ('push', 'workflow_dispatch')):
        raise ValueError('Expected a trusted main build')
    match = re.fullmatch(r'\.github/workflows/([a-z-]+)\.yml', run['path'])
    if not match:
        raise ValueError('Unexpected workflow')
    for expected in producer(match[1], name):
        matches = [j for j in jobs if j['name'] == expected]
        if len(matches) != 1 or matches[0]['conclusion'] != 'success' or matches[0]['head_sha'] != run['head_sha']:
            raise ValueError('Missing or unsuccessful job for ' + name + ' — ' + expected)
        print(name, expected, matches[0]['html_url'])

if __name__ == '__main__':
    id_, name = sys.argv[1:]
    if not re.fullmatch('[0-9]+', id_):
        raise ValueError('Invalid run number')
    repo = os.environ['GITHUB_REPOSITORY']
    def get(extra=''):
        url = f'repos/{repo}/actions/runs/{id_}' + extra
        return json.loads(subprocess.check_output(['gh','api',url]))
    verify(get(), get('/jobs?filter=latest&per_page=100')['jobs'], name, repo)
