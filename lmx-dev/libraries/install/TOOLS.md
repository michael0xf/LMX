# Компиляторы и Python для личной папки

Все эти инструменты устанавливаются по желанию. Писать и запускать программы LMX можно без них. Для исполнения в готовом LMX есть интерпретатор, для генерации машинного кода на поддерживаемых платформах — встроенный SLJIT. Внешний компилятор C понадобится, например, чтобы пересобрать сам LMX из исходников.

В [подписанном списке](modules.v2.lmx) 29 архивов инструментов. Для каждого
указаны адрес поставщика (`primary`), путь в папке без сети (`path`),
точный размер в байтах (`bytes`) и сумма **всего архива** (`sha256`).
На GitLab копируется сам список. У архивов поставщиков нет второй
проверенной копии, поэтому в их записях стоит `mirror: "-"`.

| Инструмент и версия в списке | Linux с glibc | macOS | Windows |
| --- | --- | --- | --- |
| TinyCC, поставка `tccbox` 2025.10.27 | x86-64 и ARM64, от 2.17 | Intel от 10.9, Apple Silicon от 11 | x86-64, от 10 |
| GCC 15.2.0-1 | x86-64 и ARM64, от 2.28 | — | x86-64 с UCRT, от 10 |
| Clang 21.1.8-1 | x86-64 и ARM64, от 2.28 | Intel и Apple Silicon от 11 | x86-64 с UCRT, от 10 |
| CPython 3.13.18+20261215 | x86-64 и ARM64, от 2.17 | Intel от 10.15, Apple Silicon от 11 | x86-64 и ARM64, от 8.1 |
| CPython 3.14.11+20261215 | x86-64 и ARM64, от 2.17 | Intel от 10.15, Apple Silicon от 11 | x86-64 и ARM64, от 10 |

В таблице приведены ориентиры для запуска инструментов. Загрузчик выбирает
платформу и архитектуру без сравнения номеров версий LMX, ОС и libc.
Например, xPack допускает более ранние версии Windows с UCRT. Наличие
UCRT проверяется по самой библиотеке. Для Windows
на ARM64 нужна поддержка приложений ARM64. В выбранном выпуске GCC нет архива
для Mac. Там можно взять Clang. Для Windows ARM64 нет собственных сборок
этих трёх компиляторов в списке. В системе Linux только с musl нужны отдельные сборки.
Статический загрузчик x86-64 выбирает пакеты GNU при наличии в системе
загрузчика ELF `/lib64/ld-linux-x86-64.so.2`. Если компилятор уже
установлен, можно указать его при сборке LMX.

## Windows NT 4.0 SP6a и FreeDOS x86

В папке `LMX` распакованной сборки 233-r25 запустите `GET GCC` или
`GET PYTHON`. Каждая команда устанавливает только запрошенный пакет.
Загрузчик сверяет подпись каталога и SHA-256 архива. Пакеты хранятся в
`data/modules` на NT и в `DATA\M` на FreeDOS рядом с загрузчиком. В Full он лежит в `abi` на NT
и в `COMPACT` на FreeDOS. Системная установка не требуется.
В FreeDOS распакуйте Full в корень диска, например в `C:\LMX`.
Вложенные каталоги могут превысить ограничение длины пути при установке GCC.

| Система | Компилятор | Python |
| --- | --- | --- |
| NT x86 | [MinGW GCC 4.7.2](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/gcc472n1.zip) | [CPython 2.4.4](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/py244nt1.zip) |
| FreeDOS | [DJGPP GCC 9.3.0](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/gcc930d1.zip) | [MicroPython 1.24.1](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/py1241d1.zip) |

Для автономной установки скопируйте [подписанный каталог](modules.v2.lmx)
под именем `MODULES.LMX` в папку `C:\MIRROR`, а нужные ZIP из таблицы
положите в `C:\MIRROR\TOOLS` без переименования. Из папки `LMX` запустите
`GET GCC C:\MIRROR` и `GET PYTHON C:\MIRROR`. Для работы по сети на FreeDOS
понадобятся пакетный драйвер, настройка Watt-32, верные часы и RANDOM$.

