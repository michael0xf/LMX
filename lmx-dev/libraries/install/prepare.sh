#!/bin/sh
# Assemble the bytes to be signed. No key, network, build of application
# code or changes to the checkout. Run in a checkout, from any directory.
set -eu
export LC_ALL=C TZ=UTC COPYFILE_DISABLE=1
unset ZIP ZIPOPT UNZIP UNZIPOPT ZIPINFO ZIPINFOOPT
umask 022
fail() { echo "$*" >&2; exit 2; }
word() {
    case "$1" in ''|[!A-Za-z0-9]*|*[!A-Za-z0-9+_.-]*|*..*|*.) return 1 ;; esac
    [ "${#1}" -le 64 ]
}
[ "$#" -ge 1 ] || fail 'Usage: LMX_VERSION=226 LMX_SERIAL=2 sh prepare.sh NEW_DIRECTORY [RELEASE.zip ...]'
version=${LMX_VERSION:-}
serial=${LMX_SERIAL:-}
day=${LMX_DATE:-$(date -u +%Y-%m-%d)}
word "$version" || fail 'Invalid or missing LMX_VERSION.'
case "$serial" in ''|0*|*[!0-9]*) fail 'Set a positive LMX_SERIAL.' ;; esac
[ "${#serial}" -le 9 ] || fail 'Serial exceeds the format limit.'
printf '%s\n' "$day" | awk -F- '
    /^[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]$/ {
        leap=($1%4==0 && ($1%100!=0 || $1%400==0))
        days=($2==2?28+leap:($2==4 || $2==6 || $2==9 || $2==11?30:31))
        valid=($1>0 && $2>=1 && $2<=12 && $3>=1 && $3<=days)
    }
    END {exit !(NR==1 && valid)}' || fail 'Expected a calendar date YYYY-MM-DD.'
here=$(cd "$(dirname "$0")" && pwd -P)
root=$(cd "$here/../../.." && pwd -P)
lib=lmx-dev/libraries
net=docs/com.mtk.map/http/network
cmd=docs/com.mtk.map/lmx_commander
. "$root/$net/kit/digest.sh"
old=$(awk '$1=="serial:" {print $2; exit}' "$here/modules.v2.lmx")
[ "$serial" -gt "$old" ] || fail "Choose a serial newer than the checked-in list ($old)."
start=$(pwd -P)
parent=$(cd "$(dirname "$1")" && pwd -P)
dest=$parent/$(basename "$1")
shift
[ ! -e "$dest" ] && [ ! -L "$dest" ] || fail 'Use a new output directory.'
work=$(mktemp -d "$parent/.prepare.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
out=$work/release
body=$out/modules.unsigned
mkdir -p "$out/lmx" "$out/apps"
cd "$root"
# Both services receive exactly the same files. GitHub release assets have
# flat names. Offline paths keep the three groups in separate directories.
# The site links to a single, flat release. No stale app rows survive a site update.
case ${LMX_SITE_APPS:-0} in
    0) site_only=0 ;;
    1) site_only=1; [ "$#" -gt 0 ] || fail 'Supply the application ZIPs.' ;;
    *) fail 'Expected LMX_SITE_APPS=0 or 1.' ;;
esac
tag=lmx-$version
primary=https://github.com/michael0xf/LMX/releases/download/$tag
mirror=https://gitlab.com/michael0xf/lmx/-/releases/$tag/downloads
if [ "$site_only" = 1 ]; then
    primary=https://github.com/michael0xf/LMX/releases/download/lmx-downloads
    mirror=-
