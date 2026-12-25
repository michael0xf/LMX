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
    : >listener.log
    "$bin" >port 2>listener.log &
    pid=$!
    n=0
    # the wait ends at once when the port is printed; a service that has ended gives up at once, with its last lines;
    # otherwise after 60 seconds (600 steps of 0.1 s)
    while [ ! -s port ]; do
        kill -0 "$pid" 2>/dev/null && [ "$n" -lt 600 ] || { echo "no listener" >&2; tail -n 20 listener.log >&2; exit 1; }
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
