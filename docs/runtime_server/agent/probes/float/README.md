# Дробное значение в `throw` на ядре 218

Метод `check` передаёт число 2.5 в исключении `Invalid`. Обработчик
принимает его в `value :double` и проверяет значение. Оба варианта
используют одну точку входа и обходятся без пакета агента.

В `probe.lm2` написано `throw: Invalid(2.5)`. В `control.lm2` та же
константа сначала присваивается локальной переменной `part :double`,
а метод передаёт её через `throw: Invalid(part)`.

Для проверки из корня проекта укажите путь к инструменту 218 в `TOOL`
и компилятор в `CC`.

```sh
p=docs/runtime_server/agent/probes/float
out=$(mktemp -d)
build=docs/com.mtk.map/http/app/check/build.sh
MODULES="$p/probe.lm2" PROGRAM="$p/program.lm2" \
  sh "$build" "$TOOL" "$out/probe" || cat "$out/probe/tool.out"
MODULES="$p/control.lm2" PROGRAM="$p/program.lm2" \
  sh "$build" "$TOOL" "$out/control" &&
  (cd "$out/control" && ./product/lmx)
echo "$?"
```

При проверке в Linux инструмент 218 завершил сборку `probe.lm2`
с сообщением `tool: exit 10`. Контрольный вариант собрался и вернул 0.
Код 1 означает, что управление не попало в `catch`, а код 2 означает,
что полученное значение отличается от 2.5.
