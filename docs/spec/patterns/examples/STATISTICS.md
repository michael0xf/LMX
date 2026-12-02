# Статистика всей директории examples

Редакция **2026-12-01**. По текущим исходникам опубликованы **99 контрактов /198 полных LMX-измерений**. Обе стилевые формы сравниваются; общие реализации имеют одно тело.

## Итоги полных пар

| Набор | Сценарии | Полные пары | Аналогии | Только LMX | LMX процедурный | LMX функциональный | Контроль | Контроль / процедурный | Контроль / функциональный |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Haskell | 24 | 9 | 15 | 0 | 2586 | 2132 | 2794 | 1.080 | 1.311 |
| Julia | 27 | 27 | 0 | 0 | 10106 | 5203 | 2752 | 0.272 | 0.529 |
| Perl | 24 | 24 | 0 | 0 | 10968 | 6346 | 3963 | 0.361 | 0.624 |
| Common Lisp (SBCL) | 24 | 23 | 1 | 0 | 6496 | 5759 | 4411 | 0.679 | 0.766 |

Числовые итоги и отношения используют одни и те же полные пары каждого набора. Частичная аналогия и отсутствующий контроль не становятся нулевым размером и не включаются в суммы. Разные составы задач не дают общего рейтинга языков.

## Две полные LMX-записи

