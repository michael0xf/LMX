# Ф3. Что Tool 223 переводит в Mix

Linux x86-64, TinyCC, ядро `b194e2387` и `seed/linux` из `12b521d1f`.
Для проверки взяты все 18 файлов [src](../../../../../docs/com.mtk.map/src/) без нативной привязки.
Единица счёта — именованное тело метода, как в [kernel_status.py](../../../../../docs/com.mtk.map/validation/kernel_status.py).
Сигнатуры, модели данных и поля с адресами методов в число 405 не входят.

**43 метода** дошли до штатной сборки и исполняемых проверок.
Ещё **13 методов** Tool перевёл в C, но TinyCC отклонил сборку с `-Werror`.
Для остальных 349 зафиксировано, на каком шаге остановилась проверка.
[Таблица всех методов](methods.tsv) содержит имя, строку объявления, имя пробы,
место отказа, сообщение и список проходов. Код выхода относится к группе,
а не к каждому её участнику.

## Какие формы стоит разобрать первыми

1. **Модель за указателем.** В 120 телах Tool отклонил чтение поля через `:@`,
   ещё в 16 — шаг по такому адресу. Часть мест можно уточнить в самом Mix.
   Для ядра интересны случаи, когда модель известна из присвоенного значения.
2. **Вызов через поле.** В 71 теле Tool сообщил об отказе на пути к методу.
   Например, `MapVector\get` хранит адрес `MapVectorGet\get`.
   Прямой вызов второго проходит. Отдельно встречается отказ при генерации
   точки входа метода, адрес которого взят.
3. **Инициализация полей.** В 35 телах Tool не распознал поле как одну запись.
   Среди примеров есть и `scope :@MapScopeModel MapNil`, и `baseRevision :int`.
   Это одна диагностика, причины у объявлений могут различаться.
4. **Строка в `throw`.** Это уже граница между Tool и C. Она воспроизводится
   даже на сумме размеров в `MapSizeSum\sum`. Подробности ниже.

Это счётчики первых обнаруженных препятствий. Они не предсказывают, сколько
методов пройдёт после исправления одной формы. В частности, у `node` из
`MapDocumentMessage\apply` стоит сначала проверить саму запись Mix.

## Что проверить на 224

Отдельная группа `--stage retry224` повторяет восемь вызовов. На 223 в ней
видны все восемь сообщений ниже. Сравнивайте сообщения внутри методов.
Итоговый код 15 относится к записи точки входа `erase` в той же группе.

| Форма | Файл и строки | Что повторить |
| --- | --- | --- |
| `length(vector)` при `vector :@` | `collections.lmx`, 525, 1032 | `MapIteratorCreate\create` и `MapIteratorSnapshot\snapshot`. Оба начинают с `end := length(vector)` при отрицательном `end`. |
| Та же длина при проверке диапазона | `collections.lmx`, 1112, 1131, 1253 | `MapLiveEnumerate\enumerate`, `MapLiveNilling\nilling` и `MapLiveCopyFrom\copyFrom`. У первого отказ уже в присваивании перед условием. |
| Та же длина в аргументе | `collections.lmx`, 1213 | `MapLiveClear\clear` передаёт `length(vector)` в `MapLive\erase`. |
| `Имя :: (…)` в корне | `io.lmx`, 5–6, 377, 387 | `MapFileReadAPI` и `MapFileWriteAPI` задают типы полей `MapFilePort`. У `MapIOWrite\write` и `MapIORead\read` отказ на шаге `files\writeText` или `files\readText`. Само объявление сигнатуры не названо причиной. |

В первых шести методах длина через `:@` — первое препятствие. Ещё пять
выражений этой формы есть в `MapTreeReplace\replace` (`storage.lmx`, 667 и 672),
`MapDecimalText\format` и `MapLinkDetect\check` (`api.lmx`, 36, 37 и 88).
Там Tool указал на другие препятствия. Эти три метода в группу не включены.

**Копия среза.** Прямого `a[begin:end]` в этих 18 файлах нет.
После проверки 224 можно будет сравнить с ним ручные циклы в
`MapVectorRange\range` (`collections.lmx`, 123–127) и `MapTextCopy\slice`
(`values.lmx`, 77–81). У `MapBytesSlice\slice` (`bytes.lmx`, 108) другой
договор. Его `view` сохраняет общее хранилище.

