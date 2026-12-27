#!/bin/sh
# Exercise the packaging gate without opening a real session or a database.
set -eu
here=$(cd "$(dirname "$0")/.." && pwd -P)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
trap 'exit 1' HUP INT TERM
kit="$work/LMX Commander"
mkdir -p "$kit/licenses" "$kit/terminal"
app="$kit/terminal/lmx_commander"
cat > "$app" <<'CHECK'
#!/bin/sh
set -eu
[ "$#" = 1 ] && [ "$1" = --db-clients ] || exit 2
[ -z "${LMX_TEST_MARKER:-}" ] && [ "$PATH" = /nonexistent ] || exit 3
[ -d "$HOME" ] && [ "$LMX_KIT_HOME" = "$HOME/profile" ] || exit 4
[ "$TERM" = dumb ] || exit 5
echo 'MySQL Trilogy 1, PostgreSQL libpq 17, MongoDB 2'
CHECK
chmod +x "$app"
export LMX_TEST_MARKER=outer
check() { sh "$here/check-db.sh" "$kit"; }
reject() {
    if check >"$work/output" 2>&1; then
        echo "Packager accepted $1" >&2
        exit 1
    fi
}
reject 'missing notices'
echo notices >"$kit/licenses/DB-NOTICES.txt"
check
echo 'exit 9' >>"$app"
reject 'failed offline probe with correct version string'
printf '%s\n' '#!/bin/sh' 'echo "MySQL Trilogy 1, PostgreSQL libpq 17"' >"$app"
reject 'missing MongoDB'
grep -Fq 'Missing database clients' "$work/output"
echo 'PASS full kit client checks and profile isolation.'
