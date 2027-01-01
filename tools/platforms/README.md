# Сборка пакетов LMX

[English](README.en.md)

## Выпуск и учёт

[Реестр](catalog.json) задаёт платформы и интерфейсы. Окно и терминал используют один идентификатор загрузчика, но разные имена модулей. В Git добавляйте только тексты. Публикуйте ZIP и APK в GitHub Releases. После обновления сайта и подписанного каталога удаляйте заменённые пакеты.

## Что входит в комплект

LMX — персистентный язык. Ядро создаёт начальный граф, который дополняют графы модулей и приложений. Код, включая встроенные `test`, нужен во время работы. Пользователь может менять граф в интерпретаторе, исполнять код через SLJIT и сохранять изменения. Проверяйте целостность доставки по подписи и SHA-256 архива. Сохраняйте рабочие графы при повторном запуске и обновлении. Контрольная сумма поставки относится к заводской копии.

Compact и Full используют один загрузчик. В Compact начальный набор модулей ограничен. Full — полностью загруженный Compact. Commander служит оболочкой. Поставляйте модуль вместе с его графом и двоичным кодом для целевой платформы. В Full включайте все модули, независимо от числа драйверов или прямых вызовов из оболочки. Отчёт о портировании описывает пробелы и не определяет состав сборки.

Библиотеки Си уже собраны. Их исходники доступны в репозитории. Для самосборки ядра служит программа на LMX `LMX-Tool/rebuild`. Компилятор Си и Python устанавливаются отдельно. В NT и FreeDOS используются `GET GCC`, `GET PYTHON` и `REBUILD`.

Обновите имена в реестре и файлы SHA256SUMS. Измерьте готовые файлы с помощью [measure.py](measure.py). Объедините JSON-объекты из строк `MEASURED` в один объект по именам архивов. Для каждого файла укажите целые числа в байтах. Поле `size` задаёт размер загрузки, `unpacked` — сумму размеров файлов после одной распаковки. Вложенные архивы учитывайте целиком.

Команда `python3 -B tools/platforms/catalog.py --write --sizes /path/to/sizes.json` запишет размеры в реестр, обновит ссылки и пример в API библиотеки. Для повторной генерации из реестра опустите `--sizes`. Добавьте новые SHA256SUMS в индекс Git и выполните `python3 -B tools/platforms/catalog.py --check`.

- [Подпись и настройка GitHub Actions](SIGN.md).
- [Android Embedded и Compact](../embedded/android/README.md) и [Android Terminal](../embedded/android/TERMINAL.md).
- [RISC-V 64 с musl](../embedded/rv64/README.md).
- [MIR, WASM, RISC-V и Windows NT x86](../../dev/k3-work/astra-web/port-checks/README.md).
- Для Terminal на Windows и Mac из Linux с Zig 0.15.2 запустите `python3 tools/platforms/terminal-desktop.py FULL.zip OUT`. Рядом с исходным ZIP нужен SHA256SUMS. Используйте настоящее имя архива выпуска.

## GitHub Actions

Откройте [LMX platform preparation and test packages](../../.github/workflows/platforms.yml)
в разделе Actions своего репозитория. В форке сначала включите Actions.
Выберите Run workflow и укажите параметр `target`. Из командной строки в своём клоне
можно выполнить `gh workflow run platforms.yml --ref main -f target=prepare`.
Для запуска нужен доступ к Actions на запись в выбранном репозитории.

| target | Результат |
| --- | --- |
| `prepare` (по умолчанию) | Проверка GCC, musl, MinGW, запуск тестовой программы в FreeDOS и сборка Watt-32 без сборки LMX |
| `linux` | Linux x86-64 Full и Terminal |
| `windows` | Windows x64 Full с окном и терминалом |
| `mac` | macOS arm64 Full |
| `linux-sdk`, `windows-sdk`, `mac-sdk`, `mac-intel` | Compact с библиотекой ABI 1, адаптерами и загрузчиком для Linux x86-64, Windows x64, Mac arm64 или Mac Intel соответственно |
| `android` | APK Full и Compact без подписи для обеих архитектур и ZIP Compact Terminal для arm64 и x86-64 |
| `freedos` | Четыре ZIP для x86. Full и Compact в режимах VGA/VESA и 80×25. В каждом ZIP есть LIBLMX.A и адаптеры для DJGPP C и C++ |
| `all` | Все девять вариантов сборки параллельно, включая три задания на Mac |

