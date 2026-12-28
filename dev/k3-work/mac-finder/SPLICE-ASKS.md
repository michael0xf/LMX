# Что `splice` и `replaceRange` просят от ядра (до конца цепочки). Только чтение (mac-finder).

Исходник: docs/spec/patterns/LMX_Fn_Receivers/src/sequences_mutation.lmx (112 строк). Все определения — в src/ того же пакета, если не указано иное. Пути относительно docs/spec/patterns/LMX_Fn_Receivers/.

## 1. Таблица имён

| имя | определение (файл:строка) | что это | необычные формы языка в его тексте |
|---|---|---|---|
| `FxSeqSplice\splice` | sequences_mutation.lmx:70-85 | метод LMX | `target :@`, `values :@` без TYPE; `int: begin end` (параметры блоком); `throws: copy(@(FxThrows\mutation))`; `removed :@ FxSeqSlice\slice(...)` — указатель без TYPE; `return: removed` |
| `FxSeqReplaceRange\replaceRange` | sequences_mutation.lmx:7-68 (метод `replaceRange:` на строке 12) | метод LMX | `target :@`, `values :@`; `int: begin end`; `throws: copy(@(FxThrows\mutation))`; блок `int:` (16-22) с `:=`; блок `@:` (29-32); разделители `---` (49, 62); `else:` (50) после `---`; `sys.reserve`, `sys.resize`; `length(target)` на `:@`; `info\arrayType`, `info\maxLength` (путь через `:@`) |
| `FxSeqSlice\slice` | sequences.lmx:43-58 (метод 47) | метод LMX | `source :@`; блок `@:` (50-52) с `info := …`, `out := …` без TYPE; `count :int FxSeqBounds\count(...)`; `throws: copy(@(FxThrows\sequence))`; `FxSeqRead\read(source, begin + i)` (запятая между аргументами); `FxKernel\arrayWrite(...)` |
| `FxSeqInfo\get` | sequences_core.lmx:13-18 (метод 16) | метод LMX | `source :@`, `return: @`; `throws: copy(@(FxThrows\kernel))`; `return: FxKernel\arrayInfo(source := source)` — мост |
| `FxSeqBounds\count` | sequences_core.lmx:67-76 (метод 71) | метод LMX | `source :@`, `int: begin end` (блок параметров); `throws: FxKernelFailure FxTypeToken ReceiverIndex` (без copy); `throw: ReceiverIndex()`; `length(source)` |
| `FxSeqSize\sum` | sequences_core.lmx:56-65 (метод 59) | метод LMX | `int: base extra limit` (три параметра блоком); `throws: SequenceSize`; `throw: SequenceSize()` |
| `FxSeqAllocate\make` | sequences_core.lmx:32-44 (метод 36) | метод LMX | `arrayType :lmx`, `count :int`; `throws: FxKernelFailure FxTypeToken SequenceSize`; `@: out := (arrayType: []), info := FxSeqInfo\get(out)` — приведение `(arrayType: [])` с пустыми скобками; `sys.resize(out count)`; `info\maxLength` |
| `FxSeqRead\read` | sequences_core.lmx:20-26 (метод 24) | метод LMX | `source :@`, `index :int`; `throws: FxKernelFailure FxTypeToken ReceiverIndex` (без copy); `return: FxKernel\arrayRead(source := source, index := index)` — мост |
| `FxSeqAdmit\admit` | sequences_core.lmx:82-87 (метод 85) | метод LMX | `@: target value` (блок); `throws: FxKernelFailure FxTypeToken SequenceElement`; `return: FxKernel\arrayAdmit(target := target, value := value)` — мост |
| `FxKernel\arrayWrite` | нет группы `FxKernel:` в src/. Контракт: src/kernel_contracts.lmx:145 `FxKernelArrayWriteAPI :: (target :@; index :int; value :@)`. Мост: docs/core_catalog/core/kernel_bridges.lmx:185-187 (`name arrayWrite`, `target FxKernel\arrayWrite`, `signature (target :@; index :int; value :@)`, `status REQUIRED_KERNEL_INTERFACE_NOT_IMPLEMENTED`) | мост ядра, НЕ реализован | — (вызовы: sequences_mutation.lmx:32, 48, 57, 66; sequences.lmx:56; collections.lmx:90; coreStandardFunctional.lmx:186, 188) |
| `FxKernel\arrayInfo` | мост: kernel_bridges.lmx:155-157; контракт kernel_contracts.lmx:139 `FxKernelArrayInfoAPI :: (source :@; return: @)` | мост, НЕ реализован | — |
| `FxKernel\arrayRead` | мост: kernel_bridges.lmx:165-167; контракт kernel_contracts.lmx:141 | мост, НЕ реализован | — |
| `FxKernel\arrayAdmit` | мост: kernel_bridges.lmx:175-177; контракт kernel_contracts.lmx:143 `FxKernelArrayAdmitAPI :: (@: target value; return: @)` | мост, НЕ реализован | — |
| `FxThrows\mutation` | failures.lmx:37-46 (группа `mutation:`, строка 40) | список имён отказов: FxKernelFailure, FxTypeToken, ReceiverIndex, SequenceElement, SequenceSize | — |
| `FxThrows\sequence` | failures.lmx (группа `sequence:`) | список: FxKernelFailure, FxTypeToken, ReceiverIndex, SequenceSize (без SequenceStep) | — |
| `FxThrows\kernel` | failures.lmx (группа `kernel:`, строка 27) | список: FxKernelFailure, FxTypeToken | — |
| `FxKernelFailure`, `FxTypeToken`, `ReceiverIndex`, `SequenceSize`, `SequenceElement` | не имеют определения `Name:` в src; это имена отказов, перечисленные в списках `throws` и бросаемые через `throw: Name()` | имена отказов языка (нет определения) | `throw: SequenceSize()`, `throw: ReceiverIndex()`, `throw: SequenceElement()` — форма `throw: Name()` |
| `sys.resize` | язык, L2: docs/spec/L2_spec_en.md:145-146 («sys.resize(S, n) changes length and provides storage») | форма языка (встроенная) | применяется к `target :@` без TYPE (sequences_mutation.lmx:39, 42, 61) |
| `sys.reserve` | язык, L2: docs/spec/L2_spec_en.md:146 («sys.reserve(S, n) ensures reserve without changing length») | форма языка (встроенная) | `sys.reserve(target newSize)` (sequences_mutation.lmx:39) |
| `length(...)` на `:@` | язык | встроенная форма | `length(target)`, `length(values)` (sequences_mutation.lmx:18-19) — на `target :@` и `values :@` без TYPE; `length(source)` (sequences.lmx:74) |
| `copy(@(…\throws))` | язык | форма: копия списка отказов | `copy(@(FxThrows\mutation))` (sequences_mutation.lmx:13, 76) |