**Метки циклов.** Все 16 `break` и 8 `continue` написаны без метки.
Среди первых отказов обеих последних форм нет.

## Итоги по файлам

| Файл | Всего | Исполнено | Отказ C | Тело | Вызов | Зависимость | Точка входа |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `contracts.lmx` | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| `collections.lmx` | 91 | 16 | 3 | 63 | 7 | 2 | 0 |
| `bytes.lmx` | 49 | 4 | 10 | 11 | 2 | 9 | 13 |
| `placement.lmx` | 4 | 0 | 0 | 4 | 0 | 0 | 0 |
| `storage.lmx` | 43 | 4 | 0 | 37 | 1 | 1 | 0 |
| `cursor.lmx` | 39 | 0 | 0 | 38 | 0 | 1 | 0 |
| `values.lmx` | 17 | 2 | 0 | 15 | 0 | 0 | 0 |
| `dictionary.lmx` | 15 | 0 | 0 | 15 | 0 | 0 | 0 |
| `tags.lmx` | 19 | 2 | 0 | 16 | 1 | 0 | 0 |
| `scope.lmx` | 13 | 0 | 0 | 9 | 0 | 4 | 0 |
| `anchors.lmx` | 9 | 4 | 0 | 4 | 1 | 0 | 0 |
| `persistence_marks.lmx` | 7 | 3 | 0 | 4 | 0 | 0 | 0 |
| `api.lmx` | 26 | 2 | 0 | 23 | 0 | 1 | 0 |
| `io.lmx` | 16 | 2 | 0 | 12 | 1 | 1 | 0 |
| `factory.lmx` | 26 | 0 | 0 | 15 | 0 | 11 | 0 |
| `bunch_metadata.lmx` | 7 | 3 | 0 | 3 | 0 | 1 | 0 |
| `concurrency.lmx` | 16 | 0 | 0 | 16 | 0 | 0 | 0 |
| `transfer.lmx` | 7 | 0 | 0 | 7 | 0 | 0 | 0 |
| **Всего** | 405 | 43 | 13 | 292 | 13 | 31 | 13 |

В столбце `status` у каждого метода ровно один результат.

- `ok`. В программе с обычными входами проверены 39 методов через
  [check_forms.sh](../../../../../docs/com.mtk.map/validation/native/check_forms.sh).
  Ещё четыре метода открытых меток прошли
  [check_marks.sh](../../../../../docs/com.mtk.map/validation/native/check_marks.sh)
  на 100 метках. В числе проверок 6 084 пары интервалов и 1 183 разреза.
- `C`. Есть определение метода в C. Сам он или его зависимость не проходит
  компиляцию. Для `MapBytesTrim\trim` это вызов `MapBytesShift\shift`.
- `body`. В сообщении `in` указан сам метод. В таблице приведена диагностика Tool.
- `call`. Tool указал на пробный вызов. Нулевые аргументы здесь служат
  только для достижимости. Десять отказов касаются результата, ещё два —
  аргумента-массива, один — `MapSnapshotImport\import`. Такой отказ сам
  по себе не доказывает ошибку тела.
- `dependency`. Во втором проходе отказ относится к другому достигнутому
  методу. В `site` указан один короткий путь к нему по вызовам и полям
  с известным адресом. Число после имени — строка вызова в файле метода.
- `entry`. Tool остановился при записи точки входа для метода с взятым адресом.
  Показан путь до этого адреса. Для `view` и `matches` отказ повторён также
  отдельно на `MapBytesSlice\slice` и `MapBytesEqual\equal`. Путь для остальных
  определён по исходнику и отказу группы.

### Короткие примеры из исходников Mix

Номера строк относятся к `docs/com.mtk.map/src`. Для каждого отказа взят метод, в теле которого Tool выдал сообщение (`body`). Строка указывает на соответствующее выражение в исходнике. Фрагменты по отдельности не запускались.

