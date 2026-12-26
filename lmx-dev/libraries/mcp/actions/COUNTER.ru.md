# Один счётчик для двух клиентов

[English](COUNTER.en.md) · [Пакет mcp](../README.md)

Пусть агент запишет число 42 через MCP, а второй клиент прочитает его
через текстовый API LMX. Оба обращаются к одному экземпляру программы.

## Программа

В [модуле счётчика](check/counter.lm2) две строки с `add\tool` задают оба действия.

```lm2
include: "<cJSON.h>"
include: "actions.lm2"

AppActions:
    value :int 0
    table:
        fill:
            McpActions.add\tool("get" "AppActions.action.run" "Read the counter" "" 0)
            McpActions.add\tool("set" "AppActions.action.run" "Set the counter" "value:i" 1)
    action:
        name :@char
        args :@c.cJSON
        return: @c.cJSON
        run:
            if: c.strcmp(name "set") = 0
                item :@c.cJSON c.cJSON_GetObjectItemCaseSensitive(args "value")
                AppActions\value := item\valueint
            result :@c.cJSON c.cJSON_CreateObject()
            c.cJSON_AddNumberToObject(result "value" AppActions\value)
            return: result
```

У `get` нет аргументов. Для `set` поле `value:i` требует целого числа,
а последняя `1` требует права записи. Пакет проверяет запрос и передаёт
владельцу письмо с одноразовым номером запроса. Только владелец меняет `value`.
Оба действия возвращают текущее число.

В [точке входа](check/program.lm2) одна строка — `mcp.agent\run()`.

## Запуск в Linux

В Bash из корня проекта задайте в `TOOL` абсолютный путь к инструменту
[из seed](../../../../seed/README.md). Понадобятся TinyCC, Python 3 и curl.
Команда соберёт программу и проверит её с двумя временными ключами.

```bash
OUT=$(mktemp -d)/counter
sh lmx-dev/libraries/mcp/actions/check.sh "$TOOL" "$OUT"
```

Теперь запустите свой экземпляр в том же терминале. Новые ключи останутся
в переменных окружения. Программа напечатает местный адрес с выбранным портом.

```bash
export LMX_MCP_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(24))')
export LMX_MCP_WRITE_TOKEN=$(python3 -c 'import secrets; print(secrets.token_hex(24))')
coproc APP { cd "$OUT" && exec ./product/lmx; }
read -r URL <&"${APP[0]}"
echo "$URL"
```

Клиенту MCP с транспортом Streamable HTTP передайте этот адрес и заголовок
`Authorization: Bearer …` с ключом чтения `LMX_MCP_TOKEN`. Клиент увидит
`get` и `catalogue`. Ключ `LMX_MCP_WRITE_TOKEN` откроет ещё и `set`.
По запросу `catalogue` с параметром `query`, равным `AppActions.action.run`, агент
найдёт в каталоге сборки доступные ему действия этого метода.

## Проверка в том же терминале

Отправьте вызов MCP с ключом записи. В `structuredContent` вернётся `{"value":42}`.

```bash
curl --noproxy '*' -fsS "$URL" \
  -H "Authorization: Bearer $LMX_MCP_WRITE_TOKEN" -H 'Content-Type: application/json' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"set","arguments":{"value":42}}}'
```

Прочитайте счётчик с ключом чтения через тот же адрес. В ответе будет число 42.

```bash
curl --noproxy '*' -fsS "$URL" \
  -H "Authorization: Bearer $LMX_MCP_TOKEN" -H 'Content-Type: application/lmx' --data-binary @- <<'LMX'
message:
    id: "read"
    expression:
        invoke:
            method: "tools/call"
            params:
                name: "get"
LMX
```

Завершите программу командой `kill "$APP_PID"`. При следующем запуске
значение снова будет равно нулю.