Архивы и SHA256SUMS доступны три дня в Artifacts выбранного запуска.
Задания имеют только право чтения репозитория. Они не публикуют релиз,
не используют секреты и не добавляют бинарные файлы в Git. При изменении
сценариев в main автоматически выполняется только проверка prepare.
Номера по умолчанию соответствуют именам текущей серии. Повторная сборка
из другого коммита может отличаться. Для сравнения используйте SHA коммита
в названии артефакта и SHA256SUMS из самого запуска.

### Другие цели и публикация

- [macOS](../../.github/workflows/embedded-desktop.yml) с параметром `architecture=both` собирает Full и Embedded для Intel и Apple silicon на соответствующих машинах.
- [Terminal для Windows и macOS](../../.github/workflows/terminal-desktop.yml) берёт проверенный Full. Для запуска из main укажите в [terminal-inputs.json](../../.github/terminal-inputs.json) список `build`, имя исходного ZIP, номер запуска и SHA-256. Если версия уже на сайте, задание проверяет её по опубликованному SHA256SUMS. Тест запускается на выбранной ОС без SDL и файлов оконного режима.
- [Terminal Android и RV64](../../.github/workflows/terminal-cross.yml) и [Embedded Android и RV64](../../.github/workflows/embedded-cross.yml) используют отдельные задания. В Full входит Commander. В Android Compact одна и та же библиотека `liblmx.so` используется из APK и [терминального клиента](../embedded/android/COMPACT.md). В SDK Embedded по-прежнему входит подписанный APK Compact.
- [Сборка комплектов](../../.github/workflows/release-kits.yml) проверяет входные файлы из [kit-inputs.json](../../.github/kit-inputs.json). В Compact и Full входят графы ядра, загрузчик и Tool. В Full добавляются графы остальных модулей, приложения и собранные для целевой платформы библиотеки Си. На настольных ОС проверяется пересборка после распаковки с отдельно установленным компилятором. Для ZIP под NT x86 и FreeDOS используются отдельные задания упаковки.
- Для NT x86 и FreeDOS обновите [platform-publication.json](../../.github/platform-publication.json), для остальных ZIP — [kit-publication.json](../../.github/kit-publication.json). Отправляйте эти файлы отдельными коммитами. Для двух подписанных APK используется [android-publication.json](../../.github/android-publication.json). [Задание выпуска](../../.github/workflows/publish-platforms.yml) сверяет конкретное задание в main, контрольную сумму и содержимое архива. Для Terminal на Mac и Windows должны пройти и сборка, и запуск.
- После публикации всех файлов обновите реестр, страницы и SHA256SUMS одним коммитом. Pages запустит подпись. Прежде чем убрать старые файлы, задание проверит подпись и соответствие каталога новому выпуску. Встроенный список в архиве предшествует его публикации. Для получения нового списка используйте `./lmx-cli install list --online --yes` в настольном Compact или `./lmx install: list online yes` в Full. [Проверка установки](../../.github/workflows/test-installed-tools.yml) сверяет полученный список и проверяет встраивание CPython из отдельных пакетов.

## Локально

Выполняйте команды из корня полного клона. Для каждого запуска выберите
новый каталог вне Git. Сценарии не перезаписывают готовый каталог.

```sh
git clone --depth 1 https://github.com/michael0xf/LMX.git
cd LMX
sudo bash tools/platforms/dependencies.sh all
bash tools/platforms/packages.sh linux ../out-linux
bash tools/platforms/packages.sh linux-sdk ../out-linux-sdk
bash tools/platforms/packages.sh windows ../out-windows
bash tools/platforms/packages.sh windows-sdk ../out-windows-sdk
bash tools/platforms/packages.sh freedos ../out-freedos
sudo bash tools/platforms/dependencies.sh nt4
bash tools/platforms/packages.sh nt4 ../out-nt4
```