## 2. Что делает splice и replaceRange (коротко, для вопроса «что просят»)

- `FxSeqSplice\splice` сначала `FxSeqSlice\slice` берёт удаляемый диапазон (просит `FxSeqInfo\get`, `FxSeqBounds\count`, `FxSeqAllocate\make`, `FxSeqRead\read`, `FxKernel\arrayWrite`), затем вызывает `FxSeqReplaceRange\replaceRange`.
- `replaceRange` просит: `FxSeqInfo\get` (info), `FxSeqBounds\count` (removed), `FxSeqSize\sum` (newSize), `FxSeqAllocate\make` (stage, из `info\arrayType`), `FxSeqRead\read` (значения), `FxSeqAdmit\admit` (проверка перед записью), `FxKernel\arrayWrite` (в stage и в target), `sys.reserve`, `sys.resize`.
- Все мосты `FxKernel\…` в библиотеке помечены `REQUIRED_KERNEL_INTERFACE_NOT_IMPLEMENTED`: прогоны splice/replaceRange на выпущенном ядре не имеют реализации моста в LMX-библиотеке; их должно дать ядро (или C-мост), это и просит mac-numbers.

## 3. Оговорки

- Имена `Fx…` — методы пакета, а не встроенные; проверки ядром не сделано (это чтение).
- Точный порядок в `replaceRange` и блоки `---`/`else:` сохранены как в файле; в комментариях файла (строки 24-27, 34-37, 53-54) описаны инварианты записи (буфер вставки, резерв до записи).
- Файлы копий (`LMX_Receivers.lmx`, `tests/doc_examples`) не сверял: это сборочные копии.
