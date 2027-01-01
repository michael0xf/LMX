# Библиотеки LMX

Этот архив одинаков на всех платформах. Для просмотра исходников достаточно распаковать его. Подключение к сети и подписка не нужны.

| Каталог | Что в нём |
| --- | --- |
| `third_party/` | Исходники библиотек, лицензии и файлы сборки |
| `lmx-dev/libraries/` | Модули LMX, клиенты баз данных, загрузчик и API |
| `docs/core_catalog/` | Адаптеры, сигнатуры, связующий код C, примеры и справка |
| `include_languages/` | Описания платформ и исходники языковых интерфейсов |
| `src/`, `lmx-dev/kernel-3/`, `seed/` | Ядро и исходные материалы для сборки инструментов |
| `prebuilt/` | Готовые файлы для разных процессоров и операционных систем |
| `tools/full/` | Сценарии сборки, проверки символов и вызовов из L2 |

Для своей системы откройте соответствующий каталог в `prebuilt/`. В `contents.json` поле `present` перечисляет собранные статические библиотеки, а `missing` показывает, какие ещё предстоит собрать. Код для другой архитектуры можно изучать и использовать при портировании. Запускать его следует в среде соответствующей архитектуры. Исходный коммит записан в `prebuilt/source-commit.txt`, запуски сборок перечислены в `prebuilt/inputs.json`.

Инструкции по сборке и проверке находятся в `tools/full/README.ru.md`. Набор инструментов зависит от платформы. Лицензии сторонних компонентов находятся в деревьях их исходников.

# LMX libraries

Every Full edition carries this same archive. Unpack it to study and edit the sources offline.

The third-party trees and licences are under `third_party/`. LMX modules and their API are in `lmx-dev/libraries/`. The adapter sources, C shims, signatures, examples and documentation are under `docs/core_catalog/`. See `include_languages/` for language interfaces, `src/` and `lmx-dev/kernel-3/` for the kernel, and `seed/` for bootstrap sources.

Under `prebuilt/`, choose a target directory and read its `contents.json`. The `present` and `missing` lists describe which static archives have been compiled for that target. Binaries for other systems require a compatible runtime or a rebuild. See `tools/full/` for build and symbol checks. The source revision is in `prebuilt/source-commit.txt`. The run IDs and revisions of the compiled files are in `prebuilt/inputs.json`.
