#!/bin/sh
# Linux demo. Only launch processes, provision their keys and submit messages.
# No credentials in argv, no shared data files between services.
set -eu
umask 077
[ "$#" = 1 ] || { echo "usage: sh start.sh BUILD_DIRECTORY" >&2; exit 2; }
build=$(realpath "$1")
tree=$build/tree/product/lmx
client=$build/client/lmx
if [ ! -x "$client" ] || [ ! -f "$client.lmx" ]; then client=$tree; fi
for exe in "$tree" "$build"/business/orders/product/lmx "$build"/business/stock/product/lmx "$build"/commander/lmx_commander; do
    [ -x "$exe" ] && [ -f "$exe.lmx" ] || { echo "Missing $exe or its .lmx" >&2; exit 2; }
done
unset LMX_TREE_MODE LMX_TREE_AGENT LMX_TREE_AGENT_KEYS LMX_TREE_TOKEN LMX_WWM_TREE LMX_WWM_ROLES \
    LMX_MIX_MODE LMX_MIX_KEYS LMX_MIX_DATA LMX_MIX_PORT LMX_MIX_IP \
    LMX_WWM_SEALED LMX_WWM_PEERS LMX_WWM_LINKS LMX_WWM_PARENT \
    LMX_TREE_JOURNAL_KEYS LMX_TREE_JOURNAL_DATA
ip=127.0.0.1
root_ip=127.0.0.1
unset LMX_TREE_CHANNEL LMX_TREE_AGENT_CHANNEL LMX_TREE_ROLES
export LMX_WWM_LOCAL=1
base=$(mktemp -d /tmp/lmx-tree.XXXXXXXX)
children=
cleanup() {
    trap - 0
    trap '' HUP INT TERM
    for pid in $children; do kill "$pid" 2>/dev/null || :; done
    for pid in $children; do wait "$pid" 2>/dev/null || :; done
    rm -rf "$base"
}
trap cleanup 0
trap 'exit 130' HUP INT TERM
key() {
    random=$(od -An -N24 -tx1 /dev/urandom | tr -d ' \n')
    [ "${#random}" = 48 ] || exit 1
    printf '%s' "$random"
}
# Each service announces the actual bound port, never a guessed one.
ready() {
    tries=0
    while [ ! -s "$base/$1/port" ]; do
        if [ "$tries" -ge 120 ] || ! kill -0 "$2" 2>/dev/null; then
            echo "$1 did not start" >&2
            return 1
        fi
        sleep 1
        tries=$((tries+1))
    done
    IFS= read -r port <"$base/$1/port"
    case "$port" in ''|*[!0-9]*) return 1 ;; esac
    [ "$port" -gt 0 ] && [ "$port" -le 65535 ]
}
# Arguments to this shell function never go into an external env(1) command.
start_node() {
    mkdir "$base/$1"
    (
        cd "$base/$1"
        export LMX_WWM_SERVICE="$1" LMX_WWM_TOKEN="$2" LMX_WWM_PEERS="$3" \
               LMX_WWM_LINKS="$4" LMX_WWM_PORT=0 LMX_WWM_BIND="$ip"
        case "$1" in
            orders|stock) exec "$build/business/$1/product/lmx" ;;
            root) export LMX_WWM_SEALED=secure LMX_WWM_BIND="$root_ip" LMX_WWM_ROLES=bob=edit,agent=suggest ;;
        esac
        export LMX_TREE_MODE=node LMX_WWM_TREE=1
        exec "$tree"
    ) </dev/null >"$base/$1/port" &
    node_pid=$!
    children="$node_pid $children"
    ready "$1" "$node_pid"
}
admin() {
    LMX_TREE_MODE=admin LMX_TREE_IP=${3:-$ip} LMX_TREE_PORT=$1 LMX_TREE_TOKEN=$2 "$client"
}
# Validate startup replies without logging private data.
confirmed() {
    awk -v count="$1" -v target="$2" '
        !/"ok"[[:space:]]*:[[:space:]]*true/ { failed=1 }
        END { if (failed || NR != count) { print target " setup failed"; exit 1 } }
    ' >&2
}

echo "Preparing disposable Mix owners on $ip ..."
mkdir "$base/secure" "$base/data"
for actor in 1 2 3 4 5; do
    mkdir "$base/$actor"
    LMX_MIX_MODE=keygen LMX_MIX_KEYS="$base/$actor" "$tree"
    cp "$base/$actor/public" "$base/1/$actor.pub"
    if [ "$actor" != 1 ]; then cp "$base/1/public" "$base/$actor/1.pub"; fi
done
LMX_MIX_MODE=init LMX_MIX_KEYS="$base/1" LMX_MIX_DATA="$base/data" "$tree"
(
    cd "$base/secure"
    export LMX_MIX_MODE=owner LMX_MIX_KEYS="$base/1" LMX_MIX_DATA="$base/data" LMX_MIX_IP=$ip LMX_MIX_PORT=0
    exec "$tree"
) </dev/null >"$base/secure/port" &
secure_pid=$!
children=$secure_pid
ready secure "$secure_pid"
secure=$port
LMX_MIX_MODE=client LMX_MIX_KEYS="$base/1" LMX_MIX_IP=$ip LMX_MIX_PORT=$secure "$tree" <<'SECURE' | confirmed 5 secure
{"id":"grant2","op":"grant","subject":2,"mask":3}
{"id":"first","op":"open","position":0,"bias":"left"}
{"id":"before","op":"edit","cursor":"c1","baseRevision":0,"remove":0,"cells":["Private one"]}
{"id":"after","op":"edit","cursor":"c1","baseRevision":1,"remove":1,"cells":["Private two"]}
{"id":"release","op":"close","cursor":"c1"}
SECURE

