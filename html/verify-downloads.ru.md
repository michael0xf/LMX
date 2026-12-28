# Проверка загрузок LMX

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [Сайт LMX](https://michael0xf.github.io/LMX/)

Для каждого ZIP есть отдельная подпись Ed25519. Скачайте архив, его подпись и [открытый ключ](downloads/227-r4/LMX-Ed25519.pem) в одну папку. В этой папке выполните команду для вашего архива. Пример для Commander под Linux x86-64 с OpenSSL 3.

```sh
openssl pkeyutl -verify -pubin -inkey LMX-Ed25519.pem -rawin -in LMX-Commander-Window-227-r4-linux-x86_64.zip -sigfile LMX-Commander-Window-227-r4-linux-x86_64.zip.sig
```

При успешной проверке OpenSSL выведет `Signature Verified Successfully`. При ошибке не запускайте программу. Размеры на сайте указаны для ZIP, 1 МБ равен 1 000 000 байт.

<a id="commander"></a>
## LMX Commander 227-r4

[Linux x86-64 · ZIP 17,45 МБ](downloads/227-r4/LMX-Commander-Window-227-r4-linux-x86_64.zip) · после распаковки 53,65 МБ · [.sig](downloads/227-r4/LMX-Commander-Window-227-r4-linux-x86_64.zip.sig) · [SHA-256](downloads/227-r4/SHA256SUMS) · [Подпись списка](downloads/227-r4/SHA256SUMS.sig)

Распакуйте архив, перейдите в каталог `LMX-Commander` и выполните `./mix check`. Команда `./mix` открывает окно, `./mix terminal` запускает Commander в терминале. [Руководство по запуску](commander-download.ru.md).

В окне доступны [LMX Paint](paint.ru.md) и [LMX Math](math.ru.md). [Терминал SSH](ssh.ru.md) использует системный OpenSSH. Для [совместной правки](commander.ru.md#wwm) нажмите **Alt+N**. Команда `mix service` запускает [построитель микросервисов](microservice.ru.md#service).

Встроенный [MP3-плеер](tools.ru.md#player) работает в графическом режиме. [Навигатор по базам данных](db-navigator.ru.md) поддерживает SQLite, MySQL, PostgreSQL и MongoDB. Компиляторы и Python устанавливаются отдельно.

<a id="abi1"></a>
## Встраиваемая библиотека 227-abi1-preview2

[LMX-Embedded с API 1 · Linux x86-64 · ZIP 2,90 МБ](downloads/227-abi1-preview2/LMX-Embedded-227-abi1-preview2-linux-x86_64.zip) · после распаковки 10,04 МБ · [.sig](downloads/227-abi1-preview2/LMX-Embedded-227-abi1-preview2-linux-x86_64.zip.sig) · [Открытый ключ](downloads/227-abi1-preview2/LMX-Ed25519.pem)

[SHA-256](downloads/227-abi1-preview2/SHA256SUMS) · [Подпись списка](downloads/227-abi1-preview2/SHA256SUMS.sig)

## Загрузчик из выпуска 226-r2

[Контрольные суммы SHA-256](downloads/226-r2/SHA256SUMS) · [Подпись списка](downloads/226-r2/SHA256SUMS.sig)

| Программа | Архив ZIP | После распаковки | Подпись |
|---|---|---|---|
| Встраиваемое ядро | [Linux x86-64 · 2,39 МБ](downloads/226-r2/LMX-Embedded-226-r2-linux-x86_64.zip) | 8,93 МБ | [.sig](downloads/226-r2/LMX-Embedded-226-r2-linux-x86_64.zip.sig) |

Команда `mix about` в Commander и `lmx about` в переводчике выводят полную лицензию MIT, имя автора и контакты.

<a id="compiler"></a>
## Транслятор и GCC

В Linux x86-64 можно установить транслятор вместе с GCC из Commander. Первая команда получает подписанный список модулей. Вторая показывает план установки. Третья подтверждает загрузку. Если подходящая версия GCC уже установлена через этот менеджер, он использует её повторно.

GCC 15.2.0-1 распространяется отдельно по GPL-3.0-or-later. Размер загрузки GCC для Linux x86-64 составляет 172,16 МБ. Для запуска Commander и встраиваемой библиотеки компилятор не требуется.

```sh
./mix install list --online --yes
./mix install add lmx-tool 226-r2 --online
./mix install add lmx-tool 226-r2 --online --yes
```

[Архив 226 для Windows x64 и Linux](verify-downloads-226.ru.md)