| Набор / ID | Сценарий | Статус | LMX процедурный: символы / строки | LMX функциональный: символы / строки | Контроль: символы / строки | Контроль / процедурный | Контроль / функциональный |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| haskell / H01 | Replace and invoke a first-class callable | Полная пара | [193 / 14](haskell_comparision/source/lmx/H01.lm3) | [193 / 14](haskell_comparision/source/lmx/H01.lm3) | 256 / 10 | 1.326 | 1.326 |
| haskell / H02 | Named signature positions versus candidate names | Связанная аналогия | [246 / 14](haskell_comparision/source/lmx/procedural/H02.lm3) | [216 / 12](haskell_comparision/source/lmx/H02.lm3) | 332 / 10 | — | — |
| haskell / H03 | Independent bound prefixes and residual callable admission | Полная пара | [503 / 31](haskell_comparision/source/lmx/procedural/H03.lm3) | [241 / 14](haskell_comparision/source/lmx/H03.lm3) | 137 / 7 | 0.272 | 0.568 |
| haskell / H04 | Overrideable copied default | Полная пара | [266 / 17](haskell_comparision/source/lmx/procedural/H04.lm3) | [206 / 13](haskell_comparision/source/lmx/H04.lm3) | 162 / 5 | 0.609 | 0.786 |
| haskell / H05 | Dynamic and lexical binding after a graph copy | Связанная аналогия | [269 / 19](haskell_comparision/source/lmx/procedural/H05.lm3) | [257 / 17](haskell_comparision/source/lmx/H05.lm3) | 362 / 14 | — | — |
| haskell / H06 | Order of two composed computations | Полная пара | [223 / 15](haskell_comparision/source/lmx/procedural/H06.lm3) | [167 / 11](haskell_comparision/source/lmx/H06.lm3) | 67 / 3 | 0.300 | 0.401 |
| haskell / H07 | Prepared value versus raw source occurrence | Связанная аналогия | [325 / 22](haskell_comparision/source/lmx/H07.lm3) | [325 / 22](haskell_comparision/source/lmx/H07.lm3) | 582 / 16 | — | — |
| haskell / H08 | Owned formal copy versus caller place | Связанная аналогия | [134 / 17](haskell_comparision/source/lmx/H08.lm3) | [134 / 17](haskell_comparision/source/lmx/H08.lm3) | 285 / 10 | — | — |
| haskell / H09 | Finite iterator with a live declaration and body | Связанная аналогия | [287 / 27](haskell_comparision/source/lmx/H09.lm3) | [287 / 27](haskell_comparision/source/lmx/H09.lm3) | 569 / 22 | — | — |
| haskell / R01 | Merge an existing record and add a field | Связанная аналогия | [186 / 11](haskell_comparision/source/lmx/procedural/R01.lm3) | [185 / 11](haskell_comparision/source/lmx/R01.lm3) | 293 / 9 | — | — |
| haskell / R02 | Copy a field stream into group assignment | Связанная аналогия | [96 / 10](haskell_comparision/source/lmx/R02.lm3) | [96 / 10](haskell_comparision/source/lmx/R02.lm3) | 192 / 8 | — | — |
| haskell / R03 | Imported parent identity versus copied parent identity | Связанная аналогия | [231 / 15](haskell_comparision/source/lmx/R03.lm3) | [231 / 15](haskell_comparision/source/lmx/R03.lm3) | 568 / 19 | — | — |
| haskell / R04 | Computed initializer, local write and repeated activation | Связанная аналогия | [383 / 26](haskell_comparision/source/lmx/R04.lm3) | [383 / 26](haskell_comparision/source/lmx/R04.lm3) | 514 / 21 | — | — |
| haskell / R06a | Graph copy preserving shared targets | Связанная аналогия | [196 / 11](haskell_comparision/source/lmx/R06a.lm3) | [196 / 11](haskell_comparision/source/lmx/R06a.lm3) | 909 / 31 | — | — |
| haskell / R06b | Graph copy preserving a cycle | Связанная аналогия | [146 / 10](haskell_comparision/source/lmx/R06b.lm3) | [146 / 10](haskell_comparision/source/lmx/R06b.lm3) | 911 / 31 | — | — |
| haskell / R07 | User operand and preserved computation | Связанная аналогия | [156 / 12](haskell_comparision/source/lmx/R07.lm3) | [156 / 12](haskell_comparision/source/lmx/R07.lm3) | 217 / 10 | — | — |
| haskell / R09 | Uninitialized payload and local versus graph write | Связанная аналогия | [189 / 13](haskell_comparision/source/lmx/R09.lm3) | [189 / 13](haskell_comparision/source/lmx/R09.lm3) | 454 / 17 | — | — |
| haskell / A01 | Shared structural slots and replacement field identity | Связанная аналогия | [128 / 11](haskell_comparision/source/lmx/A01.lm3) | [128 / 11](haskell_comparision/source/lmx/A01.lm3) | 486 / 14 | — | — |
| haskell / V02 | Whole ASCII ticket-code predicate | Полная пара | [226 / 19](haskell_comparision/source/lmx/procedural/V02.lm3) | [160 / 6](haskell_comparision/source/lmx/V02.lm3) | 146 / 7 | 0.646 | 0.912 |
| haskell / V03 | Inject a read dependency and check interaction counts | Полная пара | [327 / 24](haskell_comparision/source/lmx/procedural/V03.lm3) | [317 / 22](haskell_comparision/source/lmx/V03.lm3) | 459 / 14 | 1.404 | 1.448 |
| haskell / V04 | Distinguish a named failure from a numeric result | Полная пара | [159 / 16](haskell_comparision/source/lmx/V04.lm3) | [159 / 16](haskell_comparision/source/lmx/V04.lm3) | 257 / 9 | 1.616 | 1.616 |
| haskell / V05 | Command/read integration check and fault modes | Полная пара | [596 / 39](haskell_comparision/source/lmx/V05.lm3) | [596 / 39](haskell_comparision/source/lmx/V05.lm3) | 885 / 31 | 1.485 | 1.485 |
| haskell / M01 | Serial state updates at one Message owner | Полная пара | [93 / 9](haskell_comparision/source/lmx/M01.lm3) | [93 / 9](haskell_comparision/source/lmx/M01.lm3) | 425 / 14 | 4.570 | 4.570 |
| haskell / M05 | Void Message procedure without a fabricated reply | Связанная аналогия | [49 / 5](haskell_comparision/source/lmx/M05.lm3) | [49 / 5](haskell_comparision/source/lmx/M05.lm3) | 289 / 11 | — | — |
| julia / J01 | Полуоткрытый диапазон с направлением | Полная пара | [375 / 20](julia_comparison/source/lmx/procedural/J01.lm3) | [110 / 8](julia_comparison/source/lmx/J01.lm3) | 109 / 3 | 0.291 | 0.991 |
| julia / J02 | Копия среза | Полная пара | [370 / 15](julia_comparison/source/lmx/procedural/J02.lm3) | [83 / 8](julia_comparison/source/lmx/J02.lm3) | 90 / 4 | 0.243 | 1.084 |
| julia / J03 | Последние уникальные события из журнала | Полная пара | [484 / 21](julia_comparison/source/lmx/procedural/J03.lm3) | [96 / 6](julia_comparison/source/lmx/J03.lm3) | 66 / 4 | 0.136 | 0.688 |
| julia / J04 | Отбор по числовой маске | Полная пара | [360 / 16](julia_comparison/source/lmx/procedural/J04.lm3) | [86 / 7](julia_comparison/source/lmx/J04.lm3) | 97 / 4 | 0.269 | 1.128 |
| julia / J05 | Энергия отклонений от опорного показания | Полная пара | [133 / 12](julia_comparison/source/lmx/procedural/J05.lm3) | [107 / 8](julia_comparison/source/lmx/J05.lm3) | 66 / 4 | 0.496 | 0.617 |
| julia / J06 | Уникальные задания для нечётного раздела | Полная пара | [243 / 17](julia_comparison/source/lmx/procedural/J06.lm3) | [110 / 6](julia_comparison/source/lmx/J06.lm3) | 59 / 4 | 0.243 | 0.536 |
| julia / J07 | Последовательные списания и возвраты с нижней границей | Полная пара | [131 / 13](julia_comparison/source/lmx/procedural/J07.lm3) | [228 / 16](julia_comparison/source/lmx/J07.lm3) | 95 / 4 | 0.725 | 0.417 |
| julia / J08 | История отрицательных остатков | Полная пара | [225 / 17](julia_comparison/source/lmx/procedural/J08.lm3) | [208 / 12](julia_comparison/source/lmx/J08.lm3) | 90 / 4 | 0.400 | 0.433 |
| julia / J09 | Общий дефицит по сопоставленным позициям склада | Полная пара | [153 / 13](julia_comparison/source/lmx/procedural/J09.lm3) | [235 / 16](julia_comparison/source/lmx/J09.lm3) | 121 / 4 | 0.791 | 0.515 |
| julia / J10 | Пороговый отбор калиброванных оценок | Полная пара | [304 / 17](julia_comparison/source/lmx/procedural/J10.lm3) | [226 / 11](julia_comparison/source/lmx/J10.lm3) | 149 / 5 | 0.490 | 0.659 |
| julia / J11 | Уникальные позиции вокруг событий | Полная пара | [297 / 21](julia_comparison/source/lmx/procedural/J11.lm3) | [279 / 16](julia_comparison/source/lmx/J11.lm3) | 110 / 4 | 0.370 | 0.394 |
| julia / J12 | Группировка уникальных ID по разделам | Полная пара | [409 / 24](julia_comparison/source/lmx/procedural/J12.lm3) | [159 / 11](julia_comparison/source/lmx/J12.lm3) | 90 / 5 | 0.220 | 0.566 |
| julia / J13 | Сигнал только после двух превышений подряд | Полная пара | [112 / 11](julia_comparison/source/lmx/procedural/J13.lm3) | [270 / 14](julia_comparison/source/lmx/J13.lm3) | 94 / 4 | 0.839 | 0.348 |
| julia / J14 | Проверка заказа против доступных запасов | Полная пара | [190 / 13](julia_comparison/source/lmx/procedural/J14.lm3) | [356 / 16](julia_comparison/source/lmx/J14.lm3) | 141 / 4 | 0.742 | 0.396 |
| julia / J15 | Первый найденный индекс без sentinel | Полная пара | [147 / 12](julia_comparison/source/lmx/procedural/J15.lm3) | [190 / 13](julia_comparison/source/lmx/J15.lm3) | 90 / 4 | 0.612 | 0.474 |
| julia / J16 | Доля годных измерений в промилле | Полная пара | [186 / 17](julia_comparison/source/lmx/procedural/J16.lm3) | [178 / 13](julia_comparison/source/lmx/J16.lm3) | 103 / 5 | 0.554 | 0.579 |
| julia / J17 | Добавление пачки в ограниченный журнал | Полная пара | [740 / 31](julia_comparison/source/lmx/procedural/J17.lm3) | [191 / 12](julia_comparison/source/lmx/J17.lm3) | 128 / 6 | 0.173 | 0.670 |
| julia / J18 | Splice с возвратом удалённых элементов | Полная пара | [1006 / 38](julia_comparison/source/lmx/procedural/J18.lm3) | [108 / 9](julia_comparison/source/lmx/J18.lm3) | 128 / 4 | 0.127 | 1.185 |
| julia / J19 | Итоги каналов после вычитания фона | Полная пара | [523 / 30](julia_comparison/source/lmx/procedural/J19.lm3) | [316 / 14](julia_comparison/source/lmx/J19.lm3) | 105 / 4 | 0.201 | 0.332 |
| julia / J20 | Ограниченная очередь по приоритету | Полная пара | [569 / 25](julia_comparison/source/lmx/procedural/J20.lm3) | [292 / 17](julia_comparison/source/lmx/J20.lm3) | 111 / 4 | 0.195 | 0.380 |
| julia / J21 | Первые уникальные значения из пачек | Полная пара | [870 / 44](julia_comparison/source/lmx/procedural/J21.lm3) | [104 / 6](julia_comparison/source/lmx/J21.lm3) | 83 / 4 | 0.095 | 0.798 |
| julia / J22 | Последние четыре цифры нормализованного номера | Полная пара | [315 / 19](julia_comparison/source/lmx/procedural/J22.lm3) | [155 / 7](julia_comparison/source/lmx/J22.lm3) | 72 / 4 | 0.229 | 0.465 |
| julia / J23 | Обратный порядок операций из сохранённых пачек | Полная пара | [730 / 38](julia_comparison/source/lmx/procedural/J23.lm3) | [102 / 6](julia_comparison/source/lmx/J23.lm3) | 82 / 4 | 0.112 | 0.804 |
| julia / J24 | Пары покупок в пределах бюджета | Полная пара | [261 / 17](julia_comparison/source/lmx/procedural/J24.lm3) | [398 / 22](julia_comparison/source/lmx/J24.lm3) | 78 / 3 | 0.299 | 0.196 |
| julia / J25 | Калибровка сигнала и отбор по порогу | Полная пара | [330 / 20](julia_comparison/source/lmx/procedural/J25.lm3) | [212 / 10](julia_comparison/source/lmx/J25.lm3) | 93 / 4 | 0.282 | 0.439 |
| julia / J26 | Хвостовое окно истории в выбранном направлении | Полная пара | [402 / 25](julia_comparison/source/lmx/procedural/J26.lm3) | [201 / 11](julia_comparison/source/lmx/J26.lm3) | 172 / 5 | 0.428 | 0.856 |
| julia / J27 | Сдвиг истории на месте и маска неизменившихся позиций | Полная пара | [241 / 18](julia_comparison/source/lmx/procedural/J27.lm3) | [203 / 11](julia_comparison/source/lmx/J27.lm3) | 130 / 8 | 0.539 | 0.640 |
| perl / P01 | Калибровка измерений и итог пакета | Полная пара | [191 / 14](perl_comparison/source/lmx/procedural/P01.lm3) | [90 / 6](perl_comparison/source/lmx/P01.lm3) | 140 / 8 | 0.733 | 1.556 |
| perl / P02 | Отбор допустимых размеров и суммарная нагрузка | Полная пара | [237 / 14](perl_comparison/source/lmx/procedural/P02.lm3) | [143 / 7](perl_comparison/source/lmx/P02.lm3) | 145 / 8 | 0.612 | 1.014 |
| perl / P03 | Итоговый баланс и сигнал дефицита | Полная пара | [126 / 11](perl_comparison/source/lmx/procedural/P03.lm3) | [100 / 7](perl_comparison/source/lmx/P03.lm3) | 145 / 8 | 1.151 | 1.450 |
| perl / P04 | Все промежуточные остатки счёта | Полная пара | [251 / 15](perl_comparison/source/lmx/procedural/P04.lm3) | [127 / 7](perl_comparison/source/lmx/P04.lm3) | 129 / 7 | 0.514 | 1.016 |
| perl / P05 | Короткое замыкание any и all | Полная пара | [194 / 19](perl_comparison/source/lmx/procedural/P05.lm3) | [256 / 13](perl_comparison/source/lmx/P05.lm3) | 123 / 7 | 0.634 | 0.480 |
| perl / P06 | Перестановка экспортируемых полей вместе с метками | Полная пара | [516 / 21](perl_comparison/source/lmx/procedural/P06.lm3) | [133 / 8](perl_comparison/source/lmx/P06.lm3) | 122 / 6 | 0.236 | 0.917 |
| perl / P07 | Изменение массива с возвратом удалённых | Полная пара | [1029 / 38](perl_comparison/source/lmx/procedural/P07.lm3) | [138 / 10](perl_comparison/source/lmx/P07.lm3) | 146 / 7 | 0.142 | 1.058 |
| perl / P08 | Ограниченный приоритетный пакет и суммарная ширина | Полная пара | [704 / 34](perl_comparison/source/lmx/procedural/P08.lm3) | [359 / 19](perl_comparison/source/lmx/P08.lm3) | 242 / 10 | 0.344 | 0.674 |
| perl / P09 | Уникальные идентификаторы и число повторных поступлений | Полная пара | [267 / 15](perl_comparison/source/lmx/procedural/P09.lm3) | [128 / 7](perl_comparison/source/lmx/P09.lm3) | 155 / 8 | 0.581 | 1.211 |
| perl / P10 | Частотная таблица с порядком первых вхождений | Полная пара | [298 / 18](perl_comparison/source/lmx/procedural/P10.lm3) | [190 / 11](perl_comparison/source/lmx/P10.lm3) | 166 / 11 | 0.557 | 0.874 |
| perl / P11 | Автовивификация групп записей | Полная пара | [430 / 22](perl_comparison/source/lmx/procedural/P11.lm3) | [227 / 16](perl_comparison/source/lmx/P11.lm3) | 218 / 12 | 0.507 | 0.960 |
| perl / P12 | Настройки окна после наложения и рабочая площадь | Полная пара | [110 / 7](perl_comparison/source/lmx/P12.lm3) | [110 / 7](perl_comparison/source/lmx/P12.lm3) | 140 / 7 | 1.273 | 1.273 |
| perl / P13 | Пакетная загрузка с сохранением размеров пакетов | Полная пара | [834 / 41](perl_comparison/source/lmx/procedural/P13.lm3) | [106 / 6](perl_comparison/source/lmx/P13.lm3) | 125 / 8 | 0.150 | 1.179 |
| perl / P14 | Проверка строки импорта и пустых полей | Полная пара | [402 / 25](perl_comparison/source/lmx/procedural/P14.lm3) | [256 / 13](perl_comparison/source/lmx/P14.lm3) | 170 / 7 | 0.423 | 0.664 |
| perl / P15 | Отбор допустимых имён и число отклонений | Полная пара | [669 / 32](perl_comparison/source/lmx/procedural/P15.lm3) | [356 / 13](perl_comparison/source/lmx/P15.lm3) | 154 / 7 | 0.230 | 0.433 |
| perl / P16 | Именованные группы с явным отсутствием | Полная пара | [549 / 33](perl_comparison/source/lmx/procedural/P16.lm3) | [454 / 11](perl_comparison/source/lmx/P16.lm3) | 144 / 7 | 0.262 | 0.317 |
| perl / P17 | Слова журнала с порогом длины | Полная пара | [577 / 32](perl_comparison/source/lmx/procedural/P17.lm3) | [472 / 15](perl_comparison/source/lmx/P17.lm3) | 182 / 8 | 0.315 | 0.386 |
| perl / P18 | Буквальная замена с отчётом о числе изменений | Полная пара | [488 / 31](perl_comparison/source/lmx/procedural/P18.lm3) | [506 / 22](perl_comparison/source/lmx/P18.lm3) | 155 / 8 | 0.318 | 0.306 |
| perl / P19 | Вычисляемая замена с сохранением ширины | Полная пара | [390 / 31](perl_comparison/source/lmx/procedural/P19.lm3) | [305 / 12](perl_comparison/source/lmx/P19.lm3) | 88 / 6 | 0.226 | 0.289 |
| perl / P20 | Исправление повторённого слова в списке строк | Полная пара | [724 / 40](perl_comparison/source/lmx/procedural/P20.lm3) | [539 / 16](perl_comparison/source/lmx/P20.lm3) | 153 / 7 | 0.211 | 0.284 |
| perl / P21 | Обратная комплементарная последовательность ДНК | Полная пара | [286 / 21](perl_comparison/source/lmx/procedural/P21.lm3) | [131 / 6](perl_comparison/source/lmx/P21.lm3) | 90 / 6 | 0.315 | 0.687 |
| perl / P22 | Независимые замыкания со своим счётчиком | Полная пара | [524 / 26](perl_comparison/source/lmx/procedural/P22.lm3) | [292 / 16](perl_comparison/source/lmx/P22.lm3) | 224 / 12 | 0.427 | 0.767 |
| perl / P23 | Ленивый итератор, в котором ноль не означает конец | Полная пара | [373 / 25](perl_comparison/source/lmx/procedural/P23.lm3) | [248 / 19](perl_comparison/source/lmx/P23.lm3) | 242 / 16 | 0.649 | 0.976 |
| perl / P24 | Освобождение ресурса при успехе и исключении | Полная пара | [799 / 54](perl_comparison/source/lmx/procedural/P24.lm3) | [680 / 47](perl_comparison/source/lmx/P24.lm3) | 365 / 18 | 0.457 | 0.537 |
| sbcl / S01 | MAPCAR: калибровка измерений и итог | Полная пара | [260 / 17](SBCL_comparison/source/lmx/procedural/S01.lm3) | [122 / 8](SBCL_comparison/source/lmx/S01.lm3) | 143 / 3 | 0.550 | 1.172 |
| sbcl / S02 | REMOVE-IF-NOT: допуск заявок и сводка отказов | Полная пара | [318 / 20](SBCL_comparison/source/lmx/procedural/S02.lm3) | [295 / 14](SBCL_comparison/source/lmx/S02.lm3) | 165 / 4 | 0.519 | 0.559 |
| sbcl / S03 | REDUCE: последовательное распределение бюджета | Полная пара | [223 / 17](SBCL_comparison/source/lmx/procedural/S03.lm3) | [314 / 18](SBCL_comparison/source/lmx/S03.lm3) | 239 / 7 | 1.072 | 0.761 |
| sbcl / S04 | MAPCAR по двум спискам: строки счёта и непарные позиции | Полная пара | [347 / 19](SBCL_comparison/source/lmx/procedural/S04.lm3) | [224 / 9](SBCL_comparison/source/lmx/S04.lm3) | 188 / 5 | 0.542 | 0.839 |
| sbcl / S05 | SOME и EVERY: короткое замыкание | Полная пара | [218 / 16](SBCL_comparison/source/lmx/procedural/S05.lm3) | [272 / 19](SBCL_comparison/source/lmx/S05.lm3) | 211 / 5 | 0.968 | 0.776 |
| sbcl / S06 | POSITION-IF: полезный префикс до первой ошибки | Полная пара | [297 / 19](SBCL_comparison/source/lmx/procedural/S06.lm3) | [313 / 18](SBCL_comparison/source/lmx/S06.lm3) | 161 / 4 | 0.542 | 0.514 |
| sbcl / S07 | STABLE-SORT: приоритетная очередь с квотой | Полная пара | [376 / 25](SBCL_comparison/source/lmx/procedural/S07.lm3) | [256 / 16](SBCL_comparison/source/lmx/S07.lm3) | 183 / 4 | 0.487 | 0.715 |
| sbcl / S08 | REMOVE-DUPLICATES: подготовка очереди новых работ | Полная пара | [506 / 31](SBCL_comparison/source/lmx/procedural/S08.lm3) | [236 / 9](SBCL_comparison/source/lmx/S08.lm3) | 234 / 5 | 0.462 | 0.992 |
| sbcl / S09 | REPLACE: изменение остатков и отчёт о правке | Полная пара | [347 / 22](SBCL_comparison/source/lmx/procedural/S09.lm3) | [237 / 11](SBCL_comparison/source/lmx/S09.lm3) | 207 / 4 | 0.597 | 0.873 |
| sbcl / S10 | Замыкание add5 | Полная пара | [260 / 21](SBCL_comparison/source/lmx/procedural/S10.lm3) | [167 / 13](SBCL_comparison/source/lmx/S10.lm3) | 119 / 5 | 0.458 | 0.713 |
| sbcl / S11 | APPLY: обороты и итоговый баланс | Полная пара | [268 / 19](SBCL_comparison/source/lmx/procedural/S11.lm3) | [164 / 9](SBCL_comparison/source/lmx/S11.lm3) | 146 / 4 | 0.545 | 0.890 |
| sbcl / S12 | Ключевые аргументы и значение по умолчанию | Полная пара | [170 / 12](SBCL_comparison/source/lmx/S12.lm3) | [170 / 12](SBCL_comparison/source/lmx/S12.lm3) | 128 / 5 | 0.753 | 0.753 |
| sbcl / S13 | Динамическая переменная SPECIAL | Полная пара | [219 / 18](SBCL_comparison/source/lmx/S13.lm3) | [219 / 18](SBCL_comparison/source/lmx/S13.lm3) | 153 / 6 | 0.699 | 0.699 |
| sbcl / S14 | LABELS: локальная рекурсия | Полная пара | [146 / 14](SBCL_comparison/source/lmx/S14.lm3) | [146 / 14](SBCL_comparison/source/lmx/S14.lm3) | 71 / 4 | 0.486 | 0.486 |
| sbcl / S15 | MULTIPLE-VALUE-BIND: план упаковки | Полная пара | [199 / 13](SBCL_comparison/source/lmx/procedural/S15.lm3) | [163 / 8](SBCL_comparison/source/lmx/S15.lm3) | 166 / 4 | 0.834 | 1.018 |
| sbcl / S16 | DESTRUCTURING-BIND: вложенная форма | Полная пара | [75 / 6](SBCL_comparison/source/lmx/S16.lm3) | [75 / 6](SBCL_comparison/source/lmx/S16.lm3) | 60 / 3 | 0.800 | 0.800 |
| sbcl / S17 | LOOP: условное накопление | Полная пара | [134 / 12](SBCL_comparison/source/lmx/procedural/S17.lm3) | [120 / 7](SBCL_comparison/source/lmx/S17.lm3) | 57 / 2 | 0.425 | 0.475 |
| sbcl / S18 | CLOS: общий вызов для разных объектов | Полная пара | [381 / 25](SBCL_comparison/source/lmx/S18.lm3) | [381 / 25](SBCL_comparison/source/lmx/S18.lm3) | 389 / 13 | 1.021 | 1.021 |
| sbcl / S19 | CLOS: изменяемый слот и сохранение полей | Полная пара | [311 / 18](SBCL_comparison/source/lmx/S19.lm3) | [311 / 18](SBCL_comparison/source/lmx/S19.lm3) | 281 / 7 | 0.904 | 0.904 |
| sbcl / S20 | Макрос: вычислить форму ровно один раз | Полная пара | [215 / 16](SBCL_comparison/source/lmx/procedural/S20.lm3) | [197 / 15](SBCL_comparison/source/lmx/S20.lm3) | 169 / 6 | 0.786 | 0.858 |
| sbcl / S21 | Условие и HANDLER-CASE | Полная пара | [186 / 16](SBCL_comparison/source/lmx/procedural/S21.lm3) | [352 / 24](SBCL_comparison/source/lmx/S21.lm3) | 178 / 7 | 0.957 | 0.506 |
| sbcl / S22 | UNWIND-PROTECT: полный жизненный цикл | Полная пара | [501 / 34](SBCL_comparison/source/lmx/procedural/S22.lm3) | [795 / 47](SBCL_comparison/source/lmx/S22.lm3) | 532 / 19 | 1.062 | 0.669 |
| sbcl / S23 | Мемоизация через HASH-TABLE | Полная пара | [539 / 33](SBCL_comparison/source/lmx/procedural/S23.lm3) | [230 / 16](SBCL_comparison/source/lmx/S23.lm3) | 231 / 8 | 0.429 | 1.004 |
| sbcl / S24 | SBCL: очередь сообщений и отдельный поток | Связанная аналогия | [435 / 39](SBCL_comparison/source/lmx/procedural/S24.lm3) | [577 / 46](SBCL_comparison/source/lmx/S24.lm3) | 251 / 8 | — | — |