# Order, stock, Commander and desk each authenticate their own upstream.
to_orders=$(key)
to_stock=$(key)
to_desk=$(key)
to_commander=$(key)
editor=$(key)
agent=$(key)
start_node orders "$(key)" "root=$to_orders" ""
orders=$port
start_node stock "$(key)" "root=$to_stock" ""
stock=$port
desk_owner=$(key)
start_node desk "$desk_owner" "commander=$to_desk" ""
desk=$port
admin "$desk" "$desk_owner" <<'DESK' | confirmed 3 desk
{"id":"deskOpen","op":"open","position":0}
{"id":"deskSeed","op":"edit","cursor":"c1","baseRevision":0,"remove":0,"cells":["Task zero"]}
{"id":"deskClose","op":"close","cursor":"c1"}
DESK
commander_owner=$(key)
start_node commander "$commander_owner" "root=$to_commander" "desk=$ip:$desk/$to_desk"
commander=$port
admin "$commander" "$commander_owner" <<'COMMANDER' | confirmed 1 commander
{"id":"linkDesk","op":"attach","target":"desk"}
COMMANDER
LMX_TREE_MODE=layout LMX_TREE_IP=$ip LMX_TREE_PORT=$commander LMX_TREE_TOKEN=$commander_owner "$client" <"$build/commander/layout.lmx"
root_owner=$(key)
# The secure placeholder carries no usable identity or link to a private key.
links="orders=$ip:$orders/$to_orders,stock=$ip:$stock/$to_stock,secure=$ip:$secure/unused-placeholder,commander=$ip:$commander/$to_commander"
start_node root "$root_owner" "bob=$editor,agent=$agent" "$links"
root=$port
root_pid=$node_pid
admin "$root" "$root_owner" "$root_ip" <<'ROOT' | confirmed 5 root
{"id":"linkOrders","op":"attach","target":"orders"}
{"id":"linkStock","op":"attach","target":"stock"}
{"id":"linkSecure","op":"attach","target":"secure"}
{"id":"linkCommander","op":"attach","target":"commander"}
{"id":"sharedText","op":"create","profile":"lmx","pageBytes":16,"text":"a :int 1\nb :int 2"}
ROOT

# Data only. Do not execute the build path or credentials as shell source.
for launcher in commander-1 commander-2 agent; do
    case "$launcher" in
        commander-1) token=$root_owner ;;
        commander-2) token=$editor ;;
        agent) token=$agent ;;
    esac
    printf '%s\n' "$build" "$root" "$secure" "$token" "$root_ip" >"$base/$launcher.settings"
    chmod 600 "$base/$launcher.settings"
    cat >"$base/$launcher" <<'CLIENT'
#!/bin/sh
set -eu
base=$(cd "$(dirname "$0")" && pwd)
{
    IFS= read -r build
    IFS= read -r LMX_TREE_PORT
    IFS= read -r LMX_MIX_PORT
    IFS= read -r LMX_TREE_TOKEN
    IFS= read -r LMX_TREE_IP
} <"$base/${0##*/}.settings"
unset LMX_TREE_CHANNEL LMX_TREE_AGENT_CHANNEL LMX_TREE_ROLES
export LMX_WWM_LOCAL=1
export LMX_TREE_PORT LMX_TREE_TOKEN LMX_MIX_PORT LMX_TREE_IP LMX_MIX_IP=127.0.0.1
export LMX_TREE_CLIENT="$build/client/lmx" LMX_MIX_CLIENT="$build/tree/product/lmx"
if [ ! -x "$LMX_TREE_CLIENT" ]; then LMX_TREE_CLIENT=$LMX_MIX_CLIENT; fi
unset LMX_TREE_MODE LMX_TREE_AGENT LMX_TREE_AGENT_KEYS LMX_MIX_MODE LMX_MIX_KEYS LMX_MIX_DATA
case "${0##*/}" in
    agent) unset LMX_MIX_PORT LMX_MIX_IP LMX_MIX_CLIENT
           export LMX_TREE_MODE=agent; exec "$LMX_TREE_CLIENT" ;;
    commander-1) export LMX_MIX_KEYS="$base/1" ;;
    commander-2) export LMX_MIX_KEYS="$base/2" ;;
    *) exit 2 ;;
esac
exec "$build/commander/lmx_commander"
CLIENT
    chmod 700 "$base/$launcher"
done
printf 'Mix ready at %s:%s\n' "$root_ip" "$root"
printf 'In two other terminals run these commands, then press Alt+N in each Commander:\n'
printf '  sh %s/commander-1\n  sh %s/commander-2\n' "$base" "$base"
printf 'Select row 4 and press F4 in both Commanders. F7 accepts a suggestion, F8 rejects it.\n'
printf 'Agent on stdin (one JSON object per line): sh %s/agent\n' "$base"
printf 'Stop here with Ctrl+C to remove demo data, credentials and launchers.\n'
wait "$root_pid"
