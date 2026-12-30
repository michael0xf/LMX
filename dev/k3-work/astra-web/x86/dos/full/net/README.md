# Сеть Commander для FreeDOS

Для сборки на Linux x86-64 нужны DJGPP, GNU make, ar, NASM, Python 3
и DOSBox. `watt.sh` запускает генератор таблиц ошибок в DOSBox
с той же библиотекой C, которой пользуется Commander. Укажите
`CWSDPMI` и при необходимости `DOSBOX`. Архив
[Watt-32](https://codeload.github.com/gvanem/Watt-32/tar.gz/9dab1c237f5e3b2c3139aaf4248236cb6dec570c)
проверяется по SHA-256 до распаковки. Для `notices.sh` требуется
[дистрибутив DJGPP 2.05](https://www.delorie.com/pub/djgpp/current/v2/djdev205.zip)
в `DJDEV_ZIP` или `$DEPS/djdev205.zip`.

Пример из каталога `dos/full` с путями без пробелов и публичным
набором доверенных корневых сертификатов для установщика в `CA_PEM`.

```sh
sh watt.sh "$WATT_TAR_GZ" "$DEPS/watt"
INSTALL_CA_FILE="$CA_PEM" sh net/build.sh "$DEPS/net" "$DEPS/watt"
```

`network.a` содержит libcurl, mbedTLS, libssh2, llhttp и Dyad
с адаптацией для акторов LMX. Watt-32 использует пакетный драйвер
сетевой карты. Адрес и параметры сети задаются средствами Watt-32,
например через `WATTCP.CFG`. Для запуска TLS нужен источник
случайных данных `RANDOM$`. Подготовка NOISE.SYS для FreeDOS
описана в [разделе о данных](../data/README.md). Если запас
случайных данных недостаточен, запрос может завершиться отказом
на этапе инициализации. Повторите его, когда драйвер накопит данные.

## Проверка

Кроме собранных `data`, `libs`, `net` и `watt`, нужны mtools,
QEMU с поддержкой SLIRP, OpenSSL, Python 3 с модулем ssl и образы
из [инструкции по потокам](../../threads/README.md).
В `NE2000_COM` задайте путь к `DRIVERS/CRYNWR/NE2000.COM`
из [набора FreeDOS](https://www.ibiblio.org/pub/micro/pc-stuff/freedos/files/repositories/1.4/net/crynwr.zip),
в `NOISE_SYS` путь к `noise386.sys`. Драйверы нужны на время проверки.

```sh
export FREEDOS_BOOT CWSDPMI QEMU_I386 NE2000_COM NOISE_SYS
sh net/check.sh "$DEPS/net" "$DEPS/libs" "$DEPS/data"
```

Гость FreeDOS в QEMU с процессором 486 и 32 МиБ отправляет HTTP-запрос
через Dyad и проверяет ответ с помощью llhttp. Затем он инициализирует
libssh2 и запрашивает тот же документ через libcurl и mbedTLS.
Для первой попытки HTTPS используется другой корневой сертификат.
Тест требует отказа до получения HTTP-данных. При второй попытке
проверяются доверенный сертификат, код 200 и содержимое документа.

QEMU направляет соединения на `10.0.2.100:8080` в локальную программу
через `guestfwd` с `restrict=on`. Закрытый ключ тестового сервера
остаётся во временном каталоге хоста. Гостю передаются только два
открытых сертификата. Доступ в интернет, внешняя служба DNS и вход
на сервер SSH в этой проверке не участвуют.
