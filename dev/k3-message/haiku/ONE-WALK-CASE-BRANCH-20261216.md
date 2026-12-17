# F3' — запись `case_branch_structures` снята с Binding (приёмка одного прохода)

Решение Opus от 16 декабря 2026: Binding заменяется одним проходом (one walk). Ядро само не пишет `case:` (в `kernel-3/kernel` нет ни одного такого модификатора), поэтому ремонт Binding для этой записи не начат. Запись удалена из `kernel-3/tests/binding-reference.txt` и из зеркал; здесь она принимается проходом. Исполнитель: Sonnet.

## Правило

Источник: `docs/spec/LMX_semantics.en.md`, якорь `choose-type-branch`, строки 909–944, правило `types.choose` («`case` branches and implementation selection»), статус normative. Цитата:

> The `case` modifier applies only to its direct children: `double:` and `float:` here are ordinary branch Structures, not variable groups. Their nested `x :double` and `x :float` remain argument declarations.

Из правила: прямые дети `case:` — обычные ветви-Structure, их вложенные объявления остаются объявлениями аргументов. Правило называет `x :double` и `x :float`; три остальные ветви записи (`lmx:`, `type:`, `length:`) того же вида и читаются так же.

## Источник записи (365 байт)

```text
probe:
    case:
        double:
            x :double
            return: double
        float:
            x :float
            return: float
        lmx:
            y :int 2
            return: int
        type:
            z :int 3
            return: int
        length:
            w :int 4
            return: int
    return: int
    run:
        return: 0
```

## Ожидаемые строки (236 байт)

Ожидаемое по правилу: пять объявлений аргументов, по одному на ветвь, в порядке источника.

```text
declaration x :double -> variable input 0 0 0 0
declaration x :float -> variable input 0 0 1 0
declaration y :int 2 -> variable input 0 0 2 0
declaration z :int 3 -> variable input 0 0 3 0
declaration w :int 4 -> variable input 0 0 4 0
```

Числа после `input` — нумерация из F3 (порядковый номер среди аргументов `probe`). Правило их не задаёт; проход подтверждает их своим правилом счёта.

## Наблюдение на F3' (gate 16 декабря, 523b97670)

Binding: `diag outcome 0`, `diag refusal rule set 0`, `diag used 0`; строк не записано. Ожидалось пять строк выше. Расхождение зафиксировано, ремонт не начат.

## Что осталось в F3'

- Переименования `case:` → `checks:` в `tests/binding_name_fault.lm2` и `tests/lower_case.lm2` сохранены (решение Opus: они верны по правилу).
- Прочие правки Binding (квадратные шаги, написания TYPE, записи слов) не затронуты.

## Typing cases moved from typing-reference.txt (16 Dec, Opus)
Opus, 16 Dec: the seven named and automatic-TYPE typing cases leave the old Typing reference. Binding, typing and their rules are carried into the one walk; each case keeps its source, its expected lines and its rule. The observed lines are the typing native of 69bf5dfe9 (rc 3, the seven failures). RULE: ruling B/C of Opus (a named automatic TYPE is taken by its label; an automatic input takes no position). The quotation at semantics section 6.1, line 605, was not found in docs/spec/LMX_semantics.en.md at origin main (line 605 is blank there, and the labels rule is fn-public-labels, lines 1783-1813), so the exact quotation is pending from Opus; no wording is invented here.

### named_actuals_out_of_order

Source (155 bytes):

```text
Mixed:
    Kind :lmx
    Kind: a
    double: d
    return: Kind
    m:
        return: a
probe:
    return: int
    run:
        Mixed\m(d := 3.5, a := 2)
```

Expected lines (194 bytes):

```text
list code
  (\ Mixed<?> m:<int>)<int>
list frame m
  (d := 3.5)<double> => d value 3.5
  (a := 2)<int> => a value 2
list group
  (:= d<?> 3.5<double>)<double>
list group
  (:= a<?> 2<int>)<int>
```

Observed on 69bf5dfe9:

```text
list code
  (\ Mixed<?> m:<?>)<?>
list frame m
  (d := 3.5)<double> => d value 3.5
  (a := 2)<int> => a value 2
list group
  (:= d<?> 3.5<double>)<double>
list group
  (:= a<?> 2<int>)<int>
```

