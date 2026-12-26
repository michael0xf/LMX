# Правка Mix с Windows через два узла Linux

[Сборка владельцев и автоматическая проверка на Windows](OWNERS.md)

Клиент на Windows подключается к корню `root` на Linux. Корень пересылает
сообщения владельцу документа `desk` на второй машине Linux. Владелец
разрешает правку по ключу клиента. Самому корню он разрешает только
пересылку. Проверим обе стороны этого правила на пустом документе.

| Машина | Адрес в примере | Куда подключается |
|---|---|---|
| Windows, редактор | — | `root` на порту 8123 |
| Linux, `root` | `192.0.2.10` | `desk` на порту 8124 |
| Linux, `desk` | `192.0.2.20` | Принимает соединения от `root` |

Подставьте адреса ваших интерфейсов. Для этого примера клиенту достаточно
доступа к корню. На всех трёх машинах откройте новые терминалы без настроек
предыдущего стенда. Переменная `LMX_WWM_LOCAL` должна отсутствовать.

## Программы

Из корня проекта на Linux с Tool 218 соберите обе версии в новые каталоги.

```sh
net=docs/com.mtk.map/http/network
CC=tcc sh "$net/build.sh" "$TOOL" /tmp/mix-build tree
CC=x86_64-win32-tcc sh "$net/win/build.sh" "$TOOL" /tmp/mix-win
```

На обоих узлах Linux нужны совместимые с машиной `tree/product/lmx`
и соседний `lmx.lmx`. На Windows x64 положите в `C:\lmx\mix-win`
три файла из второй сборки — `lmx.exe`, `lmx.lmx` и `mix-keytool.exe`.
Код libsodium встроен в обе программы. Закрытые ключи создаются на месте.

## Обмен открытыми ключами

На Windows в **cmd** выполните следующие команды под учётной записью
редактора. Для первого запуска выберите новый каталог на локальном диске
NTFS. В дальнейшем проверяйте существующую пару командой `show`.

```bat
cd /d C:\lmx\mix-win
set "KEYS=%LOCALAPPDATA%\Mix-editor"
mix-keytool.exe keygen "%KEYS%"
mix-keytool.exe show "%KEYS%"
```

На **каждом узле Linux** один раз выполните в Bash

```sh
app=/tmp/mix-build/tree/product/lmx
keys="$HOME/mix-keys"
umask 077
mkdir -m 700 "$keys" && LMX_MIX_MODE=keygen LMX_MIX_KEYS="$keys" "$app"
od -An -v -tx1 "$keys/public" | tr -d ' \n'
printf '\n'
LMX_MIX_MODE=fingerprint LMX_MIX_KEYS="$keys" "$app"
```

Передавайте между машинами **64 шестнадцатеричные цифры** открытого ключа.
В Windows это значение после `public`, в Linux — вывод `od` без пробелов.
Файлы из [хранилища Windows](KEYS.md) привязаны к пользователю через DPAPI.
Оставьте их на месте.

При каждом подтверждении сверяйте **32 цифры отпечатка** со значением
`fingerprint` на машине отправителя по независимому каналу, например
по телефону. При совпадении наберите `YES` и нажмите Enter. При расхождении
нажмите Enter и остановите настройку. Существующий ключ при смене соседа
[не заменяется автоматически](KEYTOOL.md).

На **Windows** замените `ROOT_HEX` и `DESK_HEX` открытыми ключами узлов
Linux. Подтверждайте их по очереди в интерактивной консоли.

```bat
mix-keytool.exe pin "%KEYS%" 1.pub ROOT_HEX
mix-keytool.exe pin "%KEYS%" to-desk.pub DESK_HEX
```

На **обоих узлах Linux** определите в том же Bash функцию. Она преобразует
полученные цифры в 32 байта, записывает их в файл `candidate` с правами
0600 и вызывает штатную проверку ключа.

```sh
mix_pin_hex() {
    [[ $2 =~ ^[0-9A-Fa-f]{64}$ ]] || return 1
    local i
    for ((i=0; i<64; i+=2)); do
        printf '%b' "\\x${2:i:2}" || return 1
    done > "$keys/candidate" &&
    chmod 600 "$keys/candidate" &&
    LMX_MIX_MODE=pin LMX_MIX_KEYS="$keys" LMX_MIX_SLOT="$1" "$app"
}
```

Выполните три команды своей строки. На каждой машине подставьте вместо
`EDITOR_HEX` ключ Windows, вместо `ROOT_HEX` и `DESK_HEX` ключи Linux.
Слот 1 у владельца содержит его собственный открытый ключ.

| Машина | Свой ключ | Слот 2 | Ещё один ключ |
|---|---|---|---|
| `root` | `mix_pin_hex 1 ROOT_HEX` | `mix_pin_hex 2 EDITOR_HEX` | `mix_pin_hex to-desk DESK_HEX` |
| `desk` | `mix_pin_hex 1 DESK_HEX` | `mix_pin_hex 2 ROOT_HEX` | `mix_pin_hex 3 EDITOR_HEX` |

## Запуск узлов Linux

Сначала запустите **desk**. В строке ролей `ofw--` первый слот принадлежит
владельцу, второй разрешает корню пересылку, третий разрешает редактору
чтение и запись. Дождитесь строки `8124`.

```sh
LMX_TREE_MODE=node LMX_TREE_CHANNEL="$keys" LMX_TREE_ROLES=ofw-- \
LMX_WWM_TREE=1 LMX_WWM_SERVICE=desk LMX_WWM_BIND=192.0.2.20 \
LMX_WWM_PORT=8124 "$app"
```