Для NT 4.0 SP6a (i686) локальная цель `nt4` собирает четыре ZIP. Full и Compact
используют общие объекты для работы с архивами, HTTPS и подписью.
У каждого варианта отдельная точка входа GDI или Win32 Console. Переменная
`NT4_DLLS` задаёт папку с системными DLL из ВМ для сверки импортов.
Образы и DLL в Git не нужны. Оба Compact для NT содержат одну и ту же lmx.dll ABI 1,
заголовки, адаптеры и примеры. Версия NT по умолчанию 233-r21.
В FreeDOS встроен CWSDPMI. Отдельный Loader для DOS предназначен для установки модулей.

В сборки рабочего стола, NT и FreeDOS входит [набор Mozilla](https://curl.se/docs/caextract.html)
под MPL 2.0. [Сценарий](../../lmx-dev/libraries/install/https/release-ca.sh) проверяет SHA-256,
готовит уведомление и принимает локальную копию того же файла через `LMX_CA_ARCHIVE`.
Для повторной проверки импортов после упаковки выполните
`python3 -B tools/platforms/check-desktop.py ../out-nt4/*.zip`.
Проверка учитывает PE, ELF и Mach-O. Позднюю загрузку плагинов проверяйте
при запуске соответствующей функции на целевой ОС.

Это независимые команды для Ubuntu 24.04 x86-64. Вместо all при установке
зависимостей можно указать одну из этих пяти целей. Windows собирается
через MinGW. Две проверенные DLL извлекаются из зафиксированного комплекта
в GitHub Releases. Проверки запуска на Windows есть в [отдельном задании](../../.github/workflows/commander-windows-build.yml).
Для другого номера пакета задайте переменную `LMX_VERSION` (Full и FreeDOS),
`COMPACT_VERSION` или `EMBEDDED_VERSION` перед запуском packages.sh.

### Только подготовка FreeDOS

```sh
sudo bash tools/platforms/dependencies.sh freedos
bash tools/platforms/freedos.sh "$HOME/lmx-dos-sdk"
```

Сценарий сверяет SHA-256 пяти загрузок, устанавливает DJGPP 12.2 и CWSDPMI
в указанную папку, сохраняет исходники Watt-32 и образ FreeDOS 1.4.
Для теста он загружает FreeDOS в QEMU и проверяет вывод программы READY.EXE.
DOSBox нужен для генератора таблиц Watt-32. Архивы сохраняются в
`~/.cache/lmx/freedos` или в каталоге `LMX_DOWNLOADS`. Повреждённый архив
удалите из кэша и повторите подготовку в новом каталоге.
Для повторного использования SDK выполните

```sh
FREEDOS_SDK="$HOME/lmx-dos-sdk" bash tools/platforms/packages.sh freedos ../out-dos
```

### macOS

Нужны Xcode Command Line Tools, GNU GCC 15 (`gcc-15` и `g++-15`), CMake,
Python 3.11 или новее, zip и unzip. На Mac с Homebrew можно установить
компилятор и инструменты командой `brew install gcc@15 cmake python`.
Собирайте в собственной архитектуре процессора. Full и Embedded поддерживают arm64 и Intel. Подписка Apple для сборки не нужна.
Подписи Developer ID и нотариализации в тестовых архивах нет.

```sh
bash tools/platforms/packages.sh mac ../out-mac
bash tools/platforms/packages.sh mac-sdk ../out-mac-sdk
```

### Android

На Linux x86-64 нужны GCC, CMake, Ninja, JDK 17, Android SDK с
`cmdline-tools/latest/bin/sdkmanager` и принятые лицензии SDK. Задайте
`JAVA_HOME` и `ANDROID_HOME`. Сценарий устанавливает NDK 28.2.13676358,
SDK 34 и Build Tools 34.0.0. Он использует снимок HEAD без локальных правок.

```sh
bash tools/platforms/android.sh ../out-android
```

Для установки APK нужна подпись. [Официальное задание Android](../../.github/workflows/android-release.yml)
использует защищённое окружение android-release основного репозитория.
Не помещайте ключи и пароли в форк или в Git.