| Файл | Метод и строка | Фрагмент | На чём останавливается Tool |
| --- | --- | --- | --- |
| `contracts.lmx` | `MapIntegerRecord\make`, 22 | `return: @value` | Перевод прошёл. В C есть определение метода. |
| `collections.lmx` | `MapVectorSet\set`, 46 | `MapVector\get(vector, index)` | Вызов через поле `get`. В `MapVector` оно хранит адрес метода. |
| `bytes.lmx` | `MapBytesAllocate\allocate`, 42 | `MapVector\create()` | Вызов через поле `create` в `MapVector`. |
| `placement.lmx` | `MapWorldBind\bind`, 34 | `scope\home` | Поле `home :@ MapNil` в `MapScopeModel` не распознано как одна запись. |
| `storage.lmx` | `MapTreeAllocateId\allocateId`, 10 | `document\scope` | Типизированное поле `scope :@MapScopeModel MapNil` не распознано как одна запись. |
| `cursor.lmx` | `MapCursorNext\next`, 145 | `cursor\scope` | Чтение поля через `cursor :@` без модели курсора. |
| `values.lmx` | `MapValueText\convert`, 240 | `MapText\join(MapText\slice(text, 0, 1), text)` | Вложенный вызов с `throws`. В сообщении указано `join`. |
| `dictionary.lmx` | `MapDictionaryBoundary\find`, 109 | `MapQuery\range(document, dictionary\key, 0, MapTree\length(document))` | Tool сообщает о шаге за результатом `range`. В исходнике вызов стоит в инициализаторе. |
| `tags.lmx` | `MapTagCreate\create`, 20 | `end > MapTree\length(document)` | Вызов с `throws` в правой части логического ИЛИ. При истинной левой части он пропускается. |
| `scope.lmx` | `MapScopeProject\project`, 87 | `accept(value)` | Для `accept :@` Tool сообщает, что операнды требуют преобразования. |
| `anchors.lmx` | `MapAnchorCreate\create`, 78 | `merge(@MapItemModel, @MapAnchorModel)` | Слияние двух моделей в теле метода. |
| `persistence_marks.lmx` | `MapRestoreScopes\restore`, 160 | `MapVector\size(snapshot\scopes)` | Подсчёт областей снимка вызовом через поле `size`. |
| `api.lmx` | `MapAccessProject\project`, 126 | `actual\tag` | У локального `actual :@` нет модели для шага `tag`. |
| `io.lmx` | `MapIOWrite\write`, 377 | `files\writeText(path, sys.toLmx(snapshot))` | Шаг `writeText` через поле с типом `@MapFileWriteAPI`. |
| `factory.lmx` | `MapFactoryBind\bind`, 217 | `key\dictionary` | Первый шаг от `key :@` в левой части `key\dictionary\calculator := operation`. |
| `bunch_metadata.lmx` | `MapCutCapture\capture`, 72 | `item\cursor` | Поле `cursor :@MapCursorModel MapNil` у `MapItemModel` не распознано как одна запись. |
| `concurrency.lmx` | `MapDocumentMessage\apply`, 217 | `MapOwnerApply\apply(node, request)` | Имя `node` не объявлено в методе. Стоит проверить исходник самого Mix. |
| `transfer.lmx` | `MapFileMessage\readSnapshot`, 145 | `\files\readText(path)` | Шаг `readText` через собственное поле `files :@ 0`. |

### Другие формы в тех же файлах

| Файл | Метод и строка | Фрагмент | На чём останавливается Tool |
| --- | --- | --- | --- |
| `collections.lmx` | `MapIteratorCreate\create`, 525 | `length(vector)` | Параметр `vector :@` не распознан как массив или указатель на структуру. |
| `collections.lmx` | `MapVectorIndexBy\indexBy`, 1306 | `equal(left := vector[i], right := value)` | Для `equal :@` имя аргумента `left` прочитано как необъявленное. |
| `concurrency.lmx` | `MapOwnerApply\apply`, 109 | `request\baseRevision` | У `MapEditRequest` поле `baseRevision :int` объявлено без начального значения. |
| `concurrency.lmx` | `MapNoticeConsumer\changed`, 263 | `sys.fromLmx(text)` | В этой форме перевода Tool сообщает об отсутствии поддержки операции `sys`. |

## Примеры из комплекта

В проходе `examples` проверены три файла из [examples](../../../../../docs/com.mtk.map/examples/)
поверх того же графа. Tool завершил перевод с кодом 11. До исполнения этих
примеров дело не дошло. Проверки на реальных данных из `validation/native`
выполнялись отдельно.

