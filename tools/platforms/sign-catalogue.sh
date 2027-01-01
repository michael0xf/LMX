#!/usr/bin/env bash
# WSL/Linux. Assemble a complete site catalogue, then optionally sign it locally.
set -euo pipefail
umask 077
export LC_ALL=C
unset LMX_TEST_RELEASE INSTALL_PUB LMX_SITE_APPS
fail() { printf '%s\n' "$*" >&2; exit 2; }
usage() { fail 'Usage: sign-catalogue.sh /absolute/path/to/key.pem | --check [ZIP_DIRECTORY] | --prepare NEWFILE [ZIP_DIRECTORY]'; }
root=$(cd "$(dirname "$0")/../.." && pwd -P)
check=0
output=
cache=
case ${1:-} in
    --check|--prepare)
        if [[ $1 == --prepare ]]; then
            (( $# == 2 || $# == 3 )) || usage
            [[ -n $2 && $2 != */ && ! -e $2 && ! -L $2 ]] || fail 'Choose a new output file.'
            directory=$(cd -- "$(dirname -- "$2")" && pwd -P)
            [[ $directory != "$root" && $directory != "$root/"* ]] || fail 'Save unsigned output outside the repository.'
            output=$directory/$(basename -- "$2")
            shift
        fi
        (( $# <= 2 )) || usage
        check=1
        if (( $# == 2 )); then cache=$(cd "$2" && pwd -P); fi ;;
    ''|-*) usage ;;
    *)
        (( $# == 1 )) || usage
        [[ -f "$1" && ! -L "$1" ]] || fail 'Expected an external private key file.'
        key=$(realpath -e -- "$1")
        [[ $key != "$root/"* ]] || fail 'Keep the signing key outside this repository.' ;;
esac
cd "$root"
install=lmx-dev/libraries/install
catalogue=$install/modules.v2.lmx
base=https://github.com/michael0xf/LMX/releases/download/lmx-downloads
clean() {
    local status
    status=$(git status --porcelain --untracked-files=normal) || exit 2
    [[ -z $status && $(git rev-parse HEAD) == "$head" ]] || fail 'Checkout changed or has local changes. Nothing installed.'
}
if (( ! check )); then
    head=$(git rev-parse HEAD)
    clean
fi
[[ -f $catalogue && ! -L $catalogue ]] || fail 'Missing catalogue.'
old=$(awk '$1=="serial:" {print $2}' "$catalogue")
[[ $old =~ ^[1-9][0-9]{0,8}$ ]] || fail 'Expected a single valid catalogue serial.'
export LMX_SERIAL=$((old+1))
LMX_DATE=$(date -u +%Y-%m-%d)
export LMX_DATE
work=$(mktemp -d)
next=
trap 'rm -rf "$work"; if [[ -n $next ]]; then rm -f -- "$next"; fi' EXIT
trap 'exit 1' INT TERM HUP
mkdir "$work/files"
sha256sum tools/platforms/catalog.json "$catalogue" "$install/modules.v2.pub" >"$work/inputs"
files=()
collect() {
    local manifest=$1 source=$2 sha name extra file
    while read -r sha name extra || [[ -n $sha ]]; do
        [[ $sha =~ ^[a-f0-9]{64}$ && $name =~ ^[A-Za-z0-9][A-Za-z0-9_.+-]*$ && -z $extra ]] ||
            fail "Invalid row in $manifest."
        [[ $name =~ ^LMX-(Terminal-|Compact-(Terminal-)?|Loader-|Embedded-|Preview-|Libraries-)?([0-9]+(-abi1)?-r[0-9]+)(-[a-z0-9_-]+[.](zip|apk)|[.]tar[.]gz)$ ]] || fail "Unknown entry in $manifest: $name"
        # prepare.sh requires a release label even in site mode. Individual
        # records use each ZIP's own revision, checked below against its name.
        if (( ${#files[@]} == 0 )); then export LMX_VERSION=${BASH_REMATCH[3]}; fi
        file=$work/files/$name
        [[ ! -e $file ]] || fail "Duplicate in $manifest: $name"
        if [[ -n $cache ]]; then
            cp -- "$cache/$name" "$file"
        else
            curl -q --fail --location --silent --show-error --proto '=https' --proto-redir '=https' \
                --retry 3 "$base/$name" -o "$file"
        fi
        printf '%s  %s\n' "$sha" "$name" | (cd "$work/files"; sha256sum -c -)
        files+=("$file")
    done <"$source"
}
# Ignore leftover downloads from older checkouts. Git marks paths outside
# a sparse checkout with S. Read their tracked contents from the index.
manifests() { git ls-files -t -z "$@" -- ':(glob)html/downloads/*/SHA256SUMS'; }
manifests --stage >"$work/tracked"
manifests >"$work/manifests"
while IFS= read -r -d '' record; do
    manifest=${record:2}
    if [[ $record == 'S '* && ! -e $manifest ]]; then
        git show ":$manifest" >"$work/sparse"
        collect "$manifest" "$work/sparse"
    else
        [[ $record == 'H '* && -f $manifest && ! -L $manifest ]] || fail "Invalid tracked manifest: $manifest"
        sha256sum "$manifest" >>"$work/inputs"
        collect "$manifest" "$manifest"
    fi
done <"$work/manifests"
(( ${#files[@]} )) || fail 'No registered Full ZIPs.'
LMX_SITE_APPS=1 sh "$install/prepare.sh" "$work/check" "${files[@]}"
body=$work/check/modules.unsigned
python3 -B tools/platforms/x86_tools.py "$body" "$cache"
python3 - "$body" "${files[@]}" <<'PY'
import json, re, sys
from pathlib import Path

files = {Path(f).name for f in sys.argv[2:]}
paths = {f: set() for f in files if re.fullmatch(r'LMX-(?:Terminal-)?\d+-r\d+-.+\.zip', f)}
downloads = files - paths.keys()
expected = {}
pairs = {}
for target in json.loads(Path('tools/platforms/catalog.json').read_text())['targets']:
    for slot, module in [('window', 'lmx'), ('terminal', 'lmx-terminal')]:
        asset = target.get(slot, '')
        if not asset.endswith('.zip'):
            continue
        if asset in expected or not target['loader']:
            raise SystemExit(f'Invalid or duplicate catalogue target for {asset}')
        expected[asset] = (module, set(target['loader']))
        other = target.get('terminal' if slot == 'window' else 'window', '')
        if other.endswith('.zip'):
            pairs[asset] = other
if paths.keys() != expected.keys():
    raise SystemExit(f'Missing from SHA256SUMS: {sorted(expected.keys() - paths.keys())}\n'
                     f'Missing from catalog.json: {sorted(paths.keys() - expected.keys())}')
for block in Path(sys.argv[1]).read_text().split('    module:\n')[1:]:
    row = dict(re.findall(r'^        (\w+): "([^"]*)"$', block, re.M))
    if row['path'].startswith('apps/') and row.get('archive') == 'file':
        name = row['path'].removeprefix('apps/')
        if name not in downloads or row['entry'] != name or row['kind'] not in ('lmx','c99'):
            raise SystemExit(f'Unexpected download record for {name}')
        downloads.remove(name)
        continue
    if row.get('kind') != 'app':
        continue
    name = row['path'].removeprefix('apps/')
    match = re.match(r'^LMX-(?:Terminal-)?([0-9]+-r[0-9]+)-', name)
    if not match or name not in paths or row['name'] != expected[name][0] or row['version'] != match[1]:
        raise SystemExit(f'Unexpected application record for {name}')
    paths[name].add(row['platform'])
if downloads:
    raise SystemExit(f'Missing download records: {sorted(downloads)}')
for name, systems in paths.items():
    if systems != expected[name][1]:
        raise SystemExit(f'Platform mismatch for {name}: {systems} != {expected[name][1]}')
    other = pairs.get(name)
    if other and paths[other] != systems:
        raise SystemExit(f'Platform mismatch between {name} and {other}')
    print(name, ', '.join(sorted(systems)), '(paired)' if other else '(single)')
PY
manifests --stage | cmp "$work/tracked" -
sha256sum --quiet -c "$work/inputs"
printf 'Validated %d packages for serial %s.\n' "${#files[@]}" "$LMX_SERIAL"
if [[ -n $output ]]; then
    # Publish only a complete, byte-for-byte copy. Never overwrite an existing file.
    next=$(mktemp "$directory/.modules.unsigned.XXXXXXXX")
    cp "$body" "$next"
    cmp "$body" "$next"
    ln -T -- "$next" "$output"
    printf 'Unsigned catalogue saved to %s\n' "$output"
fi
if (( check )); then exit 0; fi
clean
sh "$install/sign-site.sh" "$key" "$work/signed" "${files[@]}"
(cd "$work/signed"; sha256sum --strict --quiet -c SHA256SUMS)
cmp "$install/modules.v2.pub" "$work/signed/modules.pub"
tail -n +2 "$work/signed/modules.lmx" | cmp "$body" -
clean
next=$(mktemp "$install/.modules.lmx.XXXXXXXX")
install -m 644 "$work/signed/modules.lmx" "$next"
sha256sum --quiet -c "$work/inputs"
mv -T -- "$next" "$catalogue"
next=
printf 'Updated only %s locally. Review with git diff -- %s\n' "$catalogue" "$catalogue"