На **root** запустите корень и дождитесь строки `8123`.

```sh
LMX_TREE_MODE=node LMX_TREE_CHANNEL="$keys" LMX_TREE_ROLES=ow--- \
LMX_WWM_TREE=1 LMX_WWM_SERVICE=root LMX_WWM_BIND=192.0.2.10 \
LMX_WWM_PORT=8123 LMX_WWM_LINKS=desk=192.0.2.20:8124 "$app"
```

Во втором терминале **root** присоедините документ. Оставьте этот терминал
для проверки отказа. В пустом дереве ответ содержит `"path":"0"`.

```sh
mix_root() {
    printf '%s\n' "$1" | LMX_TREE_MODE=admin LMX_TREE_CHANNEL="$HOME/mix-keys" \
      LMX_TREE_IP=192.0.2.10 LMX_TREE_PORT=8123 /tmp/mix-build/tree/product/lmx
}
mix_root '{"id":"attachDesk","op":"attach","target":"desk"}'
```

## Чтение и правка из Windows

В прежнем **cmd** запустите клиент. Межмашинное подключение использует
ключи, `LMX_TREE_TOKEN` ему не нужен.

```bat
set "LMX_WWM_LOCAL="
set "LMX_TREE_TOKEN="
set "LMX_TREE_CHANNEL=%KEYS%"
set "LMX_TREE_IP=192.0.2.10"
set "LMX_TREE_PORT=8123"
set "LMX_TREE_MODE=panel"
lmx.exe
```

Введите по одной строке. В первом ответе ожидается пустой список ячеек.
В ответе на `open` скопируйте значение поля `cursor` целиком, включая
`desk/`, и подставьте его вместо `CURSOR` в двух последних строках.

```jsonl
{"id":"before","op":"snapshot","path":"0"}
{"id":"openDesk","op":"open","path":"0"}
{"id":"write","op":"edit","cursor":"CURSOR","baseRevision":0,"remove":0,"cells":["alpha"]}
{"id":"after","op":"snapshot","cursor":"CURSOR"}
```

Ожидаются `"ok":true`, `"revision":1` и `"cells":["alpha"]`. Повтор той же
строки `write` должен вернуть прежний результат без второй вставки.
Новой операции дайте новый `id` и укажите текущую редакцию.

Теперь во втором терминале **root** запросите тот же документ от имени корня.

```sh
mix_root '{"id":"blocked","op":"snapshot","path":"0"}'
```

Ожидается `"ok":false` без поля `cells`. Для контроля в клиенте Windows
введите `{"id":"again","op":"snapshot","path":"0"}`. Ответ должен по-прежнему
содержать одну ячейку `alpha`. Так проверяется, чей ключ использует `desk`.

## Проверка через Commander

Завершите текстовый клиент клавишами **Ctrl+C**. В том же окне сохраните
параметры подключения и запустите [Commander](../../../lmx_commander/native/WINDOWS.md).
Подставьте путь к вашему экземпляру программы.

```bat
set "LMX_TREE_MODE="
set "LMX_TREE_CLIENT=/C:/lmx/mix-win/lmx.exe"
C:\lmx\commander\lmx_commander.exe
```

Нажмите **Alt+N**, выберите `0 [desk]` и нажмите **Enter**. В документе
должна появиться строка `alpha`. **I** начинает вставку строки, **Enter**
подтверждает её, **Backspace** возвращает в корень. Подробности описаны
в [справке панели Mix](../../../lmx_commander/native/TREE.md).

## Режимы и ограничения

Клиент принимает `panel`, `agent` и `admin`. В режиме агента команда правки
возвращает предложение для подтверждения. Выбор режима `admin` не добавляет
прав ключу. В этом примере владельцы работают на Linux, журнал выключен.
Завершение процессов приведёт к потере тестового документа.

Клиент и посредник выбирают [адрес из списка](../README.md#адреса-и-разрыв-связи)
и передают запрос по уже подключённому сокету Winsock без автоматического прокси,
перенаправлений и автоматической отправки учётных данных. При отказе ключа
открытый повтор исключён. В [такой схеме](../RELAY.md) один посредник.
Он видит маршрут, размеры сообщений и время передачи. Утечка долговременного
закрытого ключа может раскрыть ранее записанный обмен.

[Стенд с шестью службами](../START.md) предназначен для одной машины.
Его локальный клиент работает с `LMX_WWM_LOCAL=1`, адресом `127.0.0.1`
и местным токеном. Не передавайте этот токен на Windows и не открывайте
стенд в сеть. Прежняя проверка `LMX_COMMANDER_TEST_MIX=1` рассчитана
на путь `3.0` и строку `Task zero` именно в том дереве. Для приведённого
здесь опыта используется ручная проверка `Alt+N` по пути `0`.

## Проверка выбора адреса

В каталоге проекта на Windows с включёнными IPv4 и IPv6 запустите

```powershell
tcc -std=c99 -I lmx-dev/libraries/wwm docs/com.mtk.map/http/network/test_peer_addresses.c -lws2_32 -o test-peer.exe
.\test-peer.exe
```

[Программа](../test_peer_addresses.c) проверяет закрытый порт, задержку первого ответа и смену адреса. Затем повторите [проверку владельцев](OWNERS.md) с параметром `--dual` у `check_relay.py`. В ней служба заказов слушает IPv4, а корень подключается по имени `localhost`.
