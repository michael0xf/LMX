# Правка Mix с Windows через Linux на macOS

Windows служит редактором, Linux — корнем `root`, macOS — владельцем
документа `desk`. У каждого участника своя пара ключей. Начните с пустого дерева.
Журнал в этом примере выключен, документ хранится в памяти.

## Однократная подготовка

Подготовьте Windows и Linux по [инструкции для трёх машин](win/README.md#программы).
Вместо второго Linux используйте macOS. На ней укажите в `TOOL` путь к
исполняемому Tool для этого Mac с соседними файлами сборки, включая
`lmx.build`. Для всех трёх машин используйте одну редакцию исходников
проекта, включая [пакет crypto](../../../../lmx-dev/libraries/crypto/crypto.sources). Соберите только дерево из корня проекта в новый каталог.

```sh
CC=clang sh docs/com.mtk.map/http/network/build.sh "$TOOL" /tmp/mix-build tree
```

Выполните [обмен открытыми ключами](win/README.md#обмен-открытыми-ключами).
Команды для `desk` выполняйте на Mac в Bash. Корень и клиент должны
подтвердить ключ Mac в `to-desk.pub`. У `desk` в слотах 1, 2 и 3 находятся
соответственно ключи Mac, Linux и Windows. Для запуска откройте чистые
терминалы без `LMX_WWM_LOCAL`. Замените `192.0.2.10` и `192.0.2.20`
адресами Linux и Mac во всех командах.

## Запуск

**macOS.** Дождитесь строки `8124`. Роль `f` даёт корню только пересылку,
`w` даёт редактору чтение и запись.

```sh
LMX_TREE_MODE=node LMX_TREE_CHANNEL="$HOME/mix-keys" LMX_TREE_ROLES=ofw-- \
LMX_WWM_TREE=1 LMX_WWM_SERVICE=desk LMX_WWM_BIND=192.0.2.20 \
LMX_WWM_PORT=8124 /tmp/mix-build/tree/product/lmx
```

**Linux.** Дождитесь строки `8123`.

```sh
LMX_TREE_MODE=node LMX_TREE_CHANNEL="$HOME/mix-keys" LMX_TREE_ROLES=ow--- \
LMX_WWM_TREE=1 LMX_WWM_SERVICE=root LMX_WWM_BIND=192.0.2.10 \
LMX_WWM_PORT=8123 LMX_WWM_LINKS=desk=192.0.2.20:8124 /tmp/mix-build/tree/product/lmx
```

**Присоединение ветви.** Во втором терминале Linux один раз для нового
корня выполните команду администратора. Ожидается `"path":"0"`.

```sh
printf '%s\n' '{"id":"attachDesk","op":"attach","target":"desk"}' | \
  LMX_TREE_MODE=admin LMX_TREE_CHANNEL="$HOME/mix-keys" \
  LMX_TREE_IP=192.0.2.10 LMX_TREE_PORT=8123 /tmp/mix-build/tree/product/lmx
```

**Windows x64.** В cmd под учётной записью редактора выполните одну строку.

```bat
set "LMX_TREE_MODE=panel" && set "LMX_TREE_CHANNEL=%LOCALAPPDATA%\Mix-editor" && set "LMX_TREE_IP=192.0.2.10" && set "LMX_TREE_PORT=8123" && C:\lmx\mix-win\lmx.exe
```

## Проверка

Вводите по одной строке. Вместо `CURSOR` подставьте всё значение `cursor`
из ответа на `open`, включая `desk/`. Повторите строку `write` дословно
перед запросом `after`.

```jsonl
{"id":"openDesk","op":"open","path":"0"}
{"id":"write","op":"edit","cursor":"CURSOR","baseRevision":0,"remove":0,"cells":["alpha"]}
{"id":"after","op":"snapshot","cursor":"CURSOR"}
```

Оба ответа на `write` должны содержать `"ok":true` и `"revision":1`.
В снимке ожидается ровно одна ячейка `"cells":["alpha"]`.

Во втором терминале Linux попробуйте прочитать документ от имени корня.

```sh
printf '%s\n' '{"id":"blocked","op":"snapshot","path":"0"}' | \
  LMX_TREE_MODE=admin LMX_TREE_CHANNEL="$HOME/mix-keys" \
  LMX_TREE_IP=192.0.2.10 LMX_TREE_PORT=8123 /tmp/mix-build/tree/product/lmx
```

Ожидается `"ok":false` без поля `cells`. Чтобы отличить отказ от обрыва,
сразу запросите на Windows `{"id":"again","op":"snapshot","path":"0"}`.
Редактор должен снова увидеть одну ячейку `alpha` и редакцию 1.