fi
printf 'catalogue:\n    format: 1\n    serial: %s\n    date: "%s"\n' "$serial" "$day" >"$body"
# Preserve vendor metadata except for the pinned Clang packages below.
# The Unix archives have one dangling llvm-ml64 symlink. Only this alias is
# omitted by tools/platforms/clang/repack.sh. The Windows ZIP is unchanged.
# tccbox wheels keep their binaries in .data/purelib until installed by pip.
awk -v site="$site_only" -v url="https://github.com/michael0xf/LMX/releases/download/lmx-downloads" '
    BEGIN {
        bytes["darwin-arm64"]=112144447; hash["darwin-arm64"]="a3a2845465c13cbcff28848740742761c7282e69e4ea1d5010e144bd62a7f2c0"
        bytes["darwin-x64"]=118194476; hash["darwin-x64"]="99aad7cfbc59417012c558e19eea8477f51b18f60d3c60eb58707607ce6b337b"
        bytes["linux-arm64"]=228780235; hash["linux-arm64"]="8c00add3c36f506b0b75f53201de3d7d5dfda03657a08ffa298cb2ac5e92711f"
        bytes["linux-x64"]=251382848; hash["linux-x64"]="be9b5ad08b00345b193ce5b6002eda6de333794dde0edc36e40d844ee2b15b4b"
    }
    /^    module:$/ {if (tool) printf "%s",row; row=""; tool=0; clang=""}
    /^        path: "tools\/xpack-clang-21[.]1[.]8-1-(darwin|linux)-(arm64|x64)[.]tar[.]gz"$/ {
        clang=$2
        sub(/^.*-1-/,"",clang); sub(/[.]tar[.]gz"$/,"",clang)
        if (!(clang in hash)) exit 2
        asset="xpack-clang-21.1.8-1-" clang "-lmx1.tar.gz"
        if (!sub(/bytes: [0-9]+\n$/, "bytes: " bytes[clang] "\n", row)) exit 2
        $0="        path: \"tools/" asset "\""
    }
    clang && /^        primary:/ {$0="        primary: \"" url "/" asset "\""}
    clang && /^        sha256:/ {$0="        sha256: \"" hash[clang] "\""}
    /^    module:$/ {wheel=0}
    /^        path: "tools\/tccbox-2025[.]10[.]27-.*[.]whl"$/ {wheel=1}
    wheel && /^        entry: "tccbox\/tcc_dist\// {
        sub(/"tccbox\//, "\"tccbox-2025.10.27.data/purelib/tccbox/")
    }
    /^    module:$/ || length(row) {row=row $0 "\n"}
    /^        kind: "tool"$/ {tool=1}
    site && /^        name: "toy"$/ {tool=1}
    END {if(tool) printf "%s",row}' "$here/modules.v2.lmx" >>"$body"
if [ "$site_only" = 0 ]; then
cmake -S third_party/lmx_c99_compact/portable -B "$work/portable" \
    -DLMX_ARCHIVES_ONLY=ON
