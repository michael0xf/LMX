# Примеры для mac-haiku: замер времени и `c.printf` с дробным числом. Только чтение.

## 1. `c.clock_gettime(c.CLOCK_MONOTONIC, …)`

**Не найдено.** Во всех `lmx-dev/kernel-3/tests/`, `lmx-dev/kernel-3/programs/`, `dev/k3-work/mac/` и `lmx-dev/libraries/` по `clock_gettime` и `CLOCK_MONOTONIC` совпадений нет.

Ближайшие рабочие примеры (с замером и объявлением структуры времени):

### 1a. Замер `c.clock()` и печать через `c.printf` — `dev/k3-work/mac/native-measure/native_cost.lm2`
- строки 1–3 — `include: "<stddef.h>"`, `include: "<time.h>"`, `include: "<stdio.h>"`.
- строки 17–18:
  ```
          began :c.clock_t c.clock()
          i :size_t 0U
          while: i < count
  ```
- строки 23 и 29: `put :c.clock_t c.clock()`, `found :c.clock_t c.clock()`.
- строка 30: `c.printf("entries %zu: put %ld us, one look-up of each %ld us\n" count (cast: (long) ((put - began) * 1000000 / c.CLOCKS_PER_SEC)) ...)`.
Это `c.clock()`, не `clock_gettime`; время берётся как `c.clock_t` и делится на `c.CLOCKS_PER_SEC`.

### 1b. Объявление структуры времени и передача её в C по адресу — `lmx-dev/kernel-3/tests/zeroed_object.lm2`
- строка 4: `include: "<time.h>"`.
- строка 20: `t :c.timespec sys.c\zero(c.timespec)` — структура `timespec`, объявлена как поле C-типа, обнулена через `sys.c\zero`.
- строка 22: `c.timespec: u := sys.c\zero(c.timespec)` — та же структура в другой записи объявления.
- строка 27: `wrong :int c.memcmp(@t @z sizeof(c.timespec)) != 0` — адрес структуры передаётся C через `@t`, размер через `sizeof(c.timespec)`.
Это тот же способ передать структуру в C, каким пойдёт `clock_gettime(c.CLOCK_MONOTONIC, @t)`.

## 2. `c.printf` с дробным числом (%f или %g)

Примеры с `%g` и `%f`:

### 2a. `lmx-dev/kernel-3/tests/c_call_printf_double.lm2` (строки 10–14)
```
        d :double 2.5
        f :float 1.5
        c.printf("%g\n" d)
        c.printf("%g %g\n" f 1.5)
        n :int c.printf("%g\n" 0.25)
```
Три строки контекста: строка 10 — `d :double 2.5`, 11 — `f :float 1.5`, 12 — `c.printf("%g\n" d)`. Программа печатает результат через C (тест проверяет, что вызов даёт значение). Оговорка из шапки файла (строки 4–5): до того, как интерпретатор выдаёт значение `c.*`-вызова, прогон отказывает.

### 2b. `lmx-dev/kernel-3/tests/printf_forms.lm2` (строки 3, 12, 13)
```
include: "<time.h>"
...
            c.printf("%ld|%lld|%zu|%f|%p|%5s|%c|%%|\n" 7L 8LL 9U 1.5 (cast: (@) 0) "ab" 'z')
            c.printf("%*d|%-*.*f|%x|%+05d|\n" 6 42 -8 2 3.14159 255U 42)
```
Дробное число `1.5` и `3.14159` с `%f`. Отличие от 2a: здесь проверяется набор форм, не значение.

### 2c. `lmx-dev/kernel-3/tests/decimal_fold_quantum.lm2` (строки 64–68)
```
        if: whole != 4 || wide != 1.5
            c.printf("another TYPE: %d %g\n" whole wide)
            bad := bad + 1
        c.printf("bad %d\n" bad)
```
Строка 68 — `%g` с дробным `wide :double 1.25 + 0.25`.

## 3. Что сказать mac-haiku

- Для `clock_gettime` в LMX-источниках примера нет. Ближайший рабочий — `c.clock()` в `native_cost.lm2` (строки 17–30): там же `<time.h>` и печать через `c.printf`.
- Для печати дробного числа рабочие примеры — 2a (`%g`) и 2b (`%f`).
- Для структуры времени в C-вызове — `zeroed_object.lm2:20` и `:27`.
