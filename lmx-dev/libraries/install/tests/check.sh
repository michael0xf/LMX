#!/bin/sh
# From the repository root. Only loopback, a new test key, a private HOME
# and temporary compiler inputs. Never use or update a publisher's key.
set -eu
unset LMX_APP_DIR
[ "$#" = 1 ] || { echo "Usage: sh $0 TOOL" >&2; exit 2; }
umask 077
tool=$(cd "$(dirname "$1")" && pwd -P)/$(basename "$1")
repo=$PWD
lib=$repo/lmx-dev/libraries
pkg=$lib/install
work=$(mktemp -d "${TMPDIR:-/tmp}/lmx-install.XXXXXXXX")
server=
cleanup() {
    if [ -n "$server" ]; then
        kill "$server" 2>/dev/null || :
        wait "$server" 2>/dev/null || :
    fi
    rm -rf "$work"
}
trap cleanup EXIT
trap 'exit 1' INT HUP TERM
cd "$work"
work=$(pwd -P)
. "$pkg/tests/ca.sh"
python3 "$pkg/tests/https_fixture.py" --serve >tls-server.log 2>&1 &
server=$!
n=0
until [ -s origin ]; do
    n=$((n + 1))
    [ "$n" -lt 12 ] && kill -0 "$server" 2>/dev/null || { cat tls-server.log >&2; exit 1; }
    sleep 1
done
origin=$(cat origin)
hex() { od -An -v -tx1 | tr -d ' \n'; }
openssl genpkey -algorithm ED25519 -out signing.pem
openssl pkey -in signing.pem -pubout -outform DER -out public.der
tail -c 32 public.der | hex >test.pub
printf '\n' >>test.pub

path=lmx-dev/libraries/toy/toy.lm2
mkdir -p 'test home' "local files/$(dirname "$path")" "damaged/$(dirname "$path")" \
    server/primary/release-1 server/mirror/v1 server/primary/main server/mirror/main \
    older newer future tampered fallback conflict
cp "$repo/$path" "local files/$path"
sed 's/base :int 40$/base :int 41/' "$repo/$path" >"local files/toy2.lm2"
cp "local files/toy2.lm2" "damaged/$path"
for d in server/primary/release-1 server/mirror/v1 server/primary/main server/mirror/main; do
    cp "$repo/$path" "$d/toy.lm2"
done
row() {
    artifact="local files/$4"
    openssl dgst -sha256 -binary "$artifact" >hash
    cat <<EOF
    module:
        name: "$1"
        version: "$2"
        kind: "lmx"
        platform: "$3"
        needs: "-"
        bytes: $(wc -c <"$artifact" | tr -d ' ')
        path: "$4"
        primary: "$origin/primary/release-$2/toy.lm2"
        mirror: "$origin/mirror/v$2/toy.lm2"
        sha256: "$(hex <hash)"
        license: "MIT"
        lmx: $5
        archive: "file"
        entry: "toy.lm2"
EOF
}
signed() {
    {
        printf 'catalogue:\n    format: %s\n    serial: %s\n    date: "2026-12-27"\n' "$2" "$1"
        row toy 1 any "$path" 225
        row elsewhere 1 unknown-platform "$path" 225
        row toy 1 unknown-platform toy2.lm2 225 | sed 's/kind: "lmx"/kind: "app"/'
        row newkernel 1 any "$path" 999999
        # A newer catalogue need not include the legacy lmx field.
        if [ "$1" != 1 ]; then row toy "$1" any toy2.lm2 225 | sed '/^        lmx:/d'; fi
    } >unsigned
    openssl pkeyutl -sign -inkey signing.pem -rawin -in unsigned -out signature
    { printf '# ed25519 '; hex <signature; printf '\n'; cat unsigned; } >"$3"
}
signed 1 1 older/modules.lmx
signed 2 1 newer/modules.lmx
signed 3 1 server/mirror/modules.lmx
signed 4 1 primary.lmx
signed 5 1 fallback/modules.lmx
signed 6 2 future/modules.lmx
# Another valid document reusing serial 2, with different contents.
sed -e '1d' -e 's/serial: 5/serial: 2/' fallback/modules.lmx >unsigned
openssl pkeyutl -sign -inkey signing.pem -rawin -in unsigned -out signature
{ printf '# ed25519 '; hex <signature; printf '\n'; cat unsigned; } >conflict/modules.lmx
sed 's/serial: 5/serial: 9/' fallback/modules.lmx >tampered/modules.lmx
rm -f signing.pem
# The two working copies move on, independently of their published versions.
cp "local files/toy2.lm2" server/primary/main/toy.lm2
cp "local files/toy2.lm2" server/mirror/main/toy.lm2