### percent_call_common_type

Source (323 bytes):

```text
Forms:
    binary:
        left :int 1
        right :int 1
sys.operators:
    item_1:
        operation :@ @(Percent\addPercent)
        template :lmx @(Forms\binary)
Percent:
    T :lmx
    T: left right
    return: T
    addPercent:
        return: left
probe:
    return: int
    run:
        Percent\addPercent(200 5)
```

Expected lines (108 bytes):

```text
list code
  (\ Percent<?> addPercent:<int>)<int>
list frame addPercent
  200<int> => left
  5<int> => right
```

Observed on 69bf5dfe9:

```text
list code
  (\ Percent<?> addPercent:<int>)<int>
list frame addPercent
  200<int> => T
  5<int> => left
```

### named_actuals_in_order

Source (155 bytes):

```text
Mixed:
    Kind :lmx
    Kind: a
    double: d
    return: Kind
    m:
        return: a
probe:
    return: int
    run:
        Mixed\m(a := 2, d := 3.5)
```

Expected lines (194 bytes):

```text
list code
  (\ Mixed<?> m:<int>)<int>
list frame m
  (a := 2)<int> => a value 2
  (d := 3.5)<double> => d value 3.5
list group
  (:= a<?> 2<int>)<int>
list group
  (:= d<?> 3.5<double>)<double>
```

Observed on 69bf5dfe9:

```text
list code
  (\ Mixed<?> m:<?>)<?>
list frame m
  (a := 2)<int> => a value 2
  (d := 3.5)<double> => d value 3.5
list group
  (:= a<?> 2<int>)<int>
list group
  (:= d<?> 3.5<double>)<double>
```

### named_actual_only_a

Source (145 bytes):

```text
Mixed:
    Kind :lmx
    Kind: a
    double: d
    return: Kind
    m:
        return: a
probe:
    return: int
    run:
        Mixed\m(a := 2)
```

Expected lines (88 bytes):

```text
list code
  (\ Mixed<?> m:<int>)<int>
list frame m
  (:= a<?> 2<int>)<int> => a value 2
```

Observed on 69bf5dfe9:

```text
list code
  (\ Mixed<?> m:<?>)<?>
list frame m
  (:= a<?> 2<int>)<int> => a value 2
```

### named_actual_only_d

Source (147 bytes):

```text
Mixed:
    Kind :lmx
    Kind: a
    double: d
    return: Kind
    m:
        return: a
probe:
    return: int
    run:
        Mixed\m(d := 3.5)
```

Expected lines (18 bytes):

```text
refused E24 1 1 2
```

Observed on 69bf5dfe9:

```text
list code
  (\ Mixed<?> m:<?>)<?>
list frame m
  (:= d<?> 3.5<double>)<double> => d value 3.5
```

### named_actual_by_type

Source (160 bytes):

```text
Mixed:
    Kind :lmx
    Kind: a
    double: d
    return: Kind
    m:
        return: a
probe:
    return: int
    run:
        Mixed\m(d := 3.5, Kind := int)
```

Expected lines (214 bytes):

```text
list code
  (\ Mixed<?> m:<int>)<int>
list frame m
  (d := 3.5)<double> => d value 3.5
  (Kind := int)<int> => Kind value int
list group
  (:= d<?> 3.5<double>)<double>
list group
  (:= Kind<?> int<TYPE int>)<int>
```

Observed on 69bf5dfe9:

```text
refused E7 1 1 2 1 1
```

### named_actual_by_type_call

Source (177 bytes):

```text
Mixed:
    Kind :lmx
    Kind: a
    double: d
    return: Kind
    m:
        return: a
probe:
    x :int 2
    return: int
    run:
        Mixed\m(d := 3.5, Kind := type(x))
```

Expected lines (228 bytes):

```text
list code
  (\ Mixed<?> m:<int>)<int>
list frame m
  (d := 3.5)<double> => d value 3.5
  (Kind := type(x))<lmx> => Kind value (type x)
list group
  (:= d<?> 3.5<double>)<double>
list group
  (:= Kind<?> (type x<int>)<lmx>)<lmx>
```

Observed on 69bf5dfe9:

```text
list code
  (\ Mixed<?> m:<lmx>)<lmx>
list frame m
  (d := 3.5)<double> => d value 3.5
  (Kind := type(x))<lmx> => Kind value type:
list group
  (:= d<?> 3.5<double>)<double>
list group
  (:= Kind<?> type:<lmx>)<lmx>
list frame type
  x<int>
```

## Author-required case: a dotted system name without include (lower_run, 16 Dec, Opus)

The author's requirement, relayed by Opus on 16 December: «Если вы в ядре напишите точку и не сделаете include это должно работать и надо на это тест» (if you write a dot in the kernel and do not make an include, it must work, and there must be a test for it). The case moves here from tests/lower-run-reference.txt, where it stood as F3's own record (added by the F3 squash 49319310b). The one walk takes the dotted system name, since its binding question is Binding's (the sys.NAME rule).

Source (65 bytes):

```text
probe:
    return: int
    run:
        return: sys.alignof(int)
```

Expected result: 4.

Observed on 14917aef2 (lower_run output, then the compile check of run_probes.py): the generated C keeps the dotted name as text, so it does not compile:

```text
sys_dotted_alignof_value_without_include: C COMPILATION FAILED (3 warnings)
C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\036f2e31-6780-4712-923b-0ed525b978e4\scratchpad\lower_run_check\work_final\sys_dotted_alignof_value_without_include.c: In function 'l_probe_run_cd9e3a0454a23f30':
C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\036f2e31-6780-4712-923b-0ed525b978e4\scratchpad\lower_run_check\work_final\sys_dotted_alignof_value_without_include.c:21:12: error: 'sys' undeclared (first use in this function)
C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\036f2e31-6780-4712-923b-0ed525b978e4\scratchpad\lower_run_check\work_final\sys_dotted_alignof_value_without_include.c:21:12: note: each undeclared identifier is reported only once for each function it appears in
C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\036f2e31-6780-4712-923b-0ed525b978e4\scratchpad\lower_run_check\work_final\sys_dotted_alignof_value_without_include.c:21:24: error: expected expression before 'int'
C:\Users\mtkra\AppData\Local\Temp\claude\6d92abb4660ab27f\036f2e31-6780-4712-923b-0ed525b978e4\scratchpad\lower_run_check\work_final\sys_dotted_alignof_value_without_include.c:19:47: warning: unused parameter 'lm_e' [-Wunused-parameter]
```

Generated C of this case, as lower_run printed it:

```text
=== run
sys_dotted_alignof_value_without_include
expected 4
=== c
/* generated by l1trans from probe.lm2 */

#include <string.h>
typedef struct Ctx Ctx;
typedef struct S_l_probe_f97691246db266f1 S_l_probe_f97691246db266f1;

struct Ctx {
    void ** cells;
};

struct S_l_probe_f97691246db266f1 {
    int result;
};

static int l_probe_run_cd9e3a0454a23f30(Ctx * lm_e, S_l_probe_f97691246db266f1 * lm_s);
static void l_LmEntry_l_probe_run_cd9e3a0454a23f30_run_228fdb061d112767(Ctx * lm_e, S_l_probe_f97691246db266f1 * lm_s);
int lmx_probe(void);

static int l_probe_run_cd9e3a0454a23f30(Ctx * lm_e, S_l_probe_f97691246db266f1 * lm_s)
{
    return sys.alignof(int);
}
static void l_LmEntry_l_probe_run_cd9e3a0454a23f30_run_228fdb061d112767(Ctx * lm_e, S_l_probe_f97691246db266f1 * lm_s)
{
    lm_s->result = l_probe_run_cd9e3a0454a23f30(lm_e, lm_s);
}
int lmx_probe(void)
{
    Ctx lm_context;
    Ctx * lm_e = &lm_context;
    lm_e->cells = 0;
    S_l_probe_f97691246db266f1 lm_local;
    S_l_probe_f97691246db266f1 * lm_p = &lm_local;
    lm_local = (S_l_probe_f97691246db266f1){0};
    l_LmEntry_l_probe_run_cd9e3a0454a23f30_run_228fdb061d112767(lm_e, lm_p);
    int lm_r = lm_p -> result;
    return lm_r;
}

=== end
```
