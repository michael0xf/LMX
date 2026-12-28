# Проверка загрузок LMX 226

Архив встраиваемых библиотек и загрузчиков. [Скачать LMX Commander](verify-downloads.ru.md#commander).

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [Сайт LMX](https://michael0xf.github.io/LMX/)

Для каждого ZIP есть отдельная подпись Ed25519. Скачайте архив, его подпись и [открытый ключ](downloads/226/LMX-Ed25519.pem) в одну папку. В этой папке выполните команду для вашего архива. Пример для LMX-Embedded под Linux x86-64 с OpenSSL 3.

```sh
openssl pkeyutl -verify -pubin -inkey LMX-Ed25519.pem -rawin -in LMX-Embedded-226-linux-x86_64.zip -sigfile LMX-Embedded-226-linux-x86_64.zip.sig
```

При успешной проверке OpenSSL выведет `Signature Verified Successfully`. При ошибке не запускайте программу. Размеры на сайте указаны для ZIP, 1 МБ равен 1 000 000 байт.

[Контрольные суммы SHA-256](downloads/226/SHA256SUMS) · [Подпись списка](downloads/226/SHA256SUMS.sig)

| Программа | Архив ZIP | После распаковки | Подпись |
|---|---|---|---|
| Встраиваемое ядро с интерфейсом загрузчика | [Windows x64 · 2,54 МБ](downloads/226/LMX-Embedded-226-windows-x64.zip) | 11,39 МБ | [.sig](downloads/226/LMX-Embedded-226-windows-x64.zip.sig) |
| Встраиваемое ядро с интерфейсом загрузчика | [Linux x86-64 · 2,39 МБ](downloads/226/LMX-Embedded-226-linux-x86_64.zip) | 8,93 МБ | [.sig](downloads/226/LMX-Embedded-226-linux-x86_64.zip.sig) |
| Загрузчик модулей | [Windows x64 · 1,40 МБ](downloads/226/LMX-Loader-226-windows-x64.zip) | 5,30 МБ | [.sig](downloads/226/LMX-Loader-226-windows-x64.zip.sig) |
| Загрузчик модулей | [Linux x86-64 · 1,50 МБ](downloads/226/LMX-Loader-226-linux-x86_64.zip) | 5,43 МБ | [.sig](downloads/226/LMX-Loader-226-linux-x86_64.zip.sig) |
