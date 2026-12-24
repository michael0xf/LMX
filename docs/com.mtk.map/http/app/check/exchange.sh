#!/bin/sh
# Requests and answers over the loopback: exchange.sh SITE, SITE the application that build.sh built. It is started, asked and told to finish; exit 0 where every answer
# and its own exit are as site.lm2 writes them.
set -u
SITE=$1
PORTFILE=$(dirname "$SITE")/port
: > "$PORTFILE"
"$SITE" > "$PORTFILE" &
PID=$!
n=0
while [ ! -s "$PORTFILE" ] && [ $n -lt 100 ]; do sleep 0.1; n=$((n + 1)); done
PORT=$(head -n 1 "$PORTFILE" | tr -d '\r')
[ -n "$PORT" ] || { echo "the application told no port"; kill $PID 2> /dev/null; exit 3; }
HELLO=$(curl -s --noproxy '*' --max-time 10 "http://127.0.0.1:$PORT/hello?name=loop")
BACK=$(curl -s --noproxy '*' --max-time 10 --data-binary 'over the loopback' "http://127.0.0.1:$PORT/echo")
END=$(curl -s --noproxy '*' --max-time 10 -X POST "http://127.0.0.1:$PORT/finish")
[ "$END" = finished ] || kill $PID 2> /dev/null
wait $PID
CODE=$?
echo "port $PORT; hello: $HELLO; echo: $BACK; finish: $END; exit $CODE"
[ "$HELLO" = loop ] && [ "$BACK" = 'over the loopback' ] && [ "$END" = finished ] && [ $CODE = 0 ]
