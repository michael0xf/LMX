# Библиотека операций на ядре 219

## Новое расхождение в длине по пути

В [`RxSlotPatch`](../../src/structures.lmx) пять полей под двумя заголовками
на одной строке. На 219 `length(@RxSlotPatch)` и
`length(@(independent\RxSlotPatch))` дают 5 на обоих путях.
Для `length(@independent\RxSlotPatch)` без внутренних скобок собранная программа
дала 0, LM3 дал 5. На 218 TinyCC отказал, а LM3 видел пустой блок и дал 0.

Сокращённая программа воспроизводит расхождение и с обычными именами.

~~~lmx
A: B:
    n :int 3
Probe:
    return: int
    run:
        return: length(@A\B)
~~~

В этом запуске на 219 получено 0 в C и 1 в LM3. В написанном C `B` выбран как
метод. Число 0 не служит эталоном. С `length(@(A\B))` получено 1 и 1.
Если перенести `B:` на следующую строку и увеличить отступ перед `n`,
расхождение для `@A\B` сохраняется. В пробе `path` промежуточное место
`p :lmx @independent\RxSlotPatch` позволяет увидеть проблему уже на сборке.
TinyCC сообщает `assignment from incompatible pointer type`.

## Что стало работать

Linux x86-64, TinyCC 0.9.27. Сравнены ядро `05ae3c39d2` с начальной сборкой
`c668f0e54` и ядро `7c4fa9e4ae` со сборкой `80522551e0`. В ячейке сначала
результат нативной сборки, затем отдельного интерпретатора LM3. Число без
пояснения — возвращённое значение. `Tool 15` и `Tool 11` — отказы перевода.
`CC` означает отказ TinyCC.

| Проба | Условие | 218 | 219 |
| --- | --- | --- | --- |
| `scalar` | `FxValueType\type(x) = type(x)` для `x :int 6` | Tool 15 / 1 | 1 / 1 |
| `array` | То же для `x :[]int [1 2]` | Tool 15 / 1 | 1 / 1 |
| `shape` | Равны ли TYPE массивов `[2]int` и `[]int` с одинаковыми элементами без импорта `layout` | Tool 15 / 0 | 0 / 0 |
| `fields` | `length(@RxSlotPatch)` | CC / 0 | 5 / 5 |
| `field` | `RxSlotPatch\oldSize + 1` | Tool 15 / отказ | 1 / 1 |
| `group` | `length(@(independent\RxSlotPatch))` | CC / 0 | 5 / 5 |
| `address` | Инициализировать `int` результатом `FxRecordOperands\record(@n)` | Tool 11 / 1 | Tool 11 / отказ в преобразовании |

`shape` использует [прежнюю программу](../bridge/probes/shape.lmx) без строки
`import: @layout`. В `address` метод возвращает адрес, поэтому согласованный
отказ здесь правилен. Отдельный правильный вызов с приёмом адреса в `@`
проверяет `ordinary`.

## Результат сигнатуры в пакете Receivers

В [исходном объявлении](../../src/kernel_contracts.lmx) написано
`FxKernelSignatureAPI :: (subject :@; return: @)`. В пробах `signature-array`
и `signature-call` изменено только требование результата во временной копии
объявления. Пакет загружается как `Receivers/Receivers.lm2` по рецепту
`packages: Receivers`. В `signature-call` через указатель `op :@FxKernelSignatureAPI`
вызывается метод с результатом `[41 42]`. Проверяется второй элемент.

| Проба | 218 | 219 |
| --- | --- | --- |
| `signature-array`, `return: []int` без вызова | CC | 7 |
| `signature-call`, `return: []int` с вызовом | Tool 14 | 42 |
| `signature`, только исходное объявление | Tool 11 | Tool 11 |
| `receivers`, все 46 исходников в одном файле пакета | Tool 11 | Tool 11 |
| `plain`, исходное объявление вне пакета | Tool 11 / 42 | Tool 11 / 42 |

В `signature-call` на 218 при чтении написанного текста встречался посторонний
байт в строке `fnptr`. Диагностика 218 может меняться между запусками. На 219
сигнатура с массивом переведена и вызвана. Для исходного `return: @` обе пробы
пакета по-прежнему называют `Receivers_FxKernelSignatureAPI` и сообщают
`a declaration spells a type word that is no system TYPE and no type of the unit`.
В `plain` LM3 выполняет только контрольный вход. Тело `FxKernel\signature`
этими пробами не проверяется.

## Сохранившиеся границы

- `literal` и `literal-call` дают Tool 15 / 1 на обоих ядрах.
  Даже в `return: type(6) = type(6)` Tool сообщает
  `the TYPE of a value that is no Array, as a value 6`. В `scalar`
  то же число сначала записано в именованное место.
- `read` и `truth` передают `@n` при `n :int 7` в [`FxSeqInteger` и `FxSeqPredicate`](../../src/sequences_core.lmx).
  Первая диагностика Tool 15 переместилась с `type(value)` на `type(@sample)`.
  LM3 по-прежнему достигает обработчиков `SequenceElement` и `FxPredicate`
  с контрольным ответом 17. До чтения 7 и проверки ненулевого значения дело не дошло.
- `missing` вызывает `FxRecordOperands\record()` без обязательного левого
  входа. Оба ядра отказали на обоих путях.
- Пять повторённых строк [описи](../../KERNEL-STATUS.md) сохранили первые
  результаты. У `record` есть определение C, LM3 дал 1. У `type` адресная
  проба останавливается на `value`, у `types` на `type(source[i]@)`,
  у `diff` на требовании входа, у `patch` на `change`. В проекции
  `diff` из прежней описи всего одно объявление. Изменение заголовков
  проверено отдельно на самом `RxSlotPatch`.
- Восемь проб моста совпали с [наблюдениями 218](../bridge/README.md).
  В частности, `type(p@)` для `p :@` по-прежнему даёт Tool 15 / 1.
  `basic.py type ordinary` дал 42 и напрямую, и письмом в каждой группе.

## Повторение

Из корня репозитория задайте `TOOL`, `RUNNER` и `CC` путями к Tool, отдельному
[исполнителю LM3](../../../../../../tools/lm3/README.md) того же ядра и TinyCC.
Укажите `ATOMIC`, если путь к библиотеке нужен линковщику.
[Скрипт](check.py) выводит фактические результаты, включая отказы.
В `run N` число N — код программы, в `lm3 0 N` — напечатанный ответ.

~~~sh
A=docs/spec/patterns/LMX_Fn_Receivers
python3 -B "$A/validation/219/check.py"
python3 -B "$A/validation/219/check.py" --show signature-call
python3 -B "$A/validation/219/check.py" signature signature-call fields group path
python3 -B "$A/validation/bridge/check.py" deref types shape declaration graph signature owner invoke
python3 -B "$A/validation/basic/basic.py" type ordinary
python3 -B "$A/tools/kernel_status.py" "$TOOL" "$RUNNER" --match '^(type|types|diff|patch|record)$' --jobs 1 --timeout 14
~~~