Команда `PYTEST` проверяет чтение и изменение целого поля через адаптер LMX.
На NT она проверяет расширение и встраивание CPython. На FreeDOS доступен
ограниченный диалект MicroPython со статически связанным адаптером.
Используйте эти версии только с доверенными локальными программами.

В Full выполните `REBUILD` из папки `LMX` со свежим каталогом исходников
и без `OUT`. В FreeDOS вернитесь в эту папку после каждой из двух перезагрузок
и повторите `REBUILD`. После последней перезагрузки выполните `GCCENV`
для запуска CWSDPMI. Готовые файлы находятся в `OUT`. Команда `GCCENV`
также позволяет запускать установленный компилятор в текущей оболочке.

[Исходники и лицензии пакетов](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-x86-tool-sources-r1.zip) и
[сценарии упаковки](../../../dev/k3-work/astra-web/x86/toolpacks/README.md)
опубликованы отдельно от сборок LMX.

<a id="compiler-path"></a>
## Расположение GCC

[Установить GCC вместе с LMX Tool](README.md#переводчик-lmx-tool-и-gcc) можно по запросу любого из этих инструментов. Пару определяют платформа и версия GCC в подписанном списке. Компилятор хранится в `data/modules` внутри каталога приложения. В Linux откройте этот каталог приложения в терминале и проверьте версию компилятора.

```sh
"./data/modules/gcc@15.2.0-1/xpack-gcc-15.2.0-1/bin/gcc" --version
```

В Windows PowerShell та же команда выглядит так.

```powershell
& ".\data\modules\gcc@15.2.0-1\xpack-gcc-15.2.0-1\bin\gcc.exe" --version
```

Для другой версии используйте путь из сообщения установщика. Чтобы выбрать этот компилятор при сборке, передайте его полный путь в `CC`. Если GCC уже установлен этим загрузчиком, при установке подходящего LMX Tool его не придётся скачивать повторно.

## Откуда взяты адреса и суммы

- **TinyCC**. У [пяти файлов на PyPI](https://pypi.org/project/tccbox/2025.10.27/#files)
  сверены SHA-256 и BLAKE2b-256 из адреса. Точные размеры и адреса указаны в
  [метаданных PyPI](https://pypi.org/pypi/tccbox/2025.10.27/json) и взяты из
  [зафиксированного списка файлов](https://github.com/comphy-lab/marangoniSheetFEM/blob/20dae489fa2ea99365ffdc84eb3065b4606ea7ae/uv.lock).
  Файл `.whl` представляет собой ZIP. В нём уже лежит
  [исполняемый файл](https://github.com/metab0t/tccbox/blob/be2df723d91a4e92cc020467f51f5edba503dae4/src/__init__.py)
  `tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/bin/tcc`, на Windows —
  `tccbox-2025.10.27.data/purelib/tccbox/tcc_dist/tcc.exe`.
  Перед установкой обновите список командой `lmx-cli install list --online --yes`.
  Установка обходится без pip и Python. Номер 2025.10.27 относится к пакету.
  Это другая сборка TinyCC, чем проверенная в [опыте с ядром 225](../../../dev/k3-work/astra-web/portability/KERNEL.md).
- **GCC и Clang**. У xPack точные размеры, адреса и суммы указаны в
  [выпуске GCC](https://api.github.com/repos/xpack-dev-tools/gcc-xpack/releases/tags/v15.2.0-1)
  и [выпуске Clang](https://api.github.com/repos/xpack-dev-tools/clang-xpack/releases/tags/v21.1.8-1).
  Все восемь сумм совпали с таблицами поставщика для
  [GCC](https://xpack-dev-tools.github.io/gcc-xpack/blog/2025/10/14/gcc-v15-2-0-1-released/)
  и [Clang](https://xpack-dev-tools.github.io/clang-xpack/blog/2026/03/05/clang-v21-1-8-1-released/).
  В четырёх архивах для Linux и macOS у ссылки `bin/llvm-ml64` нет цели
  `bin/llvm-ml`. [Сценарий упаковки](../../../tools/platforms/clang/repack.sh)
  проверяет исходную сумму и исключает ровно одну запись tar. Компилятор,
  остальные файлы и лицензии сохранены побайтово. Для архивов `-lmx1.tar.gz`
  загрузчик использует размер и SHA-256 из обновлённого подписанного каталога.
  В Windows используется исходный ZIP.
  При ручной распаковке [GCC](https://xpack-dev-tools.github.io/gcc-xpack/docs/install/)
  и [Clang](https://xpack-dev-tools.github.io/clang-xpack/docs/install/)
  сохраняется верхняя папка с номером версии. Для сборки конкретной
  программы могут понадобиться заголовки и средства разработки самой ОС.
- **Python**. В [выпуске Astral 20261215](https://api.github.com/repos/astral-sh/python-build-standalone/releases/tags/20261215)
  взяты поля `browser_download_url`, `size` и `digest` двенадцати
  [архивов](https://github.com/astral-sh/python-build-standalone/releases/tag/20261215)
  `install_only.tar.gz` обычного CPython с GIL.
  В URL знак `+` записан как `%2B`, в имени файла остаётся `+`.
  См. [условия запуска](https://github.com/astral-sh/python-build-standalone/blob/20261215/docs/running.rst)
  и [целевые системы](https://github.com/astral-sh/python-build-standalone/blob/20261215/cpython-unix/targets.yml).

## Границы проверки

[Проверка настольных комплектов](../../../tools/platforms/check-installed-tools.py)
создаёт пустой профиль, обновляет подписанный каталог и устанавливает каждую
доступную версию. GCC и Clang собирают программу на C, TinyCC запускает её
через `-run`. [Хост на C](../../../tools/platforms/python-embed.c) загружает
установленную библиотеку CPython и проверяет её версию и стандартные модули.
Отдельный тест импортирует адаптер LMX установленным Python. После проверки
загрузчик удаляет пакет. Запуск тестов выполняется отдельно от установки.
См. также [план встраивания](../../../include_languages/python/DEPLOYMENT.md).
У `install_only` нет `PYTHON.json`. Поле `license` указывает основную
лицензию инструмента. Лицензии компонентов находятся в поставке.

[Проверка распаковки](tests/archives.sh) использует местные архивы.
[Распаковщик](port_archive.h) читает ZIP и один поток gzip с tar.
Принимаются обычные файлы, каталоги и ссылки на известные элементы
внутри архива. В Windows ссылки на файлы заменяются копиями, ссылки на
каталоги отклоняются. Пределы — 100 000 имён, 4 ГиБ данных, до 64
каталогов в пути и менее 1024 байт на относительное имя. Форматы со
специальными файлами, разрежёнными областями, продолжением gzip
или дополнительной суммой заголовка gzip не поддерживаются.

## Что входит в сам загрузчик

Для доставки по HTTPS загрузчик использует статически собранные
[libcurl](../../../third_party/lmx_c99_compact/vendor/curl/COPYING),
[Mbed TLS](../../../third_party/lmx_c99_compact/vendor/mbedtls/LICENSE)
и [zlib](../../../third_party/lmx_c99_compact/vendor/zlib/LICENSE).
Тексты лицензий в комплекте называются `licenses/curl.txt`,
`licenses/mbedtls.txt` и `licenses/zlib.txt`. Дополнительные уведомления
из исходных файлов входят в `licenses/NOTICES.txt`. Их собирает
[сценарий упаковки](../../../docs/com.mtk.map/http/network/kit/licenses.sh).
Для чтения архивов и сверки подписи используются уже входящие в комплект
[miniz](../../../third_party/lmx_c99_compact/vendor/miniz/LICENSE) и
[libsodium](../../../third_party/lmx_c99_compact/vendor/libsodium/LICENSE).
Сами компиляторы и Python в исполняемый файл не включены.
