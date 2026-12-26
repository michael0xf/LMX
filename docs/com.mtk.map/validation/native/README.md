# Проверка Mix и LMX Commander на L2

Запуск из корня LMX на Linux x86-64. Рабочий каталог создаётся вне репозитория. Нужны Bash и GCC. Исходники проверки и вычисляемые правила написаны на L2. Временный графический стенд и Python для этого запуска не нужны.

Для [снимка целого документа и разреза после 100 000 правок](../../src/KERNEL-STATUS.md)
потребуется также Python 3. После сборки Tool запустите

```sh
sh docs/com.mtk.map/validation/native/check_snapshot.sh "$D/tool/lmx"
```

На Tool 223 пять [проб полей, корневых констант и группового присваивания](../../src/KERNEL-STATUS.md)
запускаются отдельно. Без `fields` скрипт включает также известные отказы переводчика.

```sh
sh docs/com.mtk.map/validation/native/probe_vectors.sh "$D/tool/lmx" fields
```

## Получение Tool из seed

Достаточно одного перехода. Если совместимый Tool уже собран, можно использовать каталог с его файлами `lmx`, `lmx.lmx` и `lmx.build` и начать со следующего блока.

```bash
set -eu
export D="$(mktemp -d)"
mkdir -p "$D/seed" "$D/tool"
K=lmx-dev/kernel-3
. tools/lmx_dev/target_row.sh
cp seed/linux/lmx.{c,lmx,build} "$D/seed/"
lmx_target "$D/seed/lmx.build" ""
gcc $CFLAGS -O0 -o "$D/seed/lmx" "$D/seed/lmx.c" $LIBS
"$D/seed/lmx" "$PWD/$K/recipe.lm2" "$PWD/$K" "$PWD/$K/tool-program.lm2" "$D/tool"
lmx_target "$D/tool/lmx.build" ""
gcc $CFLAGS -O0 -o "$D/tool/lmx" "$D/tool/lmx.c" $LIBS
```

## Запуск

Пакет собирается из `.lm2`. Файлы данных загружаются по путям в момент запуска, поскольку Tool читает все исходники пакета вместе. Объединять несколько независимых документов с одинаковым корнем `document` не следует.

```bash
set -eu
F=docs/com.mtk.map
N="$F/validation/native"
T="$D/tool"
P="$(mktemp -d)"
mkdir -p "$P/src/modules" "$P/out"
cp "$F"/{http,lmx_commander}/*.lm2 "$N/check.lm2" "$P/src/modules/"
"$T/lmx" "$PWD/$N/recipe.lm2" "$P/src" "$PWD/$N/program.lm2" "$P/out"
. tools/lmx_dev/target_row.sh
lmx_target "$T/lmx.build" ""
gcc $CFLAGS -O0 -o "$P/out/lmx" "$P/out/lmx.c" $LIBS
"$P/out/lmx"
```

25 декабря, Linux x86-64, GCC 14.2. [Проверка](check.lm2) завершилась с кодом 0.

```text
bars 2, buttons 17, workspaces 1
bars 1, buttons 3, workspaces 1
Mix + LMX Commander OK
```

Reader и Builder строят графы [корня](../../lmx_commander/layout.lmx), [вложенного документа](../../lmx_commander/example.lmx), [меню](../../lmx_commander/menus.lmx) и [письма](../../http/request.lmx). Проверка читает вхождения `item`, панель поиска и высоты, обращается к реализации адресов, допуска, выбора шрифта, прокрутки, каретки и истории. Ненулевой код 1–2 означает проблему чтения, 21–23 относится к письму, 31–39 к структуре документов, 41–56 к поведению, включая выбор получателя, разворот, вертикальную компоновку, число кнопок в ряду, строку терминала, ввод приложения и открытие закладки. Коды 57 и 58 относятся к привязкам меню Tools и значков приложений. У корня семь верхних и десять нижних кнопок. Дополнительно проверяются отступ при переносе, разметка исходника и ошибка чтения. Окно, сокеты, обработка действий и владелец документа в этот запуск не входят.

[Временная обвязка](../temporary/README.md) использует тот же Tool и отдельную программу обмена командами.
