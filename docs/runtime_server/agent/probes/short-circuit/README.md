# Два вызова с отказом в одном условии

В коротком вычислении `||` второй вызов может не понадобиться. В ядре 218
переводчик отказывает ещё до запуска. В проверках обычных программ такие
вызовы стоят в отдельных `if`.

```sh
p=docs/runtime_server/agent/probes/short-circuit
out=$(mktemp -d)
MODULES="$p/probe.lm2" PROGRAM="$p/program.lm2" \
    sh docs/com.mtk.map/http/app/check/build.sh "$TOOL" "$out/build"
cat "$out/build/tool.out"
```

Ожидаемая диагностика 218 в `ShortCircuit\start\run` — `throws expression (a call that can fail where the expression may leave it uncomputed) read`, код Tool 15.
