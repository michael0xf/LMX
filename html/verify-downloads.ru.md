# Проверка загрузок LMX

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [Сайт LMX](index.html?lang=ru)

<a id="commander"></a>
## Проверить архив LMX

[Полная сборка LMX для Linux и Windows 233-r10, для macOS 233-r8](index.html?lang=ru#downloads) открывает LMX Commander. [Компактная сборка LMX 233-r2](read.html?doc=language&lang=ru#compact) содержит только загрузчик модулей и libcurl.

Сохраните ZIP и общий [список контрольных сумм SHA-256](downloads/233-r10/SHA256SUMS) в одной папке. Архивы выпущены без подписи. Контрольная сумма позволяет проверить целостность загрузки. Личность издателя она не подтверждает.

**Linux** · В папке с архивом выполните команду и убедитесь, что рядом с именем вашего файла стоит `OK`.

```sh
sha256sum --check --ignore-missing SHA256SUMS
```

**macOS** · В папке с архивом выполните команду и убедитесь, что рядом с именем вашего файла стоит `OK`.

```sh
shasum -a 256 --ignore-missing -c SHA256SUMS
```

**Windows PowerShell** · В папке с архивом выполните команду и сравните значение `Hash` со строкой для того же файла в `SHA256SUMS`. Регистр букв не имеет значения.

```powershell
$archives = 'LMX-233-r10-windows-x64.zip', 'LMX-Compact-233-r2-windows-x64.zip'
Get-ChildItem -File | Where-Object { $_.Name -in $archives } |
    Get-FileHash -Algorithm SHA256 | Format-List Path, Hash
```

Если суммы совпали, распакуйте папку `LMX` целиком. Если вы скачали обе сборки, распакуйте их в разные каталоги.

[Запуск полной сборки](commander-download.ru.md) · [Запуск компактной сборки](read.html?doc=language&lang=ru#compact)

<a id="abi1"></a>
## Встраиваемая библиотека

Для вызова LMX из C или Python соберите библиотеку по [инструкции к API](c-api.ru.md#availability).

<a id="compiler"></a>
## Транслятор и GCC

GCC 15.2.0-1 распространяется отдельно по GPL-3.0-or-later. Размер загрузки GCC для Linux x86-64 составляет 172,16 МБ. Для запуска LMX компилятор не требуется.

Чтобы установить транслятор и GCC, в Linux x86-64 откройте терминал в папке `LMX` и запросите подписанный список модулей.

```sh
./lmx install: list online yes
```

Вместо `VERSION` подставьте версию `lmx-tool` из списка. Проверьте план установки. Если подходящая версия GCC уже установлена через этот менеджер, он использует её повторно.

```sh
./lmx install: add "lmx-tool" "VERSION" online
```

Для подтверждения повторите команду с тем же номером версии и ключом `yes`.

```sh
./lmx install: add "lmx-tool" "VERSION" online yes
```
