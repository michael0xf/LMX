# LMX Loader

## Запуск

Распакуйте архив. В каталоге `LMX` откройте терминал. Для Windows используйте
`.\lmx.exe` вместо `./lmx`. В исполняемый файл встроены полный граф ядра,
загрузчик, libcurl для HTTPS, подписанный список модулей и открытый ключ.

Установленные модули, принятый список и временные файлы установки
находятся в `data/modules` рядом с `lmx`. Каталог должен быть доступен
для записи. При переносе сборки скопируйте также `data`.

- `./lmx check` проверяет подпись и содержимое встроенного списка без сети.
- `./lmx about` печатает лицензию LMX и контакты автора.
- `./lmx install list` показывает все варианты из подписанного списка.
- `./lmx install list --online --yes` обновляет список по сети.
- `./lmx install add NAME VERSION --from FOLDER` показывает план установки
  из папки. Добавьте `--yes` для установки. Для загрузки по HTTPS замените
  `--from FOLDER` на `--online --yes`.

Скопируйте первые два поля строки. Например, для Windows x64 на другой
системе укажите `lmx@windows-x86_64` и версию из списка. Для установки
и удаления используйте одно и то же имя. Варианты для других платформ
записываются отдельно в `data/modules/.target-PLATFORM/`. Для запуска
приложения на текущей платформе служит команда
`./lmx install run NAME VERSION`. Удалить версию можно командой
`./lmx install remove NAME VERSION --yes`. Для установки из исходников
может понадобиться компилятор. Чтобы указать свой набор доверенных корневых
сертификатов в формате PEM, задайте переменную `CURL_CA_BUNDLE`.

## Getting started

Unzip the archive and open a terminal in the `LMX` directory. On Windows,
use `.\lmx.exe` in place of `./lmx`. The executable includes the full kernel
graph, module loader, libcurl for HTTPS, a signed catalogue and its public key.

The loader keeps installed modules, its accepted catalogue and working
files in `data/modules` beside `lmx`. Use a writable installation directory.
To move an installation, include its `data` folder.

- `./lmx check` verifies the built-in catalogue and its signature offline.
- `./lmx about` prints the LMX license and author contact details.
- `./lmx install list` lists all variants in the signed catalogue.
- `./lmx install list --online --yes` updates the catalogue online.
- `./lmx install add NAME VERSION --from FOLDER` previews a local install.
  Add `--yes` to install. Replace `--from FOLDER` with `--online --yes` to
  download over HTTPS.

Copy the first two fields of a row. For example, on another OS use
`lmx@windows-x86_64` and the listed version to get the Windows x64 build.
Use the same name for installation and removal. Foreign builds live under
`data/modules/.target-PLATFORM/`. Run a compatible local application with
`./lmx install run NAME VERSION`. Remove a version with
`./lmx install remove NAME VERSION --yes`. Building from source may require a
compiler. Set `CURL_CA_BUNDLE` to use a custom PEM file of trusted roots.
