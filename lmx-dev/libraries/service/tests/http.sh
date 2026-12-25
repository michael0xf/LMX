# Shared curl harness. Source after resolving bin, before using a disposable database.
work=$(mktemp -d)
pid=
cleanup() {
    if [ -n "$pid" ]; then
        kill "$pid" 2>/dev/null || :
        wait "$pid" 2>/dev/null || :
    fi
    rm -rf "$work"
}
trap cleanup EXIT
trap 'exit 1' INT TERM HUP
cd "$work"
start() {
    : >port
    "$bin" >port &
    pid=$!
    n=0
    while [ ! -s port ]; do
        kill -0 "$pid" && [ "$n" -lt 100 ] || { echo "no listener" >&2; exit 1; }
        sleep 0.1
        n=$((n + 1))
    done
    base="http://127.0.0.1:$(head -1 port | tr -d '\r')"
}
request() {
    code=$1 path=$2
    shift 2
    status=$(curl -sS --noproxy '*' --max-time 10 -w '%{http_code}' -D headers -o response "$@" "$base$path")
    printf '%s %s %s\n' "$status" "$path" "$(cat response)"
    [ "$status" = "$code" ] || exit 1
}
stop() {
    request 200 /finish -X POST
    wait "$pid"
    pid=
}