packs=$work/portable/packages
mv "$packs/c99" "$out/"
cp "$packs/sizes.tsv" "$out/"
awk -v p="$primary" -v m="$mirror" '
    /^        path:/ {asset=$2; sub(/^"c99\//,"",asset)}
    /^        primary:/ {print "        primary: \"" p "/" asset; next}
    /^        mirror:/ {print "        mirror: \"" m "/" asset; next}
    {print}' "$packs/modules.rows" >>"$body"
dep() {
    awk -F '\t' -v name="$1" '$1==name {print name "@" $2; found=1} END {exit !found}' "$out/sizes.tsv"
}
fi
# name version kind platform needs relative-archive entry license
row() {
    asset=${6##*/}
    source2=$mirror/$asset
    if [ "$mirror" = - ]; then source2=-; fi
    size=$(wc -c <"$out/$6" | tr -d ' ')
    [ "$size" -gt 0 ] && [ "$size" -lt 1000000000 ] || fail "Invalid size for $6"
    hash=$(digest "$out/$6")
    [ "${#hash}" = 64 ] || fail "No SHA-256 for $6"
    cat >>"$body" <<ROW
    module:
        name: "$1"
        version: "$2"
        kind: "$3"
        platform: "$4"
        needs: "$5"
        bytes: $size
        path: "$6"
        primary: "$primary/$asset"
        mirror: "$source2"
        sha256: "$hash"
        license: "$8"
        lmx: 226
        archive: "${9:-zip}"
        entry: "$7"
ROW
}
# Copy only versioned source files, never adjacent build products or local
# credentials. Keep repository-relative names for sibling includes.
source_zip() (
    name=$1 entry=$2 needs=$3
    shift 3
    tree=$work/tree
    mkdir "$tree"
    git ls-files --stage -- LICENSE "$@" >"$work/index"
    cut -f2- "$work/index" >"$work/files"
    grep -Fxq "$entry" "$work/files" || fail "Missing tracked entry: $entry"
    while IFS= read -r path; do
        case "$path" in *.png|*.jpg) continue ;; *[!A-Za-z0-9_./+-]*|*..*) fail "Unsupported source path: $path" ;; esac
        [ -f "$path" ] && [ ! -L "$path" ] || fail "Missing ordinary file: $path"
        printf '%s\n' "$path"
    done <"$work/files" >"$work/sources"
    cmake -E tar cf "$work/files.tar" --format=gnutar --files-from="$work/sources"
    (cd "$tree" && cmake -E tar xf "$work/files.tar")
    archive=lmx/LMX-Source-$name-$version.zip
    cd "$tree"
    find . -type f -exec chmod 644 {} +
    # In particular the compiler wrappers pic.sh and release-cc.sh are
    # invoked directly, including in a source checkout unpacked on POSIX.
    awk '$1=="100755" {print $4}' "$work/index" >"$work/executable"
    while IFS= read -r path; do chmod 755 "$path"; done <"$work/executable"
    find . -type f -exec touch -t 200001010000.00 {} +
    find . -type f -print >"$work/paths"
    sed 's|^\./||' "$work/paths" | sort >"$work/sorted"
    zip -q -X -9 "$out/$archive" -@ <"$work/sorted"
    unzip -tqq "$out/$archive"
    row "$name" "$version" lmx any "$needs" "$archive" "$entry" MIT
    cd "$root"
    rm -rf "$tree"
)
if [ "$site_only" = 0 ]; then
# Explicit package dependencies are install-time names, never shell commands.
# sljit.defines selects kernel build flags and is distinct from the C99 source.
for dir in "$lib"/*; do
    [ -d "$dir" ] || continue
    name=${dir##*/}
    word "$name" || fail "Invalid package name: $name"
    entry=$dir/$name.lm2
    needs=-
    case "$name" in
        # The C host and its bindings belong to the Embedded SDK, built
        # by install/compact. They have no standalone api.lm2 entry.
        api) continue ;;
        catalogue|service) needs=db@$version ;;
        check) needs=$(dep cjson) ;;
        crypto) needs=$(dep libsodium) ;;
        db) needs=$(dep sqlite3) ;;
        install) needs="crypto@$version,$(dep miniz),$(dep curl)" ;;
        mcp) needs=door@$version ;;
        number) needs="$(dep decnumber),$(dep libbf)" ;;
        sljit) name=lmx-sljit; entry=$dir/sljit.defines ;;
        wwm) needs="door@$version,$(dep cjson),$(dep dyad),$(dep llhttp)" ;;
    esac
    if [ "$name" = install ]; then
        source_zip "$name" "$entry" "$needs" "$dir/" "$lib/api/" html/c-api/ \
            tools/lmx_dev/about.sh tools/lmx_dev/tool_main.c
    else
        source_zip "$name" "$entry" "$needs" "$dir/"
    fi
done
source_zip mix "$net/program.lm2" "wwm@$version,crypto@$version" \
    docs/com.mtk.map/http/app/ docs/com.mtk.map/http/shared/ docs/com.mtk.map/http/address.lm2 \
    "$net/" ":(exclude)$net/kit/" ":(exclude)$net/mcp/"
source_zip commander-src "$cmd/native/window.lm2" \
    "mix@$version,mcp@$version,db@$version,service@$version,install@$version,$(dep libvterm),$(dep decnumber)" \
    "$cmd/" "$net/kit/" ":(exclude)$cmd/native/gui/" ":(exclude)$cmd/native/player/"
source_zip commander-window-src "$cmd/native/gui/device.lm2" "commander-src@$version,$(dep miniaudio)" "$cmd/native/gui/"
source_zip player-src "$cmd/native/player/player.lm2" "$(dep miniaudio),$(dep decnumber)" \
    tools/lmx_dev/about.sh "$cmd/native/player/" "$cmd/playlist.lm2" "$cmd/native/console.lm2" "$cmd/native/tools_ui.lm2" \
    "$cmd/native/audio/" ":(glob)$cmd/native/*.h" "$cmd/native/build_options.sh" "$cmd/native/win/" "$cmd/native/mac/"