# In this test binary the two source addresses are constants on loopback.
cat >local.h <<EOF
#define LI_GITHUB "$origin/primary/modules.lmx"
#define LI_GITLAB "$origin/mirror/modules.lmx"
EOF
cat >test-cc <<'EOF'
#!/bin/sh
exec "$TEST_COMPILER" -include "$TEST_HEADER" "$@"
EOF
chmod +x test-cc
suffix=
case $(uname -s) in
    Darwin) compiler=clang ;;
    MINGW*|MSYS*|CYGWIN*) compiler=tcc; suffix=.exe ;;
    *) compiler=tcc ;;
esac
cd "$repo"
TEST_COMPILER="${CC:-$compiler}" TEST_HEADER="$work/local.h" CC="$work/test-cc" \
INSTALL_LIST="$work/older/modules.lmx" INSTALL_PUB="$work/test.pub" \
    sh "$pkg/build.sh" "$tool" "$work/loader"
# Do not run a fixture built without its loopback addresses.
for host in primary mirror; do
    LC_ALL=C grep -aFq "$origin/$host/modules.lmx" "$work/loader/product/lmx$suffix" || exit 2
done
if [ -z "$suffix" ]; then
    CC="${CC:-$compiler}" sh "$lib/check/build.sh" "$tool" "$work/driver" \
        'LoaderCheck.start\run()' "$pkg/tests/loader_check.lm2"
    profile="$work/test home"
    loader="$work/loader/product/lmx"
    roots="$work/ca.pem"
else
    # Windows omits the POSIX live-terminal part of check/build.sh.
    # The scenario and check.command are identical.
    d=$work/driver
    mkdir -p "$d/src/modules" "$d/src/check" "$d/product"
    cp "$pkg/tests/loader_check.lm2" "$d/src/modules/"
    cp "$lib/check/check.lm2" "$d/src/check/"
    sed 's/packages: modules/packages: modules check/' \
        docs/com.mtk.map/validation/native/recipe.lm2 >"$d/recipe.lm2"
    printf '%s\n' 'LoaderCheck.start\run()' >"$d/program.lm2"
    "$tool" "$d/recipe.lm2" "$d/src" "$d/program.lm2" "$d/product"
    . tools/lmx_dev/target_row.sh
    lmx_target "$tool.build" "${ATOMIC:-}"
    json=$repo/third_party/lmx_c99_compact/vendor/cjson
    "${CC:-$compiler}" $CFLAGS -I"$lib/process" -I"$json" -o "$d/product/lmx.exe" \
        "$d/product/lmx.c" "$lib/process/process.c" "$json/cJSON.c" $LIBS
    profile=$(cygpath -w "$work/test home")
    loader=$(cygpath -w "$work/loader/product/lmx.exe")
    roots=$(cygpath -w "$work/ca.pem")
fi
cd "$work"
HOME="$profile" USERPROFILE="$profile" CHECK_LOADER="$loader" CURL_CA_BUNDLE="$roots" \
NO_PROXY='*' no_proxy='*' PATH='' "$work/driver/product/lmx$suffix"
test -d "$work/loader/product/data/modules"
test ! -e "$work/test home/.lmx-modules"
