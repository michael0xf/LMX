# Проверка загрузок LMX

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [Сайт LMX](index.html?lang=ru)

<a id="commander"></a>
## Проверить архив LMX

[Полная сборка LMX](index.html?lang=ru#downloads) открывает LMX Commander. [Компактная сборка LMX](read.html?doc=language&lang=ru#compact) содержит только загрузчик модулей и libcurl.

Полная сборка для Linux (оконная и терминальная) и Windows — 233-r14, для macOS — 233-r13, для Android — 233-r12. Компактная версия для Linux, Windows и macOS — 233-r3, для Android — 233-r12. Список контрольных сумм охватывает все десять файлов.

Сохраните ZIP или APK и общий [список контрольных сумм SHA-256](downloads/233-r14/SHA256SUMS) в одной папке. Архивы выпущены без подписи. Контрольная сумма позволяет проверить целостность загрузки. Личность издателя она не подтверждает.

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
$archives = 'LMX-233-r14-windows-x64.zip', 'LMX-Compact-233-r3-windows-x64.zip', 'LMX-233-r12-android.apk', 'LMX-Compact-233-r12-android.apk'
Get-ChildItem -File | Where-Object { $_.Name -in $archives } |
    Get-FileHash -Algorithm SHA256 | Format-List Path, Hash
```

После проверки APK перенесите его на устройство Android. Если вы скачали ZIP, распакуйте папку `LMX` целиком. Если вы скачали обе сборки, распакуйте их в разные каталоги.

[Запуск полной сборки](commander-download.ru.md) · [Запуск компактной сборки](read.html?doc=language&lang=ru#compact)

<a id="abi1"></a>
## Встраиваемая библиотека

На странице [«Язык LMX»](read.html?doc=language&lang=ru#embedded) скачайте архив LMX Embedded для своей системы и [контрольные суммы Embedded](downloads/233-abi1-r3/SHA256SUMS). Этот список относится к трём архивам с библиотекой. Все три архива без подписи.

В Linux выполните `sha256sum --check --ignore-missing SHA256SUMS`. В macOS — `shasum -a 256 --ignore-missing -c SHA256SUMS`. В Windows PowerShell выполните `Get-FileHash .\LMX-Embedded-233-abi1-r3-windows-x64.zip -Algorithm SHA256` и сравните результат со строкой для этого файла в `SHA256SUMS`.

Распакуйте архив. В папке `LMX-Embedded` запустите `./check` в Linux или macOS или `.\check.exe` в Windows. Чтобы проверить загрузчик, выполните `./compact/lmx check` в Linux или macOS или `.\compact\lmx.exe check` в Windows.

[Как подключить библиотеку](c-api.ru.md#availability) · [Примеры по языкам](read.html?doc=language&lang=ru#adapters)

<a id="installer"></a>
## Как LMX сам устанавливает компиляторы и Python

[Компактная сборка LMX](read.html?doc=language&lang=ru#compact) — это **автоматический установщик**. Он работает и в полной сборке. Перед установкой он показывает, откуда и сколько предстоит скачать и куда попадут файлы. После подтверждения LMX скачивает и проверяет архив, распаковывает его в папку `data/modules` рядом с программой и выводит путь к программе. Системный `PATH` остаётся прежним. В прежних версиях, включая сборку 233-r2 для macOS, модули хранятся в `~/.lmx-modules`. [Перенос данных](commander-download.ru.md#data).

В Windows x64 и macOS arm64 можно выбрать Python, TinyCC или Clang. В Windows x64 доступен и GCC. Чтобы увидеть список для своей системы, откройте терминал в папке `LMX` и выполните `.\lmx.exe install list` в Windows PowerShell или `./lmx install list` в macOS.

Например, если в списке есть Python версии `3.14.11+20261215`, в PowerShell запросите план установки.

```powershell
.\lmx.exe install add python 3.14.11+20261215 --online
```

Чтобы установить Python, повторите команду с `--yes` в конце. В macOS замените `.\lmx.exe` на `./lmx`. Так же можно выбрать компилятор, подставив его имя и версию из списка.

**Linux x86-64.** Для Python и компиляторов в каталоге есть пакеты под glibc. Их предлагает [установщик из библиотеки LMX Embedded](c-api.ru.md#lmx_loader_apply). В полной и компактной сборках 233 для Linux используется musl. Для них этих пакетов в списке пока нет.

Например, вызов `lmx_loader_apply("add", "python", "3.14.11+20261215", NULL, 1, 0)` покажет план установки Python без скачивания архива. После подтверждения замените последний аргумент на `1`.

<a id="compiler"></a>
## Транслятор и GCC

GCC 15.2.0-1 распространяется отдельно по GPL-3.0-or-later. Размер загрузки GCC для Linux x86-64 составляет 172,16 МБ. Для запуска LMX компилятор не требуется.

При выборе транслятора `lmx-tool` установщик сам добавит в план совместимую версию GCC. Если она уже установлена через LMX, повторно скачивать её не придётся.

Если ваш Commander для Linux x86-64 собран с glibc, откройте терминал в папке `LMX` и запросите подписанный список модулей.

```sh
./lmx install: list online yes
```

Вместо `VERSION` подставьте версию `lmx-tool` из списка и проверьте план установки.

```sh
./lmx install: add "lmx-tool" "VERSION" online
```

Для подтверждения повторите команду с тем же номером версии и ключом `yes`.

```sh
./lmx install: add "lmx-tool" "VERSION" online yes
```
