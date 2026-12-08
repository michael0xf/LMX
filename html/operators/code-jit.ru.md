# Генерация машинного кода

Генерация машинного кода — библиотека SLJIT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\jit`.

JIT строит машинный код во время работы программы. Создайте объект компилятора, задайте входы и рабочие регистры, добавьте инструкции и переходы, затем получите готовый код. Память компилятора и память готового кода освобождаются отдельно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SLJIT | [Справка](../../docs/core_catalog/bindings/base_sljit.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L668) | Переносимая низкоуровневая JIT-генерация через объект компилятора. |

## Содержание

- [Генерация инструкций](#purpose-instructions)
- [Переходы, вызовы и метки](#purpose-flow)
- [Регистры, стек и константы](#purpose-registers)
- [Код, память и исполнение](#purpose-code)
- [Возможности и диагностика](#purpose-configuration)

<a id="purpose-instructions"></a>
## Генерация инструкций

Emit-методы добавляют инструкции в текущий компилятор. Выберите форму по виду операндов: целые, вещественные, память или SIMD.

### Переходы, вызовы и возврат

Переходы связываются с метками или адресами; return завершает сгенерированный вызов.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler`, `alignment` | `compiler` — построитель кода. `alignment` задаётся SLJIT_LABEL_ALIGN_*: значение 0 соответствует одному байту, 1 — двум, 2 — четырём; это показатель степени 2. |
| `buffers` | Необязательная связная цепочка описаний буферов размещается после метки; каждый получает отдельный участок и метку адреса. |
| `jump` | `jump` — ранее созданное описание перехода; jump_is_mov_addr проверяет, создано ли оно операцией mov_addr. |

- [`code\jit\sljit_emit_aligned_label`](../../docs/core_catalog/bindings/code.lm2#L959)

  Создает метку, адрес которой соответствует степени значения 2. Когда для выравнивания метки необходимо добавить дополнительное пространство, оно заполняется инструкциями SLJIT_NOP. Эти метки обычно обозначают конец блока компиляции, а за ним следуют новая function или некоторые данные, доступные read-only (например, таблица переходов). В этих типичных случаях SLJIT_NOPs никогда не выполняется.

  **Форма вызова [`sljit_emit_aligned_label`](../../docs/core_catalog/bindings/code.lm2#L959):**

  ```lm2
  code\jit\sljit\sljit_emit_aligned_label(input_compiler input_alignment input_buffers)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2739) · [sljitNativeARM_32.c:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3225) · [sljitNativeARM_64.c:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2473) · [sljitNativeARM_T2_32.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2790) · [sljitNativeLOONGARCH_64.c:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2751) · [sljitNativeMIPS_common.c:3401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3401) · [sljitNativePPC_common.c:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2522) · [sljitNativeRISCV_common.c:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3388) · [sljitNativeS390X.c:3697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3697) · [sljitNativeX86_common.c:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3590)

  Источник: [sljitLir.h:1681](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1681) · [sljitLir.h:1711](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_296c709d002e404d).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_aligned_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1711)

- [`code\jit\sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/code.lm2#L2108)

  **Форма вызова [`sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/code.lm2#L2108):**

  ```lm2
  code\jit\sljit\sljit_jump_is_mov_addr(input_jump)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitSerialize.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-45)

  Источник: [sljitLir.h:2604](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_2d956b71920baa4d).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_is_mov_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2604)

### SIMD и атомарный доступ

SIMD обрабатывает несколько элементов регистра, а атомарные формы задают отдельные операции доступа к памяти.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `srcdst`, `srcdstw`, `src2`, `src2w`, `dst`, `dstw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `dst_reg`, `mem_reg`, `src_reg`, `temp_reg` | В атомарных операциях `mem_reg` содержит адрес памяти, `dst_reg` получает прочитанное значение; `src_reg` задаёт записываемое, `temp_reg` — временный регистр. |
| `vreg`, `dst_vreg`, `src1_vreg`, `lane_index`, `src_lane_index` | Векторные регистры источника/назначения и индексы их элементов. Флаги SIMD задают размер регистра и элемента; у `lane_mov` флаг STORE выбирает передачу из векторного регистра. |

- [`code\jit\sljit_emit_atomic_load`](../../docs/core_catalog/bindings/code.lm2#L1025)

  Пара операций sljit_emit_atomic_load и sljit_emit_atomic_store может выполнять atomic операцию чтения-изменения-записи. Сначала необходимо загрузить unsigned значение из memory с помощью sljit_emit_atomic_load. Затем обновленное значение должно быть записано обратно в ту же ячейку memory с помощью sljit_emit_atomic_store. thread может выполнять только одну atomic операцию за раз.

  **Форма вызова [`sljit_emit_atomic_load`](../../docs/core_catalog/bindings/code.lm2#L1025):**

  ```lm2
  code\jit\sljit\sljit_emit_atomic_load(input_compiler input_op input_dst_reg input_mem_reg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3464) · [sljitNativeARM_32.c:4765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4765) · [sljitNativeARM_64.c:3518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3518) · [sljitNativeARM_T2_32.c:4442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4442) · [sljitNativeLOONGARCH_64.c:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3811) · [sljitNativeMIPS_common.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4436) · [sljitNativePPC_common.c:3310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3310) · [sljitNativeRISCV_common.c:4143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4143) · [sljitNativeS390X.c:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4604) · [sljitNativeX86_common.c:5067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5067)

  Источник: [sljitLir.h:2378](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2378) · [sljitLir.h:2401](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_6aa5a5f908f7baf1).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_atomic_load](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2401)