source_zip mcp-server "$net/mcp/program.lm2" "mix@$version,mcp@$version,db@$version" "$net/mcp/"
source_zip runtime-server docs/runtime_server/native/program.lm2 "commander-src@$version,mcp@$version" \
    docs/runtime_server/native/ docs/runtime_server/src/text_api.lmx
fi
# Binaries are opt-in inputs. Do not claim that a particular OS or a
# version is available just because the source for it is present.
require_member() {
    [ "$(grep -Fxc -- "$1" "$work/entries")" = 1 ] || fail "Missing or duplicate $1 in $base"
}
for file do
    case "$file" in /*) ;; *) file=$start/$file ;; esac
    [ -f "$file" ] && [ ! -L "$file" ] || fail "Missing release asset: $file"
    base=${file##*/}
    suffix=
    word "$base" || fail "Bad release filename: $base"
    [ ! -e "$out/apps/$base" ] || fail "Duplicate asset: $base"
    # The site signs its own hash-checked downloads in a private directory.
    if [ "$site_only" != 1 ] || ! ln "$file" "$out/apps/$base" 2>/dev/null; then
        cp "$file" "$out/apps/$base"
    fi
    # Non-application variants are signed, intact downloads. Format 1
    # already supports a plain file as the entry of an LMX or C99 module.
    # Do not unpack an APK or mark a foreign SDK as a host application.
    if [ "$site_only" = 1 ]; then
        name=
        kind=lmx
        case "$base" in
            LMX-Libraries-*.tar.gz) name=lmx-libraries; kind=c99; stem=${base#LMX-Libraries-} ;;
            LMX-Compact-*-android.apk) name=lmx-compact-apk; stem=${base#LMX-Compact-} ;;
            LMX-*-android.apk) name=lmx-apk; stem=${base#LMX-} ;;
            LMX-Compact-Terminal-*.zip) name=lmx-compact-terminal; stem=${base#LMX-Compact-Terminal-} ;;
            LMX-Compact-*.zip) name=lmx-compact; stem=${base#LMX-Compact-} ;;
            LMX-Loader-*.zip) name=lmx-loader; stem=${base#LMX-Loader-} ;;
            LMX-Embedded-*.zip) name=lmx-embedded; stem=${base#LMX-Embedded-} ;;
            LMX-Preview-*.zip) name=lmx-preview; stem=${base#LMX-Preview-} ;;
        esac
        if [ -n "$name" ]; then
            if [ "$kind" = c99 ]; then
                rev=${stem%.tar.gz}
                platform=any
                gzip -t "$out/apps/$base"
            else
                stem=${stem%.*}
                rev=$(printf '%s\n' "$stem" | sed -nE 's/^([0-9]+(-abi1)?-r[0-9]+)-.+$/\1/p')
                platform=${stem#"$rev"-}
                case "$platform" in
                    linux-x86_64) platform=linux-x86_64-gnu ;;
                    windows-x64) platform=windows-x86_64 ;;
                    windows-nt4-x86) platform=windows-i686 ;;
                    freedos-x86) platform=freedos-i386 ;;
                esac
                unzip -tqq "$out/apps/$base"
                if unzip -Z1 "$out/apps/$base" | grep -Eq '(^|/)TEST-ONLY[.]txt$' && [ "${LMX_TEST_RELEASE:-0}" != 1 ]; then
                    fail "Test archive in a production catalogue: $base"
                fi
            fi
            word "$rev" && word "$platform" || fail "Invalid package version or platform: $base"
            row "$name" "$rev" "$kind" "$platform" - "apps/$base" "$base" "MIT + notices" file
            continue
        fi
    fi
    unzip -tqq "$out/apps/$base"
    unzip -Z1 "$out/apps/$base" >"$work/entries"
    system=
    if grep -Fxq LMX/PACKAGE.LMX "$work/entries"; then
        # A self-described ZIP does not need a platform-specific naming rule.
        # Parse four data fields. Never evaluate a release as shell or LMX.
        [ "$(grep -Fxc LMX/PACKAGE.LMX "$work/entries")" = 1 ] || fail "Duplicate descriptor: $base"
        unzip -p "$out/apps/$base" LMX/PACKAGE.LMX | head -c 1025 >"$work/descriptor"
        [ "$(wc -c <"$work/descriptor")" -le 1024 ] || fail "Oversized descriptor: $base"
        awk -F '"' '
            NR==1 && $0=="package:" { next }
            NR==2 && $1=="    name: " && NF==3 && $3=="" { name=$2; next }
            NR==3 && $1=="    version: " && NF==3 && $3=="" { rev=$2; next }
            NR==4 && $1=="    platform: " && NF==3 && $3=="" { platform=$2; next }
            NR==5 && $1=="    entry: " && NF==3 && $3=="" { entry=$2; next }
            { bad=1 }
            END {
                if (bad || NR!=5 || name=="" || rev=="" || platform=="" || entry=="" ||
                    name rev platform entry ~ /[^a-zA-Z0-9_+.\/-]/) exit 1
                print name, rev, platform, entry
            }' "$work/descriptor" >"$work/package" || fail "Invalid descriptor: $base"
        read -r name rev platform entry <"$work/package"
        word "$name" && word "$platform" || fail "Invalid package name or platform: $base"
        case "$entry" in /*|*..*|*//*|*/|./*|*/./*) fail "Invalid entry: $entry" ;; esac
    else
        case "$base" in
            *-linux-x86_64.zip) system=linux-x86_64; platform=linux-x86_64-gnu ;;
            *-linux-musl-x86_64.zip) system=linux-musl-x86_64; platform=linux-x86_64-musl ;;
            *-linux-arm64-gnu.zip) system=linux-arm64-gnu; platform=linux-arm64-gnu ;;
            *-linux-arm64.zip) system=linux-arm64; platform=linux-arm64-gnu ;;
            *-windows-x64.zip) system=windows-x64; platform=windows-x86_64; suffix=.exe ;;
            *-macos-arm64.zip) system=macos-arm64; platform=macos-arm64 ;;
            *-macos-x86_64.zip) system=macos-x86_64; platform=macos-x86_64 ;;
            *) fail "Unknown platform: $base" ;;
        esac
        stem=${base%-$system.zip}
        case "$stem" in
            LMX-Terminal-[0-9]*) name=lmx-terminal; rev=${stem#LMX-Terminal-}; entry=LMX/lmx ;;
            LMX-[0-9]*) name=lmx; rev=${stem#LMX-}; entry=LMX/lmx ;;
            LMX-Commander-Window-*) name=commander-window; rev=${stem#LMX-Commander-Window-}; entry=LMX-Commander/mix ;;
            LMX-Commander-*) name=commander; rev=${stem#LMX-Commander-}; entry=LMX-Commander/mix ;;
            LMX-Player-*) name=player; rev=${stem#LMX-Player-}; entry=lmx_player ;;
            LMX-Compact-*) name=loader; rev=${stem#LMX-Compact-}; entry=LMX/lmx ;;
            LMX-Loader-*) name=loader; rev=${stem#LMX-Loader-}; entry=LMX-Loader/lmx-loader ;;
            LMX-Embedded-*) name=embedded; rev=${stem#LMX-Embedded-}; entry=LMX-Embedded/check ;;
            LMX-Tool-*) name=lmx-tool; rev=${stem#LMX-Tool-}; entry=LMX-Tool/lmx ;;
            *) fail "Unrecognised program: $base" ;;
        esac
    fi
    word "$rev" || fail "Invalid version: $rev"
    if grep -Eq '(^|/)TEST-ONLY[.]txt$' "$work/entries" && [ "${LMX_TEST_RELEASE:-0}" != 1 ]; then
        fail "Test archive in a production catalogue: $base"
    fi
    if [ -n "$system" ] && { [ "$name" = lmx ] || [ "$name" = lmx-terminal ]; }; then
        kit=LMX
        case "$system" in
            macos-*)
                # macos_launch.sh moves the kit into the application bundle.
                # The executable next to the bundle implements the CLI.
                if grep -Eq '^(lmx$|LMX Commander[.]app/)' "$work/entries"; then
                    entry=lmx
                    kit="LMX Commander.app/Contents/Resources"
                    require_member "LMX Commander.app/Contents/Info.plist"
                    require_member "LMX Commander.app/Contents/MacOS/LMX Commander"
                    require_member "$kit/lmx"
                fi ;;
        esac
        for component in terminal/lmx client/lmx tree/lmx pair/lmx-pair check/lmx; do
            require_member "$kit/$component$suffix"
            require_member "$kit/$component.lmx"
        done
        if grep -Fq "$kit/window/" "$work/entries"; then
            require_member "$kit/window/lmx$suffix"
            require_member "$kit/window/lmx.lmx"
        fi
    fi
    require_member "$entry$suffix"
    if [ -n "$system" ] && [ "$name" = commander-window ]; then
        grep -Fxq "LMX-Commander/window/lmx_commander$suffix" "$work/entries" || fail "No window in $base"
    fi
    needs=-
    if [ "$name" = lmx-tool ]; then
        # Resolve the matching native compiler from this signed catalogue, never PATH.
        gcc_version=$(awk -F '"' -v target="$platform" '
            /^    module:$/ {name=version=kind=""}
            /^        name:/ {name=$2}
            /^        version:/ {version=$2}
            /^        kind:/ {kind=$2}
            /^        platform:/ && $2==target && name=="gcc" && kind=="tool" {gcc=version}
            END {print gcc}' "$body")
        word "$gcc_version" || fail "No GCC package for lmx-tool on $platform."
        needs=gcc@$gcc_version
    fi
    row "$name" "$rev" app "$platform" "$needs" "apps/$base" "$entry$suffix" "MIT + notices"
    # Each static x86-64 release serves both Linux catalogues. Older archives
    # with the same suffix may require glibc, so check the musl notice too.
    if [ "$system" = linux-x86_64 ] && grep -Fxq LMX/licenses/musl.txt "$work/entries"; then
        case "$name" in
            lmx|lmx-terminal|loader) row "$name" "$rev" app linux-x86_64-musl - "apps/$base" "$entry$suffix" "MIT + notices" ;;
        esac
    fi
    # The standalone ARM64 Commander is statically linked. Other ARM64
    # products are native glibc builds and have no implicit musl variant.
    if [ "$system" = linux-arm64 ] && { [ "$name" = commander ] || [ "$name" = lmx ]; }; then
        row "$name" "$rev" app linux-arm64-musl - "apps/$base" "$entry$suffix" "MIT + notices"
    fi
done
# The consumer has fixed limits. Reject ambiguous or dangling records before
# handing any bytes to the publisher, including names shared by C99 and LMX.
awk '
    $1=="name:" {name=$2; count++}
    $1=="version:" {id=name "@" $2; gsub(/"/,"",id); known[id]=1}
    $1=="platform:" {if (seen[id,$2]++) {print "Duplicate:",id,$2; bad=1}}
    $1=="needs:" && $2!="\"-\"" {gsub(/"/,"",$2); n=split($2,a,","); for(i=1;i<=n;i++) need[a[i]]=1}
    END {
        for (id in need) if (!(id in known)) {print "Missing dependency:",id; bad=1}
        if (count>1024 || count<1) bad=1
        if (bad) exit 2
        print count, "records"
    }' "$body"
[ "$(wc -c <"$body")" -le 1048437 ] || fail 'List exceeds 1 MiB including signature.'
(
    cd "$out"
    for path in modules.unsigned sizes.tsv c99/* lmx/* apps/*; do
        [ -f "$path" ] || continue
        hash=$(digest "$path")
        printf '%s  %s\n' "$hash" "$path"
    done >SHA256SUMS
)
[ ! -e "$dest" ] && [ ! -L "$dest" ] || fail 'Destination appeared during preparation.'
mv "$out" "$dest"
printf 'For the publisher: %s/modules.unsigned\n' "$dest"