При style_relation=same_minimal_form оба измерения ссылаются на один физический исходник; его тело публикуется один раз с пояснением. Различающиеся формы имеют отдельные файлы и сохраняют один observable contract.

## Общие реализации

Эти тела сравниваются отдельно от клиентов. Пересекающиеся зависимости нельзя повторно складывать как размер одного приложения; иностранные клиенты не импортируют сравнительные модули.

| Набор / ID | Операции | LMX: символы / строки | Контроль: символы / строки |
| --- | --- | ---: | ---: |
| julia / JI01 | Упорядоченные обходы, предикаты и свёртки | 5356 / 293 | 2758 / 125 |
| julia / JI02 | Границы, маски и устройство массивов | 3747 / 188 | 2529 / 114 |
| julia / JI03 | Изменение диапазона с сохранением target | 2365 / 85 | 1230 / 50 |
| julia / JI04 | Сортировка, уникальность и группировка | 2395 / 133 | 1614 / 86 |
| perl / PI01 | Общие последовательные коллекции | 3105 / 167 | 1387 / 85 |
| perl / PI02 | Срез и изменение диапазона | 3407 / 138 | 1168 / 50 |
| perl / PI03 | Стабильная сортировка и unique | 1656 / 91 | 1174 / 55 |
| perl / PI04 | Группировка с произвольным ключом | 739 / 42 | 568 / 26 |
| perl / PI05 | Композиция записей и копирование data-графа | 71 / 6 | 1002 / 44 |
| perl / PI06 | Полный синхронный bracket | 404 / 18 | 454 / 23 |
| perl / PI07 | Построение шаблонов и операции над regex-движком | 8942 / 392 | 3999 / 168 |
| sbcl / SI01 | Обходы, фильтрация и свёртка | 2537 / 127 | 1503 / 47 |
| sbcl / SI02 | Короткие предикаты, первый индекс и запись значения | 1499 / 87 | 674 / 24 |
| sbcl / SI03 | Устойчивая сортировка и первые уникальные элементы | 1656 / 91 | 1218 / 43 |
| sbcl / SI04 | Замена диапазона и сохранение target | 1602 / 57 | 1262 / 38 |
| sbcl / SI05 | Частичное применение произвольной конечной функции | 482 / 17 | 454 / 13 |
| sbcl / SI06 | Мемоизация с явным равенством полного ключа | 1134 / 48 | 508 / 15 |
| haskell / H01 | apply | 2053 / 165 | 79 / 3 |
| haskell / H03 | partial | 15501 / 807 | 699 / 17 |
| haskell / H06 | compose | 13648 / 727 | 389 / 15 |
| haskell / H07 | lazy, once | 13929 / 740 | 1309 / 35 |
| haskell / H09 | Cycles\iterate | 75 / 11 | 644 / 19 |
| haskell / V02 | between | 240 / 14 | 315 / 6 |
| haskell / R01 | derive / record composition | 71 / 6 | 108 / 3 |