- [`code\jit\sljit_emit_atomic_store`](../../docs/core_catalog/bindings/code.lm2#L1130)

  Операции sljit_emit_atomic_load и sljit_emit_atomic_store позволяют выполнять atomic операции чтения-изменения-записи. См. описание sljit_emit_atomic_load.

  **Форма вызова [`sljit_emit_atomic_store`](../../docs/core_catalog/bindings/code.lm2#L1130):**

  ```lm2
  code\jit\sljit\sljit_emit_atomic_store(input_compiler input_op input_src_reg input_mem_reg input_temp_reg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3495) · [sljitNativeARM_32.c:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4800) · [sljitNativeARM_64.c:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3579) · [sljitNativeARM_T2_32.c:4477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4477) · [sljitNativeLOONGARCH_64.c:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3876) · [sljitNativeMIPS_common.c:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4470) · [sljitNativePPC_common.c:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3344) · [sljitNativeRISCV_common.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4177) · [sljitNativeS390X.c:4629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4629) · [sljitNativeX86_common.c:5084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5084)

  Источник: [sljitLir.h:2405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2405) · [sljitLir.h:2422](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_22365a0f0e1ca400).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_atomic_store](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2422)

- [`code\jit\sljit_emit_simd_extend`](../../docs/core_catalog/bindings/code.lm2#L1342)

  Расширяет элементы и сохраняет их в векторном регистре. Операция расширения увеличивает размер элементов (например, с bit 16 до bit 64). Для integer значений расширение может быть подписанным или unsigned.

  **Форма вызова [`sljit_emit_simd_extend`](../../docs/core_catalog/bindings/code.lm2#L1342):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_extend(input_compiler input_type input_vreg input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3843) · [sljitNativeARM_32.c:4543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4543) · [sljitNativeARM_64.c:3321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3321) · [sljitNativeARM_T2_32.c:4220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4220) · [sljitNativeLOONGARCH_64.c:3645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3645) · [sljitNativeRISCV_common.c:4569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4569) · [sljitNativeS390X.c:4433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4433) · [sljitNativeX86_common.c:4785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4785)

  Источник: [sljitLir.h:2295](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2295) · [sljitLir.h:2313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_24434f760eb220a0).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_extend](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2313)

- [`code\jit\sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/code.lm2#L1225)

  Перемещает данные между дорожкой векторного регистра и регистром или memory. Если argument srcdst является регистром, он должен быть регистром с плавающей запятой, если указан SLJIT_SIMD_FLOAT, или регистром общего назначения в противном случае.

  **Форма вызова [`sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/code.lm2#L1225):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_lane_mov(input_compiler input_type input_vreg input_lane_index input_srcdst input_srcdstw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3812) · [sljitNativeARM_32.c:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4377) · [sljitNativeARM_64.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3199) · [sljitNativeARM_T2_32.c:4054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4054) · [sljitNativeLOONGARCH_64.c:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3471) · [sljitNativeRISCV_common.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4436) · [sljitNativeS390X.c:4270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4270) · [sljitNativeX86_common.c:4212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4212)

  Источник: [sljitLir.h:2234](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2234) · [sljitLir.h:2261](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_f4e79027b1601892).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_lane_mov](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2261)

- [`code\jit\sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/code.lm2#L1148)

  Реплицирует скалярное значение из дорожки во все дорожки векторного регистра.

  **Форма вызова [`sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/code.lm2#L1148):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_lane_replicate(input_compiler input_type input_vreg input_src input_src_lane_index)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3828) · [sljitNativeARM_32.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4494) · [sljitNativeARM_64.c:3289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3289) · [sljitNativeARM_T2_32.c:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4171) · [sljitNativeLOONGARCH_64.c:3612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3612) · [sljitNativeRISCV_common.c:4542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4542) · [sljitNativeS390X.c:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4410) · [sljitNativeX86_common.c:4547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4547)

  Источник: [sljitLir.h:2265](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2265) · [sljitLir.h:2280](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_35d416cd69e0bd0f).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_lane_replicate](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2280)

- [`code\jit\sljit_emit_simd_mov`](../../docs/core_catalog/bindings/code.lm2#L1370)

  Перемещает данные между векторным регистром и memory.

  **Форма вызова [`sljit_emit_simd_mov`](../../docs/core_catalog/bindings/code.lm2#L1370):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_mov(input_compiler input_type input_vreg input_srcdst input_srcdstw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3782) · [sljitNativeARM_32.c:4124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4124) · [sljitNativeARM_64.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2987) · [sljitNativeARM_T2_32.c:3801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3801) · [sljitNativeLOONGARCH_64.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3365) · [sljitNativeRISCV_common.c:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4309) · [sljitNativeS390X.c:4144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4144) · [sljitNativeX86_common.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3902)

  Источник: [sljitLir.h:2183](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2183) · [sljitLir.h:2201](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_fe406532e63186fd).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_mov](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2201)

- [`code\jit\sljit_emit_simd_op2`](../../docs/core_catalog/bindings/code.lm2#L1204)

  Выполняйте операции SIMD с использованием векторных регистров.

  **Форма вызова [`sljit_emit_simd_op2`](../../docs/core_catalog/bindings/code.lm2#L1204):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_op2(input_compiler input_type input_dst_vreg input_src1_vreg input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3873) · [sljitNativeARM_32.c:4685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4685) · [sljitNativeARM_64.c:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3463) · [sljitNativeARM_T2_32.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4362) · [sljitNativeLOONGARCH_64.c:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3759) · [sljitNativeRISCV_common.c:4666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4666) · [sljitNativeS390X.c:4547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4547) · [sljitNativeX86_common.c:4974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4974)

  Источник: [sljitLir.h:2346](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2346) · [sljitLir.h:2361](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_44249766b2c6bf1a).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_op2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2361)

- [`code\jit\sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/code.lm2#L1352)

  Реплицирует скалярное значение на все дорожки векторного регистра.

  **Форма вызова [`sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/code.lm2#L1352):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_replicate(input_compiler input_type input_vreg input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3797) · [sljitNativeARM_32.c:4277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4277) · [sljitNativeARM_64.c:3135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3135) · [sljitNativeARM_T2_32.c:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3954) · [sljitNativeLOONGARCH_64.c:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3413) · [sljitNativeRISCV_common.c:4378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4378) · [sljitNativeS390X.c:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4188) · [sljitNativeX86_common.c:3961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3961)

  Источник: [sljitLir.h:2205](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2205) · [sljitLir.h:2223](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_62fad6277fa678c6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_replicate](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2223)

- [`code\jit\sljit_emit_simd_sign`](../../docs/core_catalog/bindings/code.lm2#L1323)

  Извлеките старший bit (обычно знаковый bit) из каждого элемента вектора.

  **Форма вызова [`sljit_emit_simd_sign`](../../docs/core_catalog/bindings/code.lm2#L1323):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_sign(input_compiler input_type input_vreg input_dst input_dstw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3858) · [sljitNativeARM_32.c:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4608) · [sljitNativeARM_64.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3386) · [sljitNativeARM_T2_32.c:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4285) · [sljitNativeLOONGARCH_64.c:3712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3712) · [sljitNativeRISCV_common.c:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4635) · [sljitNativeS390X.c:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4493) · [sljitNativeX86_common.c:4860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4860)

  Источник: [sljitLir.h:2317](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2317) · [sljitLir.h:2331](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_df1a6fd74c14c05f).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_simd_sign](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2331)

### Целочисленные инструкции

Семейство задаёт операции над регистрами, непосредственными значениями и операндами памяти.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `src3`, `src3w`, `dst`, `dstw`, `mem`, `memw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `reg`, `dst_reg`, `src1_reg`, `src2_reg` | Номера регистров, читаемых или записываемых выбранной инструкцией; `dst_reg` — назначение. |
| `shift_arg` | Число битов сдвига второго операнда в `sljit_emit_op2_shift`: складываются `src1` и `src2 << shift_arg`. |
| `instruction`, `size` | Уже закодированная нативная инструкция и её длина в байтах для `emit_op_custom`. |

- [`code\jit\sljit_emit_cmp`](../../docs/core_catalog/bindings/code.lm2#L1590)

  Операция integer сравнения. В большинстве архитектур это реализовано как операция сравнения (sljit_emit_op2u с SLJIT_SUB), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например, ARM64 или RISCV) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_EQUAL и SLJIT_SIG_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

  **Форма вызова [`sljit_emit_cmp`](../../docs/core_catalog/bindings/code.lm2#L1590):**

  ```lm2
  code\jit\sljit\sljit_emit_cmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3572) · [sljitNativeLOONGARCH_64.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2907) · [sljitNativeMIPS_common.c:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3611) · [sljitNativeRISCV_common.c:3561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3561)

  Источник: [sljitLir.h:1866](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1866) · [sljitLir.h:1875](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_bf11b4c3cd5e9b56).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_cmp](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1875)

- [`code\jit\sljit_emit_mem`](../../docs/core_catalog/bindings/code.lm2#L1293)

  sljit_emit_mem выдает инструкции для различных операций с memory:

  **Форма вызова [`sljit_emit_mem`](../../docs/core_catalog/bindings/code.lm2#L1293):**

  ```lm2
  code\jit\sljit\sljit_emit_mem(input_compiler input_type input_reg input_mem input_memw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3307) · [sljitNativeARM_32.c:3909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3909) · [sljitNativeARM_64.c:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2784) · [sljitNativeARM_T2_32.c:3424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3424) · [sljitNativeLOONGARCH_64.c:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3281) · [sljitNativeMIPS_common.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4177) · [sljitNativePPC_common.c:3110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3110) · [sljitNativeRISCV_common.c:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4087) · [sljitNativeS390X.c:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4085) · [sljitNativeX86_32.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1333) · [sljitNativeX86_64.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1082)

  Источник: [sljitLir.h:2051](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2051) · [sljitLir.h:2079](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_ddc85f4a8ee2b31e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_mem](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2079)

- [`code\jit\sljit_emit_mem_update`](../../docs/core_catalog/bindings/code.lm2#L1305)

  Выполните одну загрузку или сохранение memory с помощью инструкции обновления. Если запрошенная форма инструкции не поддерживается CPU, она возвращает SLJIT_ERR_UNSUPPORTED вместо эмуляции инструкции. Это позволяет специализировать жесткие циклы на основе поддерживаемых форм инструкций (см. flag SLJIT_MEM_SUPP). Формы абсолютного адреса (SLJIT_MEM0) никогда не поддерживаются, а базовый (первый) регистр, указанный argument mem, не должен быть SLJIT_SP, а также должен отличаться от регистра, указанного argument reg.

  **Форма вызова [`sljit_emit_mem_update`](../../docs/core_catalog/bindings/code.lm2#L1305):**

  ```lm2
  code\jit\sljit\sljit_emit_mem_update(input_compiler input_type input_reg input_mem input_memw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3725) · [sljitNativeARM_32.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3940) · [sljitNativeARM_64.c:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2855) · [sljitNativeARM_T2_32.c:3599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3599) · [sljitNativePPC_common.c:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3175)

  Источник: [sljitLir.h:2083](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2083) · [sljitLir.h:2100](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e53b20a91e5cd4b5).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_mem_update](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2100)

- [`code\jit\sljit_emit_op0`](../../docs/core_catalog/bindings/code.lm2#L880)

  flag: - (может уничтожить flag) Пропускать stack frame перед возвратом, если включена технология Intel Control-flow Enforcement (CET). Для других архитектур инструкции не выдаются.

  **Форма вызова [`sljit_emit_op0`](../../docs/core_catalog/bindings/code.lm2#L880):**

  ```lm2
  code\jit\sljit\sljit_emit_op0(input_compiler input_op)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-1912) · [sljitNativeARM_32.c:2376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2376) · [sljitNativeARM_64.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1607) · [sljitNativeARM_T2_32.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1894) · [sljitNativeLOONGARCH_64.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1910) · [sljitNativeMIPS_common.c:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2447) · [sljitNativePPC_common.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1413) · [sljitNativeRISCV_common.c:2596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2596) · [sljitNativeS390X.c:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1918) · [sljitNativeX86_common.c:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1420)

  Источник: [sljitLir.h:1224](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1224) · [sljitLir.h:1230](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_3d0c4359f8810532).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op0](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1230)

- [`code\jit\sljit_emit_op1`](../../docs/core_catalog/bindings/code.lm2#L1547)

  Следующие унарные операции поддерживаются с помощью sljit_emit_op2: - двоичное not: SLJIT_XOR с немедленным -1 в качестве src1 или src2 - отрицание: SLJIT_SUB с немедленным 0 в качестве src1 Примечание: эти операции оптимизируются compiler, если цель CPU имеет для них специальные формы инструкций.

  **Форма вызова [`sljit_emit_op1`](../../docs/core_catalog/bindings/code.lm2#L1547):**

  ```lm2
  code\jit\sljit\sljit_emit_op1(input_compiler input_op input_dst input_dstw input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-1953) · [sljitNativeARM_32.c:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2458) · [sljitNativeARM_64.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1644) · [sljitNativeARM_T2_32.c:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1990) · [sljitNativeLOONGARCH_64.c:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1951) · [sljitNativeMIPS_common.c:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2595) · [sljitNativePPC_common.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1622) · [sljitNativeRISCV_common.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2646) · [sljitNativeS390X.c:2121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2121) · [sljitNativeX86_common.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1899)

  Источник: [sljitNativeS390X.c:2118](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativeS390X.c#L2118) · [sljitLir.h:1313](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e9f435b919df9c97).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op1](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1319)

- [`code\jit\sljit_emit_op2`](../../docs/core_catalog/bindings/code.lm2#L1670)

  flag: - (может уничтожить flag) Пусть bit_length будет длиной операции поворота: 32 или 64. Второй операнд всегда маскируется (bit_length - 1).

  **Форма вызова [`sljit_emit_op2`](../../docs/core_catalog/bindings/code.lm2#L1670):**

  ```lm2
  code\jit\sljit\sljit_emit_op2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2009) · [sljitNativeARM_32.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2502) · [sljitNativeARM_64.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1751) · [sljitNativeARM_T2_32.c:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2075) · [sljitNativeLOONGARCH_64.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2008) · [sljitNativeMIPS_common.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2660) · [sljitNativePPC_common.c:1765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1765) · [sljitNativeRISCV_common.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2712) · [sljitNativeS390X.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2929) · [sljitNativeX86_common.c:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2691)

  Источник: [sljitLir.h:1394](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1394) · [sljitLir.h:1400](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_cee8276803d6605e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1400)

- [`code\jit\sljit_emit_op2_shift`](../../docs/core_catalog/bindings/code.lm2#L1631)

  Выполняет операцию сложения, при которой второй argument сдвигается на значение.

  **Форма вызова [`sljit_emit_op2_shift`](../../docs/core_catalog/bindings/code.lm2#L1631):**

  ```lm2
  code\jit\sljit\sljit_emit_op2_shift(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w input_shift_arg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2195) · [sljitNativeARM_32.c:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2636) · [sljitNativeARM_64.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1900) · [sljitNativeARM_T2_32.c:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2203) · [sljitNativeLOONGARCH_64.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2177) · [sljitNativeMIPS_common.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2848) · [sljitNativePPC_common.c:2128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2128) · [sljitNativeRISCV_common.c:2899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2899) · [sljitNativeS390X.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3148) · [sljitNativeX86_common.c:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3031)

  Источник: [sljitLir.h:1477](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1477) · [sljitLir.h:1482](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_cd75c21c3dc411b2).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2_shift](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1482)

- [`code\jit\sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/code.lm2#L1697)

  Выполните integer арифметическую операцию, затем ее результат сравнивается с нулем. В большинстве архитектур он реализуется как sljit_emit_op2, за которым следует sljit_emit_jump. Однако некоторые архитектуры (например: RISCV) могут дополнительно оптимизировать сгенерированный код. Рекомендуется использовать эту форму операции, когда это необходимо (например, для циклов со счетчиками).

  **Форма вызова [`sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/code.lm2#L1697):**

  ```lm2
  code\jit\sljit\sljit_emit_op2cmpz(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3683) · [sljitLir.c:3700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3700)

  Источник: [sljitLir.h:1897](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1897) · [sljitLir.h:1911](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_6544ad6fbf9e7e21).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2cmpz](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1911)

- [`code\jit\sljit_emit_op2r`](../../docs/core_catalog/bindings/code.lm2#L1086)

  Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

  **Форма вызова [`sljit_emit_op2r`](../../docs/core_catalog/bindings/code.lm2#L1086):**

  ```lm2
  code\jit\sljit\sljit_emit_op2r(input_compiler input_op input_dst_reg input_src1 input_src1w input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2082) · [sljitNativeARM_32.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2569) · [sljitNativeARM_64.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1814) · [sljitNativeARM_T2_32.c:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2129) · [sljitNativeLOONGARCH_64.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2083) · [sljitNativeMIPS_common.c:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2750) · [sljitNativePPC_common.c:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2022) · [sljitNativeRISCV_common.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2792) · [sljitNativeS390X.c:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3012) · [sljitNativeX86_common.c:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2808)

  Источник: [sljitLir.h:1419](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1419) · [sljitLir.h:1420](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e65778ab4885b559).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2r](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1420)

- [`code\jit\sljit_emit_op2u`](../../docs/core_catalog/bindings/code.lm2#L1567)

  function sljit_emit_op2u аналогична sljit_emit_op2, за исключением того, что результат отбрасывается.

  **Форма вызова [`sljit_emit_op2u`](../../docs/core_catalog/bindings/code.lm2#L1567):**

  ```lm2
  code\jit\sljit\sljit_emit_op2u(input_compiler input_op input_src1 input_src1w input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2071) · [sljitNativeARM_32.c:2558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2558) · [sljitNativeARM_64.c:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1803) · [sljitNativeARM_T2_32.c:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2118) · [sljitNativeLOONGARCH_64.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2072) · [sljitNativeMIPS_common.c:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2733) · [sljitNativePPC_common.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2007) · [sljitNativeRISCV_common.c:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2781) · [sljitNativeS390X.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2999) · [sljitNativeX86_common.c:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2779)

  Источник: [sljitLir.h:1405](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1405) · [sljitLir.h:1408](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_7c9af844d1b221d1).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op2u](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1408)

- [`code\jit\sljit_emit_op_addr`](../../docs/core_catalog/bindings/code.lm2#L1449)

  Сохраните значение метки (см.: sljit_set_label / sljit_set_target) Flags: - (не изменяет flag)

  **Форма вызова [`sljit_emit_op_addr`](../../docs/core_catalog/bindings/code.lm2#L1449):**

  ```lm2
  code\jit\sljit\sljit_emit_op_addr(input_compiler input_op input_dst input_dstw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3577) · [sljitNativeARM_32.c:4883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4883) · [sljitNativeARM_64.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3761) · [sljitNativeARM_T2_32.c:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4550) · [sljitNativeLOONGARCH_64.c:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-4046) · [sljitNativeMIPS_common.c:4560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4560) · [sljitNativePPC_common.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3432) · [sljitNativeRISCV_common.c:4782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4782) · [sljitNativeS390X.c:4777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4777) · [sljitNativeX86_common.c:5342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5342)

  Источник: [sljitLir.h:2463](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2463) · [sljitLir.h:2465](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b5375daf8329889f).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2465)

- [`code\jit\sljit_emit_op_custom`](../../docs/core_catalog/bindings/code.lm2#L853)

  Любая инструкция может быть вставлена в stream команд с помощью sljit_emit_op_custom. Он имеет ту же цель, что и встроенная сборка. parameter size должен соответствовать размеру инструкции целевой архитектуры:

  **Форма вызова [`sljit_emit_op_custom`](../../docs/core_catalog/bindings/code.lm2#L853):**

  ```lm2
  code\jit\sljit\sljit_emit_op_custom(input_compiler input_instruction input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2337) · [sljitNativeARM_32.c:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2774) · [sljitNativeARM_64.c:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2031) · [sljitNativeARM_T2_32.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2340) · [sljitNativeLOONGARCH_64.c:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2312) · [sljitNativeMIPS_common.c:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2982) · [sljitNativePPC_common.c:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2269) · [sljitNativeRISCV_common.c:3041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3041) · [sljitNativeS390X.c:3299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3299) · [sljitNativeX86_common.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3214)

  Источник: [sljitLir.h:2529](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2529) · [sljitLir.h:2540](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_bada82f2c1c0695b).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_custom](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2540)

- [`code\jit\sljit_emit_op_dst`](../../docs/core_catalog/bindings/code.lm2#L1433)

  Копирует обратный адрес в dst. Адрес возврата — это адрес, по которому выполнение продолжается после возврата вызванной function (см.: sljit_emit_return / sljit_emit_return_void). Flags: — (не изменяет flag)

  **Форма вызова [`sljit_emit_op_dst`](../../docs/core_catalog/bindings/code.lm2#L1433):**

  ```lm2
  code\jit\sljit\sljit_emit_op_dst(input_compiler input_op input_dst input_dstw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2299) · [sljitNativeARM_32.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2715) · [sljitNativeARM_64.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1989) · [sljitNativeARM_T2_32.c:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2281) · [sljitNativeLOONGARCH_64.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2268) · [sljitNativeMIPS_common.c:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2936) · [sljitNativePPC_common.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2228) · [sljitNativeRISCV_common.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2997) · [sljitNativeS390X.c:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3252) · [sljitNativeX86_common.c:3177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3177)

  Источник: [sljitLir.h:1532](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1532) · [sljitLir.h:1538](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_505ea03dc1f47d16).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_dst](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1538)

- [`code\jit\sljit_emit_op_flags`](../../docs/core_catalog/bindings/code.lm2#L1513)

  Выполните операцию, используя условные flag в качестве второго argument. type всегда должен находиться в диапазоне от SLJIT_EQUAL до SLJIT_ORDERED_LESS_EQUAL. Значение, представленное type, равно 1, если условие, представленное type, выполнено, и 0 в противном случае.

  **Форма вызова [`sljit_emit_op_flags`](../../docs/core_catalog/bindings/code.lm2#L1513):**

  ```lm2
  code\jit\sljit\sljit_emit_op_flags(input_compiler input_op input_dst input_dstw input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2983) · [sljitNativeARM_32.c:3692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3692) · [sljitNativeARM_64.c:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2662) · [sljitNativeARM_T2_32.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3235) · [sljitNativeLOONGARCH_64.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3065) · [sljitNativeMIPS_common.c:3792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3792) · [sljitNativePPC_common.c:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2801) · [sljitNativeRISCV_common.c:3753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3753) · [sljitNativeS390X.c:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3858) · [sljitNativeX86_common.c:3726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3726)

  Источник: [sljitLir.h:1939](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1939) · [sljitLir.h:1951](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_74952049f64c7b61).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_flags](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1951)

- [`code\jit\sljit_emit_op_src`](../../docs/core_catalog/bindings/code.lm2#L1467)

  Предварительная выборка значения, которое используется только один раз (и может быть впоследствии удалено). Примечание: то же, что и SLJIT_PREFETCH_L1, если целевой CPU не поддерживает эту форму инструкции. Примечание: эта инструкция никогда не дает сбоя, даже если адрес memory недействителен. flag: - (не изменяет flag)

  **Форма вызова [`sljit_emit_op_src`](../../docs/core_catalog/bindings/code.lm2#L1467):**

  ```lm2
  code\jit\sljit\sljit_emit_op_src(input_compiler input_op input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2245) · [sljitNativeARM_32.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2684) · [sljitNativeARM_64.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1948) · [sljitNativeARM_T2_32.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2251) · [sljitNativeLOONGARCH_64.c:2226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2226) · [sljitNativeMIPS_common.c:2903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2903) · [sljitNativePPC_common.c:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2199) · [sljitNativeRISCV_common.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2969) · [sljitNativeS390X.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3217) · [sljitNativeX86_common.c:3150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3150)

  Источник: [sljitLir.h:1518](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1518) · [sljitLir.h:1525](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b018c06c5401ee25).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_op_src](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1525)

- [`code\jit\sljit_emit_select`](../../docs/core_catalog/bindings/code.lm2#L1415)

  Выдайте команду условного выбора, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора, если не указан SLJIT_COMPARE_SELECT.

  **Форма вызова [`sljit_emit_select`](../../docs/core_catalog/bindings/code.lm2#L1415):**

  ```lm2
  code\jit\sljit\sljit_emit_select(input_compiler input_type input_dst_reg input_src1 input_src1w input_src2_reg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3035) · [sljitNativeARM_32.c:3733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3733) · [sljitNativeARM_64.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2710) · [sljitNativeARM_T2_32.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3288) · [sljitNativeLOONGARCH_64.c:3154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3154) · [sljitNativeMIPS_common.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3944) · [sljitNativePPC_common.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2957) · [sljitNativeRISCV_common.c:3844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3844) · [sljitNativeS390X.c:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3929) · [sljitNativeX86_32.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1253) · [sljitNativeX86_64.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1027)

  Источник: [sljitLir.h:1961](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1961) · [sljitLir.h:1995](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_710286f6686cd228).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_select](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1995)

- [`code\jit\sljit_emit_shift_into`](../../docs/core_catalog/bindings/code.lm2#L1110)

  Операнд src3 содержит ненулевое значение. Улучшает сгенерированный код на определенных архитектурах, что обеспечивает небольшое повышение производительности.

  **Форма вызова [`sljit_emit_shift_into`](../../docs/core_catalog/bindings/code.lm2#L1110):**

  ```lm2
  code\jit\sljit\sljit_emit_shift_into(input_compiler input_op input_dst_reg input_src1_reg input_src2_reg input_src3 input_src3w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2101) · [sljitNativeARM_32.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2587) · [sljitNativeARM_64.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1831) · [sljitNativeARM_T2_32.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2146) · [sljitNativeLOONGARCH_64.c:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2101) · [sljitNativeMIPS_common.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2768) · [sljitNativePPC_common.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2040) · [sljitNativeRISCV_common.c:2816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2816) · [sljitNativeS390X.c:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3030) · [sljitNativeX86_common.c:2840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2840)

  Источник: [sljitLir.h:1459](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1459) · [sljitLir.h:1464](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_32703b839d146144).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_shift_into](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1464)

### Вещественные инструкции

Эти варианты используют вещественные регистры, значения и сравнения.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `dst`, `dstw`, `mem`, `memw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `freg`, `dst_freg`, `src2_freg`, `reg` | Вещественные регистры и целочисленный регистр для копирования представления; `dst_freg` получает результат. В загрузке/записи направление выбирается флагами операции. |

- [`code\jit\sljit_emit_fcmp`](../../docs/core_catalog/bindings/code.lm2#L1604)

  Операция сравнения с плавающей запятой. В большинстве архитектур это реализовано как операция SLJIT_CMP_F32/64  (установка соответствующих flag), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например: MIPS) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_F_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

  **Форма вызова [`sljit_emit_fcmp`](../../docs/core_catalog/bindings/code.lm2#L1604):**

  ```lm2
  code\jit\sljit\sljit_emit_fcmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3665)

  Источник: [sljitLir.h:1879](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1879) · [sljitLir.h:1889](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e0c4f88879c156c9).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fcmp](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1889)

- [`code\jit\sljit_emit_fcopy`](../../docs/core_catalog/bindings/code.lm2#L1041)

  Специальное копирование данных, включающее регистры с плавающей запятой.

  **Форма вызова [`sljit_emit_fcopy`](../../docs/core_catalog/bindings/code.lm2#L1041):**

  ```lm2
  code\jit\sljit\sljit_emit_fcopy(input_compiler input_op input_freg input_reg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2707) · [sljitNativeARM_32.c:3089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3089) · [sljitNativeARM_64.c:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2345) · [sljitNativeARM_T2_32.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2654) · [sljitNativeLOONGARCH_64.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2716) · [sljitNativeMIPS_32.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-128) · [sljitNativeMIPS_64.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-177) · [sljitNativePPC_32.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-431) · [sljitNativePPC_64.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-691) · [sljitNativeRISCV_32.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-81) · [sljitNativeRISCV_64.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-221) · [sljitNativeS390X.c:3650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3650) · [sljitNativeX86_32.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1609) · [sljitNativeX86_64.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1378)

  Источник: [sljitLir.h:1656](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1656) · [sljitLir.h:1662](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_57c4dfc0095f6ae5).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fcopy](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1662)

- [`code\jit\sljit_emit_fmem`](../../docs/core_catalog/bindings/code.lm2#L1265)

  То же, что sljit_emit_mem, за исключением следующего:

  **Форма вызова [`sljit_emit_fmem`](../../docs/core_catalog/bindings/code.lm2#L1265):**

  ```lm2
  code\jit\sljit\sljit_emit_fmem(input_compiler input_type input_freg input_mem input_memw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3745) · [sljitNativeALPHA_64.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3386) · [sljitNativeARM_32.c:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4041) · [sljitNativeARM_T2_32.c:3718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3718) · [sljitNativeMIPS_common.c:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4330)

  Источник: [sljitLir.h:2104](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2104) · [sljitLir.h:2116](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_12710799cc4f94d4).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fmem](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2116)

- [`code\jit\sljit_emit_fmem_update`](../../docs/core_catalog/bindings/code.lm2#L1275)

  То же, что sljit_emit_mem_update, за исключением следующего:

  **Форма вызова [`sljit_emit_fmem_update`](../../docs/core_catalog/bindings/code.lm2#L1275):**

  ```lm2
  code\jit\sljit\sljit_emit_fmem_update(input_compiler input_type input_freg input_mem input_memw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3760) · [sljitNativeARM_64.c:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2909) · [sljitNativePPC_common.c:3271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3271)

  Источник: [sljitLir.h:2120](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2120) · [sljitLir.h:2130](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_58369f4d532d513e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fmem_update](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2130)

- [`code\jit\sljit_emit_fop1`](../../docs/core_catalog/bindings/code.lm2#L1534)

  flag: - (может уничтожить flag)

  **Форма вызова [`sljit_emit_fop1`](../../docs/core_catalog/bindings/code.lm2#L1534):**

  ```lm2
  code\jit\sljit\sljit_emit_fop1(input_compiler input_op input_dst input_dstw input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2548) · [sljitNativeARM_32.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2919) · [sljitNativeARM_64.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2195) · [sljitNativeARM_T2_32.c:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2488) · [sljitNativeLOONGARCH_64.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2527) · [sljitNativeMIPS_common.c:3234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3234) · [sljitNativePPC_common.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2369) · [sljitNativeRISCV_common.c:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3218) · [sljitNativeS390X.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3466) · [sljitNativeX86_common.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3384)

  Источник: [sljitLir.h:1578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1578) · [sljitLir.h:1582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_83b455229edfb9da).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fop1](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1582)

- [`code\jit\sljit_emit_fop2`](../../docs/core_catalog/bindings/code.lm2#L1656)

  flag: - (может уничтожить flag)

  **Форма вызова [`sljit_emit_fop2`](../../docs/core_catalog/bindings/code.lm2#L1656):**

  ```lm2
  code\jit\sljit\sljit_emit_fop2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2595) · [sljitNativeARM_32.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2966) · [sljitNativeARM_64.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2240) · [sljitNativeARM_T2_32.c:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2535) · [sljitNativeLOONGARCH_64.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2577) · [sljitNativeMIPS_common.c:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3284) · [sljitNativePPC_common.c:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2419) · [sljitNativeRISCV_common.c:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3268) · [sljitNativeS390X.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3522) · [sljitNativeX86_common.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3466)

  Источник: [sljitLir.h:1598](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1598) · [sljitLir.h:1602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b340ec0317bbb8ec).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fop2](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1602)

- [`code\jit\sljit_emit_fop2r`](../../docs/core_catalog/bindings/code.lm2#L1064)

  Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

  **Форма вызова [`sljit_emit_fop2r`](../../docs/core_catalog/bindings/code.lm2#L1064):**

  ```lm2
  code\jit\sljit\sljit_emit_fop2r(input_compiler input_op input_dst_freg input_src1 input_src1w input_src2 input_src2w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3552) · [sljitNativeLOONGARCH_64.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2650) · [sljitNativeS390X.c:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3590) · [sljitNativeX86_common.c:3525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3525)

  Источник: [sljitLir.h:1614](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1614) · [sljitLir.h:1615](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b9f62ba062960d38).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fop2r](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1615)

- [`code\jit\sljit_emit_fselect`](../../docs/core_catalog/bindings/code.lm2#L1393)

  Выдайте команду условного выбора с плавающей запятой, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора.

  **Форма вызова [`sljit_emit_fselect`](../../docs/core_catalog/bindings/code.lm2#L1393):**

  ```lm2
  code\jit\sljit\sljit_emit_fselect(input_compiler input_type input_dst_freg input_src1 input_src1w input_src2_freg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3141) · [sljitNativeARM_32.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3813) · [sljitNativeARM_64.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2762) · [sljitNativeARM_T2_32.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3394) · [sljitNativeLOONGARCH_64.c:3245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3245) · [sljitNativeMIPS_common.c:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4052) · [sljitNativePPC_common.c:3056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3056) · [sljitNativeRISCV_common.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4043) · [sljitNativeS390X.c:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4042) · [sljitNativeX86_common.c:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3864)

  Источник: [sljitLir.h:2000](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2000) · [sljitLir.h:2015](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_731e65a0d6314bfa).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fselect](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2015)

<a id="purpose-flow"></a>
## Переходы, вызовы и метки

Метка фиксирует позицию кода, а переход или вызов связывается с ней либо с адресом назначения.

Переходы связываются с метками или адресами; return завершает сгенерированный вызов.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw` | Регистр/адрес цели косвенного вызова или перехода либо возвращаемое значение; `srcw` дополняет выбранную адресацию. |
| `jump`, `label` | Описание перехода и метка внутри строящегося кода. `set_label` связывает их; функции `get_next_*` обходят описания. |
| `addr`, `new_target`, `executable_offset` | Адрес изменяемого перехода, новый адрес цели и смещение исполняемого отображения относительно доступного для записи. |
| `arg_types` | Сигнатура вызова: тип результата и типы аргументов, закодированные через `SLJIT_ARGS*`. |

- [`code\jit\sljit_get_first_jump`](../../docs/core_catalog/bindings/code.lm2#L2009)

  **Форма вызова [`sljit_get_first_jump`](../../docs/core_catalog/bindings/code.lm2#L2009):**

  ```lm2
  code\jit\sljit\sljit_get_first_jump(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2578)

  Источник: [sljitLir.h:2578](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_5a839b5f4ebd55b6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_first_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2578)

- [`code\jit\sljit_get_first_label`](../../docs/core_catalog/bindings/code.lm2#L2021)

  function перечисления меток/переходов/констант. Элементы в каждой группе нумеруются в порядке создания. Сериализация/десериализация сохраняет этот порядок для каждой группы. Например, пятая метка после десериализации относится к тому же местоположению машинного кода, что и пятая метка до сериализации.

  **Форма вызова [`sljit_get_first_label`](../../docs/core_catalog/bindings/code.lm2#L2021):**

  ```lm2
  code\jit\sljit\sljit_get_first_label(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2577)

  Источник: [sljitLir.h:2572](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2572) · [sljitLir.h:2577](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_d095412b00b097f6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_first_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2577)

- [`code\jit\sljit_get_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L2129)

  Возвращает address инструкций перехода и константы после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

  **Форма вызова [`sljit_get_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L2129):**

  ```lm2
  code\jit\sljit\sljit_get_jump_addr(input_jump)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2487)

  Источник: [sljitLir.h:2483](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2483) · [sljitLir.h:2487](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_aee8914cb283a0d3).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_jump_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2487)

- [`code\jit\sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/code.lm2#L2165)

  **Форма вызова [`sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/code.lm2#L2165):**

  ```lm2
  code\jit\sljit\sljit_get_label_abs_addr(input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке — варианты исходников:** [sljitLir.h:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2478) · [sljitLir.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2480)

  Источник: [sljitLir.h:2478](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_0f1a0192338594a0).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_label_abs_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2478)

- [`code\jit\sljit_get_label_addr`](../../docs/core_catalog/bindings/code.lm2#L2172)

  Возвращает address метки после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

  **Форма вызова [`sljit_get_label_addr`](../../docs/core_catalog/bindings/code.lm2#L2172):**

  ```lm2
  code\jit\sljit\sljit_get_label_addr(input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2476)

  Источник: [sljitLir.h:2468](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2468) · [sljitLir.h:2476](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_1d168eeab7ab7dd9).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_label_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2476)

- [`code\jit\sljit_get_label_index`](../../docs/core_catalog/bindings/code.lm2#L2156)

  Каждой метке присваивается номер, начинающийся с 0, который представляет index ее создания. Первая метка, созданная compiler, имеет index 0, вторая — index 1, третья — index 2 и так далее. Возвращаемое значение не указано после вызова sljit_generate_code().

  **Форма вызова [`sljit_get_label_index`](../../docs/core_catalog/bindings/code.lm2#L2156):**

  ```lm2
  code\jit\sljit\sljit_get_label_index(input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitSerialize.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-30)

  Источник: [sljitLir.h:2585](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2585) · [sljitLir.h:2594](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_3e1db3cf0361fb88).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_label_index](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2594)

- [`code\jit\sljit_get_next_jump`](../../docs/core_catalog/bindings/code.lm2#L2086)

  **Форма вызова [`sljit_get_next_jump`](../../docs/core_catalog/bindings/code.lm2#L2086):**

  ```lm2
  code\jit\sljit\sljit_get_next_jump(input_jump)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2582)

  Источник: [sljitLir.h:2582](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_2f7cc0cfca1c0862).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_next_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2582)

- [`code\jit\sljit_get_next_label`](../../docs/core_catalog/bindings/code.lm2#L2144)

  **Форма вызова [`sljit_get_next_label`](../../docs/core_catalog/bindings/code.lm2#L2144):**

  ```lm2
  code\jit\sljit\sljit_get_next_label(input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2581)

  Источник: [sljitLir.h:2581](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_0f5e97140ac38178).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_next_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2581)

- [`code\jit\sljit_jump_get_label`](../../docs/core_catalog/bindings/code.lm2#L2117)

  **Форма вызова [`sljit_jump_get_label`](../../docs/core_catalog/bindings/code.lm2#L2117):**

  ```lm2
  code\jit\sljit\sljit_jump_get_label(input_jump)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2601)

  Источник: [sljitLir.h:2601](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_20f5537baa7c3a08).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_get_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2601)

- [`code\jit\sljit_jump_get_target`](../../docs/core_catalog/bindings/code.lm2#L2134)

  **Форма вызова [`sljit_jump_get_target`](../../docs/core_catalog/bindings/code.lm2#L2134):**

  ```lm2
  code\jit\sljit\sljit_jump_get_target(input_jump)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2603)

  Источник: [sljitLir.h:2603](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b4def31a1a0d27b6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_get_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2603)

- [`code\jit\sljit_jump_has_label`](../../docs/core_catalog/bindings/code.lm2#L2098)

  function sljit_jump_has_label() и sljit_jump_has_target() возвращают ненулевое значение, если для перехода установлена метка или цель соответственно. Оба могут вернуться с нулевым значением. Две другие function возвращают значение, присвоенное переходу.

  **Форма вызова [`sljit_jump_has_label`](../../docs/core_catalog/bindings/code.lm2#L2098):**

  ```lm2
  code\jit\sljit\sljit_jump_has_label(input_jump)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitSerialize.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-35)

  Источник: [sljitLir.h:2596](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2596) · [sljitLir.h:2600](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_2fd3eb74e4e623bc).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_has_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2600)

- [`code\jit\sljit_jump_has_target`](../../docs/core_catalog/bindings/code.lm2#L2103)

  **Форма вызова [`sljit_jump_has_target`](../../docs/core_catalog/bindings/code.lm2#L2103):**

  ```lm2
  code\jit\sljit\sljit_jump_has_target(input_jump)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitSerialize.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-40)

  Источник: [sljitLir.h:2602](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_32cc30e5e6f91921).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_jump_has_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2602)

- [`code\jit\sljit_set_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1859)

  Для выполнения динамических модификаций кода требуются только адрес и исполняемое offset. См. function sljit_get_executable_offset.

  **Форма вызова [`sljit_set_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1859):**

  ```lm2
  code\jit\sljit\sljit_set_jump_addr(input_addr input_new_target input_executable_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3614) · [sljitNativeARM_32.c:4928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4928) · [sljitNativeARM_64.c:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3800) · [sljitNativeARM_T2_32.c:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4589) · [sljitNativeLOONGARCH_64.c:3970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3970) · [sljitNativeMIPS_32.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-184) · [sljitNativeMIPS_64.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-199) · [sljitNativePPC_32.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-473) · [sljitNativePPC_64.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-706) · [sljitNativeRISCV_32.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-135) · [sljitNativeRISCV_64.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-263) · [sljitNativeS390X.c:4717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4717) · [sljitNativeX86_common.c:5405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5405)

  Источник: [sljitLir.h:2490](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2490) · [sljitLir.h:2492](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_47e5e6375a190554).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_jump_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2492)

- [`code\jit\sljit_set_label`](../../docs/core_catalog/bindings/code.lm2#L1767)

  Установите пункт назначения перехода на эту метку.

  **Форма вызова [`sljit_set_label`](../../docs/core_catalog/bindings/code.lm2#L1767):**

  ```lm2
  code\jit\sljit\sljit_set_label(input_jump input_label)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-631)

  Источник: [sljitLir.h:1916](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1916) · [sljitLir.h:1917](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_4c91f95f854e2630).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1917)

- [`code\jit\sljit_emit_call`](../../docs/core_catalog/bindings/code.lm2#L1005)

  Вызов function, совместимой с compiler C (ABI). type должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP и/или SLJIT_CALL_RETURN arg_types , можно указать с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

  **Форма вызова [`sljit_emit_call`](../../docs/core_catalog/bindings/code.lm2#L1005):**

  ```lm2
  code\jit\sljit\sljit_emit_call(input_compiler input_type input_arg_types)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2904) · [sljitNativeARM_32.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3503) · [sljitNativeARM_64.c:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2553) · [sljitNativeARM_T2_32.c:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3055) · [sljitNativeLOONGARCH_64.c:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2891) · [sljitNativeMIPS_32.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-338) · [sljitNativeMIPS_64.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-288) · [sljitNativePPC_common.c:2697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2697) · [sljitNativeRISCV_common.c:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3545) · [sljitNativeS390X.c:3775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3775) · [sljitNativeX86_32.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1039) · [sljitNativeX86_64.c:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-897)

  Источник: [sljitLir.h:1858](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1858) · [sljitLir.h:1864](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_6b9ddf9c8f47f674).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_call](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1864)

- [`code\jit\sljit_emit_icall`](../../docs/core_catalog/bindings/code.lm2#L1247)

  Вызов function, совместимой с compiler C (ABI). Прямая форма: установите src в SLJIT_IMM() и srcw в адрес Косвенная форма: любой другой допустимый type режима адресации должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_CALL_RETURN arg_types может быть указан с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

  **Форма вызова [`sljit_emit_icall`](../../docs/core_catalog/bindings/code.lm2#L1247):**

  ```lm2
  code\jit\sljit\sljit_emit_icall(input_compiler input_type input_arg_types input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2953) · [sljitNativeARM_32.c:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3603) · [sljitNativeARM_64.c:2634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2634) · [sljitNativeARM_T2_32.c:3145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3145) · [sljitNativeLOONGARCH_64.c:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3037) · [sljitNativeMIPS_32.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-394) · [sljitNativeMIPS_64.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-330) · [sljitNativePPC_common.c:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2767) · [sljitNativeRISCV_common.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3725) · [sljitNativeS390X.c:3825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3825) · [sljitNativeX86_32.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1089) · [sljitNativeX86_64.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-917)

  Источник: [sljitLir.h:1929](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1929) · [sljitLir.h:1937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_49bae83f20a9a67e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_icall](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1937)

- [`code\jit\sljit_emit_ijump`](../../docs/core_catalog/bindings/code.lm2#L1492)

  Выполните непрямой прыжок или быстрый вызов. Прямая форма: установите для src значение SLJIT_IMM() и для srcw адрес. Косвенная форма: любой другой допустимый type режима адресации должен находиться между SLJIT_JUMP и SLJIT_FAST_CALL.

  **Форма вызова [`sljit_emit_ijump`](../../docs/core_catalog/bindings/code.lm2#L1492):**

  ```lm2
  code\jit\sljit\sljit_emit_ijump(input_compiler input_type input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2922) · [sljitNativeARM_32.c:3559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3559) · [sljitNativeARM_64.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2606) · [sljitNativeARM_T2_32.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3112) · [sljitNativeLOONGARCH_64.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3006) · [sljitNativeMIPS_common.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3750) · [sljitNativePPC_common.c:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2719) · [sljitNativeRISCV_common.c:3691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3691) · [sljitNativeS390X.c:3791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3791) · [sljitNativeX86_common.c:3689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3689)

  Источник: [sljitLir.h:1921](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1921) · [sljitLir.h:1927](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_749a507ea3af7d07).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_ijump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1927)

- [`code\jit\sljit_emit_jump`](../../docs/core_catalog/bindings/code.lm2#L908)

  Выдать команду перехода. Пункт назначения не задан, только type прыжка. type должен быть между SLJIT_JUMP и SLJIT_FAST_CALL. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP.

  **Форма вызова [`sljit_emit_jump`](../../docs/core_catalog/bindings/code.lm2#L908):**

  ```lm2
  code\jit\sljit\sljit_emit_jump(input_compiler input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2844) · [sljitNativeARM_32.c:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3284) · [sljitNativeARM_64.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2527) · [sljitNativeARM_T2_32.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2844) · [sljitNativeLOONGARCH_64.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2856) · [sljitNativeMIPS_common.c:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3495) · [sljitNativePPC_common.c:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2661) · [sljitNativeRISCV_common.c:3513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3513) · [sljitNativeS390X.c:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3751) · [sljitNativeX86_common.c:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3666)

  Источник: [sljitLir.h:1851](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1851) · [sljitLir.h:1856](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_13cfe4257a58a99d).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_jump](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1856)

- [`code\jit\sljit_emit_label`](../../docs/core_catalog/bindings/code.lm2#L1991)

  Создает метку, которая может быть целью инструкций перехода / mov_addr.

  **Форма вызова [`sljit_emit_label`](../../docs/core_catalog/bindings/code.lm2#L1991):**

  ```lm2
  code\jit\sljit\sljit_emit_label(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2723) · [sljitNativeARM_32.c:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3209) · [sljitNativeARM_64.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2457) · [sljitNativeARM_T2_32.c:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2774) · [sljitNativeLOONGARCH_64.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2735) · [sljitNativeMIPS_common.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3384) · [sljitNativePPC_common.c:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2506) · [sljitNativeRISCV_common.c:3372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3372) · [sljitNativeS390X.c:3681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3681) · [sljitNativeX86_common.c:3568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3568)

  Источник: [sljitLir.h:1667](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1667) · [sljitLir.h:1669](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_d88ccb833f6ff19b).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_label](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1669)

- [`code\jit\sljit_emit_return`](../../docs/core_catalog/bindings/code.lm2#L1475)

  **Форма вызова [`sljit_emit_return`](../../docs/core_catalog/bindings/code.lm2#L1475):**

  ```lm2
  code\jit\sljit\sljit_emit_return(input_compiler input_op input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3533)

  Источник: [sljitLir.h:967](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_27c67c56ff6514d4).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_return](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L967)

- [`code\jit\sljit_emit_return_to`](../../docs/core_catalog/bindings/code.lm2#L1735)

  Восстанавливает сохраненные регистры и освобождает область stack, затем выполнение продолжается с адреса, указанного исходным операндом. Эта операция аналогична sljit_emit_return, но игнорирует обратный адрес. Код, в котором продолжается выполнение, должен использовать тот же context, что и вызывающая function (см. sljit_set_context). Значение слова (pointer) можно передать в регистр SLJIT_RETURN_REG. Эту function можно использовать для перехода к обработчикам исключений.

  **Форма вызова [`sljit_emit_return_to`](../../docs/core_catalog/bindings/code.lm2#L1735):**

  ```lm2
  code\jit\sljit\sljit_emit_return_to(input_compiler input_src input_srcw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-914) · [sljitNativeARM_32.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1644) · [sljitNativeARM_64.c:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1580) · [sljitNativeARM_T2_32.c:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1846) · [sljitNativeLOONGARCH_64.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1105) · [sljitNativeMIPS_common.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1314) · [sljitNativePPC_common.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1107) · [sljitNativeRISCV_common.c:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1426) · [sljitNativeS390X.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1891) · [sljitNativeX86_32.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-647) · [sljitNativeX86_64.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-760)

  Источник: [sljitLir.h:970](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L970) · [sljitLir.h:978](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_37a2c9f6df6f1bf7).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_return_to](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L978)

- [`code\jit\sljit_emit_return_void`](../../docs/core_catalog/bindings/code.lm2#L1948)

  Вернитесь к вызывающей function. function sljit_emit_return_void не возвращает никакого значения. function sljit_emit_return возвращает одно значение, загруженное из исходного операнда. Операция загрузки может быть между SLJIT_MOV и SLJIT_MOV_P (см. sljit_emit_op1) и SLJIT_MOV_F32/SLJIT_MOV_F64 ( (см. sljit_emit_fop1) в зависимости от return value, указанного sljit_emit_enter/sljit_set_context..

  **Форма вызова [`sljit_emit_return_void`](../../docs/core_catalog/bindings/code.lm2#L1948):**

  ```lm2
  code\jit\sljit\sljit_emit_return_void(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-905) · [sljitNativeARM_32.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1636) · [sljitNativeARM_64.c:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1570) · [sljitNativeARM_T2_32.c:1838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1838) · [sljitNativeLOONGARCH_64.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1096) · [sljitNativeMIPS_common.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1301) · [sljitNativePPC_common.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1098) · [sljitNativeRISCV_common.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1417) · [sljitNativeS390X.c:1882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1882) · [sljitNativeX86_32.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-634) · [sljitNativeX86_64.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-749)

  Источник: [sljitLir.h:958](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L958) · [sljitLir.h:965](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_f57e898c45e43f9c).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_return_void](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L965)

<a id="purpose-registers"></a>
## Регистры, стек и константы

Контекст вызова задаёт доступные регистры и стек, а константы и адреса передают необходимые значения в код.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type`, `options` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `dst`, `dstw`, `reg`, `freg`, `value` | Назначение и регистры; `value` задаёт вещественную константу для `emit_fset32/64`. `dstw` дополняет адресацию назначения. |
| `const_`, `addr`, `new_constant`, `executable_offset`, `jump`, `target`, `init_value` | Описание или адрес константы/перехода и записываемое значение/цель. `executable_offset` связывает доступное для записи и исполняемое отображения. |
| `arg_types`, `scratches`, `saveds`, `local_size`, `offset` | Сигнатура функции, числа рабочих и сохраняемых регистров, размер локальной области в байтах; `offset` в `get_local_base` — смещение внутри этой области. |
| `stack`, `start_size`, `max_size`, `new_start`, `extra_allocation`, `allocator_data` | Стек SLJIT, начальный/предельный размеры и резерв в байтах, новая начальная граница при resize; `allocator_data` передаётся выделителю. |
| `func_ptr`, `context`, `func` | `set_function_context` заполняет `context` по адресу `addr` и функции `func`; `func_ptr`, если передан, получает адрес этого описания. |

- [`code\jit\sljit_allocate_stack`](../../docs/core_catalog/bindings/code.lm2#L1843)

  Выделяет новый stack. Возвращает NULL в случае неудачи. Примечание: см. sljit_create_compiler для объяснения allocator_data.

  **Форма вызова [`sljit_allocate_stack`](../../docs/core_catalog/bindings/code.lm2#L1843):**

  ```lm2
  code\jit\sljit\sljit_allocate_stack(input_start_size input_max_size input_allocator_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitUtils.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-190) · [sljitUtils.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-267)

  Источник: [sljitLir.h:2714](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2714) · [sljitLir.h:2716](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_c0d0ccc561e36951).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_allocate_stack](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2716)

- [`code\jit\sljit_free_stack`](../../docs/core_catalog/bindings/code.lm2#L1792)

  **Форма вызова [`sljit_free_stack`](../../docs/core_catalog/bindings/code.lm2#L1792):**

  ```lm2
  code\jit\sljit\sljit_free_stack(input_stack input_allocator_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitUtils.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-220) · [sljitUtils.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-245) · [sljitUtils.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-255)

  Источник: [sljitLir.h:2717](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_4f0fb179182bcbb8).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_free_stack](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2717)

- [`code\jit\sljit_get_const_addr`](../../docs/core_catalog/bindings/code.lm2#L2076)

  **Форма вызова [`sljit_get_const_addr`](../../docs/core_catalog/bindings/code.lm2#L2076):**

  ```lm2
  code\jit\sljit\sljit_get_const_addr(input_const_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2488)

  Источник: [sljitLir.h:2488](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_15d73ba7aaf58862).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_const_addr](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2488)

- [`code\jit\sljit_get_first_const`](../../docs/core_catalog/bindings/code.lm2#L2000)

  **Форма вызова [`sljit_get_first_const`](../../docs/core_catalog/bindings/code.lm2#L2000):**

  ```lm2
  code\jit\sljit\sljit_get_first_const(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2579)

  Источник: [sljitLir.h:2579](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_46300508dc8ab139).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_first_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2579)

- [`code\jit\sljit_get_local_base`](../../docs/core_catalog/bindings/code.lm2#L1754)

  Копирует базовый адрес SLJIT_SP + offset в dst. offset может представлять начальный адрес значения в локальных данных (stack). offset не ограничено пределами локальных данных и может иметь любое значение. Например, если в stack хранится array byte со offset 0x40, а R0 содержит offset элемента array плюс 0x120, этот элемент можно изменить двумя инструкциями SLJIT:

  **Форма вызова [`sljit_get_local_base`](../../docs/core_catalog/bindings/code.lm2#L1754):**

  ```lm2
  code\jit\sljit\sljit_get_local_base(input_compiler input_dst input_dstw input_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3893) · [sljitNativeARM_64.c:3669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3669) · [sljitNativeX86_common.c:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5225)

  Источник: [sljitLir.h:2427](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2427) · [sljitLir.h:2438](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_a59a49327611f990).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_local_base](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2438)

- [`code\jit\sljit_get_next_const`](../../docs/core_catalog/bindings/code.lm2#L2067)

  **Форма вызова [`sljit_get_next_const`](../../docs/core_catalog/bindings/code.lm2#L2067):**

  ```lm2
  code\jit\sljit\sljit_get_next_const(input_const_)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2583)

  Источник: [sljitLir.h:2583](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_15e35a565499d4c7).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_next_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2583)

- [`code\jit\sljit_get_register_index`](../../docs/core_catalog/bindings/code.lm2#L2225)

  Следующая function является вспомогательной для sljit_emit_op_custom. Он возвращает реальный index регистра машины ( >=0 ) всех регистров.

  **Форма вызова [`sljit_get_register_index`](../../docs/core_catalog/bindings/code.lm2#L2225):**

  ```lm2
  code\jit\sljit\sljit_get_register_index(input_type input_reg)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2327) · [sljitNativeARM_32.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2758) · [sljitNativeARM_64.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2018) · [sljitNativeARM_T2_32.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2324) · [sljitNativeLOONGARCH_64.c:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2299) · [sljitNativeMIPS_common.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2969) · [sljitNativePPC_common.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2256) · [sljitNativeRISCV_common.c:3028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3028) · [sljitNativeS390X.c:3286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3286) · [sljitNativeX86_common.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3196)

  Источник: [sljitLir.h:2512](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2512) · [sljitLir.h:2527](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_c1043f8d4f46cc27).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_register_index](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2527)

- [`code\jit\sljit_set_const`](../../docs/core_catalog/bindings/code.lm2#L1827)

  Для кода операции должно быть установлено то же значение, которое было передано в sljit_emit_const.

  **Форма вызова [`sljit_set_const`](../../docs/core_catalog/bindings/code.lm2#L1827):**

  ```lm2
  code\jit\sljit\sljit_set_const(input_addr input_op input_new_constant input_executable_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3639) · [sljitNativeARM_32.c:4933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4933) · [sljitNativeARM_64.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3820) · [sljitNativeARM_T2_32.c:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4601) · [sljitNativeLOONGARCH_64.c:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-4085) · [sljitNativeMIPS_common.c:4602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4602) · [sljitNativePPC_common.c:3474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3474) · [sljitNativeRISCV_common.c:4824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4824) · [sljitNativeS390X.c:4729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4729) · [sljitNativeX86_common.c:5418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5418)

  Источник: [sljitLir.h:2493](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2493) · [sljitLir.h:2494](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_2cd05aab0b797262).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2494)

- [`code\jit\sljit_set_context`](../../docs/core_catalog/bindings/code.lm2#L1183)

  compiler SLJIT имеет текущий context (который содержит размер локального стекового пространства, количество используемых регистров и т. д.), который инициализируется sljit_emit_enter. Некоторым function (например, sljit_emit_return) требуется этот context, чтобы иметь возможность генерировать соответствующий код. Однако некоторые фрагменты кода (скомпилированные отдельно) могут не иметь нормальной точки входа, поэтому их context неизвестен compiler.

  **Форма вызова [`sljit_set_context`](../../docs/core_catalog/bindings/code.lm2#L1183):**

  ```lm2
  code\jit\sljit\sljit_set_context(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-835) · [sljitNativeARM_32.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1464) · [sljitNativeARM_64.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1456) · [sljitNativeARM_T2_32.c:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1646) · [sljitNativeLOONGARCH_64.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1021) · [sljitNativeMIPS_common.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1189) · [sljitNativePPC_common.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1012) · [sljitNativeRISCV_common.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1310) · [sljitNativeS390X.c:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1794) · [sljitNativeX86_32.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-540) · [sljitNativeX86_64.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-641)

  Источник: [sljitLir.h:941](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L941) · [sljitLir.h:954](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_0e16c90d30ed64b3).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_context](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L954)

- [`code\jit\sljit_set_function_context`](../../docs/core_catalog/bindings/code.lm2#L794)

  Заполните argument context, используя адрес и function. Если func_ptr равен NULL, он не будет установлен в адрес context. Если addr равен NULL, адрес function также берется из pointer function.

  **Форма вызова [`sljit_set_function_context`](../../docs/core_catalog/bindings/code.lm2#L794):**

  ```lm2
  code\jit\sljit\sljit_set_function_context(input_func_ptr input_context input_addr input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitNativePPC_common.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-295)

  Источник: [sljitNativePPC_common.c:270](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitNativePPC_common.c#L270) · [sljitLir.h:2768](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2768)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_97843b57a7cf1127).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_function_context](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2771)

- [`code\jit\sljit_set_target`](../../docs/core_catalog/bindings/code.lm2#L1780)

  Установите адрес назначения перехода на эту метку.

  **Форма вызова [`sljit_set_target`](../../docs/core_catalog/bindings/code.lm2#L1780):**

  ```lm2
  code\jit\sljit\sljit_set_target(input_jump input_target)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-639)

  Источник: [sljitLir.h:1918](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1918) · [sljitLir.h:1919](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_d811d6781fc64e0e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_target](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1919)

- [`code\jit\sljit_stack_resize`](../../docs/core_catalog/bindings/code.lm2#L1810)

  Может использоваться для увеличения (расширения) или уменьшения (сжатия) области стековой memory. Новое начальное местоположение внутри области memory stack передается в argument new_start. Если операция прошла успешно, возвращаемое значение содержит начальное местоположение. Это значение также устанавливается в стартовом field object stack. В случае ошибки object stack не изменяется, и возвращается значение NULL. function всегда завершается с ошибкой, если new_start меньше min_start или больше конечных field object stack.

  **Форма вызова [`sljit_stack_resize`](../../docs/core_catalog/bindings/code.lm2#L1810):**

  ```lm2
  code\jit\sljit\sljit_stack_resize(input_stack input_new_start input_extra_allocation)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitUtils.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-227) · [sljitUtils.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-328)

  Источник: [sljitLir.h:2719](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2719) · [sljitLir.h:2743](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_118ab28167165076).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_stack_resize](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2743)

- [`code\jit\sljit_emit_const`](../../docs/core_catalog/bindings/code.lm2#L1717)

  Сохраните значение, которое можно изменить во время выполнения. Константой можно управлять с помощью sljit_get_const_addr и sljit_set_const.

  **Форма вызова [`sljit_emit_const`](../../docs/core_catalog/bindings/code.lm2#L1717):**

  ```lm2
  code\jit\sljit\sljit_emit_const(input_compiler input_op input_dst input_dstw input_init_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3531) · [sljitNativeARM_32.c:4846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4846) · [sljitNativeARM_64.c:3715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3715) · [sljitNativeARM_T2_32.c:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4520) · [sljitNativeLOONGARCH_64.c:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3998) · [sljitNativeMIPS_common.c:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4510) · [sljitNativePPC_common.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3382) · [sljitNativeRISCV_common.c:4729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4729) · [sljitNativeS390X.c:4667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4667) · [sljitNativeX86_common.c:5255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5255)

  Источник: [sljitLir.h:2440](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2440) · [sljitLir.h:2450](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_f8269fd3ab88345d).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_const](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2450)

- [`code\jit\sljit_emit_enter`](../../docs/core_catalog/bindings/code.lm2#L1169)

  local_size должен быть >= 0 и <= SLJIT_MAX_LOCAL_SIZE.

  **Форма вызова [`sljit_emit_enter`](../../docs/core_catalog/bindings/code.lm2#L1169):**

  ```lm2
  code\jit\sljit\sljit_emit_enter(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-736) · [sljitNativeARM_32.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1292) · [sljitNativeARM_64.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1274) · [sljitNativeARM_T2_32.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1429) · [sljitNativeLOONGARCH_64.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-931) · [sljitNativeMIPS_common.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-976) · [sljitNativePPC_common.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-891) · [sljitNativeRISCV_common.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1186) · [sljitNativeS390X.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1691) · [sljitNativeX86_32.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-313) · [sljitNativeX86_64.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-456)

  Источник: [sljitLir.h:934](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L934) · [sljitLir.h:937](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b9e11618c06dbbf5).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_enter](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L937)

- [`code\jit\sljit_emit_fset32`](../../docs/core_catalog/bindings/code.lm2#L974)

  Устанавливает в регистр с плавающей запятой немедленное значение.

  **Форма вызова [`sljit_emit_fset32`](../../docs/core_catalog/bindings/code.lm2#L974):**

  ```lm2
  code\jit\sljit\sljit_emit_fset32(input_compiler input_freg input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2667) · [sljitNativeARM_32.c:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3021) · [sljitNativeARM_64.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2289) · [sljitNativeARM_T2_32.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2586) · [sljitNativeLOONGARCH_64.c:2676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2676) · [sljitNativeMIPS_common.c:3360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3360) · [sljitNativePPC_common.c:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2482) · [sljitNativeRISCV_common.c:3348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3348) · [sljitNativeS390X.c:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3616) · [sljitNativeX86_32.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1507) · [sljitNativeX86_64.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1336)

  Источник: [sljitLir.h:1620](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1620) · [sljitLir.h:1622](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_a9ad0efac3ae5827).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fset32](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1622)

- [`code\jit\sljit_emit_fset64`](../../docs/core_catalog/bindings/code.lm2#L988)

  **Форма вызова [`sljit_emit_fset64`](../../docs/core_catalog/bindings/code.lm2#L988):**

  ```lm2
  code\jit\sljit\sljit_emit_fset64(input_compiler input_freg input_value)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2687) · [sljitNativeARM_32.c:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3053) · [sljitNativeARM_64.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2317) · [sljitNativeARM_T2_32.c:2618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2618) · [sljitNativeLOONGARCH_64.c:2696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2696) · [sljitNativeMIPS_32.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-88) · [sljitNativeMIPS_64.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-148) · [sljitNativePPC_32.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-407) · [sljitNativePPC_64.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-671) · [sljitNativeRISCV_32.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-56) · [sljitNativeRISCV_64.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-201) · [sljitNativeS390X.c:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3633) · [sljitNativeX86_32.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1542) · [sljitNativeX86_64.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1357)

  Источник: [sljitLir.h:1624](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_6da5fc994adf04f6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_emit_fset64](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L1624)

<a id="purpose-code"></a>
## Код, память и исполнение

После добавления инструкций получают исполняемый блок. Его память сохраняют на время вызовов и освобождают отдельно от компилятора.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler`, `allocator_data`, `user_data` | `compiler` хранит строящийся код; `allocator_data` передаётся его allocator, `user_data` — отдельные данные приложения. `free_compiler` освобождает `compiler`. |
| `size` | В alloc_memory это размер в байтах: до 64 на 32-битной системе и до 128 на 64-битной. Полученная память принадлежит `compiler`. |
| `buffer`, `size`, `options` | Serialize возвращает новый буфер и записывает размер в байтах через `size`; `options` — SLJIT_SERIALIZE_*. Deserialize читает этот `buffer` заданного размер в байтах и требует `options` = 0. |
| `code`, `exec_allocator_data` | `generate_code` возвращает исполняемый код; `options` выбирает SLJIT_GENERATE_CODE_*. `exec_allocator_data` относится к allocator исполняемой памяти и передаётся также в free_code. |
| `verbose` | Поток FILE для диагностического вывода; NULL отключает вывод. |

- [`code\jit\sljit_alloc_memory`](../../docs/core_catalog/bindings/code.lm2#L895)

  Выделите небольшой объем memory. Размер должен быть <= 64 byte для битовой архитектуры 32 и <= 128 byte для битовой архитектуры 64. Область memory принадлежит compiler и освобождается sljit_free_compiler. Возвращаемый pointer выравнивается по sizeof(sljit_sw). Отлично подходит для выделения небольших блоков во время компиляции и не нужно беспокоиться об их освобождении. Размера достаточно, чтобы вместить не более pointer 16. Если размер находится за пределами диапазона, function вернет значение NULL. Однако это return value не указывает на то, что memory больше нет (не устанавливает текущий error code compiler в состояние нехватки memory).

  **Форма вызова [`sljit_alloc_memory`](../../docs/core_catalog/bindings/code.lm2#L895):**

  ```lm2
  code\jit\sljit\sljit_alloc_memory(input_compiler input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-715)

  Источник: [sljitLir.h:690](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L690) · [sljitLir.h:699](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e89b0a52ecf8cbb8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_alloc_memory](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L699)

- [`code\jit\sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/code.lm2#L1976)

  Возвращает данные allocator, переданные в sljit_create_compiler.

  **Форма вызова [`sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/code.lm2#L1976):**

  ```lm2
  code\jit\sljit\sljit_compiler_get_allocator_data(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-702)

  Источник: [sljitLir.h:701](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L701) · [sljitLir.h:702](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_fe7cf6c412eca20e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_compiler_get_allocator_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L702)

- [`code\jit\sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/code.lm2#L1981)

  **Форма вызова [`sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/code.lm2#L1981):**

  ```lm2
  code\jit\sljit\sljit_compiler_get_user_data(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-705)

  Источник: [sljitLir.h:705](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b1e07e9c1248f388).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_compiler_get_user_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L705)

- [`code\jit\sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/code.lm2#L824)

  Устанавливает/получает пользовательские данные для compiler.

  **Форма вызова [`sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/code.lm2#L824):**

  ```lm2
  code\jit\sljit\sljit_compiler_set_user_data(input_compiler input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-704)

  Источник: [sljitLir.h:703](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L703) · [sljitLir.h:704](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_48c07dc146d75ffa).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_compiler_set_user_data](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L704)

- [`code\jit\sljit_compiler_verbose`](../../docs/core_catalog/bindings/code.lm2#L837)

  Передача NULL отключает подробную информацию.

  **Форма вызова [`sljit_compiler_verbose`](../../docs/core_catalog/bindings/code.lm2#L837):**

  ```lm2
  code\jit\sljit\sljit_compiler_verbose(input_compiler input_verbose)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-1168)

  Источник: [sljitLir.h:708](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L708) · [sljitLir.h:709](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_06b5b0ec035a99da).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_compiler_verbose](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L709)

- [`code\jit\sljit_create_compiler`](../../docs/core_catalog/bindings/code.lm2#L1922)

  Создает compiler SLJIT. allocator_data требуется некоторым специальным менеджерам memory. Этот pointer передается макросам SLJIT_MALLOC и SLJIT_FREE. Большинство allocator (в том числе и по умолчанию) игнорируют это значение, и рекомендуется передавать NULL в качестве фиктивного значения для allocator_data.

  **Форма вызова [`sljit_create_compiler`](../../docs/core_catalog/bindings/code.lm2#L1922):**

  ```lm2
  code\jit\sljit\sljit_create_compiler(input_allocator_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-486)

  Источник: [sljitLir.h:663](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L663) · [sljitLir.h:670](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_a4af95035a7ed909).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_create_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L670)

- [`code\jit\sljit_deserialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L812)

  Создайте новый instance compiler из buffer, созданного sljit_serialize_compiler(). Если операция прошла успешно, возвращается новый instance compiler. В противном случае возвращаемое значение — NULL.

  **Форма вызова [`sljit_deserialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L812):**

  ```lm2
  code\jit\sljit\sljit_deserialize_compiler(input_buffer input_size input_options input_allocator_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitSerialize.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-323)

  Источник: [sljitLir.h:2637](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2637) · [sljitLir.h:2661](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_872a5a2a475c00bb).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_deserialize_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2661)

- [`code\jit\sljit_free_code`](../../docs/core_catalog/bindings/code.lm2#L1934)

  Бесплатный исполняемый код.

  **Форма вызова [`sljit_free_code`](../../docs/core_catalog/bindings/code.lm2#L1934):**

  ```lm2
  code\jit\sljit\sljit_free_code(input_code input_exec_allocator_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-624)

  Источник: [sljitLir.h:733](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L733) · [sljitLir.h:735](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_9501204662de9933).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_free_code](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L735)

- [`code\jit\sljit_free_compiler`](../../docs/core_catalog/bindings/code.lm2#L1958)

  Освобождает все, кроме скомпилированного машинного кода.

  **Форма вызова [`sljit_free_compiler`](../../docs/core_catalog/bindings/code.lm2#L1958):**

  ```lm2
  code\jit\sljit\sljit_free_compiler(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-591)

  Источник: [sljitLir.h:672](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L672) · [sljitLir.h:673](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_7dfaf473734e3b73).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_free_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L673)

- [`code\jit\sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/code.lm2#L1899)

  Свободная неиспользуемая исполняемая memory. allocator сохраняет некоторую свободную memory, чтобы уменьшить количество выделений memory для исполняемых файлов OS. Это повышает производительность, поскольку такие вызовы являются дорогостоящими. Однако иногда желательно освободить все неиспользуемые области memory, например. до завершения работы приложения.

  **Форма вызова [`sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/code.lm2#L1899):**

  ```lm2
  code\jit\sljit\sljit_free_unused_memory_exec()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [sljitExecAllocatorCore.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitExecAllocatorCore.c&lang=ru#line-297) · [sljitWXExecAllocatorPosix.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorPosix.c&lang=ru#line-141) · [sljitWXExecAllocatorWindows.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorWindows.c&lang=ru#line-99)

  Источник: [sljitLir.h:2776](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2776) · [sljitLir.h:2781](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_56bef411404977c5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_free_unused_memory_exec](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2781)

- [`code\jit\sljit_generate_code`](../../docs/core_catalog/bindings/code.lm2#L924)

  Создайте исполняемый код из stream инструкций. Это последний шаг генерации кода, и после этого вызова больше никаких инструкций выдаваться не может.

  **Форма вызова [`sljit_generate_code`](../../docs/core_catalog/bindings/code.lm2#L924):**

  ```lm2
  code\jit\sljit\sljit_generate_code(input_compiler input_options input_exec_allocator_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-440) · [sljitNativeARM_32.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-865) · [sljitNativeARM_64.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-519) · [sljitNativeARM_T2_32.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-611) · [sljitNativeLOONGARCH_64.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-687) · [sljitNativeMIPS_common.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-733) · [sljitNativePPC_common.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-609) · [sljitNativeRISCV_common.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-911) · [sljitNativeS390X.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1406) · [sljitNativeX86_common.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-919)

  Источник: [sljitLir.h:724](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L724) · [sljitLir.h:731](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_19caaac27d8c7c51).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_generate_code](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L731)

- [`code\jit\sljit_get_compiler_error`](../../docs/core_catalog/bindings/code.lm2#L2033)

  Возвращает текущий error code. Если возникает ошибка, будущие вызовы, использующие тот же argument compiler, возвращаются раньше с тем же error code. Таким образом, нет необходимости проверять ошибку после каждого вызова, достаточно сделать это после компиляции кода. Удаление этих проверок повышает производительность процесса компиляции.

  **Форма вызова [`sljit_get_compiler_error`](../../docs/core_catalog/bindings/code.lm2#L2033):**

  ```lm2
  code\jit\sljit\sljit_get_compiler_error(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-680)

  Источник: [sljitLir.h:675](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L675) · [sljitLir.h:680](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b9a63a4225f0c477).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_compiler_error](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L680)

- [`code\jit\sljit_get_executable_offset`](../../docs/core_catalog/bindings/code.lm2#L2046)

  Когда используется защищенный allocator исполняемых файлов, код JIT сопоставляется дважды. Первое сопоставление имеет разрешения на чтение/запись, а второе сопоставление имеет разрешения на чтение/исполнение. Эта function возвращает относительное offset исполняемого сопоставления, используя записываемое сопоставление в качестве основы после успешной генерации машинного кода. Возвращаемое значение всегда равно 0 для обычного allocator исполняемых файлов, поскольку он использует только одно сопоставление с разрешениями на чтение/запись/исполнение. Для динамических модификаций кода требуется это значение.

  **Форма вызова [`sljit_get_executable_offset`](../../docs/core_catalog/bindings/code.lm2#L2046):**

  ```lm2
  code\jit\sljit\sljit_get_executable_offset(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-746)

  Источник: [sljitLir.h:737](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L737) · [sljitLir.h:746](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_37f7766a0f632dd7).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_executable_offset](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L746)

- [`code\jit\sljit_get_generated_code_size`](../../docs/core_catalog/bindings/code.lm2#L2057)

  С помощью этой function можно получить информацию о потреблении исполняемой memory сгенерированного кода. Возвращаемое значение можно использовать в статистических целях.

  **Форма вызова [`sljit_get_generated_code_size`](../../docs/core_catalog/bindings/code.lm2#L2057):**

  ```lm2
  code\jit\sljit\sljit_get_generated_code_size(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация в заголовке:** [sljitLir.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-752)

  Источник: [sljitLir.h:748](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L748) · [sljitLir.h:752](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_406080f344b99a1e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_generated_code_size](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L752)

- [`code\jit\sljit_serialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L941)

  Сериализуйте внутреннюю structure compiler в buffer. Если сериализация прошла успешно, возвращаемое значение представляет собой вновь выделенный buffer, который выделяется memory allocator, назначенным compiler. В противном случае возвращаемое значение — NULL. В отличие от sljit_generate_code(), сериализация не изменяет внутреннее состояние compiler, поэтому генерацию кода можно продолжить.

  **Форма вызова [`sljit_serialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L941):**

  ```lm2
  code\jit\sljit\sljit_serialize_compiler(input_compiler input_options input_size)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitSerialize.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-129)

  Источник: [sljitLir.h:2612](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2612) · [sljitLir.h:2634](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e2201e439a5d8198).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_serialize_compiler](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2634)

- [`code\jit\sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/code.lm2#L1966)

  Устанавливает error code compiler SLJIT_ERR_ALLOC_FAILED, за исключением случаев, когда ошибка была обнаружена ранее. После установки error code compiler ведет себя так, как если бы ошибка выделения произошла во время вызова function SLJIT. Это может значительно упростить проверку ошибок, поскольку достаточно проверить состояние compiler после компиляции кода.

  **Форма вызова [`sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/code.lm2#L1966):**

  ```lm2
  code\jit\sljit\sljit_set_compiler_memory_error(input_compiler)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-618)

  Источник: [sljitLir.h:682](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L682) · [sljitLir.h:688](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_7c032810fffdca05).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_compiler_memory_error](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L688)

<a id="example-capi_b9a63a4225f0c477"></a>
### Шаблон вызова: `code\jit\sljit_get_compiler_error`

Проверка нового компилятора до выдачи первой инструкции.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        @code\jit\sljit\struct_sljit_compiler: compiler
        return: code\jit\sljit\sljit_s32
        run:
            return: code\jit\sljit_get_compiler_error(compiler)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `compiler` | A successfully allocated sljit_compiler with no emitted operations and no manually injected error. |

Условия этого примера:

- Create the compiler using the supported target profile and keep it alive; free it after the query.
- Decode SLJIT_INLINE sljit_s32 as its admitted signed 32-bit ABI rather than treating the declaration decoration as a new scalar type.

Проверка ожидает нативный результат: `0`.

[Пример LMX](../../docs/core_catalog/bindings/base_sljit.help.lm2#L48) · [Проверка LMX](../../docs/core_catalog/bindings/base_sljit.help.lm2#L61)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-configuration"></a>
## Возможности и диагностика

Проверяйте состояние компилятора и поддержку нужных инструкций перед использованием выбранного варианта кода.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `feature_type` | `type` выбирает сравнение для cmp_info; `feature_type` — свойство CPU для has_cpu_feature. `get_platform_name` вызывается без аргументов и возвращает имя платформы. |
| `compiler`, `current_flags` | `set_current_flags` сообщает `compiler`, какие flags уже установлены перед следующим использованием. |
| `addr`, `size`, `executable_offset` | Адрес и размер в байтах выбирают буфер только для чтения; `executable_offset` связывает записываемое и исполняемое отображения. Пара start_writing → end_writing разрешает изменение одного буфера за раз. |

- [`code\jit\sljit_cmp_info`](../../docs/core_catalog/bindings/code.lm2#L2237)

  Если type находится между SLJIT_ORDERED_EQUAL и SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info , возвращается: ноль — если процессор поддерживает type сравнения с плавающей запятой один — если для сравнения требуется две машинные инструкции два — если для сравнения требуется более двух машинных инструкций

  **Форма вызова [`sljit_cmp_info`](../../docs/core_catalog/bindings/code.lm2#L2237):**

  ```lm2
  code\jit\sljit\sljit_cmp_info(input_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitLir.c:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3652) · [sljitNativeALPHA_64.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-608) · [sljitNativeARM_64.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-667) · [sljitNativeLOONGARCH_64.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-860) · [sljitNativeMIPS_common.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-921) · [sljitNativePPC_common.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-805) · [sljitNativeRISCV_common.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1113) · [sljitNativeS390X.c:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1681) · [sljitNativeX86_common.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1103)

  Источник: [sljitLir.h:818](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L818) · [sljitLir.h:828](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_242972bdfcc2c16c).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_cmp_info](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L828)

- [`code\jit\sljit_get_platform_name`](../../docs/core_catalog/bindings/code.lm2#L1909)

  Получите удобочитаемое имя платформы. Может быть полезно на таких платформах, как ARM, где function ARM и Thumb2 могут быть смешаны, и полезно знать type генератора кода.

  **Форма вызова [`sljit_get_platform_name`](../../docs/core_catalog/bindings/code.lm2#L1909):**

  ```lm2
  code\jit\sljit\sljit_get_platform_name()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-33) · [sljitNativeARM_32.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-33) · [sljitNativeARM_64.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-33) · [sljitNativeARM_T2_32.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-27) · [sljitNativeLOONGARCH_64.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-27) · [sljitNativeMIPS_common.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-38) · [sljitNativePPC_common.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-27) · [sljitNativeRISCV_common.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-157) · [sljitNativeS390X.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-36) · [sljitNativeX86_common.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-27)

  Источник: [sljitLir.h:2668](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2668) · [sljitLir.h:2671](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_33ffb3378d7e33f7).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_get_platform_name](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2671)

- [`code\jit\sljit_has_cpu_feature`](../../docs/core_catalog/bindings/code.lm2#L2212)

  **Форма вызова [`sljit_has_cpu_feature`](../../docs/core_catalog/bindings/code.lm2#L2212):**

  ```lm2
  code\jit\sljit\sljit_has_cpu_feature(input_feature_type)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C — варианты исходников:** [sljitNativeALPHA_64.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-574) · [sljitNativeARM_32.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1164) · [sljitNativeARM_64.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-638) · [sljitNativeARM_T2_32.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-733) · [sljitNativeLOONGARCH_64.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-826) · [sljitNativeMIPS_common.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-880) · [sljitNativePPC_common.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-772) · [sljitNativeRISCV_common.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1079) · [sljitNativeS390X.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1650) · [sljitNativeX86_common.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1032)

  Источник: [sljitLir.h:816](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_fa5718aae5b7d38b).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_has_cpu_feature](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L816)

- [`code\jit\sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/code.lm2#L1872)

  **Форма вызова [`sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/code.lm2#L1872):**

  ```lm2
  code\jit\sljit\sljit_read_only_buffer_end_writing(input_addr input_size input_executable_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3918)

  Источник: [sljitLir.h:2499](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_a79ca1cd787517cf).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_read_only_buffer_end_writing](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2499)

- [`code\jit\sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/code.lm2#L1887)

  Одновременно доступен для записи только один buffer, поэтому sljit_read_only_buffer_end_writing() необходимо вызвать перед повторным вызовом sljit_read_only_buffer_start_writing().

  **Форма вызова [`sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/code.lm2#L1887):**

  ```lm2
  code\jit\sljit\sljit_read_only_buffer_start_writing(input_addr input_size input_executable_offset)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:3909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3909)

  Источник: [sljitLir.h:2496](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2496) · [sljitLir.h:2498](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_ce2eda03dea317c4).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_read_only_buffer_start_writing](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2498)

- [`code\jit\sljit_set_current_flags`](../../docs/core_catalog/bindings/code.lm2#L867)

  Определите доступные на данный момент flag состояния CPU. Обычно он используется после операций sljit_emit_label или sljit_emit_op_custom, чтобы определить, какие flag состояния CPU доступны.

  **Форма вызова [`sljit_set_current_flags`](../../docs/core_catalog/bindings/code.lm2#L867):**

  ```lm2
  code\jit\sljit\sljit_set_current_flags(input_compiler input_current_flags)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sljitLir.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-650)

  Источник: [sljitLir.h:2558](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2558) · [sljitLir.h:2565](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_bfc39a8d1d233241).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Репозиторий: sljit: sljit_set_current_flags](https://github.com/zherczeg/sljit/blob/23d64b71b8f5fa51d774a01459770f7e1b68d371/sljit_src/sljitLir.h#L2565)

[Все группы операторов](../operators.ru.md)
