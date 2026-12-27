# Правка документа через корень Mix на Linux

Алиса подключается к `root`. Документ хранится у `desk`. Корень находит
ветвь и пересылает зашифрованные сообщения. Ключ Алисы проверяет сам
`desk`. В этом примере он разрешает ей правку, а корню только пересылку.

Соберите [программу](START.md) командой
`CC=tcc sh docs/com.mtk.map/http/network/build.sh "$TOOL" /tmp/mix-build tree`.
На каждой машине нужны `tree/product/lmx` и соседний `lmx.lmx`.
Замените в командах адреса `192.0.2.10` и `192.0.2.20` на IPv4-адреса
`root` и `desk`. Клиенту нужен доступ к порту 8123 корня, корню — к порту 8124
владельца документа.

## Ключи

На каждой машине в чистом терминале создайте свою пару ключей один раз.

```sh
app=/tmp/mix-build/tree/product/lmx
keys="$HOME/mix-keys"
umask 077
mkdir -m 700 "$keys" && LMX_MIX_MODE=keygen LMX_MIX_KEYS="$keys" "$app"
LMX_MIX_MODE=fingerprint LMX_MIX_KEYS="$keys" "$app"
```

Передавайте только `public`. На каждой машине поместите полученные файлы
в `$HOME` под именами `root.pub`, `desk.pub` и `alice.pub` по имени отправителя.
Свой файл доступен как `$keys/public`. Определите в том же терминале функцию
для подтверждения одного ключа.

```sh
mix_pin() {
    install -m 600 "$2" "$keys/candidate" &&
    LMX_MIX_MODE=pin LMX_MIX_KEYS="$keys" LMX_MIX_SLOT="$1" "$app"
}
```

Выполните команды своей строки по одной. Для каждого ключа сравните все
32 шестнадцатеричные цифры отпечатка с результатом `fingerprint` у его владельца, например
по телефону. При совпадении введите `YES`. Иначе нажмите Enter и остановите
настройку. Команда `mix_pin 2` создаёт `2.pub`, а `mix_pin to-desk` — `to-desk.pub`.

| Машина | Первый ключ | Второй ключ | Третий ключ |
|---|---|---|---|
| root | `mix_pin 1 "$keys/public"` | `mix_pin 2 "$HOME/alice.pub"` | `mix_pin to-desk "$HOME/desk.pub"` |
| desk | `mix_pin 1 "$keys/public"` | `mix_pin 2 "$HOME/root.pub"` | `mix_pin 3 "$HOME/alice.pub"` |
| alice | `mix_pin 1 "$HOME/root.pub"` | `mix_pin to-desk "$HOME/desk.pub"` | — |

## Запуск

Каждая позиция `LMX_TREE_ROLES` соответствует файлу от `1.pub` до `5.pub`.
Буква `o` обозначает владельца, `w` разрешает чтение и правку, `r` — чтение
с курсором, `f` — только пересылку. Знак `-` отключает позицию.
Права действуют на узел целиком.

Сначала запустите **desk**. Дождитесь строки `8124`.

```sh
LMX_TREE_MODE=node LMX_TREE_CHANNEL="$keys" LMX_TREE_ROLES=ofw-- \
LMX_WWM_TREE=1 LMX_WWM_SERVICE=desk LMX_WWM_BIND=192.0.2.20 \
LMX_WWM_PORT=8124 "$app"
```

Затем запустите **root**. Дождитесь строки `8123`.

```sh
LMX_TREE_MODE=node LMX_TREE_CHANNEL="$keys" LMX_TREE_ROLES=ow--- \
LMX_WWM_TREE=1 LMX_WWM_SERVICE=root LMX_WWM_BIND=192.0.2.10 \
LMX_WWM_PORT=8123 LMX_WWM_LINKS=desk=192.0.2.20:8124 "$app"
```

Во втором терминале **root** подключитесь к самому корню с его ключом
и присоедините `desk`. В пустом дереве ответ содержит `"path":"0"`.

```sh
printf '%s\n' '{"id":"attachDesk","op":"attach","target":"desk"}' | \
  LMX_TREE_MODE=admin LMX_TREE_CHANNEL="$HOME/mix-keys" \
  LMX_TREE_IP=192.0.2.10 LMX_TREE_PORT=8123 /tmp/mix-build/tree/product/lmx
```

На машине **alice** запустите клиент.

```sh
LMX_TREE_MODE=panel LMX_TREE_CHANNEL="$keys" \
LMX_TREE_IP=192.0.2.10 LMX_TREE_PORT=8123 "$app"
```

Вводите по одной строке. В двух последних строках замените `CURSOR`
значением поля `cursor` из ответа на `open`, включая начало `desk/`.

```jsonl
{"id":"before","op":"snapshot","path":"0"}
{"id":"openDesk","op":"open","path":"0"}
{"id":"write","op":"edit","cursor":"CURSOR","baseRevision":0,"remove":0,"cells":["alpha"]}
{"id":"after","op":"snapshot","cursor":"CURSOR"}
```

В новом документе первая выборка пуста, последняя содержит `["alpha"]`
и `"revision":1`.
При потере ответа повторите ту же строку с тем же `id`. Для новой правки
возьмите новый `id` и текущую редакцию. В этом запуске журнал выключен.

Путь нужен для открытия, дальше правка идёт по курсору. Поддерживается один
посредник. Корень видит маршрут, размеры и время обмена. Узлы сети видят
адреса. Утечка долговременного закрытого ключа может раскрыть записанный
ранее обмен. [Проверка на одной машине](checks/routing.lm2) дополнительно
охватывает второго редактора, читателя и переподключение ветви.
