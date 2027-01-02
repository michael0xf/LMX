# 198 библиотек FreeDOS Full

[Эталонный список](../archives.txt) задаёт 198 статических архивов для DJGPP. В `LMX/ABI/FULL/FILES.TXT` слева стоит короткое имя файла на FAT, справа — исходное. В том же каталоге лежит `contents.json` под коротким именем из этой таблицы. Поле `present` перечисляет библиотеки, а `services` — три зависимости среды исполнения.

| Архив | Назначение |
| --- | --- |
| `libsupport.a` | Недостающие функции C99 и POSIX, в том числе математические функции и работа со временем |
| `libpthread.a` | [Кооперативные потоки](threads/README.md), синхронизация и атомарные операции |
| `libwatt.a` | Сетевой стек Watt-32 |

Для компоновки из каталога `LMX` выполните `gcc app.o @ABI/FULL.RSP -o app.exe`. Если одно имя экспортируют несколько библиотек, перед файлом ответов укажите нужный архив из `FILES.TXT`. Заголовки и флаги каждого примера указаны в [cases.tsv](clients/cases.tsv) и [check.py](clients/check.py). Тексты лицензий собраны в `ABI/LICENSES.ZIP`.

## Проверка двух опубликованных Full

Для проверки нужны Linux x86-64, DJGPP 12.2, QEMU, FreeDOS 1.4 и заголовки, созданные при сборке. Из корня репозитория в Ubuntu используйте следующие команды. Задайте `GUI` и `TERMINAL` как пути к двум ZIP. Для чтения артефакта сборки через GitHub CLI нужен доступ к Actions.

```sh
set -eu
work=$(mktemp -d)
sudo bash tools/platforms/dependencies.sh freedos
bash tools/platforms/freedos.sh "$work/sdk"
. "$work/sdk/env.sh"
run=$(jq -er '.sources[] | select(.targets | index("freedos-x86")) | .run' .github/library-inputs.json)
gh run download "$run" -n headers-freedos-x86 -D "$work"
python3 -B tools/full/dos/clients/headers.py unpack "$work/headers.tar.gz" "$work/includes"
sh tools/full/dos/clients/noise.sh "$work/includes/netlib"
python3 -B tools/full/verify_freedos.py --published "$GUI" "$TERMINAL" > "$work/checked.json"
bash tools/full/dos/clients/release.sh "$work/includes" "$work/results" "$GUI" "$TERMINAL"
```

Если срок хранения артефакта истёк, соберите заголовки по рецепту [Full library inventory](../../../.github/workflows/full-inventory.yml) на зафиксированном коммите. Передайте корневой каталог этой сборки вместо `"$work/includes"`. Файлы библиотек во всех четырёх прогонах берутся из проверяемых ZIP.

[Проверка состава](../verify_freedos.py) сопоставляет содержимое ZIP, таблицу имён, `contents.json` и эталон. Она проверяет формат каждого объекта i386 COFF и индекс символов. [Проверка интерфейса](clients/launch.py) запускает оба Commander с вводом через BIOS, читает экран, открывает калькулятор и SQLite, проверяет сохранение состояния и выход.

Для каждого идентификатора кросс-компилятор DJGPP компонует отдельный [клиент на C](clients/cases). Карта компоновки должна показать, какой объект нужного архива разрешил прямую ссылку клиента. FreeDOS выполняет клиенты в QEMU с 48 МиБ памяти. Результаты сравниваются побайтово. Второй прогон начинается с [распаковки ZIP](clients/extract.c) внутри FreeDOS. Проверка читает FAT16 без поддержки длинных имён, отвергает записи VFAT и сверяет каждый файл с оригиналом. Для повторной компоновки архивы читаются с этого диска.

## Границы портов

PnetCDF использует один локальный процесс MPI. Sokol рисует через программный рендерер SDL3. Для сетевой работы нужны пакетный драйвер и настройка Watt-32. Для генерации случайных данных нужен драйвер RANDOM$. Проверки клиентских библиотек баз данных выполняются без удалённых серверов. Каждый тест проверяет конкретную операцию из своего исходного файла.
