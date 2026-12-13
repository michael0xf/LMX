# Генерация машинного кода

Генерация машинного кода — библиотека SLJIT.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `code\jit`.

JIT строит машинный код во время работы программы. Создайте объект компилятора, задайте входы и рабочие регистры, добавьте инструкции и переходы, затем получите готовый код. Память компилятора и память готового кода освобождаются отдельно.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| SLJIT | [Справка](../../docs/core_catalog/bindings/base_sljit.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sljit.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/code.lm2#L717) | Переносимая низкоуровневая JIT-генерация через объект компилятора. |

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

- [`code\jit\sljit_emit_aligned_label`](../../docs/core_catalog/bindings/code.lm2#L1033)

  Создает метку, адрес которой соответствует степени значения 2. Когда для выравнивания метки необходимо добавить дополнительное пространство, оно заполняется инструкциями SLJIT_NOP. Эти метки обычно обозначают конец блока компиляции, а за ним следуют новая function или некоторые данные, доступные read-only (например, таблица переходов). В этих типичных случаях SLJIT_NOPs никогда не выполняется.

  **Форма вызова [`sljit_emit_aligned_label`](../../docs/core_catalog/bindings/code.lm2#L1033):**

  ```lm2
  code\jit\sljit\sljit_emit_aligned_label(input_compiler input_alignment input_buffers)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  При желании с помощью этой операции можно выделить buffer для хранения данных или кода, доступных read-only. buffer передаются в виде цепочного списка, и для каждого элемента списка выделяется отдельная область memory. Все buffer выравниваются по размеру инструкции SLJIT_NOP, а их начальный адрес возвращается в виде метки. Для получения реального адреса можно использовать function sljit_get_label_abs_addr или операцию SLJIT_MOV_ABS_ADDR.

  Метка первого buffer всегда совпадает с возвращаемой меткой. buffer изначально инициализируются инструкциями SLJIT_NOP. alignment buffer можно управлять по их начальному адресу и размерам. Если начальный адрес выровнен по N, а размер также делится на N, следующий buffer выравнивается по N. Т.е. если buffer выровнен по byte 16 и его размер делится на 4, следующий buffer выравнивается по byte 4.

  Примечание. Если buffer выровнен по N (>=2) byte, он также выровнен по N/2 по byte.

  align представляет alignment, и его значение может быть указано константами SLJIT_LABEL_*.

  buffers — это список buffer, доступных read-only, хранящихся в цепном списке.
  После вызова sljit_generate_code эти buffer можно изменить с помощью function sljit_read_only_buffer_start_writing() /
  sljit_read_only_buffer_end_writing() .

  Примечание: пул констант (если имеется) может храниться перед меткой.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2739)
  - [sljitNativeARM_32.c:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3225)
  - [sljitNativeARM_64.c:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2473)
  - [sljitNativeARM_T2_32.c:2790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2790)
  - [sljitNativeLOONGARCH_64.c:2751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2751)
  - [sljitNativeMIPS_common.c:3401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3401)
  - [sljitNativePPC_common.c:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2522)
  - [sljitNativeRISCV_common.c:3388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3388)
  - [sljitNativeS390X.c:3697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3697)
  - [sljitNativeX86_common.c:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3590)

  </details>

  Источник: [sljitLir.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1681) · [Адаптер LMX: code.lm2:1019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1019) · [sljitLir.h:1711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1711) · [Адаптер LMX: code.lm2:1019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1019)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_296c709d002e404d).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1711 (sljit: sljit_emit_aligned_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1711) · [Адаптер LMX: code.lm2:1019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1019)

- [`code\jit\sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/code.lm2#L2127)

  **Форма вызова [`sljit_jump_is_mov_addr`](../../docs/core_catalog/bindings/code.lm2#L2127):**

  ```lm2
  code\jit\sljit\sljit_jump_is_mov_addr(input_jump)
  ```

  <a id="worked-capi_2d956b71920baa4d"></a>
  **Пример на LMX · `sljit_jump_is_mov_addr`**

  Соберём входные данные для `sljit_jump_is_mov_addr` в одном описании метода.

  ```lm2
  ReadSljitJumpIsMovAddr:
      @code\jit\sljit\struct_sljit_jump: jump
      return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
      run:
          return: code\jit\sljit\sljit_jump_is_mov_addr(jump)
  ```

  При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [sljitSerialize.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-45)

  Источник: [sljitLir.h:2604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2604) · [Адаптер LMX: code.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_2d956b71920baa4d).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2604 (sljit: sljit_jump_is_mov_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2604) · [Адаптер LMX: code.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

### SIMD и атомарный доступ

SIMD обрабатывает несколько элементов регистра, а атомарные формы задают отдельные операции доступа к памяти.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `srcdst`, `srcdstw`, `src2`, `src2w`, `dst`, `dstw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `dst_reg`, `mem_reg`, `src_reg`, `temp_reg` | В атомарных операциях `mem_reg` содержит адрес памяти, `dst_reg` получает прочитанное значение; `src_reg` задаёт записываемое, `temp_reg` — временный регистр. |
| `vreg`, `dst_vreg`, `src1_vreg`, `lane_index`, `src_lane_index` | Векторные регистры источника/назначения и индексы их элементов. Флаги SIMD задают размер регистра и элемента; у `lane_mov` флаг STORE выбирает передачу из векторного регистра. |

- [`code\jit\sljit_emit_atomic_load`](../../docs/core_catalog/bindings/code.lm2#L1097)

  Пара операций sljit_emit_atomic_load и sljit_emit_atomic_store может выполнять atomic операцию чтения-изменения-записи. Сначала необходимо загрузить unsigned значение из memory с помощью sljit_emit_atomic_load. Затем обновленное значение должно быть записано обратно в ту же ячейку memory с помощью sljit_emit_atomic_store. thread может выполнять только одну atomic операцию за раз.

  **Форма вызова [`sljit_emit_atomic_load`](../../docs/core_catalog/bindings/code.lm2#L1097):**

  ```lm2
  code\jit\sljit\sljit_emit_atomic_load(input_compiler input_op input_dst_reg input_mem_reg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие условия должны быть удовлетворены, иначе операция не определена:
  - адрес, указанный в mem_reg, должен быть кратен размеру значения (поддерживаются только обновления с естественным выравниванием)
  - между операциями загрузки и сохранения не допускаются никакие операции с memory
  - операция с memory (op) и базовый адрес (хранящийся в mem_reg), передаваемые операциям загрузки/сохранения, должны быть одинаковыми (mem_reg может быть другим регистром, только его значение должно быть одинаковым)
  — магазин всегда должен следить за загрузкой одной и той же транзакции.

  op должен быть между SLJIT_MOV и SLJIT_MOV_P
  dst_reg  — это регистр, куда будут загружаться данные, в mem_reg — базовый адрес загрузки memory (это не может быть SLJIT_SP или виртуальный регистр на x86-32)

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3464)
  - [sljitNativeARM_32.c:4765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4765)
  - [sljitNativeARM_64.c:3518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3518)
  - [sljitNativeARM_T2_32.c:4442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4442)
  - [sljitNativeLOONGARCH_64.c:3811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3811)
  - [sljitNativeMIPS_common.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4436)
  - [sljitNativePPC_common.c:3310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3310)
  - [sljitNativeRISCV_common.c:4143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4143)
  - [sljitNativeS390X.c:4604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4604)
  - [sljitNativeX86_common.c:5067](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5067)

  </details>

  Источник: [sljitLir.h:2378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2378) · [Адаптер LMX: code.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1084) · [sljitLir.h:2401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2401) · [Адаптер LMX: code.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1084)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_6aa5a5f908f7baf1).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2401 (sljit: sljit_emit_atomic_load)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2401) · [Адаптер LMX: code.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1084)

- [`code\jit\sljit_emit_atomic_store`](../../docs/core_catalog/bindings/code.lm2#L1190)

  Операции sljit_emit_atomic_load и sljit_emit_atomic_store позволяют выполнять atomic операции чтения-изменения-записи. См. описание sljit_emit_atomic_load.

  **Форма вызова [`sljit_emit_atomic_store`](../../docs/core_catalog/bindings/code.lm2#L1190):**

  ```lm2
  code\jit\sljit\sljit_emit_atomic_store(input_compiler input_op input_src_reg input_mem_reg input_temp_reg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  op должен находиться между SLJIT_MOV и SLJIT_MOV_P
  src_reg  — это регистр, значение которого сохраняется в memory. mem_reg — базовый адрес хранилища memory (это не может быть SLJIT_SP или виртуальный регистр на x86 — 32)
  temp_reg  — это рабочий регистр, который должен быть инициализирован значением, загруженным в dst_reg во время соответствующей операции sljit_emit_atomic_load, или операция не определена.
  Регистр temp_reg сохраняет свое значение, если сохранение в memory прошло успешно. В противном случае его значение не определено.

  flag: ATOMIC_STORED, если установлен flag ATOMIC_STORED, это означает, что memory обновляется новым значением. В противном случае memory не изменяется.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3495)
  - [sljitNativeARM_32.c:4800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4800)
  - [sljitNativeARM_64.c:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3579)
  - [sljitNativeARM_T2_32.c:4477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4477)
  - [sljitNativeLOONGARCH_64.c:3876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3876)
  - [sljitNativeMIPS_common.c:4470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4470)
  - [sljitNativePPC_common.c:3344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3344)
  - [sljitNativeRISCV_common.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4177)
  - [sljitNativeS390X.c:4629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4629)
  - [sljitNativeX86_common.c:5084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5084)

  </details>

  Источник: [sljitLir.h:2405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2405) · [Адаптер LMX: code.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1177) · [sljitLir.h:2422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2422) · [Адаптер LMX: code.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_22365a0f0e1ca400).

  **По теме:** [DevDocs: Синхронизация и потоки C: по теме](https://devdocs.io/c/thread) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2422 (sljit: sljit_emit_atomic_store)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2422) · [Адаптер LMX: code.lm2:1177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1177)

- [`code\jit\sljit_emit_simd_extend`](../../docs/core_catalog/bindings/code.lm2#L1382)

  Расширяет элементы и сохраняет их в векторном регистре. Операция расширения увеличивает размер элементов (например, с bit 16 до bit 64). Для integer значений расширение может быть подписанным или unsigned.

  **Форма вызова [`sljit_emit_simd_extend`](../../docs/core_catalog/bindings/code.lm2#L1382):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_extend(input_compiler input_type input_vreg input_src input_srcw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

  type должен быть комбинацией опций SLJIT_SIMD_* и SLJIT_SIMD_EXTEND_*, за исключением SLJIT_SIMD_STORE. vreg — векторный регистр назначения операции src, который должен быть операндом memory или векторным регистром.
  В последнем случае исходные элементы сохраняются в нижней половине регистра.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [sljitLir.c:3843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3843)
  - [sljitNativeARM_32.c:4543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4543)
  - [sljitNativeARM_64.c:3321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3321)
  - [sljitNativeARM_T2_32.c:4220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4220)
  - [sljitNativeLOONGARCH_64.c:3645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3645)
  - [sljitNativeRISCV_common.c:4569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4569)
  - [sljitNativeS390X.c:4433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4433)
  - [sljitNativeX86_common.c:4785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4785)

  </details>

  Источник: [sljitLir.h:2295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2295) · [Адаптер LMX: code.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369) · [sljitLir.h:2313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2313) · [Адаптер LMX: code.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_24434f760eb220a0).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2313 (sljit: sljit_emit_simd_extend)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2313) · [Адаптер LMX: code.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369)

- [`code\jit\sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/code.lm2#L1274)

  Перемещает данные между дорожкой векторного регистра и регистром или memory. Если argument srcdst является регистром, он должен быть регистром с плавающей запятой, если указан SLJIT_SIMD_FLOAT, или регистром общего назначения в противном случае.

  **Форма вызова [`sljit_emit_simd_lane_mov`](../../docs/core_catalog/bindings/code.lm2#L1274):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_lane_mov(input_compiler input_type input_vreg input_lane_index input_srcdst input_srcdstw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

  type должен представлять собой комбинацию опций SLJIT_SIMD_*. Дополнительные опции:
  SLJIT_32 — когда SLJIT_SIMD_FLOAT не установлен SLJIT_SIMD_LANE_SIGNED — когда SLJIT_SIMD_STORE установлен и SLJIT_SIMD_FLOAT не установлен SLJIT_SIMD_LANE_ZERO — когда указан SLJIT_SIMD_LOAD vreg — векторный регистр источника или назначения операции lane_index — index полосы. srcdst — операнд назначения для загрузки и операнд источника для магазинов.

  Примечание:
  Размер элемента должен быть меньше размера регистра.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [sljitLir.c:3812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3812)
  - [sljitNativeARM_32.c:4377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4377)
  - [sljitNativeARM_64.c:3199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3199)
  - [sljitNativeARM_T2_32.c:4054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4054)
  - [sljitNativeLOONGARCH_64.c:3471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3471)
  - [sljitNativeRISCV_common.c:4436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4436)
  - [sljitNativeS390X.c:4270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4270)
  - [sljitNativeX86_common.c:4212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4212)

  </details>

  Источник: [sljitLir.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2234) · [Адаптер LMX: code.lm2:1260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1260) · [sljitLir.h:2261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2261) · [Адаптер LMX: code.lm2:1260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_f4e79027b1601892).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2261 (sljit: sljit_emit_simd_lane_mov)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2261) · [Адаптер LMX: code.lm2:1260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1260)

- [`code\jit\sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/code.lm2#L1205)

  Реплицирует скалярное значение из дорожки во все дорожки векторного регистра.

  **Форма вызова [`sljit_emit_simd_lane_replicate`](../../docs/core_catalog/bindings/code.lm2#L1205):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_lane_replicate(input_compiler input_type input_vreg input_src input_src_lane_index)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

  type должен представлять собой комбинацию опций SLJIT_SIMD_*, кроме SLJIT_SIMD_STORE.
  vreg — векторный регистр назначения операции. src — векторный регистр, дорожка которого реплицируется. src_lane_index — index дорожки регистра src.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [sljitLir.c:3828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3828)
  - [sljitNativeARM_32.c:4494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4494)
  - [sljitNativeARM_64.c:3289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3289)
  - [sljitNativeARM_T2_32.c:4171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4171)
  - [sljitNativeLOONGARCH_64.c:3612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3612)
  - [sljitNativeRISCV_common.c:4542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4542)
  - [sljitNativeS390X.c:4410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4410)
  - [sljitNativeX86_common.c:4547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4547)

  </details>

  Источник: [sljitLir.h:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2265) · [Адаптер LMX: code.lm2:1194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1194) · [sljitLir.h:2280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2280) · [Адаптер LMX: code.lm2:1194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1194)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_35d416cd69e0bd0f).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2280 (sljit: sljit_emit_simd_lane_replicate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2280) · [Адаптер LMX: code.lm2:1194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1194)

- [`code\jit\sljit_emit_simd_mov`](../../docs/core_catalog/bindings/code.lm2#L1408)

  Перемещает данные между векторным регистром и memory.

  **Форма вызова [`sljit_emit_simd_mov`](../../docs/core_catalog/bindings/code.lm2#L1408):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_mov(input_compiler input_type input_vreg input_srcdst input_srcdstw)
  ```

  <a id="worked-capi_fe406532e63186fd"></a>
  **Пример на LMX · `sljit_emit_simd_mov`**

  Соберём входные данные для `sljit_emit_simd_mov` в одном описании метода.

  ```lm2
  ReadSljitEmitSimdMov:
      @code\jit\sljit\struct_sljit_compiler: compiler
      code\jit\sljit\sljit_s32: givenType
      code\jit\sljit\sljit_s32: vreg
      code\jit\sljit\sljit_s32: srcdst
      code\jit\sljit\sljit_sw: srcdstw
      return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
      run:
          return: code\jit\sljit\sljit_emit_simd_mov(compiler givenType vreg srcdst srcdstw)
  ```

  При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

  type должен быть комбинацией опций SLJIT_SIMD_* и SLJIT_SIMD_MEM_*. vreg — векторный регистр источника или назначения операции. srcdst должен быть операндом memory или векторным регистром.

  Примечание:
  alignment и размер элемента должны быть меньше или равны размеру векторного регистра.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [sljitLir.c:3782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3782)
  - [sljitNativeARM_32.c:4124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4124)
  - [sljitNativeARM_64.c:2987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2987)
  - [sljitNativeARM_T2_32.c:3801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3801)
  - [sljitNativeLOONGARCH_64.c:3365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3365)
  - [sljitNativeRISCV_common.c:4309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4309)
  - [sljitNativeS390X.c:4144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4144)
  - [sljitNativeX86_common.c:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3902)

  </details>

  Источник: [sljitLir.h:2183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2183) · [Адаптер LMX: code.lm2:1396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1396) · [sljitLir.h:2201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2201) · [Адаптер LMX: code.lm2:1396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_fe406532e63186fd).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2201 (sljit: sljit_emit_simd_mov)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2201) · [Адаптер LMX: code.lm2:1396](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1396)

- [`code\jit\sljit_emit_simd_op2`](../../docs/core_catalog/bindings/code.lm2#L1256)

  Выполняйте операции SIMD с использованием векторных регистров.

  **Форма вызова [`sljit_emit_simd_op2`](../../docs/core_catalog/bindings/code.lm2#L1256):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_op2(input_compiler input_type input_dst_vreg input_src1_vreg input_src2 input_src2w)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

  type должен быть комбинацией опций SLJIT_SIMD_*, SLJIT_SIMD_MEM_*
   и SLJIT_SIMD_OP2_*, за исключением SLJIT_SIMD_LOAD и SLJIT_SIMD_STORE
  dst_vreg  — регистр назначения операции. src1_vreg — первый исходный регистр операции. src2 — второй исходный операнд операции.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [sljitLir.c:3873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3873)
  - [sljitNativeARM_32.c:4685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4685)
  - [sljitNativeARM_64.c:3463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3463)
  - [sljitNativeARM_T2_32.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4362)
  - [sljitNativeLOONGARCH_64.c:3759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3759)
  - [sljitNativeRISCV_common.c:4666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4666)
  - [sljitNativeS390X.c:4547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4547)
  - [sljitNativeX86_common.c:4974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4974)

  </details>

  Источник: [sljitLir.h:2346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2346) · [Адаптер LMX: code.lm2:1243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1243) · [sljitLir.h:2361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2361) · [Адаптер LMX: code.lm2:1243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1243)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_44249766b2c6bf1a).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2361 (sljit: sljit_emit_simd_op2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2361) · [Адаптер LMX: code.lm2:1243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1243)

- [`code\jit\sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/code.lm2#L1392)

  Реплицирует скалярное значение на все дорожки векторного регистра.

  **Форма вызова [`sljit_emit_simd_replicate`](../../docs/core_catalog/bindings/code.lm2#L1392):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_replicate(input_compiler input_type input_vreg input_src input_srcw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если операция не поддерживается, возвращается SLJIT_ERR_UNSUPPORTED. При передаче SLJIT_SIMD_TEST машинные инструкции не генерируются.

  type должен быть комбинацией параметров SLJIT_SIMD_*, кроме SLJIT_SIMD_STORE.
  vreg — целевой векторный регистр операции.
  src — значение для многократного повторения.

  Примечание:
  Сочетание src == SLJIT_IMM и srcw == 0 можно использовать для обнуления регистра даже при установленном SLJIT_SIMD_FLOAT.

  flag: - (не изменяются).

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [sljitLir.c:3797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3797)
  - [sljitNativeARM_32.c:4277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4277)
  - [sljitNativeARM_64.c:3135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3135)
  - [sljitNativeARM_T2_32.c:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3954)
  - [sljitNativeLOONGARCH_64.c:3413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3413)
  - [sljitNativeRISCV_common.c:4378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4378)
  - [sljitNativeS390X.c:4188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4188)
  - [sljitNativeX86_common.c:3961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3961)

  </details>

  Источник: [sljitLir.h:2205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2205) · [Адаптер LMX: code.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369) · [sljitLir.h:2223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2223) · [Адаптер LMX: code.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_62fad6277fa678c6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2223 (sljit: sljit_emit_simd_replicate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2223) · [Адаптер LMX: code.lm2:1369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1369)

- [`code\jit\sljit_emit_simd_sign`](../../docs/core_catalog/bindings/code.lm2#L1365)

  Извлеките старший bit (обычно знаковый bit) из каждого элемента вектора.

  **Форма вызова [`sljit_emit_simd_sign`](../../docs/core_catalog/bindings/code.lm2#L1365):**

  ```lm2
  code\jit\sljit\sljit_emit_simd_sign(input_compiler input_type input_vreg input_dst input_dstw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если операция не поддерживается, она возвращается с SLJIT_ERR_UNSUPPORTED. Если передан SLJIT_SIMD_TEST, он не выдает никаких инструкций.

  type должен представлять собой комбинацию опций SLJIT_SIMD_* и SLJIT_32, за исключением SLJIT_SIMD_LOAD. vreg — это исходный векторный регистр операции. dst — операнд назначения.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (8)</summary>

  - [sljitLir.c:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3858)
  - [sljitNativeARM_32.c:4608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4608)
  - [sljitNativeARM_64.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3386)
  - [sljitNativeARM_T2_32.c:4285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4285)
  - [sljitNativeLOONGARCH_64.c:3712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3712)
  - [sljitNativeRISCV_common.c:4635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4635)
  - [sljitNativeS390X.c:4493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4493)
  - [sljitNativeX86_common.c:4860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-4860)

  </details>

  Источник: [sljitLir.h:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2317) · [Адаптер LMX: code.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1353) · [sljitLir.h:2331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2331) · [Адаптер LMX: code.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_df1a6fd74c14c05f).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2331 (sljit: sljit_emit_simd_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2331) · [Адаптер LMX: code.lm2:1353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1353)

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

- [`code\jit\sljit_emit_cmp`](../../docs/core_catalog/bindings/code.lm2#L1616)

  Операция integer сравнения. В большинстве архитектур это реализовано как операция сравнения (sljit_emit_op2u с SLJIT_SUB), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например, ARM64 или RISCV) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_EQUAL и SLJIT_SIG_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

  **Форма вызова [`sljit_emit_cmp`](../../docs/core_catalog/bindings/code.lm2#L1616):**

  ```lm2
  code\jit\sljit\sljit_emit_cmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  flag: может уничтожать flag.

  </details>

  **Реализация C — варианты исходников:** [sljitLir.c:3572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3572) · [sljitNativeLOONGARCH_64.c:2907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2907) · [sljitNativeMIPS_common.c:3611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3611) · [sljitNativeRISCV_common.c:3561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3561)

  Источник: [sljitLir.h:1866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1866) · [Адаптер LMX: code.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598) · [sljitLir.h:1875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1875) · [Адаптер LMX: code.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_bf11b4c3cd5e9b56).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1875 (sljit: sljit_emit_cmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1875) · [Адаптер LMX: code.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598)

- [`code\jit\sljit_emit_mem`](../../docs/core_catalog/bindings/code.lm2#L1337)

  sljit_emit_mem выдает инструкции для различных операций с memory:

  **Форма вызова [`sljit_emit_mem`](../../docs/core_catalog/bindings/code.lm2#L1337):**

  ```lm2
  code\jit\sljit\sljit_emit_mem(input_compiler input_type input_reg input_mem input_memw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда SLJIT_MEM_UNALIGNED / SLJIT_MEM_ALIGNED_16 /
  SLJIT_MEM_ALIGNED_32  установлен в argument type:
  Выдавать инструкции для загрузки или сохранения невыровненной memory. Если SLJIT_UNALIGNED не определен, единственным способом доступа к данным невыровненной memory является использование sljit_emit_mem. В противном случае все операции (например.
  sljit_emit_op1/2,  или sljit_emit_fop1/2)  поддерживает несогласованный доступ.
  В общем, производительность невыровненного доступа к memory часто ниже, чем выровненного, и его следует избегать.

  Когда в argument reg передается пара регистров:
  Выдавайте инструкции для перемещения данных между парой регистров и memory. Пара регистров может быть указана макросом SLJIT_REG_PAIR. Первый регистр загружается или сохраняется в месте, указанном argument mem/memw, а конечный адрес этой операции является начальным адресом передачи данных между вторым регистром и memory. argument type должен быть SLJIT_MOV. Для этой операции разрешены параметры SLJIT_MEM_UNALIGNED / SLJIT_MEM_ALIGNED_*
  .

  type должен находиться между SLJIT_MOV и SLJIT_MOV_P и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. reg — это регистр или пара регистров, которые являются источником или местом назначения операции. mem должен быть операндом memory.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (11)</summary>

  - [sljitNativeALPHA_64.c:3307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3307)
  - [sljitNativeARM_32.c:3909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3909)
  - [sljitNativeARM_64.c:2784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2784)
  - [sljitNativeARM_T2_32.c:3424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3424)
  - [sljitNativeLOONGARCH_64.c:3281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3281)
  - [sljitNativeMIPS_common.c:4177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4177)
  - [sljitNativePPC_common.c:3110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3110)
  - [sljitNativeRISCV_common.c:4087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4087)
  - [sljitNativeS390X.c:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4085)
  - [sljitNativeX86_32.c:1333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1333)
  - [sljitNativeX86_64.c:1082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1082)

  </details>

  Источник: [sljitLir.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2051) · [Адаптер LMX: code.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325) · [sljitLir.h:2079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2079) · [Адаптер LMX: code.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_ddc85f4a8ee2b31e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2079 (sljit: sljit_emit_mem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2079) · [Адаптер LMX: code.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325)

- [`code\jit\sljit_emit_mem_update`](../../docs/core_catalog/bindings/code.lm2#L1349)

  Выполните одну загрузку или сохранение memory с помощью инструкции обновления. Если запрошенная форма инструкции не поддерживается CPU, она возвращает SLJIT_ERR_UNSUPPORTED вместо эмуляции инструкции. Это позволяет специализировать жесткие циклы на основе поддерживаемых форм инструкций (см. flag SLJIT_MEM_SUPP). Формы абсолютного адреса (SLJIT_MEM0) никогда не поддерживаются, а базовый (первый) регистр, указанный argument mem, не должен быть SLJIT_SP, а также должен отличаться от регистра, указанного argument reg.

  **Форма вызова [`sljit_emit_mem_update`](../../docs/core_catalog/bindings/code.lm2#L1349):**

  ```lm2
  code\jit\sljit\sljit_emit_mem_update(input_compiler input_type input_reg input_mem input_memw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type должен находиться между SLJIT_MOV и SLJIT_MOV_P и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. reg — это регистр источника или назначения операции. mem должен быть операндом memory.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [sljitLir.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3725)
  - [sljitNativeARM_32.c:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3940)
  - [sljitNativeARM_64.c:2855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2855)
  - [sljitNativeARM_T2_32.c:3599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3599)
  - [sljitNativePPC_common.c:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3175)

  </details>

  Источник: [sljitLir.h:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2083) · [Адаптер LMX: code.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325) · [sljitLir.h:2100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2100) · [Адаптер LMX: code.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e53b20a91e5cd4b5).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2100 (sljit: sljit_emit_mem_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2100) · [Адаптер LMX: code.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1325)

- [`code\jit\sljit_emit_op0`](../../docs/core_catalog/bindings/code.lm2#L953)

  flag: - (может уничтожить flag) Пропускать stack frame перед возвратом, если включена технология Intel Control-flow Enforcement (CET). Для других архитектур инструкции не выдаются.

  **Форма вызова [`sljit_emit_op0`](../../docs/core_catalog/bindings/code.lm2#L953):**

  ```lm2
  code\jit\sljit\sljit_emit_op0(input_compiler input_op)
  ```

  <a id="worked-capi_3d0c4359f8810532"></a>
  **Пример на LMX · `sljit_emit_op0`**

  Соберём входные данные для `sljit_emit_op0` в одном описании метода.

  ```lm2
  ReadSljitEmitOp0:
      @code\jit\sljit\struct_sljit_compiler: compiler
      code\jit\sljit\sljit_s32: op
      return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
      run:
          return: code\jit\sljit\sljit_emit_op0(compiler op)
  ```

  При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:1912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-1912)
  - [sljitNativeARM_32.c:2376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2376)
  - [sljitNativeARM_64.c:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1607)
  - [sljitNativeARM_T2_32.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1894)
  - [sljitNativeLOONGARCH_64.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1910)
  - [sljitNativeMIPS_common.c:2447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2447)
  - [sljitNativePPC_common.c:1413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1413)
  - [sljitNativeRISCV_common.c:2596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2596)
  - [sljitNativeS390X.c:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1918)
  - [sljitNativeX86_common.c:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1420)

  </details>

  Источник: [sljitLir.h:1224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1224) · [Адаптер LMX: code.lm2:944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-944) · [sljitLir.h:1230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1230) · [Адаптер LMX: code.lm2:944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_3d0c4359f8810532).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1230 (sljit: sljit_emit_op0)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1230) · [Адаптер LMX: code.lm2:944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-944)

- [`code\jit\sljit_emit_op1`](../../docs/core_catalog/bindings/code.lm2#L1575)

  Следующие унарные операции поддерживаются с помощью sljit_emit_op2: - двоичное not: SLJIT_XOR с немедленным -1 в качестве src1 или src2 - отрицание: SLJIT_SUB с немедленным 0 в качестве src1

  **Форма вызова [`sljit_emit_op1`](../../docs/core_catalog/bindings/code.lm2#L1575):**

  ```lm2
  code\jit\sljit\sljit_emit_op1(input_compiler input_op input_dst input_dstw input_src input_srcw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Следующие унарные операции поддерживаются с помощью sljit_emit_op2: - двоичное not: SLJIT_XOR с немедленным -1 в качестве src1 или src2 - отрицание: SLJIT_SUB с немедленным 0 в качестве src1

  Примечание: эти операции оптимизируются compiler, если цель CPU имеет для них специальные формы инструкций.

  LEVAL будет определен позже с другими parameter по мере необходимости.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:1953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-1953)
  - [sljitNativeARM_32.c:2458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2458)
  - [sljitNativeARM_64.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1644)
  - [sljitNativeARM_T2_32.c:1990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1990)
  - [sljitNativeLOONGARCH_64.c:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1951)
  - [sljitNativeMIPS_common.c:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2595)
  - [sljitNativePPC_common.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1622)
  - [sljitNativeRISCV_common.c:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2646)
  - [sljitNativeS390X.c:2121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2121)
  - [sljitNativeX86_common.c:1899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1899)

  </details>

  Источник: [sljitNativeS390X.c:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2118) · [sljitLir.h:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1313) · [Адаптер LMX: code.lm2:1547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e9f435b919df9c97).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1319 (sljit: sljit_emit_op1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1319) · [Адаптер LMX: code.lm2:1547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547)

- [`code\jit\sljit_emit_op2`](../../docs/core_catalog/bindings/code.lm2#L1693)

  flag: - (может уничтожить flag) Пусть bit_length будет длиной операции поворота: 32 или 64. Второй операнд всегда маскируется (bit_length - 1).

  **Форма вызова [`sljit_emit_op2`](../../docs/core_catalog/bindings/code.lm2#L1693):**

  ```lm2
  code\jit\sljit\sljit_emit_op2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2009)
  - [sljitNativeARM_32.c:2502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2502)
  - [sljitNativeARM_64.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1751)
  - [sljitNativeARM_T2_32.c:2075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2075)
  - [sljitNativeLOONGARCH_64.c:2008](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2008)
  - [sljitNativeMIPS_common.c:2660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2660)
  - [sljitNativePPC_common.c:1765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1765)
  - [sljitNativeRISCV_common.c:2712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2712)
  - [sljitNativeS390X.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2929)
  - [sljitNativeX86_common.c:2691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2691)

  </details>

  Источник: [sljitLir.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1394) · [Адаптер LMX: code.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660) · [sljitLir.h:1400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1400) · [Адаптер LMX: code.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_cee8276803d6605e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1400 (sljit: sljit_emit_op2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1400) · [Адаптер LMX: code.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660)

- [`code\jit\sljit_emit_op2_shift`](../../docs/core_catalog/bindings/code.lm2#L1655)

  Выполняет операцию сложения, при которой второй argument сдвигается на значение.

  **Форма вызова [`sljit_emit_op2_shift`](../../docs/core_catalog/bindings/code.lm2#L1655):**

  ```lm2
  code\jit\sljit\sljit_emit_op2_shift(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w input_shift_arg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  op должен быть SLJIT_ADD | SLJIT_SHL_IMM, , где непосредственное значение хранится в shift_arg.

  flag: - (может уничтожить flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2195)
  - [sljitNativeARM_32.c:2636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2636)
  - [sljitNativeARM_64.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1900)
  - [sljitNativeARM_T2_32.c:2203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2203)
  - [sljitNativeLOONGARCH_64.c:2177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2177)
  - [sljitNativeMIPS_common.c:2848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2848)
  - [sljitNativePPC_common.c:2128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2128)
  - [sljitNativeRISCV_common.c:2899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2899)
  - [sljitNativeS390X.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3148)
  - [sljitNativeX86_common.c:3031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3031)

  </details>

  Источник: [sljitLir.h:1477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1477) · [Адаптер LMX: code.lm2:1635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1635) · [sljitLir.h:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1482) · [Адаптер LMX: code.lm2:1635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1635)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_cd75c21c3dc411b2).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1482 (sljit: sljit_emit_op2_shift)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1482) · [Адаптер LMX: code.lm2:1635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1635)

- [`code\jit\sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/code.lm2#L1719)

  Выполните integer арифметическую операцию, затем ее результат сравнивается с нулем. В большинстве архитектур он реализуется как sljit_emit_op2, за которым следует sljit_emit_jump. Однако некоторые архитектуры (например: RISCV) могут дополнительно оптимизировать сгенерированный код. Рекомендуется использовать эту форму операции, когда это необходимо (например, для циклов со счетчиками).

  **Форма вызова [`sljit_emit_op2cmpz`](../../docs/core_catalog/bindings/code.lm2#L1719):**

  ```lm2
  code\jit\sljit\sljit_emit_op2cmpz(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  op должна быть операцией sljit_emit_op2, где может быть установлен нулевой flag, op можно комбинировать с установками flag состояния SLJIT_SET_*, за исключением bit опции SLJIT_SET_Z, SLJIT_REWRITABLE_JUMP  или SLJIT_JUMP_IF_*.

  Примечание. SLJIT_JUMP_IF_NON_ZERO является операцией по умолчанию, если не указан ни SLJIT_JUMP_IF_ZERO, ни SLJIT_JUMP_IF_NON_ZERO.
  flag: устанавливает flag переменной в зависимости от argument операции, нулевой flag не определен.

  </details>

  **Реализация C — варианты исходников:** [sljitLir.c:3683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3683) · [sljitLir.c:3700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3700)

  Источник: [sljitLir.h:1897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1897) · [Адаптер LMX: code.lm2:1697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1697) · [sljitLir.h:1911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1911) · [Адаптер LMX: code.lm2:1697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1697)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_6544ad6fbf9e7e21).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1911 (sljit: sljit_emit_op2cmpz)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1911) · [Адаптер LMX: code.lm2:1697](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1697)

- [`code\jit\sljit_emit_op2r`](../../docs/core_catalog/bindings/code.lm2#L1152)

  Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

  **Форма вызова [`sljit_emit_op2r`](../../docs/core_catalog/bindings/code.lm2#L1152):**

  ```lm2
  code\jit\sljit\sljit_emit_op2r(input_compiler input_op input_dst_reg input_src1 input_src1w input_src2 input_src2w)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2082)
  - [sljitNativeARM_32.c:2569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2569)
  - [sljitNativeARM_64.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1814)
  - [sljitNativeARM_T2_32.c:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2129)
  - [sljitNativeLOONGARCH_64.c:2083](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2083)
  - [sljitNativeMIPS_common.c:2750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2750)
  - [sljitNativePPC_common.c:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2022)
  - [sljitNativeRISCV_common.c:2792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2792)
  - [sljitNativeS390X.c:3012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3012)
  - [sljitNativeX86_common.c:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2808)

  </details>

  Источник: [sljitLir.h:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1419) · [Адаптер LMX: code.lm2:1136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1136) · [sljitLir.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1420) · [Адаптер LMX: code.lm2:1136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e65778ab4885b559).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1420 (sljit: sljit_emit_op2r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1420) · [Адаптер LMX: code.lm2:1136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1136)

- [`code\jit\sljit_emit_op2u`](../../docs/core_catalog/bindings/code.lm2#L1594)

  function sljit_emit_op2u аналогична sljit_emit_op2, за исключением того, что результат отбрасывается.

  **Форма вызова [`sljit_emit_op2u`](../../docs/core_catalog/bindings/code.lm2#L1594):**

  ```lm2
  code\jit\sljit\sljit_emit_op2u(input_compiler input_op input_src1 input_src1w input_src2 input_src2w)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2071)
  - [sljitNativeARM_32.c:2558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2558)
  - [sljitNativeARM_64.c:1803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1803)
  - [sljitNativeARM_T2_32.c:2118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2118)
  - [sljitNativeLOONGARCH_64.c:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2072)
  - [sljitNativeMIPS_common.c:2733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2733)
  - [sljitNativePPC_common.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2007)
  - [sljitNativeRISCV_common.c:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2781)
  - [sljitNativeS390X.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-2999)
  - [sljitNativeX86_common.c:2779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2779)

  </details>

  Источник: [sljitLir.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1405) · [Адаптер LMX: code.lm2:1579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1579) · [sljitLir.h:1408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1408) · [Адаптер LMX: code.lm2:1579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_7c9af844d1b221d1).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1408 (sljit: sljit_emit_op2u)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1408) · [Адаптер LMX: code.lm2:1579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1579)

- [`code\jit\sljit_emit_op_addr`](../../docs/core_catalog/bindings/code.lm2#L1481)

  Сохраните значение метки (см.: sljit_set_label / sljit_set_target) Flags: - (не изменяет flag)

  **Форма вызова [`sljit_emit_op_addr`](../../docs/core_catalog/bindings/code.lm2#L1481):**

  ```lm2
  code\jit\sljit\sljit_emit_op_addr(input_compiler input_op input_dst input_dstw)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:3577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3577)
  - [sljitNativeARM_32.c:4883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4883)
  - [sljitNativeARM_64.c:3761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3761)
  - [sljitNativeARM_T2_32.c:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4550)
  - [sljitNativeLOONGARCH_64.c:4046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-4046)
  - [sljitNativeMIPS_common.c:4560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4560)
  - [sljitNativePPC_common.c:3432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3432)
  - [sljitNativeRISCV_common.c:4782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4782)
  - [sljitNativeS390X.c:4777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4777)
  - [sljitNativeX86_common.c:5342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5342)

  </details>

  Источник: [sljitLir.h:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2463) · [Адаптер LMX: code.lm2:1470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1470) · [sljitLir.h:2465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2465) · [Адаптер LMX: code.lm2:1470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1470)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b5375daf8329889f).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2465 (sljit: sljit_emit_op_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2465) · [Адаптер LMX: code.lm2:1470](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1470)

- [`code\jit\sljit_emit_op_custom`](../../docs/core_catalog/bindings/code.lm2#L925)

  Любая инструкция может быть вставлена в stream команд с помощью sljit_emit_op_custom. Он имеет ту же цель, что и встроенная сборка. parameter size должен соответствовать размеру инструкции целевой архитектуры:

  **Форма вызова [`sljit_emit_op_custom`](../../docs/core_catalog/bindings/code.lm2#L925):**

  ```lm2
  code\jit\sljit\sljit_emit_op_custom(input_compiler input_instruction input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  x86: 0 < размер <= 15, argument инструкции может быть выровнен по byte.
  Thumb2: если размер == 2, argument инструкции должен быть выровнен по byte 2.
  если размер == 4, argument инструкции должен быть выровнен по byte 4.
  s390x: размер может быть 2, 4,  или 6, argument инструкции может быть выровнен по byte.
  В противном случае: размер должен быть 4, а argument инструкции должен быть выровнен по byte 4.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2337)
  - [sljitNativeARM_32.c:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2774)
  - [sljitNativeARM_64.c:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2031)
  - [sljitNativeARM_T2_32.c:2340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2340)
  - [sljitNativeLOONGARCH_64.c:2312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2312)
  - [sljitNativeMIPS_common.c:2982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2982)
  - [sljitNativePPC_common.c:2269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2269)
  - [sljitNativeRISCV_common.c:3041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3041)
  - [sljitNativeS390X.c:3299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3299)
  - [sljitNativeX86_common.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3214)

  </details>

  Источник: [sljitLir.h:2529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2529) · [Адаптер LMX: code.lm2:914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-914) · [sljitLir.h:2540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2540) · [Адаптер LMX: code.lm2:914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_bada82f2c1c0695b).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2540 (sljit: sljit_emit_op_custom)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2540) · [Адаптер LMX: code.lm2:914](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-914)

- [`code\jit\sljit_emit_op_dst`](../../docs/core_catalog/bindings/code.lm2#L1466)

  Копирует обратный адрес в dst. Адрес возврата — это адрес, по которому выполнение продолжается после возврата вызванной function (см.: sljit_emit_return / sljit_emit_return_void). Flags: — (не изменяет flag)

  **Форма вызова [`sljit_emit_op_dst`](../../docs/core_catalog/bindings/code.lm2#L1466):**

  ```lm2
  code\jit\sljit\sljit_emit_op_dst(input_compiler input_op input_dst input_dstw)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2299)
  - [sljitNativeARM_32.c:2715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2715)
  - [sljitNativeARM_64.c:1989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1989)
  - [sljitNativeARM_T2_32.c:2281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2281)
  - [sljitNativeLOONGARCH_64.c:2268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2268)
  - [sljitNativeMIPS_common.c:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2936)
  - [sljitNativePPC_common.c:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2228)
  - [sljitNativeRISCV_common.c:2997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2997)
  - [sljitNativeS390X.c:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3252)
  - [sljitNativeX86_common.c:3177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3177)

  </details>

  Источник: [sljitLir.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1532) · [Адаптер LMX: code.lm2:1454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1454) · [sljitLir.h:1538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1538) · [Адаптер LMX: code.lm2:1454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_505ea03dc1f47d16).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1538 (sljit: sljit_emit_op_dst)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1538) · [Адаптер LMX: code.lm2:1454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1454)

- [`code\jit\sljit_emit_op_flags`](../../docs/core_catalog/bindings/code.lm2#L1542)

  Выполните операцию, используя условные flag в качестве второго argument. type всегда должен находиться в диапазоне от SLJIT_EQUAL до SLJIT_ORDERED_LESS_EQUAL. Значение, представленное type, равно 1, если условие, представленное type, выполнено, и 0 в противном случае.

  **Форма вызова [`sljit_emit_op_flags`](../../docs/core_catalog/bindings/code.lm2#L1542):**

  ```lm2
  code\jit\sljit\sljit_emit_op_flags(input_compiler input_op input_dst input_dstw input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда op — SLJIT_MOV или SLJIT_MOV32:
  Установите для dst значение, представленное type (0 или 1).
  flag: - (не изменяет flag) Если op равен SLJIT_AND, SLJIT_AND32, SLJIT_OR, SLJIT_OR32, SLJIT_XOR,  или SLJIT_XOR32. Выполняет двоичную операцию, используя dst в качестве первого argument и значение, представленное type, в качестве второго argument. Результат записывается в dst.
  flag: Z (может уничтожить flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2983)
  - [sljitNativeARM_32.c:3692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3692)
  - [sljitNativeARM_64.c:2662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2662)
  - [sljitNativeARM_T2_32.c:3235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3235)
  - [sljitNativeLOONGARCH_64.c:3065](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3065)
  - [sljitNativeMIPS_common.c:3792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3792)
  - [sljitNativePPC_common.c:2801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2801)
  - [sljitNativeRISCV_common.c:3753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3753)
  - [sljitNativeS390X.c:3858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3858)
  - [sljitNativeX86_common.c:3726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3726)

  </details>

  Источник: [sljitLir.h:1939](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1939) · [Адаптер LMX: code.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1527) · [sljitLir.h:1951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1951) · [Адаптер LMX: code.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1527)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_74952049f64c7b61).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1951 (sljit: sljit_emit_op_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1951) · [Адаптер LMX: code.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1527)

- [`code\jit\sljit_emit_op_src`](../../docs/core_catalog/bindings/code.lm2#L1498)

  Предварительная выборка значения, которое используется только один раз (и может быть впоследствии удалено).

  **Форма вызова [`sljit_emit_op_src`](../../docs/core_catalog/bindings/code.lm2#L1498):**

  ```lm2
  code\jit\sljit\sljit_emit_op_src(input_compiler input_op input_src input_srcw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Предварительная выборка значения, которое используется только один раз (и может быть впоследствии удалено).

  Примечание: то же, что и SLJIT_PREFETCH_L1, если целевой CPU не поддерживает эту форму инструкции.

  Примечание: эта инструкция никогда не дает сбоя, даже если адрес memory недействителен. flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2245)
  - [sljitNativeARM_32.c:2684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2684)
  - [sljitNativeARM_64.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1948)
  - [sljitNativeARM_T2_32.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2251)
  - [sljitNativeLOONGARCH_64.c:2226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2226)
  - [sljitNativeMIPS_common.c:2903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2903)
  - [sljitNativePPC_common.c:2199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2199)
  - [sljitNativeRISCV_common.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2969)
  - [sljitNativeS390X.c:3217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3217)
  - [sljitNativeX86_common.c:3150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3150)

  </details>

  Источник: [sljitLir.h:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1518) · [Адаптер LMX: code.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485) · [sljitLir.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1525) · [Адаптер LMX: code.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b018c06c5401ee25).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1525 (sljit: sljit_emit_op_src)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1525) · [Адаптер LMX: code.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485)

- [`code\jit\sljit_emit_select`](../../docs/core_catalog/bindings/code.lm2#L1449)

  Выдайте команду условного выбора, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора, если не указан SLJIT_COMPARE_SELECT.

  **Форма вызова [`sljit_emit_select`](../../docs/core_catalog/bindings/code.lm2#L1449):**

  ```lm2
  code\jit\sljit\sljit_emit_select(input_compiler input_type input_dst_reg input_src1 input_src1w input_src2_reg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type должен находиться между SLJIT_EQUAL и SLJIT_ORDERED_LESS_EQUAL, если опция SLJIT_COMPARE_SELECT не указана, type должен быть между SLJIT_LESS и SLJIT_SET_SIG_LESS_EQUAL, если указана опция SLJIT_COMPARE_SELECT, type можно комбинировать (или объединять) с SLJIT_32 для перемещения Значения битовых регистров 32 вместо type размером в слово можно объединить (или объединить) с SLJIT_COMPARE_SELECT, который сравнивает src1 и src2_reg перед выполнением выбора. dst_reg и src2_reg должны быть действительными регистрами src1 должен быть допустимым операндом.

  Примечание. Если src1 является операндом memory, его значение может быть загружено, даже если условие ложно.

  Примечание. Если указан SLJIT_COMPARE_SELECT, bit flag состояния могут не представлять результат обычной операции сравнения, поэтому flag не указываются после операции.

  Примечание. Если sljit_has_cpu_feature(SLJIT_HAS_CMOV)  возвращает ненулевое значение:
  (a) условное перемещение регистра (dst_reg==src2_reg, src1 — регистр) может быть выполнено с помощью одной инструкции, за исключением RISCV, где необходимы три инструкции.
  (b) условный сброс (dst_reg==src2_reg, src1==SLJIT_IMM, src1w==0) может быть выполнен с помощью одной инструкции, за исключением x86, где необходимы две инструкции

  flag:
  Если SLJIT_COMPARE_SELECT не указан: - (не изменяет flag) Если указан SLJIT_COMPARE_SELECT: - (может уничтожить flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (11)</summary>

  - [sljitNativeALPHA_64.c:3035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3035)
  - [sljitNativeARM_32.c:3733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3733)
  - [sljitNativeARM_64.c:2710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2710)
  - [sljitNativeARM_T2_32.c:3288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3288)
  - [sljitNativeLOONGARCH_64.c:3154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3154)
  - [sljitNativeMIPS_common.c:3944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3944)
  - [sljitNativePPC_common.c:2957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2957)
  - [sljitNativeRISCV_common.c:3844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3844)
  - [sljitNativeS390X.c:3929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3929)
  - [sljitNativeX86_32.c:1253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1253)
  - [sljitNativeX86_64.c:1027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1027)

  </details>

  Источник: [sljitLir.h:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1961) · [Адаптер LMX: code.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1433) · [sljitLir.h:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1995) · [Адаптер LMX: code.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1433)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_710286f6686cd228).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1995 (sljit: sljit_emit_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1995) · [Адаптер LMX: code.lm2:1433](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1433)

- [`code\jit\sljit_emit_shift_into`](../../docs/core_catalog/bindings/code.lm2#L1172)

  Операнд src3 содержит ненулевое значение. Улучшает сгенерированный код на определенных архитектурах, что обеспечивает небольшое повышение производительности.

  **Форма вызова [`sljit_emit_shift_into`](../../docs/core_catalog/bindings/code.lm2#L1172):**

  ```lm2
  code\jit\sljit\sljit_emit_shift_into(input_compiler input_op input_dst_reg input_src1_reg input_src2_reg input_src3 input_src3w)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2101)
  - [sljitNativeARM_32.c:2587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2587)
  - [sljitNativeARM_64.c:1831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1831)
  - [sljitNativeARM_T2_32.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2146)
  - [sljitNativeLOONGARCH_64.c:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2101)
  - [sljitNativeMIPS_common.c:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2768)
  - [sljitNativePPC_common.c:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2040)
  - [sljitNativeRISCV_common.c:2816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-2816)
  - [sljitNativeS390X.c:3030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3030)
  - [sljitNativeX86_common.c:2840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-2840)

  </details>

  Источник: [sljitLir.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1459) · [Адаптер LMX: code.lm2:1157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1157) · [sljitLir.h:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1464) · [Адаптер LMX: code.lm2:1157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_32703b839d146144).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1464 (sljit: sljit_emit_shift_into)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1464) · [Адаптер LMX: code.lm2:1157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1157)

### Вещественные инструкции

Эти варианты используют вещественные регистры, значения и сравнения.

| Аргументы | Назначение и применение |
| --- | --- |
| `compiler` | Построитель, в который добавляется машинная инструкция. |
| `op`, `type` | Код операции и флаги `SLJIT_*`: вид инструкции, разрядность и выбранный режим. |
| `src`, `srcw`, `src1`, `src1w`, `src2`, `src2w`, `dst`, `dstw`, `mem`, `memw` | Пары `src/srcw`, `dst/dstw` и аналогичные задают регистр, адрес памяти либо непосредственное значение. Дополнительное слово хранит значение или смещение; назначение выбирается среди допустимых для инструкции регистров и адресов. |
| `freg`, `dst_freg`, `src2_freg`, `reg` | Вещественные регистры и целочисленный регистр для копирования представления; `dst_freg` получает результат. В загрузке/записи направление выбирается флагами операции. |

- [`code\jit\sljit_emit_fcmp`](../../docs/core_catalog/bindings/code.lm2#L1630)

  Операция сравнения с плавающей запятой. В большинстве архитектур это реализовано как операция SLJIT_CMP_F32/64  (установка соответствующих flag), за которой следует sljit_emit_jump. Однако некоторые архитектуры (например: MIPS) могут дополнительно оптимизировать сгенерированный код. При необходимости рекомендуется использовать эту форму сравнения. type должен быть между SLJIT_F_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 или SLJIT_REWRITABLE_JUMP.

  **Форма вызова [`sljit_emit_fcmp`](../../docs/core_catalog/bindings/code.lm2#L1630):**

  ```lm2
  code\jit\sljit\sljit_emit_fcmp(input_compiler input_type input_src1 input_src1w input_src2 input_src2w)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  flag: уничтожить flag.
  Примечание. Если какой-либо операнд имеет значение NaN, поведение зависит от type сравнения.

  </details>

  **Реализация C:** [sljitLir.c:3665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3665)

  Источник: [sljitLir.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1879) · [Адаптер LMX: code.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598) · [sljitLir.h:1889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1889) · [Адаптер LMX: code.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e0c4f88879c156c9).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1889 (sljit: sljit_emit_fcmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1889) · [Адаптер LMX: code.lm2:1598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1598)

- [`code\jit\sljit_emit_fcopy`](../../docs/core_catalog/bindings/code.lm2#L1111)

  Специальное копирование данных, включающее регистры с плавающей запятой.

  **Форма вызова [`sljit_emit_fcopy`](../../docs/core_catalog/bindings/code.lm2#L1111):**

  ```lm2
  code\jit\sljit\sljit_emit_fcopy(input_compiler input_op input_freg input_reg)
  ```

  <a id="worked-capi_57c4dfc0095f6ae5"></a>
  **Пример на LMX · `sljit_emit_fcopy`**

  Соберём входные данные для `sljit_emit_fcopy` в одном описании метода.

  ```lm2
  ReadSljitEmitFcopy:
      @code\jit\sljit\struct_sljit_compiler: compiler
      code\jit\sljit\sljit_s32: op
      code\jit\sljit\sljit_s32: freg
      code\jit\sljit\sljit_s32: reg
      return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
      run:
          return: code\jit\sljit\sljit_emit_fcopy(compiler op freg reg)
  ```

  При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  op должен быть между SLJIT_COPY_TO_F64 и SLJIT_COPY32_FROM_F32 freg должен быть регистром с плавающей запятой reg должен быть регистром или парой регистров

  </details>

  <details>
  <summary>Реализация C — варианты исходников (14)</summary>

  - [sljitNativeALPHA_64.c:2707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2707)
  - [sljitNativeARM_32.c:3089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3089)
  - [sljitNativeARM_64.c:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2345)
  - [sljitNativeARM_T2_32.c:2654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2654)
  - [sljitNativeLOONGARCH_64.c:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2716)
  - [sljitNativeMIPS_32.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-128)
  - [sljitNativeMIPS_64.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-177)
  - [sljitNativePPC_32.c:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-431)
  - [sljitNativePPC_64.c:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-691)
  - [sljitNativeRISCV_32.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-81)
  - [sljitNativeRISCV_64.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-221)
  - [sljitNativeS390X.c:3650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3650)
  - [sljitNativeX86_32.c:1609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1609)
  - [sljitNativeX86_64.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1378)

  </details>

  Источник: [sljitLir.h:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1656) · [Адаптер LMX: code.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1101) · [sljitLir.h:1662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1662) · [Адаптер LMX: code.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_57c4dfc0095f6ae5).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1662 (sljit: sljit_emit_fcopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1662) · [Адаптер LMX: code.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1101)

- [`code\jit\sljit_emit_fmem`](../../docs/core_catalog/bindings/code.lm2#L1311)

  То же, что sljit_emit_mem, за исключением следующего:

  **Форма вызова [`sljit_emit_fmem`](../../docs/core_catalog/bindings/code.lm2#L1311):**

  ```lm2
  code\jit\sljit\sljit_emit_fmem(input_compiler input_type input_freg input_mem input_memw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Загрузка или сохранение пары регистров не поддерживается.

  type должен быть SLJIT_MOV_F64 или SLJIT_MOV_F32 и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*.
  freg — это исходный или целевой регистр операции с плавающей запятой. mem должен быть операндом memory.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (5)</summary>

  - [sljitLir.c:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3745)
  - [sljitNativeALPHA_64.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3386)
  - [sljitNativeARM_32.c:4041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4041)
  - [sljitNativeARM_T2_32.c:3718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3718)
  - [sljitNativeMIPS_common.c:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4330)

  </details>

  Источник: [sljitLir.h:2104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2104) · [Адаптер LMX: code.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299) · [sljitLir.h:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2116) · [Адаптер LMX: code.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_12710799cc4f94d4).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2116 (sljit: sljit_emit_fmem)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2116) · [Адаптер LMX: code.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299)

- [`code\jit\sljit_emit_fmem_update`](../../docs/core_catalog/bindings/code.lm2#L1321)

  То же, что sljit_emit_mem_update, за исключением следующего:

  **Форма вызова [`sljit_emit_fmem_update`](../../docs/core_catalog/bindings/code.lm2#L1321):**

  ```lm2
  code\jit\sljit\sljit_emit_fmem_update(input_compiler input_type input_freg input_mem input_memw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type должен быть SLJIT_MOV_F64 или SLJIT_MOV_F32 и может комбинироваться (или редактироваться) с flag SLJIT_MEM_*. freg — это исходный или целевой регистр операции с плавающей запятой. mem должен быть операндом memory.

  flag: - (не изменяет flag)

  </details>

  **Реализация C — варианты исходников:** [sljitLir.c:3760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3760) · [sljitNativeARM_64.c:2909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2909) · [sljitNativePPC_common.c:3271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3271)

  Источник: [sljitLir.h:2120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2120) · [Адаптер LMX: code.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299) · [sljitLir.h:2130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2130) · [Адаптер LMX: code.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_58369f4d532d513e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2130 (sljit: sljit_emit_fmem_update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2130) · [Адаптер LMX: code.lm2:1299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1299)

- [`code\jit\sljit_emit_fop1`](../../docs/core_catalog/bindings/code.lm2#L1562)

  flag: - (может уничтожить flag)

  **Форма вызова [`sljit_emit_fop1`](../../docs/core_catalog/bindings/code.lm2#L1562):**

  ```lm2
  code\jit\sljit\sljit_emit_fop1(input_compiler input_op input_dst input_dstw input_src input_srcw)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2548)
  - [sljitNativeARM_32.c:2919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2919)
  - [sljitNativeARM_64.c:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2195)
  - [sljitNativeARM_T2_32.c:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2488)
  - [sljitNativeLOONGARCH_64.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2527)
  - [sljitNativeMIPS_common.c:3234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3234)
  - [sljitNativePPC_common.c:2369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2369)
  - [sljitNativeRISCV_common.c:3218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3218)
  - [sljitNativeS390X.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3466)
  - [sljitNativeX86_common.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3384)

  </details>

  Источник: [sljitLir.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1578) · [Адаптер LMX: code.lm2:1547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547) · [sljitLir.h:1582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1582) · [Адаптер LMX: code.lm2:1547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_83b455229edfb9da).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1582 (sljit: sljit_emit_fop1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1582) · [Адаптер LMX: code.lm2:1547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1547)

- [`code\jit\sljit_emit_fop2`](../../docs/core_catalog/bindings/code.lm2#L1679)

  flag: - (может уничтожить flag)

  **Форма вызова [`sljit_emit_fop2`](../../docs/core_catalog/bindings/code.lm2#L1679):**

  ```lm2
  code\jit\sljit\sljit_emit_fop2(input_compiler input_op input_dst input_dstw input_src1 input_src1w input_src2 input_src2w)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2595)
  - [sljitNativeARM_32.c:2966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2966)
  - [sljitNativeARM_64.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2240)
  - [sljitNativeARM_T2_32.c:2535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2535)
  - [sljitNativeLOONGARCH_64.c:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2577)
  - [sljitNativeMIPS_common.c:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3284)
  - [sljitNativePPC_common.c:2419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2419)
  - [sljitNativeRISCV_common.c:3268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3268)
  - [sljitNativeS390X.c:3522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3522)
  - [sljitNativeX86_common.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3466)

  </details>

  Источник: [sljitLir.h:1598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1598) · [Адаптер LMX: code.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660) · [sljitLir.h:1602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1602) · [Адаптер LMX: code.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b340ec0317bbb8ec).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1602 (sljit: sljit_emit_fop2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1602) · [Адаптер LMX: code.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1660)

- [`code\jit\sljit_emit_fop2r`](../../docs/core_catalog/bindings/code.lm2#L1132)

  Аналогично sljit_emit_fop2, за исключением того, что местом назначения всегда является регистр.

  **Форма вызова [`sljit_emit_fop2r`](../../docs/core_catalog/bindings/code.lm2#L1132):**

  ```lm2
  code\jit\sljit\sljit_emit_fop2r(input_compiler input_op input_dst_freg input_src1 input_src1w input_src2 input_src2w)
  ```

  **Реализация C — варианты исходников:** [sljitLir.c:3552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3552) · [sljitNativeLOONGARCH_64.c:2650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2650) · [sljitNativeS390X.c:3590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3590) · [sljitNativeX86_common.c:3525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3525)

  Источник: [sljitLir.h:1614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1614) · [Адаптер LMX: code.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1116) · [sljitLir.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1615) · [Адаптер LMX: code.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b9f62ba062960d38).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1615 (sljit: sljit_emit_fop2r)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1615) · [Адаптер LMX: code.lm2:1116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1116)

- [`code\jit\sljit_emit_fselect`](../../docs/core_catalog/bindings/code.lm2#L1429)

  Выдайте команду условного выбора с плавающей запятой, которая перемещает src1 в dst_reg, если установлен условный flag, или src2_reg в dst_reg в противном случае. Условный flag должен быть установлен перед выполнением инструкции выбора.

  **Форма вызова [`sljit_emit_fselect`](../../docs/core_catalog/bindings/code.lm2#L1429):**

  ```lm2
  code\jit\sljit\sljit_emit_fselect(input_compiler input_type input_dst_freg input_src1 input_src1w input_src2_freg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  type должен быть между SLJIT_EQUAL и SLJIT_ORDERED_LESS_EQUAL. type можно комбинировать (или редактировать) с SLJIT_32 для перемещения битовых значений 32 с плавающей запятой вместо битовых значений 64. dst_freg и src2_freg должны быть действительными. Регистры с плавающей запятой src1 должны быть действительными. операнд

  Примечание. Если src1 является операндом memory, его значение может быть загружено, даже если условие ложно.

  flag: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3141)
  - [sljitNativeARM_32.c:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3813)
  - [sljitNativeARM_64.c:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2762)
  - [sljitNativeARM_T2_32.c:3394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3394)
  - [sljitNativeLOONGARCH_64.c:3245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3245)
  - [sljitNativeMIPS_common.c:4052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4052)
  - [sljitNativePPC_common.c:3056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3056)
  - [sljitNativeRISCV_common.c:4043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4043)
  - [sljitNativeS390X.c:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4042)
  - [sljitNativeX86_common.c:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3864)

  </details>

  Источник: [sljitLir.h:2000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2000) · [Адаптер LMX: code.lm2:1413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1413) · [sljitLir.h:2015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2015) · [Адаптер LMX: code.lm2:1413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1413)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_731e65a0d6314bfa).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2015 (sljit: sljit_emit_fselect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2015) · [Адаптер LMX: code.lm2:1413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1413)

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

- [`code\jit\sljit_get_first_jump`](../../docs/core_catalog/bindings/code.lm2#L2026)

  **Форма вызова [`sljit_get_first_jump`](../../docs/core_catalog/bindings/code.lm2#L2026):**

  ```lm2
  code\jit\sljit\sljit_get_first_jump(input_compiler)
  ```

  **Реализация в заголовке:** [sljitLir.h:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2578) · [Адаптер LMX: code.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2021)

  Источник: [sljitLir.h:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2578) · [Адаптер LMX: code.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2021)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_5a839b5f4ebd55b6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2578 (sljit: sljit_get_first_jump)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2578) · [Адаптер LMX: code.lm2:2021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2021)

- [`code\jit\sljit_get_first_label`](../../docs/core_catalog/bindings/code.lm2#L2038)

  function перечисления меток/переходов/констант. Элементы в каждой группе нумеруются в порядке создания. Сериализация/десериализация сохраняет этот порядок для каждой группы. Например, пятая метка после десериализации относится к тому же местоположению машинного кода, что и пятая метка до сериализации.

  **Форма вызова [`sljit_get_first_label`](../../docs/core_catalog/bindings/code.lm2#L2038):**

  ```lm2
  code\jit\sljit\sljit_get_first_label(input_compiler)
  ```

  **Реализация в заголовке:** [sljitLir.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2577) · [Адаптер LMX: code.lm2:2030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2030)

  Источник: [sljitLir.h:2572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2572) · [Адаптер LMX: code.lm2:2030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2030) · [sljitLir.h:2577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2577) · [Адаптер LMX: code.lm2:2030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_d095412b00b097f6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2577 (sljit: sljit_get_first_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2577) · [Адаптер LMX: code.lm2:2030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2030)

- [`code\jit\sljit_get_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L2148)

  Возвращает address инструкций перехода и константы после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

  **Форма вызова [`sljit_get_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L2148):**

  ```lm2
  code\jit\sljit\sljit_get_jump_addr(input_jump)
  ```

  **Реализация в заголовке:** [sljitLir.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2487) · [Адаптер LMX: code.lm2:2140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

  Источник: [sljitLir.h:2483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2483) · [Адаптер LMX: code.lm2:2140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140) · [sljitLir.h:2487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2487) · [Адаптер LMX: code.lm2:2140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_aee8914cb283a0d3).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2487 (sljit: sljit_get_jump_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2487) · [Адаптер LMX: code.lm2:2140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

- [`code\jit\sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/code.lm2#L2184)

  **Форма вызова [`sljit_get_label_abs_addr`](../../docs/core_catalog/bindings/code.lm2#L2184):**

  ```lm2
  code\jit\sljit\sljit_get_label_abs_addr(input_label)
  ```

  **Реализация в заголовке — варианты исходников:** [sljitLir.h:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2478) · [Адаптер LMX: code.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179) · [sljitLir.h:2480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2480) · [Адаптер LMX: code.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

  Источник: [sljitLir.h:2478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2478) · [Адаптер LMX: code.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_0f1a0192338594a0).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2478 (sljit: sljit_get_label_abs_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2478) · [Адаптер LMX: code.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

- [`code\jit\sljit_get_label_addr`](../../docs/core_catalog/bindings/code.lm2#L2191)

  Возвращает address метки после вызова sljit_generate_code и до освобождения compiler с помощью sljit_free_compiler. Рекомендуется сохранить эти address в другом месте до вызова sljit_free_compiler.

  **Форма вызова [`sljit_get_label_addr`](../../docs/core_catalog/bindings/code.lm2#L2191):**

  ```lm2
  code\jit\sljit\sljit_get_label_addr(input_label)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Адрес, возвращаемый sljit_get_label_addr, подходит для цели перехода/вызова, а адрес, возвращаемый sljit_get_label_abs_addr, подходит для чтения memory.

  </details>

  **Реализация в заголовке:** [sljitLir.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2476) · [Адаптер LMX: code.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

  Источник: [sljitLir.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2468) · [Адаптер LMX: code.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179) · [sljitLir.h:2476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2476) · [Адаптер LMX: code.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_1d168eeab7ab7dd9).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2476 (sljit: sljit_get_label_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2476) · [Адаптер LMX: code.lm2:2179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2179)

- [`code\jit\sljit_get_label_index`](../../docs/core_catalog/bindings/code.lm2#L2175)

  Каждой метке присваивается номер, начинающийся с 0, который представляет index ее создания. Первая метка, созданная compiler, имеет index 0, вторая — index 1, третья — index 2 и так далее. Возвращаемое значение не указано после вызова sljit_generate_code().

  **Форма вызова [`sljit_get_label_index`](../../docs/core_catalog/bindings/code.lm2#L2175):**

  ```lm2
  code\jit\sljit\sljit_get_label_index(input_label)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Рекомендуется использовать эту function для получения index создания метки, поскольку sljit_emit_label() может вернуть последнюю метку, если с момента последнего вызова sljit_emit_label() код не был сгенерирован.

  </details>

  **Реализация C:** [sljitSerialize.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-30)

  Источник: [sljitLir.h:2585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2585) · [Адаптер LMX: code.lm2:2167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2167) · [sljitLir.h:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2594) · [Адаптер LMX: code.lm2:2167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_3e1db3cf0361fb88).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2594 (sljit: sljit_get_label_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2594) · [Адаптер LMX: code.lm2:2167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2167)

- [`code\jit\sljit_get_next_jump`](../../docs/core_catalog/bindings/code.lm2#L2105)

  **Форма вызова [`sljit_get_next_jump`](../../docs/core_catalog/bindings/code.lm2#L2105):**

  ```lm2
  code\jit\sljit\sljit_get_next_jump(input_jump)
  ```

  **Реализация в заголовке:** [sljitLir.h:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2582) · [Адаптер LMX: code.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2100)

  Источник: [sljitLir.h:2582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2582) · [Адаптер LMX: code.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2100)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_2f7cc0cfca1c0862).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2582 (sljit: sljit_get_next_jump)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2582) · [Адаптер LMX: code.lm2:2100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2100)

- [`code\jit\sljit_get_next_label`](../../docs/core_catalog/bindings/code.lm2#L2163)

  **Форма вызова [`sljit_get_next_label`](../../docs/core_catalog/bindings/code.lm2#L2163):**

  ```lm2
  code\jit\sljit\sljit_get_next_label(input_label)
  ```

  **Реализация в заголовке:** [sljitLir.h:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2581) · [Адаптер LMX: code.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2158)

  Источник: [sljitLir.h:2581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2581) · [Адаптер LMX: code.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2158)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_0f5e97140ac38178).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2581 (sljit: sljit_get_next_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2581) · [Адаптер LMX: code.lm2:2158](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2158)

- [`code\jit\sljit_jump_get_label`](../../docs/core_catalog/bindings/code.lm2#L2136)

  **Форма вызова [`sljit_jump_get_label`](../../docs/core_catalog/bindings/code.lm2#L2136):**

  ```lm2
  code\jit\sljit\sljit_jump_get_label(input_jump)
  ```

  **Реализация в заголовке:** [sljitLir.h:2601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2601) · [Адаптер LMX: code.lm2:2131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2131)

  Источник: [sljitLir.h:2601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2601) · [Адаптер LMX: code.lm2:2131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_20f5537baa7c3a08).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2601 (sljit: sljit_jump_get_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2601) · [Адаптер LMX: code.lm2:2131](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2131)

- [`code\jit\sljit_jump_get_target`](../../docs/core_catalog/bindings/code.lm2#L2153)

  **Форма вызова [`sljit_jump_get_target`](../../docs/core_catalog/bindings/code.lm2#L2153):**

  ```lm2
  code\jit\sljit\sljit_jump_get_target(input_jump)
  ```

  **Реализация в заголовке:** [sljitLir.h:2603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2603) · [Адаптер LMX: code.lm2:2140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

  Источник: [sljitLir.h:2603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2603) · [Адаптер LMX: code.lm2:2140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b4def31a1a0d27b6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2603 (sljit: sljit_jump_get_target)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2603) · [Адаптер LMX: code.lm2:2140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2140)

- [`code\jit\sljit_jump_has_label`](../../docs/core_catalog/bindings/code.lm2#L2117)

  function sljit_jump_has_label() и sljit_jump_has_target() возвращают ненулевое значение, если для перехода установлена метка или цель соответственно. Оба могут вернуться с нулевым значением. Две другие function возвращают значение, присвоенное переходу.

  **Форма вызова [`sljit_jump_has_label`](../../docs/core_catalog/bindings/code.lm2#L2117):**

  ```lm2
  code\jit\sljit\sljit_jump_has_label(input_jump)
  ```

  **Реализация C:** [sljitSerialize.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-35)

  Источник: [sljitLir.h:2596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2596) · [Адаптер LMX: code.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109) · [sljitLir.h:2600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2600) · [Адаптер LMX: code.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_2fd3eb74e4e623bc).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2600 (sljit: sljit_jump_has_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2600) · [Адаптер LMX: code.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

- [`code\jit\sljit_jump_has_target`](../../docs/core_catalog/bindings/code.lm2#L2122)

  **Форма вызова [`sljit_jump_has_target`](../../docs/core_catalog/bindings/code.lm2#L2122):**

  ```lm2
  code\jit\sljit\sljit_jump_has_target(input_jump)
  ```

  **Реализация C:** [sljitSerialize.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-40)

  Источник: [sljitLir.h:2602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2602) · [Адаптер LMX: code.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_32cc30e5e6f91921).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2602 (sljit: sljit_jump_has_target)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2602) · [Адаптер LMX: code.lm2:2109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2109)

- [`code\jit\sljit_set_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1877)

  Для выполнения динамических модификаций кода требуются только адрес и исполняемое offset. См. function sljit_get_executable_offset.

  **Форма вызова [`sljit_set_jump_addr`](../../docs/core_catalog/bindings/code.lm2#L1877):**

  ```lm2
  code\jit\sljit\sljit_set_jump_addr(input_addr input_new_target input_executable_offset)
  ```

  <details>
  <summary>Реализация C — варианты исходников (13)</summary>

  - [sljitNativeALPHA_64.c:3614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3614)
  - [sljitNativeARM_32.c:4928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4928)
  - [sljitNativeARM_64.c:3800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3800)
  - [sljitNativeARM_T2_32.c:4589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4589)
  - [sljitNativeLOONGARCH_64.c:3970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3970)
  - [sljitNativeMIPS_32.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-184)
  - [sljitNativeMIPS_64.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-199)
  - [sljitNativePPC_32.c:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-473)
  - [sljitNativePPC_64.c:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-706)
  - [sljitNativeRISCV_32.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-135)
  - [sljitNativeRISCV_64.c:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-263)
  - [sljitNativeS390X.c:4717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4717)
  - [sljitNativeX86_common.c:5405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5405)

  </details>

  Источник: [sljitLir.h:2490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2490) · [Адаптер LMX: code.lm2:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1866) · [sljitLir.h:2492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2492) · [Адаптер LMX: code.lm2:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1866)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_47e5e6375a190554).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2492 (sljit: sljit_set_jump_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2492) · [Адаптер LMX: code.lm2:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1866)

- [`code\jit\sljit_set_label`](../../docs/core_catalog/bindings/code.lm2#L1786)

  Установите пункт назначения перехода на эту метку.

  **Форма вызова [`sljit_set_label`](../../docs/core_catalog/bindings/code.lm2#L1786):**

  ```lm2
  code\jit\sljit\sljit_set_label(input_jump input_label)
  ```

  **Реализация C:** [sljitLir.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-631)

  Источник: [sljitLir.h:1916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1916) · [Адаптер LMX: code.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1778) · [sljitLir.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1917) · [Адаптер LMX: code.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1778)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_4c91f95f854e2630).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1917 (sljit: sljit_set_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1917) · [Адаптер LMX: code.lm2:1778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1778)

- [`code\jit\sljit_emit_call`](../../docs/core_catalog/bindings/code.lm2#L1079)

  Вызов function, совместимой с compiler C (ABI). type должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP и/или SLJIT_CALL_RETURN arg_types , можно указать с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

  **Форма вызова [`sljit_emit_call`](../../docs/core_catalog/bindings/code.lm2#L1079):**

  ```lm2
  code\jit\sljit\sljit_emit_call(input_compiler input_type input_arg_types)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  flag: уничтожить все flag.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (12)</summary>

  - [sljitNativeALPHA_64.c:2904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2904)
  - [sljitNativeARM_32.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3503)
  - [sljitNativeARM_64.c:2553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2553)
  - [sljitNativeARM_T2_32.c:3055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3055)
  - [sljitNativeLOONGARCH_64.c:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2891)
  - [sljitNativeMIPS_32.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-338)
  - [sljitNativeMIPS_64.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-288)
  - [sljitNativePPC_common.c:2697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2697)
  - [sljitNativeRISCV_common.c:3545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3545)
  - [sljitNativeS390X.c:3775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3775)
  - [sljitNativeX86_32.c:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1039)
  - [sljitNativeX86_64.c:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-897)

  </details>

  Источник: [sljitLir.h:1858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1858) · [Адаптер LMX: code.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1067) · [sljitLir.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1864) · [Адаптер LMX: code.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1067)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_6b9ddf9c8f47f674).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1864 (sljit: sljit_emit_call)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1864) · [Адаптер LMX: code.lm2:1067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1067)

- [`code\jit\sljit_emit_icall`](../../docs/core_catalog/bindings/code.lm2#L1295)

  Вызов function, совместимой с compiler C (ABI). Прямая форма: установите src в SLJIT_IMM() и srcw в адрес Косвенная форма: любой другой допустимый type режима адресации должен быть SLJIT_CALL или SLJIT_CALL_REG_ARG. type можно комбинировать (или редактировать) с SLJIT_CALL_RETURN arg_types может быть указан с помощью макроса SLJIT_ARGSx (SLJIT_ARG_RETURN / SLJIT_ARG_VALUE) .

  **Форма вызова [`sljit_emit_icall`](../../docs/core_catalog/bindings/code.lm2#L1295):**

  ```lm2
  code\jit\sljit\sljit_emit_icall(input_compiler input_type input_arg_types input_src input_srcw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  flag: уничтожить все flag.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (12)</summary>

  - [sljitNativeALPHA_64.c:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2953)
  - [sljitNativeARM_32.c:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3603)
  - [sljitNativeARM_64.c:2634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2634)
  - [sljitNativeARM_T2_32.c:3145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3145)
  - [sljitNativeLOONGARCH_64.c:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3037)
  - [sljitNativeMIPS_32.c:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-394)
  - [sljitNativeMIPS_64.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-330)
  - [sljitNativePPC_common.c:2767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2767)
  - [sljitNativeRISCV_common.c:3725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3725)
  - [sljitNativeS390X.c:3825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3825)
  - [sljitNativeX86_32.c:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1089)
  - [sljitNativeX86_64.c:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-917)

  </details>

  Источник: [sljitLir.h:1929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1929) · [Адаптер LMX: code.lm2:1279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1279) · [sljitLir.h:1937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1937) · [Адаптер LMX: code.lm2:1279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1279)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_49bae83f20a9a67e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1937 (sljit: sljit_emit_icall)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1937) · [Адаптер LMX: code.lm2:1279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1279)

- [`code\jit\sljit_emit_ijump`](../../docs/core_catalog/bindings/code.lm2#L1522)

  Выполните непрямой прыжок или быстрый вызов. Прямая форма: установите для src значение SLJIT_IMM() и для srcw адрес. Косвенная форма: любой другой допустимый type режима адресации должен находиться между SLJIT_JUMP и SLJIT_FAST_CALL.

  **Форма вызова [`sljit_emit_ijump`](../../docs/core_catalog/bindings/code.lm2#L1522):**

  ```lm2
  code\jit\sljit\sljit_emit_ijump(input_compiler input_type input_src input_srcw)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  flag: не изменяет flag.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2922)
  - [sljitNativeARM_32.c:3559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3559)
  - [sljitNativeARM_64.c:2606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2606)
  - [sljitNativeARM_T2_32.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-3112)
  - [sljitNativeLOONGARCH_64.c:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3006)
  - [sljitNativeMIPS_common.c:3750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3750)
  - [sljitNativePPC_common.c:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2719)
  - [sljitNativeRISCV_common.c:3691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3691)
  - [sljitNativeS390X.c:3791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3791)
  - [sljitNativeX86_common.c:3689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3689)

  </details>

  Источник: [sljitLir.h:1921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1921) · [Адаптер LMX: code.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1510) · [sljitLir.h:1927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1927) · [Адаптер LMX: code.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1510)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_749a507ea3af7d07).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1927 (sljit: sljit_emit_ijump)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1927) · [Адаптер LMX: code.lm2:1510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1510)

- [`code\jit\sljit_emit_jump`](../../docs/core_catalog/bindings/code.lm2#L981)

  Выдать команду перехода. Пункт назначения не задан, только type прыжка. type должен быть между SLJIT_JUMP и SLJIT_FAST_CALL. type можно комбинировать (или редактировать) с SLJIT_REWRITABLE_JUMP.

  **Форма вызова [`sljit_emit_jump`](../../docs/core_catalog/bindings/code.lm2#L981):**

  ```lm2
  code\jit\sljit\sljit_emit_jump(input_compiler input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  flag: не изменяет flag.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2844)
  - [sljitNativeARM_32.c:3284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3284)
  - [sljitNativeARM_64.c:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2527)
  - [sljitNativeARM_T2_32.c:2844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2844)
  - [sljitNativeLOONGARCH_64.c:2856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2856)
  - [sljitNativeMIPS_common.c:3495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3495)
  - [sljitNativePPC_common.c:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2661)
  - [sljitNativeRISCV_common.c:3513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3513)
  - [sljitNativeS390X.c:3751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3751)
  - [sljitNativeX86_common.c:3666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3666)

  </details>

  Источник: [sljitLir.h:1851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1851) · [Адаптер LMX: code.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-972) · [sljitLir.h:1856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1856) · [Адаптер LMX: code.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_13cfe4257a58a99d).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1856 (sljit: sljit_emit_jump)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1856) · [Адаптер LMX: code.lm2:972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-972)

- [`code\jit\sljit_emit_label`](../../docs/core_catalog/bindings/code.lm2#L2008)

  Создает метку, которая может быть целью инструкций перехода / mov_addr.

  **Форма вызова [`sljit_emit_label`](../../docs/core_catalog/bindings/code.lm2#L2008):**

  ```lm2
  code\jit\sljit\sljit_emit_label(input_compiler)
  ```

  <a id="worked-capi_d88ccb833f6ff19b"></a>
  **Пример на LMX · `sljit_emit_label`**

  Сохраним адрес, возвращённый `sljit_emit_label`, и проверим его перед обращением к данным.

  ```lm2
  @code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_struct_sljit_label: address := code\jit\sljit\sljit_emit_label(compiler)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2723](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2723)
  - [sljitNativeARM_32.c:3209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3209)
  - [sljitNativeARM_64.c:2457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2457)
  - [sljitNativeARM_T2_32.c:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2774)
  - [sljitNativeLOONGARCH_64.c:2735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2735)
  - [sljitNativeMIPS_common.c:3384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3384)
  - [sljitNativePPC_common.c:2506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2506)
  - [sljitNativeRISCV_common.c:3372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3372)
  - [sljitNativeS390X.c:3681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3681)
  - [sljitNativeX86_common.c:3568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3568)

  </details>

  Источник: [sljitLir.h:1667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1667) · [Адаптер LMX: code.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2002) · [sljitLir.h:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1669) · [Адаптер LMX: code.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2002)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_d88ccb833f6ff19b).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1669 (sljit: sljit_emit_label)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1669) · [Адаптер LMX: code.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2002)

- [`code\jit\sljit_emit_return`](../../docs/core_catalog/bindings/code.lm2#L1506)

  **Форма вызова [`sljit_emit_return`](../../docs/core_catalog/bindings/code.lm2#L1506):**

  ```lm2
  code\jit\sljit\sljit_emit_return(input_compiler input_op input_src input_srcw)
  ```

  **Реализация C:** [sljitLir.c:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3533)

  Источник: [sljitLir.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-967) · [Адаптер LMX: code.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_27c67c56ff6514d4).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:967 (sljit: sljit_emit_return)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-967) · [Адаптер LMX: code.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1485)

- [`code\jit\sljit_emit_return_to`](../../docs/core_catalog/bindings/code.lm2#L1755)

  Восстанавливает сохраненные регистры и освобождает область stack, затем выполнение продолжается с адреса, указанного исходным операндом. Эта операция аналогична sljit_emit_return, но игнорирует обратный адрес. Код, в котором продолжается выполнение, должен использовать тот же context, что и вызывающая function (см. sljit_set_context). Значение слова (pointer) можно передать в регистр SLJIT_RETURN_REG. Эту function можно использовать для перехода к обработчикам исключений.

  **Форма вызова [`sljit_emit_return_to`](../../docs/core_catalog/bindings/code.lm2#L1755):**

  ```lm2
  code\jit\sljit\sljit_emit_return_to(input_compiler input_src input_srcw)
  ```

  <details>
  <summary>Реализация C — варианты исходников (11)</summary>

  - [sljitNativeALPHA_64.c:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-914)
  - [sljitNativeARM_32.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1644)
  - [sljitNativeARM_64.c:1580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1580)
  - [sljitNativeARM_T2_32.c:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1846)
  - [sljitNativeLOONGARCH_64.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1105)
  - [sljitNativeMIPS_common.c:1314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1314)
  - [sljitNativePPC_common.c:1107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1107)
  - [sljitNativeRISCV_common.c:1426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1426)
  - [sljitNativeS390X.c:1891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1891)
  - [sljitNativeX86_32.c:647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-647)
  - [sljitNativeX86_64.c:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-760)

  </details>

  Источник: [sljitLir.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-970) · [Адаптер LMX: code.lm2:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1742) · [sljitLir.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-978) · [Адаптер LMX: code.lm2:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_37a2c9f6df6f1bf7).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:978 (sljit: sljit_emit_return_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-978) · [Адаптер LMX: code.lm2:1742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1742)

- [`code\jit\sljit_emit_return_void`](../../docs/core_catalog/bindings/code.lm2#L1965)

  Вернитесь к вызывающей function. function sljit_emit_return_void не возвращает никакого значения. function sljit_emit_return возвращает одно значение, загруженное из исходного операнда. Операция загрузки может быть между SLJIT_MOV и SLJIT_MOV_P (см. sljit_emit_op1) и SLJIT_MOV_F32/SLJIT_MOV_F64 ( (см. sljit_emit_fop1) в зависимости от return value, указанного sljit_emit_enter/sljit_set_context..

  **Форма вызова [`sljit_emit_return_void`](../../docs/core_catalog/bindings/code.lm2#L1965):**

  ```lm2
  code\jit\sljit\sljit_emit_return_void(input_compiler)
  ```

  <details>
  <summary>Реализация C — варианты исходников (11)</summary>

  - [sljitNativeALPHA_64.c:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-905)
  - [sljitNativeARM_32.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1636)
  - [sljitNativeARM_64.c:1570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1570)
  - [sljitNativeARM_T2_32.c:1838](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1838)
  - [sljitNativeLOONGARCH_64.c:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1096)
  - [sljitNativeMIPS_common.c:1301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1301)
  - [sljitNativePPC_common.c:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1098)
  - [sljitNativeRISCV_common.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1417)
  - [sljitNativeS390X.c:1882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1882)
  - [sljitNativeX86_32.c:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-634)
  - [sljitNativeX86_64.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-749)

  </details>

  Источник: [sljitLir.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-958) · [Адаптер LMX: code.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1956) · [sljitLir.h:965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-965) · [Адаптер LMX: code.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1956)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_f57e898c45e43f9c).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:965 (sljit: sljit_emit_return_void)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-965) · [Адаптер LMX: code.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1956)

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

- [`code\jit\sljit_allocate_stack`](../../docs/core_catalog/bindings/code.lm2#L1861)

  Выделяет новый stack. Возвращает NULL в случае неудачи.

  **Форма вызова [`sljit_allocate_stack`](../../docs/core_catalog/bindings/code.lm2#L1861):**

  ```lm2
  code\jit\sljit\sljit_allocate_stack(input_start_size input_max_size input_allocator_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделяет новый stack. Возвращает NULL в случае неудачи.

  Примечание: см. sljit_create_compiler для объяснения allocator_data.

  </details>

  **Реализация C — варианты исходников:** [sljitUtils.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-190) · [sljitUtils.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-267)

  Источник: [sljitLir.h:2714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2714) · [Адаптер LMX: code.lm2:1851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1851) · [sljitLir.h:2716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2716) · [Адаптер LMX: code.lm2:1851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1851)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_c0d0ccc561e36951).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2716 (sljit: sljit_allocate_stack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2716) · [Адаптер LMX: code.lm2:1851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1851)

- [`code\jit\sljit_free_stack`](../../docs/core_catalog/bindings/code.lm2#L1811)

  **Форма вызова [`sljit_free_stack`](../../docs/core_catalog/bindings/code.lm2#L1811):**

  ```lm2
  code\jit\sljit\sljit_free_stack(input_stack input_allocator_data)
  ```

  **Реализация C — варианты исходников:** [sljitUtils.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-220) · [sljitUtils.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-245) · [sljitUtils.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-255)

  Источник: [sljitLir.h:2717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2717) · [Адаптер LMX: code.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1804)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_4f0fb179182bcbb8).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2717 (sljit: sljit_free_stack)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2717) · [Адаптер LMX: code.lm2:1804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1804)

- [`code\jit\sljit_get_const_addr`](../../docs/core_catalog/bindings/code.lm2#L2095)

  **Форма вызова [`sljit_get_const_addr`](../../docs/core_catalog/bindings/code.lm2#L2095):**

  ```lm2
  code\jit\sljit\sljit_get_const_addr(input_const_)
  ```

  **Реализация в заголовке:** [sljitLir.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2488) · [Адаптер LMX: code.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2089)

  Источник: [sljitLir.h:2488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2488) · [Адаптер LMX: code.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_15d73ba7aaf58862).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2488 (sljit: sljit_get_const_addr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2488) · [Адаптер LMX: code.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2089)

- [`code\jit\sljit_get_first_const`](../../docs/core_catalog/bindings/code.lm2#L2017)

  **Форма вызова [`sljit_get_first_const`](../../docs/core_catalog/bindings/code.lm2#L2017):**

  ```lm2
  code\jit\sljit\sljit_get_first_const(input_compiler)
  ```

  **Реализация в заголовке:** [sljitLir.h:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2579) · [Адаптер LMX: code.lm2:2012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2012)

  Источник: [sljitLir.h:2579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2579) · [Адаптер LMX: code.lm2:2012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2012)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_46300508dc8ab139).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2579 (sljit: sljit_get_first_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2579) · [Адаптер LMX: code.lm2:2012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2012)

- [`code\jit\sljit_get_local_base`](../../docs/core_catalog/bindings/code.lm2#L1773)

  Копирует базовый адрес SLJIT_SP + offset в dst. offset может представлять начальный адрес значения в локальных данных (stack). offset не ограничено пределами локальных данных и может иметь любое значение. Например, если в stack хранится array byte со offset 0x40, а R0 содержит offset элемента array плюс 0x120, этот элемент можно изменить двумя инструкциями SLJIT:

  **Форма вызова [`sljit_get_local_base`](../../docs/core_catalog/bindings/code.lm2#L1773):**

  ```lm2
  code\jit\sljit\sljit_get_local_base(input_compiler input_dst input_dstw input_offset)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sljit_get_local_base(compiler, SLJIT_R1, 0, 0x40 - 0x120); sljit_emit_op1(compiler, SLJIT_MOV_U8, SLJIT_MEM2(SLJIT_R1, SLJIT_R0), 0, SLJIT_IMM, 0x5);

  flag: - (может уничтожить flag)

  </details>

  **Реализация C — варианты исходников:** [sljitLir.c:3893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3893) · [sljitNativeARM_64.c:3669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3669) · [sljitNativeX86_common.c:5225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5225)

  Источник: [sljitLir.h:2427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2427) · [Адаптер LMX: code.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1760) · [sljitLir.h:2438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2438) · [Адаптер LMX: code.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1760)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_a59a49327611f990).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2438 (sljit: sljit_get_local_base)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2438) · [Адаптер LMX: code.lm2:1760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1760)

- [`code\jit\sljit_get_next_const`](../../docs/core_catalog/bindings/code.lm2#L2085)

  **Форма вызова [`sljit_get_next_const`](../../docs/core_catalog/bindings/code.lm2#L2085):**

  ```lm2
  code\jit\sljit\sljit_get_next_const(input_const_)
  ```

  **Реализация в заголовке:** [sljitLir.h:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2583) · [Адаптер LMX: code.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2079)

  Источник: [sljitLir.h:2583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2583) · [Адаптер LMX: code.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_15e35a565499d4c7).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2583 (sljit: sljit_get_next_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2583) · [Адаптер LMX: code.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2079)

- [`code\jit\sljit_get_register_index`](../../docs/core_catalog/bindings/code.lm2#L2249)

  Следующая function является вспомогательной для sljit_emit_op_custom. Он возвращает реальный index регистра машины ( >=0 ) всех регистров.

  **Форма вызова [`sljit_get_register_index`](../../docs/core_catalog/bindings/code.lm2#L2249):**

  ```lm2
  code\jit\sljit\sljit_get_register_index(input_type input_reg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если type SLJIT_GP_REGISTER:
  reg должен быть регистром SLJIT_R(i), SLJIT_S(i) или SLJIT_SP.

  Если type SLJIT_FLOAT_REGISTER:
  reg должен быть регистром SLJIT_FR(i) или SLJIT_FS(i)

  Если type SLJIT_SIMD_REG_64 / 128 / 256 / 512 :
  reg, это должен быть регистр SLJIT_FR(i) или SLJIT_FS(i).

  Примечание. Он возвращает -1 для неизвестных регистров, таких как виртуальные регистры на x86-32 или неподдерживаемые регистры SIMD.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:2327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2327)
  - [sljitNativeARM_32.c:2758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-2758)
  - [sljitNativeARM_64.c:2018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2018)
  - [sljitNativeARM_T2_32.c:2324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2324)
  - [sljitNativeLOONGARCH_64.c:2299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2299)
  - [sljitNativeMIPS_common.c:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-2969)
  - [sljitNativePPC_common.c:2256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2256)
  - [sljitNativeRISCV_common.c:3028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3028)
  - [sljitNativeS390X.c:3286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3286)
  - [sljitNativeX86_common.c:3196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-3196)

  </details>

  Источник: [sljitLir.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2512) · [Адаптер LMX: code.lm2:2241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2241) · [sljitLir.h:2527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2527) · [Адаптер LMX: code.lm2:2241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_c1043f8d4f46cc27).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2527 (sljit: sljit_get_register_index)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2527) · [Адаптер LMX: code.lm2:2241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2241)

- [`code\jit\sljit_set_const`](../../docs/core_catalog/bindings/code.lm2#L1846)

  Для кода операции должно быть установлено то же значение, которое было передано в sljit_emit_const.

  **Форма вызова [`sljit_set_const`](../../docs/core_catalog/bindings/code.lm2#L1846):**

  ```lm2
  code\jit\sljit\sljit_set_const(input_addr input_op input_new_constant input_executable_offset)
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:3639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3639)
  - [sljitNativeARM_32.c:4933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4933)
  - [sljitNativeARM_64.c:3820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3820)
  - [sljitNativeARM_T2_32.c:4601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4601)
  - [sljitNativeLOONGARCH_64.c:4085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-4085)
  - [sljitNativeMIPS_common.c:4602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4602)
  - [sljitNativePPC_common.c:3474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3474)
  - [sljitNativeRISCV_common.c:4824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4824)
  - [sljitNativeS390X.c:4729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4729)
  - [sljitNativeX86_common.c:5418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5418)

  </details>

  Источник: [sljitLir.h:2493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2493) · [Адаптер LMX: code.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1834) · [sljitLir.h:2494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2494) · [Адаптер LMX: code.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1834)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_2cd05aab0b797262).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2494 (sljit: sljit_set_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2494) · [Адаптер LMX: code.lm2:1834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1834)

- [`code\jit\sljit_set_context`](../../docs/core_catalog/bindings/code.lm2#L1238)

  compiler SLJIT имеет текущий context (который содержит размер локального стекового пространства, количество используемых регистров и т. д.), который инициализируется sljit_emit_enter. Некоторым function (например, sljit_emit_return) требуется этот context, чтобы иметь возможность генерировать соответствующий код. Однако некоторые фрагменты кода (скомпилированные отдельно) могут не иметь нормальной точки входа, поэтому их context неизвестен compiler.

  **Форма вызова [`sljit_set_context`](../../docs/core_catalog/bindings/code.lm2#L1238):**

  ```lm2
  code\jit\sljit\sljit_set_context(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  sljit_set_context и sljit_emit_enter имеют одинаковые argument, но sljit_set_context не генерирует никакого машинного кода.

  Примечание. Каждый вызов sljit_emit_enter и sljit_set_context перезаписывает предыдущий context.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (11)</summary>

  - [sljitNativeALPHA_64.c:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-835)
  - [sljitNativeARM_32.c:1464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1464)
  - [sljitNativeARM_64.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1456)
  - [sljitNativeARM_T2_32.c:1646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1646)
  - [sljitNativeLOONGARCH_64.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-1021)
  - [sljitNativeMIPS_common.c:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-1189)
  - [sljitNativePPC_common.c:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-1012)
  - [sljitNativeRISCV_common.c:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1310)
  - [sljitNativeS390X.c:1794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1794)
  - [sljitNativeX86_32.c:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-540)
  - [sljitNativeX86_64.c:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-641)

  </details>

  Источник: [sljitLir.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-941) · [Адаптер LMX: code.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210) · [sljitLir.h:954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-954) · [Адаптер LMX: code.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_0e16c90d30ed64b3).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:954 (sljit: sljit_set_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-954) · [Адаптер LMX: code.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210)

- [`code\jit\sljit_set_function_context`](../../docs/core_catalog/bindings/code.lm2#L866)

  Заполните argument context, используя адрес и function. Если func_ptr равен NULL, он не будет установлен в адрес context. Если addr равен NULL, адрес function также берется из pointer function.

  **Форма вызова [`sljit_set_function_context`](../../docs/core_catalog/bindings/code.lm2#L866):**

  ```lm2
  code\jit\sljit\sljit_set_function_context(input_func_ptr input_context input_addr input_func)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сдвиг > 0

  </details>

  **Реализация C:** [sljitNativePPC_common.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-295)

  Источник: [sljitNativePPC_common.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-270) · [sljitLir.h:2768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2768) · [Адаптер LMX: code.lm2:852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-852)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_97843b57a7cf1127).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2771 (sljit: sljit_set_function_context)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2771) · [Адаптер LMX: code.lm2:852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-852)

- [`code\jit\sljit_set_target`](../../docs/core_catalog/bindings/code.lm2#L1799)

  Установите адрес назначения перехода на эту метку.

  **Форма вызова [`sljit_set_target`](../../docs/core_catalog/bindings/code.lm2#L1799):**

  ```lm2
  code\jit\sljit\sljit_set_target(input_jump input_target)
  ```

  **Реализация C:** [sljitLir.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-639)

  Источник: [sljitLir.h:1918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1918) · [Адаптер LMX: code.lm2:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1791) · [sljitLir.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1919) · [Адаптер LMX: code.lm2:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1791)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_d811d6781fc64e0e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1919 (sljit: sljit_set_target)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1919) · [Адаптер LMX: code.lm2:1791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1791)

- [`code\jit\sljit_stack_resize`](../../docs/core_catalog/bindings/code.lm2#L1829)

  Может использоваться для увеличения (расширения) или уменьшения (сжатия) области стековой memory. Новое начальное местоположение внутри области memory stack передается в argument new_start. Если операция прошла успешно, возвращаемое значение содержит начальное местоположение. Это значение также устанавливается в стартовом field object stack. В случае ошибки object stack не изменяется, и возвращается значение NULL. function всегда завершается с ошибкой, если new_start меньше min_start или больше конечных field object stack.

  **Форма вызова [`sljit_stack_resize`](../../docs/core_catalog/bindings/code.lm2#L1829):**

  ```lm2
  code\jit\sljit\sljit_stack_resize(input_stack input_new_start input_extra_allocation)
  ```

  <a id="worked-capi_118ab28167165076"></a>
  **Пример на LMX · `sljit_stack_resize`**

  Соберём входные данные для `sljit_stack_resize` в одном описании метода.

  ```lm2
  ReadSljitStackResize:
      @code\jit\sljit\struct_sljit_stack: stack
      @code\jit\sljit\sljit_u8: new_start
      code\jit\sljit\sljit_uw: extra_allocation
      return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_u8_ptr_SLJIT_FUNC
      run:
          return: code\jit\sljit\sljit_stack_resize(stack new_start extra_allocation)
  ```

  При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_u8_ptr_SLJIT_FUNC`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда extra_allocation равен 0:
  Возвращаемое значение всегда равно new_start, если операция прошла успешно.

  Когда extra_allocation больше, чем 0:
  Возвращает новое место начала stack, если операция прошла успешно. Начальное местоположение вычисляется с использованием значения alignment, зависящего от allocator. Значение alignment всегда является степенью 2 (обычно равно размеру страницы операционной системы).

  alignUp(x): возвращает ((x + (alignment - 1)) & ~(alignment - 1))
  alignDown(x): возвращает (x & ~(alignment - 1))
  start_location: max(alignDown(alignUp(new_start) - extra_allocation), min_start)

  Примечание: min_start <= start_location <= new_start)

  </details>

  **Реализация C — варианты исходников:** [sljitUtils.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-227) · [sljitUtils.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitUtils.c&lang=ru#line-328)

  Источник: [sljitLir.h:2719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2719) · [Адаптер LMX: code.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1816) · [sljitLir.h:2743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2743) · [Адаптер LMX: code.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1816)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_118ab28167165076).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2743 (sljit: sljit_stack_resize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2743) · [Адаптер LMX: code.lm2:1816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1816)

- [`code\jit\sljit_emit_const`](../../docs/core_catalog/bindings/code.lm2#L1737)

  Сохраните значение, которое можно изменить во время выполнения. Константой можно управлять с помощью sljit_get_const_addr и sljit_set_const.

  **Форма вызова [`sljit_emit_const`](../../docs/core_catalog/bindings/code.lm2#L1737):**

  ```lm2
  code\jit\sljit\sljit_emit_const(input_compiler input_op input_dst input_dstw input_init_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  op должен быть SLJIT_MOV, SLJIT_MOV32, SLJIT_MOV_S32,
  SLJIT_MOV_U8, SLJIT_MOV32_U8

  Примечание: когда используется SLJIT_MOV_U8, а dst является регистром, init_value поддерживает значение 9 со знаком bit между [-256..255]

  Flags: - (не изменяет flag)

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:3531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-3531)
  - [sljitNativeARM_32.c:4846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-4846)
  - [sljitNativeARM_64.c:3715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-3715)
  - [sljitNativeARM_T2_32.c:4520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-4520)
  - [sljitNativeLOONGARCH_64.c:3998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-3998)
  - [sljitNativeMIPS_common.c:4510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-4510)
  - [sljitNativePPC_common.c:3382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-3382)
  - [sljitNativeRISCV_common.c:4729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-4729)
  - [sljitNativeS390X.c:4667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-4667)
  - [sljitNativeX86_common.c:5255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-5255)

  </details>

  Источник: [sljitLir.h:2440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2440) · [Адаптер LMX: code.lm2:1724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1724) · [sljitLir.h:2450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2450) · [Адаптер LMX: code.lm2:1724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1724)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_f8269fd3ab88345d).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2450 (sljit: sljit_emit_const)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2450) · [Адаптер LMX: code.lm2:1724](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1724)

- [`code\jit\sljit_emit_enter`](../../docs/core_catalog/bindings/code.lm2#L1223)

  local_size должен быть >= 0 и <= SLJIT_MAX_LOCAL_SIZE.

  **Форма вызова [`sljit_emit_enter`](../../docs/core_catalog/bindings/code.lm2#L1223):**

  ```lm2
  code\jit\sljit\sljit_emit_enter(input_compiler input_options input_arg_types input_scratches input_saveds input_local_size)
  ```

  <details>
  <summary>Реализация C — варианты исходников (11)</summary>

  - [sljitNativeALPHA_64.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-736)
  - [sljitNativeARM_32.c:1292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1292)
  - [sljitNativeARM_64.c:1274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-1274)
  - [sljitNativeARM_T2_32.c:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-1429)
  - [sljitNativeLOONGARCH_64.c:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-931)
  - [sljitNativeMIPS_common.c:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-976)
  - [sljitNativePPC_common.c:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-891)
  - [sljitNativeRISCV_common.c:1186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1186)
  - [sljitNativeS390X.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1691)
  - [sljitNativeX86_32.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-313)
  - [sljitNativeX86_64.c:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-456)

  </details>

  Источник: [sljitLir.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-934) · [Адаптер LMX: code.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210) · [sljitLir.h:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-937) · [Адаптер LMX: code.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b9e11618c06dbbf5).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:937 (sljit: sljit_emit_enter)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-937) · [Адаптер LMX: code.lm2:1210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1210)

- [`code\jit\sljit_emit_fset32`](../../docs/core_catalog/bindings/code.lm2#L1048)

  Устанавливает в регистр с плавающей запятой немедленное значение.

  **Форма вызова [`sljit_emit_fset32`](../../docs/core_catalog/bindings/code.lm2#L1048):**

  ```lm2
  code\jit\sljit\sljit_emit_fset32(input_compiler input_freg input_value)
  ```

  <details>
  <summary>Реализация C — варианты исходников (11)</summary>

  - [sljitNativeALPHA_64.c:2667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2667)
  - [sljitNativeARM_32.c:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3021)
  - [sljitNativeARM_64.c:2289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2289)
  - [sljitNativeARM_T2_32.c:2586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2586)
  - [sljitNativeLOONGARCH_64.c:2676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2676)
  - [sljitNativeMIPS_common.c:3360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-3360)
  - [sljitNativePPC_common.c:2482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-2482)
  - [sljitNativeRISCV_common.c:3348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-3348)
  - [sljitNativeS390X.c:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3616)
  - [sljitNativeX86_32.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1507)
  - [sljitNativeX86_64.c:1336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1336)

  </details>

  Источник: [sljitLir.h:1620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1620) · [Адаптер LMX: code.lm2:1038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1038) · [sljitLir.h:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1622) · [Адаптер LMX: code.lm2:1038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1038)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_a9ad0efac3ae5827).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1622 (sljit: sljit_emit_fset32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1622) · [Адаптер LMX: code.lm2:1038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1038)

- [`code\jit\sljit_emit_fset64`](../../docs/core_catalog/bindings/code.lm2#L1062)

  **Форма вызова [`sljit_emit_fset64`](../../docs/core_catalog/bindings/code.lm2#L1062):**

  ```lm2
  code\jit\sljit\sljit_emit_fset64(input_compiler input_freg input_value)
  ```

  <details>
  <summary>Реализация C — варианты исходников (14)</summary>

  - [sljitNativeALPHA_64.c:2687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-2687)
  - [sljitNativeARM_32.c:3053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-3053)
  - [sljitNativeARM_64.c:2317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-2317)
  - [sljitNativeARM_T2_32.c:2618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-2618)
  - [sljitNativeLOONGARCH_64.c:2696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-2696)
  - [sljitNativeMIPS_32.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_32.c&lang=ru#line-88)
  - [sljitNativeMIPS_64.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_64.c&lang=ru#line-148)
  - [sljitNativePPC_32.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_32.c&lang=ru#line-407)
  - [sljitNativePPC_64.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_64.c&lang=ru#line-671)
  - [sljitNativeRISCV_32.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_32.c&lang=ru#line-56)
  - [sljitNativeRISCV_64.c:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_64.c&lang=ru#line-201)
  - [sljitNativeS390X.c:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-3633)
  - [sljitNativeX86_32.c:1542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_32.c&lang=ru#line-1542)
  - [sljitNativeX86_64.c:1357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_64.c&lang=ru#line-1357)

  </details>

  Источник: [sljitLir.h:1624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1624) · [Адаптер LMX: code.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_6da5fc994adf04f6).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:1624 (sljit: sljit_emit_fset64)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-1624) · [Адаптер LMX: code.lm2:1053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1053)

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

- [`code\jit\sljit_alloc_memory`](../../docs/core_catalog/bindings/code.lm2#L968)

  Выделите небольшой объем memory.

  **Форма вызова [`sljit_alloc_memory`](../../docs/core_catalog/bindings/code.lm2#L968):**

  ```lm2
  code\jit\sljit\sljit_alloc_memory(input_compiler input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выделите небольшой объем memory. Размер должен быть <= 64 byte для битовой архитектуры 32 и <= 128 byte для битовой архитектуры 64. Область memory принадлежит compiler и освобождается sljit_free_compiler. Возвращаемый pointer выравнивается по sizeof(sljit_sw). Отлично подходит для выделения небольших блоков во время компиляции и не нужно беспокоиться об их освобождении. Размера достаточно, чтобы вместить не более pointer 16. Если размер находится за пределами диапазона, function вернет значение NULL. Однако это return value не указывает на то, что memory больше нет (не устанавливает текущий error code compiler в состояние нехватки memory).

  </details>

  **Реализация C:** [sljitLir.c:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-715)

  Источник: [sljitLir.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-690) · [Адаптер LMX: code.lm2:957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-957) · [sljitLir.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-699) · [Адаптер LMX: code.lm2:957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-957)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e89b0a52ecf8cbb8).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:699 (sljit: sljit_alloc_memory)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-699) · [Адаптер LMX: code.lm2:957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-957)

- [`code\jit\sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/code.lm2#L1993)

  Возвращает данные allocator, переданные в sljit_create_compiler.

  **Форма вызова [`sljit_compiler_get_allocator_data`](../../docs/core_catalog/bindings/code.lm2#L1993):**

  ```lm2
  code\jit\sljit\sljit_compiler_get_allocator_data(input_compiler)
  ```

  **Реализация в заголовке:** [sljitLir.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-702) · [Адаптер LMX: code.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

  Источник: [sljitLir.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-701) · [Адаптер LMX: code.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987) · [sljitLir.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-702) · [Адаптер LMX: code.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_fe7cf6c412eca20e).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:702 (sljit: sljit_compiler_get_allocator_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-702) · [Адаптер LMX: code.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

- [`code\jit\sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/code.lm2#L1998)

  **Форма вызова [`sljit_compiler_get_user_data`](../../docs/core_catalog/bindings/code.lm2#L1998):**

  ```lm2
  code\jit\sljit\sljit_compiler_get_user_data(input_compiler)
  ```

  **Реализация в заголовке:** [sljitLir.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-705) · [Адаптер LMX: code.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

  Источник: [sljitLir.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-705) · [Адаптер LMX: code.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b1e07e9c1248f388).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:705 (sljit: sljit_compiler_get_user_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-705) · [Адаптер LMX: code.lm2:1987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1987)

- [`code\jit\sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/code.lm2#L896)

  Устанавливает/получает пользовательские данные для compiler.

  **Форма вызова [`sljit_compiler_set_user_data`](../../docs/core_catalog/bindings/code.lm2#L896):**

  ```lm2
  code\jit\sljit\sljit_compiler_set_user_data(input_compiler input_user_data)
  ```

  **Реализация в заголовке:** [sljitLir.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-704) · [Адаптер LMX: code.lm2:889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-889)

  Источник: [sljitLir.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-703) · [Адаптер LMX: code.lm2:889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-889) · [sljitLir.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-704) · [Адаптер LMX: code.lm2:889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_48c07dc146d75ffa).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:704 (sljit: sljit_compiler_set_user_data)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-704) · [Адаптер LMX: code.lm2:889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-889)

- [`code\jit\sljit_compiler_verbose`](../../docs/core_catalog/bindings/code.lm2#L909)

  Передача NULL отключает подробную информацию.

  **Форма вызова [`sljit_compiler_verbose`](../../docs/core_catalog/bindings/code.lm2#L909):**

  ```lm2
  code\jit\sljit\sljit_compiler_verbose(input_compiler input_verbose)
  ```

  **Реализация C:** [sljitLir.c:1168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-1168)

  Источник: [sljitLir.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-708) · [Адаптер LMX: code.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-901) · [sljitLir.h:709](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-709) · [Адаптер LMX: code.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-901)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_06b5b0ec035a99da).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:709 (sljit: sljit_compiler_verbose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-709) · [Адаптер LMX: code.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-901)

- [`code\jit\sljit_create_compiler`](../../docs/core_catalog/bindings/code.lm2#L1940)

  Создает compiler SLJIT. allocator_data требуется некоторым специальным менеджерам memory. Этот pointer передается макросам SLJIT_MALLOC и SLJIT_FREE. Большинство allocator (в том числе и по умолчанию) игнорируют это значение, и рекомендуется передавать NULL в качестве фиктивного значения для allocator_data.

  **Форма вызова [`sljit_create_compiler`](../../docs/core_catalog/bindings/code.lm2#L1940):**

  ```lm2
  code\jit\sljit\sljit_create_compiler(input_allocator_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Возвращает NULL в случае неудачи.

  </details>

  **Реализация C:** [sljitLir.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-486)

  Источник: [sljitLir.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-663) · [Адаптер LMX: code.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1932) · [sljitLir.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-670) · [Адаптер LMX: code.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1932)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_a4af95035a7ed909).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:670 (sljit: sljit_create_compiler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-670) · [Адаптер LMX: code.lm2:1932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1932)

  <a id="scenario-more_systems_sljit_sum"></a>
  **Скомпилировать сложение двух аргументов в памяти**

  SLJIT создаёт машинный код во время работы программы. Опишем функцию с двумя целыми аргументами, сложением и возвратом результата.

  ```lm3
  include: "../bindings/code.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_sljit.lm2"

  MoreSystemsSljitSum:
      return: int
      run:
          @code\jit\sljit\struct_sljit_compiler: compiler := code\jit\sljit\sljit_create_compiler(0)
          Standard\assert(compiler != 0)
          Standard\assert(code\jit\sljit\sljit_emit_enter(compiler 0 SljitNative\MORE_SYSTEMS_SUM_SIGNATURE() 1 2 0) = SljitNative\SLJIT_SUCCESS())
          Standard\assert(code\jit\sljit\sljit_emit_op2(compiler SljitNative\SLJIT_ADD() SljitNative\SLJIT_R0() 0 SljitNative\SLJIT_S0() 0 SljitNative\SLJIT_S1() 0) = SljitNative\SLJIT_SUCCESS())
          Standard\assert(code\jit\sljit\sljit_emit_return(compiler SljitNative\SLJIT_MOV() SljitNative\SLJIT_R0() 0) = SljitNative\SLJIT_SUCCESS())
          @: machineCode := code\jit\sljit\sljit_generate_code(compiler 0 0)
          Standard\assert(machineCode != 0)
          code\jit\sljit\sljit_free_compiler(compiler)
          Standard\assert(SljitNative\callSum(machineCode 20 22) = 42)
          Standard\assert(SljitNative\callSum(machineCode, -3, 4) = 1)
          code\jit\sljit\sljit_free_code(machineCode 0)
          Standard\puts("JIT sums: 20 + 22 = 42; -3 + 4 = 1")
          return: 0
  ```

  Сгенерированный код вычисляет 20 + 22 = 42 и −3 + 4 = 1. Память компилятора и исполняемый код освобождаются отдельными вызовами.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sljit_sum.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_sljit_sum.lm3&lang=ru&ref=main#line-1)

- [`code\jit\sljit_deserialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L884)

  Создайте новый instance compiler из buffer, созданного sljit_serialize_compiler(). Если операция прошла успешно, возвращается новый instance compiler. В противном случае возвращаемое значение — NULL.

  **Форма вызова [`sljit_deserialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L884):**

  ```lm2
  code\jit\sljit\sljit_deserialize_compiler(input_buffer input_size input_options input_allocator_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buffer указывает на данные memory, выровненные по словам, которые были созданы с помощью sljit_serialize_compiler(). Размер — это размер в byte. Опции buffer должны быть 0
  allocator_data . укажите данные, специфичные для allocator, дополнительные сведения см. в sljit_create_compiler().

  Примечания:
  — Метки, назначенные переходам, восстанавливаются с соответствующей меткой в наборе меток, созданном десериализатором. Целевые address, присвоенные переходам, также восстанавливаются. Неинициализированные прыжки остаются неинициализированными.
  - После десериализации sljit_generate_code() выполняет
  не обязательно должна быть следующей операцией над возвращенным compiler, генерацию кода можно продолжить.
  Даже sljit_serialize_compiler() можно вызвать снова.
  — Если отладка включена, buffer без отладочной информации не могут быть десериализованы.

  </details>

  **Реализация C:** [sljitSerialize.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-323)

  Источник: [sljitLir.h:2637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2637) · [Адаптер LMX: code.lm2:871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-871) · [sljitLir.h:2661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2661) · [Адаптер LMX: code.lm2:871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-871)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_872a5a2a475c00bb).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2661 (sljit: sljit_deserialize_compiler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2661) · [Адаптер LMX: code.lm2:871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-871)

- [`code\jit\sljit_free_code`](../../docs/core_catalog/bindings/code.lm2#L1951)

  Бесплатный исполняемый код.

  **Форма вызова [`sljit_free_code`](../../docs/core_catalog/bindings/code.lm2#L1951):**

  ```lm2
  code\jit\sljit\sljit_free_code(input_code input_exec_allocator_data)
  ```

  **Реализация C:** [sljitLir.c:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-624)

  Источник: [sljitLir.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-733) · [Адаптер LMX: code.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1944) · [sljitLir.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-735) · [Адаптер LMX: code.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1944)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_9501204662de9933).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:735 (sljit: sljit_free_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-735) · [Адаптер LMX: code.lm2:1944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1944)

- [`code\jit\sljit_free_compiler`](../../docs/core_catalog/bindings/code.lm2#L1975)

  Освобождает все, кроме скомпилированного машинного кода.

  **Форма вызова [`sljit_free_compiler`](../../docs/core_catalog/bindings/code.lm2#L1975):**

  ```lm2
  code\jit\sljit\sljit_free_compiler(input_compiler)
  ```

  **Реализация C:** [sljitLir.c:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-591)

  Источник: [sljitLir.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-672) · [Адаптер LMX: code.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969) · [sljitLir.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-673) · [Адаптер LMX: code.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_7dfaf473734e3b73).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:673 (sljit: sljit_free_compiler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-673) · [Адаптер LMX: code.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969)

- [`code\jit\sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/code.lm2#L1917)

  Свободная неиспользуемая исполняемая memory. allocator сохраняет некоторую свободную memory, чтобы уменьшить количество выделений memory для исполняемых файлов OS. Это повышает производительность, поскольку такие вызовы являются дорогостоящими. Однако иногда желательно освободить все неиспользуемые области memory, например. до завершения работы приложения.

  **Форма вызова [`sljit_free_unused_memory_exec`](../../docs/core_catalog/bindings/code.lm2#L1917):**

  ```lm2
  code\jit\sljit\sljit_free_unused_memory_exec()
  ```

  **Реализация C — варианты исходников:** [sljitExecAllocatorCore.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitExecAllocatorCore.c&lang=ru#line-297) · [sljitWXExecAllocatorPosix.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorPosix.c&lang=ru#line-141) · [sljitWXExecAllocatorWindows.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2Fallocator_src%2FsljitWXExecAllocatorWindows.c&lang=ru#line-99)

  Источник: [sljitLir.h:2776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2776) · [Адаптер LMX: code.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1909) · [sljitLir.h:2781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2781) · [Адаптер LMX: code.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1909)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_56bef411404977c5).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2781 (sljit: sljit_free_unused_memory_exec)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2781) · [Адаптер LMX: code.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1909)

- [`code\jit\sljit_generate_code`](../../docs/core_catalog/bindings/code.lm2#L997)

  Создайте исполняемый код из stream инструкций. Это последний шаг генерации кода, и после этого вызова больше никаких инструкций выдаваться не может.

  **Форма вызова [`sljit_generate_code`](../../docs/core_catalog/bindings/code.lm2#L997):**

  ```lm2
  code\jit\sljit\sljit_generate_code(input_compiler input_options input_exec_allocator_data)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  опции — это комбинация bit SLJIT_GENERATE_CODE_*. exec_allocator_data передается function SLJIT_MALLOC_EXEC и SLJIT_MALLOC_FREE.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-440)
  - [sljitNativeARM_32.c:865](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-865)
  - [sljitNativeARM_64.c:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-519)
  - [sljitNativeARM_T2_32.c:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-611)
  - [sljitNativeLOONGARCH_64.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-687)
  - [sljitNativeMIPS_common.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-733)
  - [sljitNativePPC_common.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-609)
  - [sljitNativeRISCV_common.c:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-911)
  - [sljitNativeS390X.c:1406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1406)
  - [sljitNativeX86_common.c:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-919)

  </details>

  Источник: [sljitLir.h:724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-724) · [Адаптер LMX: code.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-986) · [sljitLir.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-731) · [Адаптер LMX: code.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-986)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_19caaac27d8c7c51).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:731 (sljit: sljit_generate_code)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-731) · [Адаптер LMX: code.lm2:986](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-986)

- [`code\jit\sljit_get_compiler_error`](../../docs/core_catalog/bindings/code.lm2#L2050)

  Возвращает текущий error code. Если возникает ошибка, будущие вызовы, использующие тот же argument compiler, возвращаются раньше с тем же error code. Таким образом, нет необходимости проверять ошибку после каждого вызова, достаточно сделать это после компиляции кода. Удаление этих проверок повышает производительность процесса компиляции.

  **Форма вызова [`sljit_get_compiler_error`](../../docs/core_catalog/bindings/code.lm2#L2050):**

  ```lm2
  code\jit\sljit\sljit_get_compiler_error(input_compiler)
  ```

  **Реализация в заголовке:** [sljitLir.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-680) · [Адаптер LMX: code.lm2:2042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2042)

  Источник: [sljitLir.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-675) · [Адаптер LMX: code.lm2:2042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2042) · [sljitLir.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-680) · [Адаптер LMX: code.lm2:2042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b9a63a4225f0c477).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:680 (sljit: sljit_get_compiler_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-680) · [Адаптер LMX: code.lm2:2042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2042)

- [`code\jit\sljit_get_executable_offset`](../../docs/core_catalog/bindings/code.lm2#L2063)

  Когда используется защищенный allocator исполняемых файлов, код JIT сопоставляется дважды.

  **Форма вызова [`sljit_get_executable_offset`](../../docs/core_catalog/bindings/code.lm2#L2063):**

  ```lm2
  code\jit\sljit\sljit_get_executable_offset(input_compiler)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Когда используется защищенный allocator исполняемых файлов, код JIT сопоставляется дважды. Первое сопоставление имеет разрешения на чтение/запись, а второе сопоставление имеет разрешения на чтение/исполнение. Эта function возвращает относительное offset исполняемого сопоставления, используя записываемое сопоставление в качестве основы после успешной генерации машинного кода. Возвращаемое значение всегда равно 0 для обычного allocator исполняемых файлов, поскольку он использует только одно сопоставление с разрешениями на чтение/запись/исполнение. Для динамических модификаций кода требуется это значение.

  Перед успешной генерацией кода эта function возвращает 0.

  </details>

  **Реализация в заголовке:** [sljitLir.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-746) · [Адаптер LMX: code.lm2:2054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2054)

  Источник: [sljitLir.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-737) · [Адаптер LMX: code.lm2:2054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2054) · [sljitLir.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-746) · [Адаптер LMX: code.lm2:2054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2054)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_37f7766a0f632dd7).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:746 (sljit: sljit_get_executable_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-746) · [Адаптер LMX: code.lm2:2054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2054)

- [`code\jit\sljit_get_generated_code_size`](../../docs/core_catalog/bindings/code.lm2#L2074)

  С помощью этой function можно получить информацию о потреблении исполняемой memory сгенерированного кода. Возвращаемое значение можно использовать в статистических целях.

  **Форма вызова [`sljit_get_generated_code_size`](../../docs/core_catalog/bindings/code.lm2#L2074):**

  ```lm2
  code\jit\sljit\sljit_get_generated_code_size(input_compiler)
  ```

  <a id="worked-capi_406080f344b99a1e"></a>
  **Пример на LMX · `sljit_get_generated_code_size`**

  Соберём входные данные для `sljit_get_generated_code_size` в одном описании метода.

  ```lm2
  ReadSljitGetGeneratedCodeSize:
      @code\jit\sljit\struct_sljit_compiler: compiler
      return: code\jit\sljit\sljit_uw
      run:
          return: code\jit\sljit\sljit_get_generated_code_size(compiler)
  ```

  При вызове `run` получим значение типа `sljit_uw`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Перед успешной генерацией кода эта function возвращает 0.

  </details>

  **Реализация в заголовке:** [sljitLir.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-752) · [Адаптер LMX: code.lm2:2067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2067)

  Источник: [sljitLir.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-748) · [Адаптер LMX: code.lm2:2067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2067) · [sljitLir.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-752) · [Адаптер LMX: code.lm2:2067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2067)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_406080f344b99a1e).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:752 (sljit: sljit_get_generated_code_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-752) · [Адаптер LMX: code.lm2:2067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2067)

- [`code\jit\sljit_serialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L1014)

  Сериализуйте внутреннюю structure compiler в buffer. Если сериализация прошла успешно, возвращаемое значение представляет собой вновь выделенный buffer, который выделяется memory allocator, назначенным compiler. В противном случае возвращаемое значение — NULL. В отличие от sljit_generate_code(), сериализация не изменяет внутреннее состояние compiler, поэтому генерацию кода можно продолжить.

  **Форма вызова [`sljit_serialize_compiler`](../../docs/core_catalog/bindings/code.lm2#L1014):**

  ```lm2
  code\jit\sljit\sljit_serialize_compiler(input_compiler input_options input_size)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  параметры должны быть комбинацией bit параметра SLJIT_SERIALIZE_*. Размер — это выходной argument, который устанавливается в байтовый размер buffer результата, если операция прошла успешно.

  Примечания:
  - Эта function полезна для предварительной компиляции (AOT).
  - Возвращенный buffer должен быть позже освобожден вызывающей стороной.
  Для этой цели подходит макрос SLJIT_FREE():
  SLJIT_FREE(returned_buffer, sljit_get_allocator_data(compiler))
  - memory, выделенная sljit_alloc_memory(), не сериализуется.
  - type возвращаемого buffer — sljit_uw*, чтобы подчеркнуть, что buffer выровнен по словам. Однако выходной argument 'size' содержит размер в byte, поэтому это значение всегда делится на sizeof(sljit_uw).

  </details>

  **Реализация C:** [sljitSerialize.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitSerialize.c&lang=ru#line-129)

  Источник: [sljitLir.h:2612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2612) · [Адаптер LMX: code.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1002) · [sljitLir.h:2634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2634) · [Адаптер LMX: code.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1002)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_e2201e439a5d8198).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2634 (sljit: sljit_serialize_compiler)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2634) · [Адаптер LMX: code.lm2:1002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1002)

- [`code\jit\sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/code.lm2#L1983)

  Устанавливает error code compiler SLJIT_ERR_ALLOC_FAILED, за исключением случаев, когда ошибка была обнаружена ранее. После установки error code compiler ведет себя так, как если бы ошибка выделения произошла во время вызова function SLJIT. Это может значительно упростить проверку ошибок, поскольку достаточно проверить состояние compiler после компиляции кода.

  **Форма вызова [`sljit_set_compiler_memory_error`](../../docs/core_catalog/bindings/code.lm2#L1983):**

  ```lm2
  code\jit\sljit\sljit_set_compiler_memory_error(input_compiler)
  ```

  **Реализация C:** [sljitLir.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-618)

  Источник: [sljitLir.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-682) · [Адаптер LMX: code.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969) · [sljitLir.h:688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-688) · [Адаптер LMX: code.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_7c032810fffdca05).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:688 (sljit: sljit_set_compiler_memory_error)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-688) · [Адаптер LMX: code.lm2:1969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1969)

<a id="example-capi_b9a63a4225f0c477"></a>
### Пример на LMX · `sljit_get_compiler_error`

Создадим компилятор SLJIT и убедимся, что получили действительный указатель. Перед выводом первой инструкции прочитаем код ошибки.

```lm2
ReadyToCompile:
    @code\jit\sljit\struct_sljit_compiler: compiler
    return: int
    run:
        code\jit\sljit\sljit_s32: status := code\jit\sljit\sljit_get_compiler_error(compiler)
        return: status = 0
```

У только что созданного компилятора код равен нулю. Если код иной, продолжать генерацию нельзя.

[`sljit_get_compiler_error`](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_b9a63a4225f0c477) · [Исходные данные](../../docs/core_catalog/bindings/base_sljit.help.lm2#L54) · [Проверка вызова](../../docs/core_catalog/bindings/base_sljit.help.lm2#L68)

**Практические примеры**

- [Скомпилировать сложение двух аргументов в памяти](../../docs/core_catalog/bindings/help/base_sljit.ru.md#scenario-more_systems_sljit_sum)

<a id="purpose-configuration"></a>
## Возможности и диагностика

Проверяйте состояние компилятора и поддержку нужных инструкций перед использованием выбранного варианта кода.

| Аргументы | Назначение и применение |
| --- | --- |
| `type`, `feature_type` | `type` выбирает сравнение для cmp_info; `feature_type` — свойство CPU для has_cpu_feature. `get_platform_name` вызывается без аргументов и возвращает имя платформы. |
| `compiler`, `current_flags` | `set_current_flags` сообщает `compiler`, какие flags уже установлены перед следующим использованием. |
| `addr`, `size`, `executable_offset` | Адрес и размер в байтах выбирают буфер только для чтения; `executable_offset` связывает записываемое и исполняемое отображения. Пара start_writing → end_writing разрешает изменение одного буфера за раз. |

- [`code\jit\sljit_cmp_info`](../../docs/core_catalog/bindings/code.lm2#L2261)

  Если type находится между SLJIT_ORDERED_EQUAL и SLJIT_ORDERED_LESS_EQUAL, sljit_cmp_info , возвращается: ноль — если процессор поддерживает type сравнения с плавающей запятой один — если для сравнения требуется две машинные инструкции два — если для сравнения требуется более двух машинных инструкций

  **Форма вызова [`sljit_cmp_info`](../../docs/core_catalog/bindings/code.lm2#L2261):**

  ```lm2
  code\jit\sljit\sljit_cmp_info(input_type)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Если результат ненулевой, рекомендуется избегать использования указанного type сравнения, если это легко сделать.

  В противном случае он возвращает ноль.

  </details>

  <details>
  <summary>Реализация C — варианты исходников (9)</summary>

  - [sljitLir.c:3652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3652)
  - [sljitNativeALPHA_64.c:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-608)
  - [sljitNativeARM_64.c:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-667)
  - [sljitNativeLOONGARCH_64.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-860)
  - [sljitNativeMIPS_common.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-921)
  - [sljitNativePPC_common.c:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-805)
  - [sljitNativeRISCV_common.c:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1113)
  - [sljitNativeS390X.c:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1681)
  - [sljitNativeX86_common.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1103)

  </details>

  Источник: [sljitLir.h:818](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-818) · [Адаптер LMX: code.lm2:2253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2253) · [sljitLir.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-828) · [Адаптер LMX: code.lm2:2253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_242972bdfcc2c16c).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:828 (sljit: sljit_cmp_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-828) · [Адаптер LMX: code.lm2:2253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2253)

- [`code\jit\sljit_get_platform_name`](../../docs/core_catalog/bindings/code.lm2#L1927)

  Получите удобочитаемое имя платформы. Может быть полезно на таких платформах, как ARM, где function ARM и Thumb2 могут быть смешаны, и полезно знать type генератора кода.

  **Форма вызова [`sljit_get_platform_name`](../../docs/core_catalog/bindings/code.lm2#L1927):**

  ```lm2
  code\jit\sljit\sljit_get_platform_name()
  ```

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-33)
  - [sljitNativeARM_32.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-33)
  - [sljitNativeARM_64.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-33)
  - [sljitNativeARM_T2_32.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-27)
  - [sljitNativeLOONGARCH_64.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-27)
  - [sljitNativeMIPS_common.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-38)
  - [sljitNativePPC_common.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-27)
  - [sljitNativeRISCV_common.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-157)
  - [sljitNativeS390X.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-36)
  - [sljitNativeX86_common.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-27)

  </details>

  Источник: [sljitLir.h:2668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2668) · [Адаптер LMX: code.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1920) · [sljitLir.h:2671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2671) · [Адаптер LMX: code.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_33ffb3378d7e33f7).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2671 (sljit: sljit_get_platform_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2671) · [Адаптер LMX: code.lm2:1920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1920)

- [`code\jit\sljit_has_cpu_feature`](../../docs/core_catalog/bindings/code.lm2#L2237)

  **Форма вызова [`sljit_has_cpu_feature`](../../docs/core_catalog/bindings/code.lm2#L2237):**

  ```lm2
  code\jit\sljit\sljit_has_cpu_feature(input_feature_type)
  ```

  <a id="worked-capi_fa5718aae5b7d38b"></a>
  **Пример на LMX · `sljit_has_cpu_feature`**

  Соберём входные данные для `sljit_has_cpu_feature` в одном описании метода.

  ```lm2
  ReadSljitHasCpuFeature:
      code\jit\sljit\sljit_s32: feature_type
      return: code\jit\sljit\SLJIT_API_FUNC_ATTRIBUTE_sljit_s32
      run:
          return: code\jit\sljit\sljit_has_cpu_feature(feature_type)
  ```

  При вызове `run` получим значение типа `SLJIT_API_FUNC_ATTRIBUTE_sljit_s32`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Реализация C — варианты исходников (10)</summary>

  - [sljitNativeALPHA_64.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeALPHA_64.c&lang=ru#line-574)
  - [sljitNativeARM_32.c:1164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_32.c&lang=ru#line-1164)
  - [sljitNativeARM_64.c:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_64.c&lang=ru#line-638)
  - [sljitNativeARM_T2_32.c:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeARM_T2_32.c&lang=ru#line-733)
  - [sljitNativeLOONGARCH_64.c:826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeLOONGARCH_64.c&lang=ru#line-826)
  - [sljitNativeMIPS_common.c:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeMIPS_common.c&lang=ru#line-880)
  - [sljitNativePPC_common.c:772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativePPC_common.c&lang=ru#line-772)
  - [sljitNativeRISCV_common.c:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeRISCV_common.c&lang=ru#line-1079)
  - [sljitNativeS390X.c:1650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeS390X.c&lang=ru#line-1650)
  - [sljitNativeX86_common.c:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitNativeX86_common.c&lang=ru#line-1032)

  </details>

  Источник: [sljitLir.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-816) · [Адаптер LMX: code.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2232)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_fa5718aae5b7d38b).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:816 (sljit: sljit_has_cpu_feature)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-816) · [Адаптер LMX: code.lm2:2232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-2232)

- [`code\jit\sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/code.lm2#L1890)

  **Форма вызова [`sljit_read_only_buffer_end_writing`](../../docs/core_catalog/bindings/code.lm2#L1890):**

  ```lm2
  code\jit\sljit\sljit_read_only_buffer_end_writing(input_addr input_size input_executable_offset)
  ```

  **Реализация C:** [sljitLir.c:3918](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3918)

  Источник: [sljitLir.h:2499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2499) · [Адаптер LMX: code.lm2:1881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1881)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_a79ca1cd787517cf).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2499 (sljit: sljit_read_only_buffer_end_writing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2499) · [Адаптер LMX: code.lm2:1881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1881)

- [`code\jit\sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/code.lm2#L1905)

  Одновременно доступен для записи только один buffer, поэтому sljit_read_only_buffer_end_writing() необходимо вызвать перед повторным вызовом sljit_read_only_buffer_start_writing().

  **Форма вызова [`sljit_read_only_buffer_start_writing`](../../docs/core_catalog/bindings/code.lm2#L1905):**

  ```lm2
  code\jit\sljit\sljit_read_only_buffer_start_writing(input_addr input_size input_executable_offset)
  ```

  **Реализация C:** [sljitLir.c:3909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-3909)

  Источник: [sljitLir.h:2496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2496) · [Адаптер LMX: code.lm2:1894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1894) · [sljitLir.h:2498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2498) · [Адаптер LMX: code.lm2:1894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1894)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_ce2eda03dea317c4).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2498 (sljit: sljit_read_only_buffer_start_writing)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2498) · [Адаптер LMX: code.lm2:1894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-1894)

- [`code\jit\sljit_set_current_flags`](../../docs/core_catalog/bindings/code.lm2#L940)

  Определите доступные на данный момент flag состояния CPU. Обычно он используется после операций sljit_emit_label или sljit_emit_op_custom, чтобы определить, какие flag состояния CPU доступны.

  **Форма вызова [`sljit_set_current_flags`](../../docs/core_catalog/bindings/code.lm2#L940):**

  ```lm2
  code\jit\sljit\sljit_set_current_flags(input_compiler input_current_flags)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  current_flags должен быть допустимой комбинацией констант SLJIT_SET_* и SLJIT_CURRENT_FLAGS_*.

  </details>

  **Реализация C:** [sljitLir.c:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.c&lang=ru#line-650)

  Источник: [sljitLir.h:2558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2558) · [Адаптер LMX: code.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-930) · [sljitLir.h:2565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2565) · [Адаптер LMX: code.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-930)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sljit.ru.md#method-capi_bfc39a8d1d233241).

  **По теме:** [DevDocs: Функции: справочник C](https://devdocs.io/c/language/functions) · [Википедия: JIT-компиляция](https://ru.wikipedia.org/wiki/JIT-%D0%BA%D0%BE%D0%BC%D0%BF%D0%B8%D0%BB%D1%8F%D1%86%D0%B8%D1%8F) · [Исходник C: sljitLir.h:2565 (sljit: sljit_set_current_flags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsljit%2Fsljit_src%2FsljitLir.h&lang=ru#line-2565) · [Адаптер LMX: code.lm2:930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcode.lm2&lang=ru#line-930)

[Все группы операторов](../operators.ru.md)