| Файл | Место | Короткий фрагмент | Результат |
| --- | --- | --- | --- |
| `storage_cases.lmx` | `MapStorageCases\variableDepth` | `document\root` | У `document :@` не установлена модель. |
| `tag_cases.lmx` | `MapTagCases\overlapsAndValues` | `MapQuery\range(...)` | Tool сообщает о шаге через результат вызова. |
| `message_case.lmx` | `MapMessageExample\submit` | `answer: accepted` | В строке ответа нужен путь к методу. |
| `message_case.lmx` | `MapLoadExample\start` | `owner\document` | Чтение через `owner :@` без модели. |

## Повторение

Из корня репозитория с `TOOL`, указывающим на исполняемый файл Tool 223,
и `CC`, указывающим на TinyCC. Для каждого запуска нужна новая папка.
Следующие команды запускают две программы на реальных данных, а затем
только переводят отдельный метод и группу.

```sh
R=dev/k3-work/astra-web/mix/f3-223
N=docs/com.mtk.map/validation/native
OUT=$(mktemp -d)
export CC="${CC:-tcc}"
sh "$N/check_forms.sh" "$TOOL"
sh "$N/check_marks.sh" "$TOOL"
python3 -B "$R/probe.py" "$TOOL" "$OUT/one" --method 'MapCursorNext\next'
python3 -B "$R/probe.py" "$TOOL" "$OUT/strict" --stage strict
```

[Сценарий](probe.py) для `--method` и `--stage` останавливается до
исполнения. У синтетических проб нули и пустые строки служат только
для достижимости тела. **Не запускайте полученный из проб бинарник.**
Отказ в отдельном методе выше ожидаем, поэтому в оболочке с `set -e`
запустите его отдельной командой.

Для повторения указаны имена групп в столбце `runs` таблицы.
Каждый проход начинается с неизменённых 18 файлов. Меняется только
набор вызывающих методов. Состав проходов зафиксирован для 223.

| `--stage` | Число проб | Что получилось на 223 |
| --- | ---: | --- |
| `all` | 405 | Код 11. 292 сообщения в телах и 13 в вызывающих методах. |
| `reach` | 100 | Код 11. У 31 метода найден путь к названной Tool зависимости. |
| `view`, `matches`, `findSet`, `set`, `getSigned` | 69, 62, 59, 58, 57 | Код 15. После каждого отказа отложены вызовы, ведущие к указанной точке входа. |
| `translated` | 56 | Проверены имена и определения всех 56 методов и их вызывающих методов в C. Строгая сборка не проходит. |
| `strict` | 43 | Проверены определения в C. Программа собрана TinyCC со штатными флагами. |
| `retry224` | 8 | Код 15. Шесть отказов на длине и два на вызовах через поля файлового порта. |
| `examples` | 3 файла | Код 11. Вызовы примеров выше. |

## Контроль для разработчиков ядра

В `MapSizeSum\sum` строка `throw: MapFailure("size overflow")` даёт
в C присваивание `(*lm_f_1) = "size overflow"`. Слева `KernelLmx *`,
справа строка C. Со штатным `-Werror` это первая ошибка TinyCC.
Для описи остальных таких же мест провели отдельную компиляцию без
`-Werror`, без запуска. Получено 18 предупреждений в 12 методах.
Тринадцатый метод `MapBytesTrim\trim` зависит от `MapBytesShift\shift`.

[Контрольная проба](named.py) в отдельной временной копии заменяет
только передачу этих 18 литералов. Вместо одной строки в примере выше
получается

```lmx
whyNamed1 :[]char "size overflow"
throw: MapFailure(whyNamed1)
```

[Входные данные проверки](named.lm2) вызывают все 13 методов. Со штатным
`-Werror` программа собралась и вернула 0. Проверены переполнение при
чтении числа, диапазон вектора, обрезка пробелов и изменение байтов.
Этот результат не включён в 43 исходных метода. Для запуска только
этого контроля из корня репозитория используйте

```sh
R=dev/k3-work/astra-web/mix/f3-223
OUT=$(mktemp -d)
python3 -B "$R/named.py" "$TOOL" "$OUT/control" || exit 1
. tools/lmx_dev/target_row.sh
flags="$OUT/control/bin/lmx.build"
if [ ! -f "$flags" ]; then flags="$TOOL.build"; fi
lmx_target "$flags" "${ATOMIC:-}"
"$CC" $CFLAGS -std=c99 -o "$OUT/control/bin/lmx" "$OUT/control/bin/lmx.c" $LIBS &&
    "$OUT/control/bin/lmx"
```