## Полный подсчёт и воспроизведение

Обе клиентские записи включают все объявления, локальные helpers, комментарии внутри границы, Throws и ссылки copy. Убираются только пробельные Unicode-символы. Дополнительно сохраняются все символы, непустые строки, UTF-8-байты и SHA-256. Исходные строки нормализуются в LF с одним завершающим переводом строки.

По авторской оценке, явные конечные Throws и общий throws: copy(Throws) — преимущество LMX: точно видны возможные ошибки метода. Они полностью входят в каждое измерение. Процедурная запись использует прямые операции и явный поток управления; функциональная — композицию, Expression и общие операции.

Поле lmx и прежние однозначные totals/ratio оставлены в JSON только как явно помеченные функциональные совместимые зеркала. Сравниваемые значения находятся в lmx_variants/ratios; в пользовательских таблицах обе формы представлены отдельными столбцами.

Источники: [Haskell coverage](haskell_comparision/comparison_index.json), [Julia](julia_comparison/examples.json), [Perl](perl_comparison/examples.json), [SBCL](SBCL_comparison/examples.json). [JSON](STATISTICS.json), [CSV клиентов](STATISTICS.csv), [CSV реализаций](IMPLEMENTATIONS.csv), [реестр физических исходников](SOURCE_INVENTORY.json).

Из корня spec: python3 patterns/examples/tools/refresh_examples_statistics.py. Затем python3 patterns/tools/build_publication_data.py --text создаёт единую модель всех объявленных контрактов, включая клиентов группы 09 и сценарии групп 10–11. PDF и XLSX строятся через patterns/tools/publish_pdfs.py и patterns/tools/publish_workbooks.mjs из этой общей модели.

Source/JSON/publication checks only. No language is executed by this generator. Revised LMX parsing and runtime execution are NOT_RUN. Existing foreign execution receipts remain separate in suite validation.
