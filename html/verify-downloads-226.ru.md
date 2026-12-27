# Проверка загрузок LMX 226

Архив выпуска 226. В этих сборках Commander из баз данных доступна только SQLite.

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [Сайт LMX](https://michael0xf.github.io/LMX/)

Для каждого ZIP есть отдельная подпись Ed25519. Скачайте архив, его подпись и [открытый ключ](downloads/226/LMX-Ed25519.pem) в одну папку. В этой папке выполните команду для вашего архива. Пример для Commander под Linux x86-64 с OpenSSL 3.

```sh
openssl pkeyutl -verify -pubin -inkey LMX-Ed25519.pem -rawin -in LMX-Commander-226-linux-x86_64.zip -sigfile LMX-Commander-226-linux-x86_64.zip.sig
```

При успешной проверке OpenSSL выведет `Signature Verified Successfully`. При ошибке не запускайте программу. Размеры на сайте указаны для ZIP, 1 МБ равен 1 000 000 байт.

[Контрольные суммы SHA-256](downloads/226/SHA256SUMS) · [Подпись списка](downloads/226/SHA256SUMS.sig)

| Программа | Архив | Подпись |
|---|---|---|
| Commander в окне и в терминале | [Linux x86-64 · 12,86 МБ](downloads/226/LMX-Commander-Window-226-linux-x86_64.zip) | [.sig](downloads/226/LMX-Commander-Window-226-linux-x86_64.zip.sig) |
| Commander в терминале | [Windows x64 · 7,89 МБ](downloads/226/LMX-Commander-226-windows-x64.zip) | [.sig](downloads/226/LMX-Commander-226-windows-x64.zip.sig) |
| Commander в терминале | [Linux x86-64 · 8,29 МБ](downloads/226/LMX-Commander-226-linux-x86_64.zip) | [.sig](downloads/226/LMX-Commander-226-linux-x86_64.zip.sig) |
| Commander в терминале | [Linux ARM64 · 10,18 МБ](downloads/226/LMX-Commander-226-linux-arm64.zip) | [.sig](downloads/226/LMX-Commander-226-linux-arm64.zip.sig) |
| MP3-плеер | [Windows x64 · 0,85 МБ](downloads/226/LMX-Player-226-windows-x64.zip) | [.sig](downloads/226/LMX-Player-226-windows-x64.zip.sig) |
| MP3-плеер | [Linux x86-64 · 0,91 МБ](downloads/226/LMX-Player-226-linux-x86_64.zip) | [.sig](downloads/226/LMX-Player-226-linux-x86_64.zip.sig) |
| Встраиваемое ядро с интерфейсом загрузчика | [Windows x64 · 2,54 МБ](downloads/226/LMX-Embedded-226-windows-x64.zip) | [.sig](downloads/226/LMX-Embedded-226-windows-x64.zip.sig) |
| Встраиваемое ядро с интерфейсом загрузчика | [Linux x86-64 · 2,39 МБ](downloads/226/LMX-Embedded-226-linux-x86_64.zip) | [.sig](downloads/226/LMX-Embedded-226-linux-x86_64.zip.sig) |
| Загрузчик модулей | [Windows x64 · 1,40 МБ](downloads/226/LMX-Loader-226-windows-x64.zip) | [.sig](downloads/226/LMX-Loader-226-windows-x64.zip.sig) |
| Загрузчик модулей | [Linux x86-64 · 1,50 МБ](downloads/226/LMX-Loader-226-linux-x86_64.zip) | [.sig](downloads/226/LMX-Loader-226-linux-x86_64.zip.sig) |
| Переводчик LMX Tool | [Windows x64 · 3,51 МБ](downloads/226/LMX-Tool-226-windows-x64.zip) | [.sig](downloads/226/LMX-Tool-226-windows-x64.zip.sig) |
| Переводчик LMX Tool | [Linux x86-64 · 3,59 МБ](downloads/226/LMX-Tool-226-linux-x86_64.zip) | [.sig](downloads/226/LMX-Tool-226-linux-x86_64.zip.sig) |

Команда `mix about` в Commander и `lmx about` в переводчике выводят полную лицензию MIT, имя автора и контакты.
