# База контролей S1 на принятой связке

Sonnet, 29 ноября 2026, поручение `OPUS-SONNET-S1-BASE-20261129-16`. Кода не менял, не
коммитил. Программы — [s1-controls](../opus/s1-controls/), мои пробы и сценарии —
[s1base/](s1base/), выходы — `build2/sonnet-s1base/` (`build-01`, `build-02`,
`build-03`, `trace-05`, `trace-06`). Исходник ядра — `selfbuild/src/l2src/lmx_graph_run.lm2`; номера строк без
имени файла относятся к нему.

## Коротко

- Нормы S1 база не выполняет в `a1` (короткое имя видно вперёд, 5), `b1` и `c1`
  (`parent` под `independent` — запись `independent`, не 0), `d1`, `e1` и в новой `f1`
  черновика 10 (норма 12).
- `f1_outer` (5) и `k1` (7) совпадают с нормой; `f1_before` отказывает, но по другой
  причине (раздел 4).
- В бинарнике любой отказ ядра — выход 1 и `lmx: R0 was stopped: its turn failed`;
  код ответа 3, 4 или 5 виден только в трассе и в `graph_trans run`.
- Голое имя Structure под `const:` идёт структурным путём; сегодня оно отвечает 5,
  потому что DATA запуска — запись `const`, а у неё нет `return`.

## Команды

```text
python -I -B s1base/run_s1.py build      # девять программ, под machine.lock.d
python -I -B s1base/run_s1.py build z    # z1, z2
python -I -B s1base/run_s1.py build n    # четыре программы черновика 10
python -I -B s1base/trace_s1.py          # gdb, в слоте lmx-dev sandbox-build
lmxtool-tool.exe 0 entry 0 -- graph-program R S B FE RT GRAPH SOURCE OUT
OUT/p-prod.exe 0 entry N
```

- Связка та же, что в [S0-CONTROLS](S0-CONTROLS.md): инструмент `00e52004`, Graph
  `d1da669c`, стадия `build2/opus-s3/stage-s3-01`.
- У `graph-program` нет forced-режима: forced-бинарник собран теми же четырьмя
  командами, что записаны в `record.txt` native-сборки, с `emit … forced`. Это не
  отдельная команда инструмента.
- `graph-check` для этих программ я не запускал: его режим успеха требует выход 0.
- Трассы сняты на native-бинарниках (символы ядра в них есть); forced не трассировал.

## 1. Бинарники

Для программ с отказом настоящий выход бинарника 1: `entry 1` проходит, `entry 2` нет;
с `entry` равным коду интерпретатора (3 или 4) они тоже не проходят
(`exit 1, expected 3`).

| Программа | interp | выход бинарника | `entry N` / `N+1` | native SHA-256 | forced SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `a1_short_before` | 5 | 5 | 0 / не 0 | `10ecd72c30a5548eed55ce24648fd0414891d4f88533e7f502c9a9ca0f94bd69` | `3c86cc062c4003eaf97e6602431d42c528f3b52bf3ecf4adeed074f1f712c59e` |
| `a2_path_before` | 5 | 5 | 0 / не 0 | `77fa9c6eb8904de596f384cb4335169aead7a87c86109a9e750dd05e1edf66f4` | `6be55d50fa63c550f82a93b5cb95b1868305b2addc4911e44b295b11944642ec` |
| `a3_short_after` | 5 | 5 | 0 / не 0 | `f8434e22d3dec4998700e8a9452124986f0163e0351bef1db095b010e6ddb822` | `f56b20f5b623578fd149cfbd41172a148bdcac7a7781506df9a20133c8f056ad` |
| `a4_code_early` | ответ 3 | 1 | 0 / не 0 | `932c4df3728cf8ba0d5f1e78ab9662a9e4e3e3cf575af5667fbd149de320e7f6` | `3f7c0dd83f9b7d8bfea5a28fcffce4e27f4cbe7ae130e0202752a39b3d52c149` |
| `b1_box` | 12 | 12 | 0 / не 0 | `59b3030519d6d07802d05393dc672b7906780c79597aeb1714dd20939ae546d5` | `45a0cd96fd8ab46e21124c39a3a2251c1cb241f83067ff989fec48544e82c4bd` |
| `c1_detached` | 11 | 11 | 0 / не 0 | `f454b04020ff164daf458462c707f9e682b8e4010776413dec9e767c9b0ef0de` | `4f53c5b368aeefd88373a2b7886c4bea0571b36de421c6d182151fc871ac9b6c` |
| `d1_grandchild` | ответ 3 | 1 | 0 / не 0 | `5a105706358933992f5835052a97f76e8b076e553a9b7509428ca5a978021038` | `fa5e100f504804b67ce84180a8ca57f4cffe9af4ee8ec44291ba099803fa422e` |
| `e1_inner` | ответ 4 | 1 | 0 / не 0 | `f5e83adbf318ff64f62bbd28e9932c2546797a864d8541f6095ab02c3d5530ea` | `67f3d6f14b6d6907653e5d0ea220672d036d6c7a2bab98b65e1d873e2d3c8798` |
| `f1_two_k` | ответ 3 | 1 | 0 / не 0 | `5ab0105f470e05f34885cb7ebfec5c81153f5ad3b047b00a9f85a5068686c52c` | `f7ce3f9f8ce998e83af3b7a8751139d9d1e0ff0e130f788785e47ad02cf2c779` |
| `z1_bare_const` | ответ 5 | 1 | 0 / не 0 | `6261ffd71157da697ca753254dfb95a7d0ae7e39e00e20b0b7652bb43e0d47fe` | `c0d0b517c7bd7ba1b041f30f7a5f59ad9bf2fe95bf7827819802ef6b13405ba5` |
| `z2_bare_plain` | 7 | 7 | 0 / не 0 | `9c6c3e0d45dd43ad1c99ef232932a6e35e767a7c103d326c7d9cdd0bc564a2f4` | `eb0ab9ad3e65f2422812b0aa851c0dea2772f6cbb5987b58273e29a1c5125569` |

`graph-program` собрал все программы (выход 0). Native и forced совпали по выходам.

## 2. Трассы

Строки `space_find` из выдержек убраны. `input_row` возвращает строку кадра,
`work_data_find_scope` — число записей имени среди полей одного уровня DATA.

### a1 и a3: где находится короткое имя `SumContext`

- Решает строка кадра: `lmx_graph_select_binding` спрашивает `lmx_graph_input_row`
  (2728) и возвращает значение строки (2746).
- До поиска по лексическим уровням (`lmx_graph_lexical_binding`, 2815) дело не доходит.
- Строку имени под `const:` открывает подготовка входов всего DATA запуска, ветвь
  модификатора (1421–1431; открытие — `lmx_graph_work_open_parts`, 1463; прежняя
  трасса — [TRACES-S1](TRACES-S1.md)); порядок записи она не учитывает.
- Входов в тело `sum` — по одному в `a1` и в `a3` (`invoke_data_value … (sum)`).

`a1`:

```text
6 launch_prepared code 0x22ad6f5e710(Before) parent 0x22ad6f5dcb0(-) | data 0x22ad6f5dcb0(-) parent 0x22ad6e54b00(@)
    built data of the first entry = 0x22ad6f5dcb0
    built D\[1]return = 0x22ad6f5e1e0
    built D\[2]Before = 0x22ad6f5e710
    built D\[2]Before\[0]return = 0x22ad6f58d10
    built D\[2]Before\[0]return\[0]- = 0x22ad6e501c0
    built D\[3]const = 0x22ad6f5ed80
    built D\[3]const\[0]SumContext = 0x22ad6e53210
    built D\[3]const\[0]SumContext\[2]return = 0x22ad6e53830
    built D\[3]const\[0]SumContext\[3]sum = 0x22ad6e53ce0
7 invoke_data_value code 0x22ad6f5e710(Before) parent 0x22ad6f5dcb0(-) | data 0x22ad6f5dcb0(-) parent 0x22ad6e54b00(@)
10 operand_read name SumContext
11 select_binding name SumContext | scope 0x22ad6f5e710(Before)
12 input_row name SumContext
    <- 12 input_row row 0x22ad6e69288
    <- 11 select_binding 0x22ad6e53210(SumContext) parent 0x22ad6f5ed80(const)
    <- 10 operand_read status 0
16 launch_prepared code 0x22ad6e53ce0(sum) parent 0x22ad6e53210(SumContext) | data 0x22ad6e53210(SumContext) parent 0x22ad6f5ed80(const)
17 invoke_data_value code 0x22ad6e53ce0(sum) parent 0x22ad6e53210(SumContext) | data 0x22ad6e53210(SumContext) parent 0x22ad6f5ed80(const)
    <- 16 launch_prepared status 0
    <- 6 launch_prepared status 0
```

`a3`:

```text
2 launch_prepared code 0x22275b5d8c0(After) parent 0x22275b5dcb0(-) | data 0x22275b5dcb0(-) parent 0x222759f4910(@)
    built data of the first entry = 0x22275b5dcb0
    built D\[0]return = 0x22275b5e010
    built D\[1]const = 0x22275b5e540
    built D\[1]const\[0]SumContext = 0x22275b5eec0
    built D\[1]const\[0]SumContext\[2]return = 0x222759f02e0
    built D\[1]const\[0]SumContext\[3]sum = 0x222759f0790
    built D\[2]After = 0x22275b5d8c0
    built D\[2]After\[0]return = 0x222759f2d70
    built D\[2]After\[0]return\[0]- = 0x22275b5e970
3 invoke_data_value code 0x22275b5d8c0(After) parent 0x22275b5dcb0(-) | data 0x22275b5dcb0(-) parent 0x222759f4910(@)
6 operand_read name SumContext
7 select_binding name SumContext | scope 0x22275b5d8c0(After)
8 input_row name SumContext
    <- 8 input_row row 0x22275a082e0
    <- 7 select_binding 0x22275b5eec0(SumContext) parent 0x22275b5e540(const)
    <- 6 operand_read status 0
12 launch_prepared code 0x222759f0790(sum) parent 0x22275b5eec0(SumContext) | data 0x22275b5eec0(SumContext) parent 0x22275b5e540(const)
13 invoke_data_value code 0x222759f0790(sum) parent 0x22275b5eec0(SumContext) | data 0x22275b5eec0(SumContext) parent 0x22275b5e540(const)
    <- 12 launch_prepared status 0
    <- 2 launch_prepared status 0
```

### a2: прямые переходы `base\const\SumContext\sum`

- `base` даёт строка кадра (ссылочное место).
- Дальше три шага `lmx_graph_step_index`: `const` — поле 3 у `D`, `SumContext` — поле 0
  записи `const`, `sum` — поле 3 у `SumContext`.
- Достигнутый узел `sum` совпадает с построенным `D\[3]const\[0]SumContext\[3]sum`;
  запуск получает его же.

```text
6 launch_prepared code 0x2279e31e710(Before) parent 0x2279e31dcb0(-) | data 0x2279e31dcb0(-) parent 0x2279e121740(@)
    built data of the first entry = 0x2279e31dcb0
    built D\[1]return = 0x2279e31e1e0
    built D\[2]Before = 0x2279e31e710
    built D\[2]Before\[0]return = 0x2279e318d10
    built D\[2]Before\[0]return\[0]- = 0x2279e1201c0
    built D\[3]const = 0x2279e123ad0
    built D\[3]const\[0]SumContext = 0x2279e123e20
    built D\[3]const\[0]SumContext\[2]return = 0x2279e124440
    built D\[3]const\[0]SumContext\[3]sum = 0x2279e1248f0
10 operand_read name base
11 select_binding name base | scope 0x2279e31e710(Before)
12 input_row name base
    <- 12 input_row row 0x2279e139da0
    <- 11 select_binding 0x2279e13a5b0 kind 6
    <- 10 operand_read status 0
13 step_index owner 0x2279e31dcb0(-) step const
14 data_find_scope name const | owner 0x2279e31dcb0(-)
    <- 14 data_find_scope count 1 at 3
    <- 13 step_index index 3 -> 0x2279e123ad0(const) parent 0x2279e31dcb0(-)
15 step_index owner 0x2279e123ad0(const) step SumContext
16 data_find_scope name SumContext | owner 0x2279e123ad0(const)
    <- 16 data_find_scope count 1 at 0
    <- 15 step_index index 0 -> 0x2279e123e20(SumContext) parent 0x2279e123ad0(const)
17 step_index owner 0x2279e123e20(SumContext) step sum
18 data_find_scope name sum | owner 0x2279e123e20(SumContext)
    <- 18 data_find_scope count 1 at 3
    <- 17 step_index index 3 -> 0x2279e1248f0(sum) parent 0x2279e123e20(SumContext)
24 launch_prepared code 0x2279e1248f0(sum) parent 0x2279e123e20(SumContext) | data 0x2279e123e20(SumContext) parent 0x2279e123ad0(const)
    <- 24 launch_prepared status 0
    <- 6 launch_prepared status 0
exit 0
```

### b1: `Box`

- Оба обращения пишут один и тот же `Box`; бинарник выходит с 12 (1, затем 2).
- `Box->parent` — запись `independent`, не 0: **расхождение с нормой**.
- `Step->parent` — `D`.
- Имя `Box` дают строки кадра (на каждом вызове свои).

```text
    built data of the first entry = 0x18caaf9dca0
    built D\[0]return = 0x18caaf9e000
    built D\[1]independent = 0x18caaf9e530
    built D\[1]independent\[0]Box = 0x18caaf9eeb0
    built D\[2]Step = 0x18caaf98f00
    built D\[2]Step\[0]- = 0x18cab2104c0
    built D\[2]Step\[0]-\[1]- = 0x18cab210980
    built D\[2]Step\[0]-\[2]- = 0x18cab211100
    built D\[2]Step\[1]return = 0x18cab2124c0
    built D\[2]Step\[1]return\[0]- = 0x18cab212810
6 operand_read name Box
7 select_binding name Box | scope 0x18caaf98f00(Step)
8 input_row name Box
    <- 8 input_row row 0x18cab229050
    <- 7 select_binding 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent)
    <- 6 operand_read status 0
9 operand_read name Box
10 select_binding name Box | scope 0x18caaf98f00(Step)
11 input_row name Box
    <- 11 input_row row 0x18cab229050
    <- 10 select_binding 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent)
    <- 9 operand_read status 0
12 store_path_int owner 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent) slot 0
13 replace_leaf owner 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent) slot 0
    <- 12 store_path_int status 0
    <- 13 replace_leaf status 0
14 operand_read name Box
15 select_binding name Box | scope 0x18caaf98f00(Step)
16 input_row name Box
    <- 16 input_row row 0x18cab229050
    <- 15 select_binding 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent)
    <- 14 operand_read status 0
22 operand_read name Box
23 select_binding name Box | scope 0x18caaf98f00(Step)
24 input_row name Box
    <- 24 input_row row 0x18cab228de0
    <- 23 select_binding 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent)
    <- 22 operand_read status 0
25 operand_read name Box
26 select_binding name Box | scope 0x18caaf98f00(Step)
27 input_row name Box
    <- 27 input_row row 0x18cab228de0
    <- 26 select_binding 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent)
    <- 25 operand_read status 0
28 store_path_int owner 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent) slot 0
29 replace_leaf owner 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent) slot 0
    <- 28 store_path_int status 0
    <- 29 replace_leaf status 0
30 operand_read name Box
31 select_binding name Box | scope 0x18caaf98f00(Step)
32 input_row name Box
    <- 32 input_row row 0x18cab228de0
    <- 31 select_binding 0x18caaf9eeb0(Box) parent 0x18caaf9e530(independent)
    <- 30 operand_read status 0
exit 0
```

### c1: `C()` под `independent`

- `lmx_graph_call_candidates` отвечает 0 кандидатов, имя `C` даёт строка кадра.
- Выбранная `C`: `parent` — запись `independent`, не 0.
- Переданные DATA — эта запись `independent` (не 0): **расхождение с нормой**.

```text
1 launch_prepared code 0x1ee3d102d60(Run) parent 0x1ee3d0fdc90(-) | data 0x1ee3d0fdc90(-) parent 0x1ee3d0feac0(@)
    built data of the first entry = 0x1ee3d0fdc90
    built D\[0]independent = 0x1ee3d0fdfe0
    built D\[0]independent\[0]C = 0x1ee3d0fe330
    built D\[0]independent\[0]C\[2]send = 0x1ee3d0f8c90
    built D\[1]Run = 0x1ee3d102d60
    built D\[1]Run\[0]C = 0x1ee3d0fe950
2 invoke_data_value code 0x1ee3d102d60(Run) parent 0x1ee3d0fdc90(-) | data 0x1ee3d0fdc90(-) parent 0x1ee3d0feac0(@)
5 call_candidates name C
    <- 5 call_candidates status 0 candidates 0
6 operand_read name C
7 select_binding name C | scope 0x1ee3d102d60(Run)
8 input_row name C
    <- 8 input_row row 0x1ee3d114000
    <- 7 select_binding 0x1ee3d0fe330(C) parent 0x1ee3d0fdfe0(independent)
    <- 6 operand_read status 0
9 eval_structural code 0x1ee3d0fe330(C) parent 0x1ee3d0fdfe0(independent)
10 launch_prepared code 0x1ee3d0fe330(C) parent 0x1ee3d0fdfe0(independent) | data 0x1ee3d0fdfe0(independent) parent 0x1ee3d0fdc90(-)
11 invoke_data_value code 0x1ee3d0fe330(C) parent 0x1ee3d0fdfe0(independent) | data 0x1ee3d0fdfe0(independent) parent 0x1ee3d0fdc90(-)
    <- 11 invoke_data_value status 0
    <- 10 launch_prepared status 0
    <- 9 eval_structural status 0
    <- 2 invoke_data_value status 0
    <- 1 launch_prepared status 0
exit 0
```

### e1: почему 4

- Фактический 6 привязан к входу 0, а вход 0 — `Inner`: имя под `const:` получило
  номер входа раньше `x`.
- Число не принимается входом-Structure, и `lmx_graph_eval_structural` отвечает 4:
  кандидат дошёл до допуска и не допущен (7702–7703).

```text
1 eval_structural code 0x1d37c5f0300(C) parent 0x1d37c74dc90(-)
2 bind_inputs data 0x1d37c74dc90(-)
    <- 2 bind_inputs status 0 | actual 0 -> input 0 named Inner
    <- 1 eval_structural status 4
exit 0
```

### d1: почему 3

- DATA запуска `Deep` — это `Inner`, поэтому строк для имён `D` нет (`input_row` 0).
- На уровне `Inner` записей `K` нет; на уровне `D` — тоже 0: запись `const` отвечает
  своим словом, а не именами своих объявлений.
- Выше тоже ничего; `lmx_graph_operand_read` отвечает 3 (1625–1626).

```text
1 eval_structural code 0x2106dfc0970(Deep) parent 0x2106dfb8f10(Inner)
3 invoke_data_value code 0x2106dfc0970(Deep) parent 0x2106dfb8f10(Inner) | data 0x2106dfb8f10(Inner) parent 0x2106dfbdca0(-)
4 operand_read name K
5 work_data_find_scope name K | owner 0x2106dfb8f10(Inner)
    <- 5 work_data_find_scope count 0 at 2
7 work_data_find_scope name K | owner 0x2106dfb8f10(Inner)
    <- 7 work_data_find_scope count 0 at 2
9 select_binding name K | scope 0x2106dfc0970(Deep)
10 input_row name K
    <- 10 input_row row 0x0
11 work_data_find_scope name K | owner 0x2106dfb8f10(Inner)
    <- 11 work_data_find_scope count 0 at 2
20 work_data_find_scope name K | owner 0x2106dfb8f10(Inner)
    <- 20 work_data_find_scope count 0 at 2
23 work_data_find_scope name K | owner 0x2106dfbdca0(-)
    <- 23 work_data_find_scope count 0 at 3
26 work_data_find_scope name K | owner 0x2106dfc2c00(@)
    <- 26 work_data_find_scope count 0 at 2
29 work_data_find_scope name K | owner 0x2106dfb9310(L2)
    <- 29 work_data_find_scope count 0 at 5
31 work_data_find_scope name K | owner 0x2106dfb93c0(-)
    <- 31 work_data_find_scope count 0 at 1
34 input_row name K
    <- 34 input_row row 0x0
35 work_data_find_scope name K | owner 0
    <- 35 work_data_find_scope count 0 at 0
38 work_data_find_scope name K | owner 0
    <- 38 work_data_find_scope count 0 at 0
40 work_data_find_scope name K | owner 0
    <- 40 work_data_find_scope count 0 at 0
44 work_data_find_scope name K | owner 0x2106dfb9310(L2)
    <- 44 work_data_find_scope count 0 at 5
45 work_data_find_scope name K | owner 0x2106dfb9310(L2)
    <- 45 work_data_find_scope count 0 at 5
```

Конец трассы:

```text
    <- 99 lexical_binding 0
    <- 4 operand_read status 3
    <- 3 invoke_data_value status 3
    <- 2 launch_prepared status 3
    <- 1 eval_structural status 3
exit 0
```

### f1 в редакции черновика 9: почему 3

Программа, собранная первой (`1829b288…`, коммит `ef9a6ea54`): две `K` и один читатель.
Потом вы переписали её (раздел 4).

- `input_row` отдаёт 0: у двух строк имени `K` поиск строки не выбирает ни одну
  (по коду `lmx_graph_work_row_scope`, 149–156; саму эту функцию не трассировал).
- Уровни DATA дают 0 по той же причине, что в `d1`; ответ 3.

```text
1 eval_structural code 0x1b07bb80970(R) parent 0x1b07bd1dc90(-)
3 invoke_data_value code 0x1b07bb80970(R) parent 0x1b07bd1dc90(-) | data 0x1b07bd1dc90(-) parent 0x1b07bd1e9d0(@)
8 operand_read name K
9 work_data_find_scope name K | owner 0x1b07bd1dc90(-)
    <- 9 work_data_find_scope count 0 at 4
11 work_data_find_scope name K | owner 0x1b07bd1dc90(-)
    <- 11 work_data_find_scope count 0 at 4
13 select_binding name K | scope 0x1b07bb80970(R)
14 input_row name K
    <- 14 input_row row 0x0
15 work_data_find_scope name K | owner 0x1b07bd1dc90(-)
    <- 15 work_data_find_scope count 0 at 4
24 work_data_find_scope name K | owner 0x1b07bd1dc90(-)
    <- 24 work_data_find_scope count 0 at 4
27 work_data_find_scope name K | owner 0x1b07bd1e9d0(@)
    <- 27 work_data_find_scope count 0 at 2
30 work_data_find_scope name K | owner 0x1b07bd19300(L2)
    <- 30 work_data_find_scope count 0 at 5
32 work_data_find_scope name K | owner 0x1b07bd193b0(-)
    <- 32 work_data_find_scope count 0 at 1
35 input_row name K
    <- 35 input_row row 0x0
```

Конец трассы:

```text
    <- 94 lexical_binding 0
    <- 8 operand_read status 3
    <- 3 invoke_data_value status 3
    <- 2 launch_prepared status 3
    <- 1 eval_structural status 3
exit 0
```

### a4: короткое имя в CODE R0

- Ни строки кадра, ни записи на уровнях нет; `lmx_graph_operand_read` отвечает 3.

```text
1 operand_read name SumContext
2 work_data_find_scope name SumContext | owner 0
    <- 2 work_data_find_scope count 0 at 0
4 work_data_find_scope name SumContext | owner 0
    <- 4 work_data_find_scope count 0 at 0
6 select_binding name SumContext | scope 0x1eb29409310(L2)
7 input_row name SumContext
    <- 7 input_row row 0x0
8 work_data_find_scope name SumContext | owner 0
    <- 8 work_data_find_scope count 0 at 0
17 work_data_find_scope name SumContext | owner 0x1eb294093c0(-)
    <- 17 work_data_find_scope count 0 at 1
22 work_data_find_scope name SumContext | owner 0x1eb294093c0(-)
    <- 22 work_data_find_scope count 0 at 1
    <- 6 select_binding 0
25 select_binding name SumContext | scope 0x1eb29409310(L2)
26 input_row name SumContext
    <- 26 input_row row 0x0
```

Конец трассы:

```text
    <- 39 lexical_binding 0
    <- 1 operand_read status 3
exit 0
```

## 3. Голое имя Structure под `const:`

Пробы [z1](s1base/z1_bare_const.lm2) (под `const:`) и
[z2](s1base/z2_bare_plain.lm2) (без квалификатора): `Call(return: Inner())`.

- В обоих случаях сначала спрашиваются кандидаты `fn`/`sub`
  (`lmx_graph_call_candidates`), их 0.
- Затем голова читается `lmx_graph_operand_read`, запуск идёт структурным путём
  `lmx_graph_eval_structural`.
- Под `const:` имя даёт строка кадра; без квалификатора — уровень DATA
  (`work_data_find_scope`, 1 запись).
- Под `const:` DATA запуска — запись `const` (`parent` у `Inner`); у неё нет `return`,
  и `lmx_graph_launch_prepared` отвечает 5 (8241–8242). Native выходит с 1.
- Без квалификатора DATA — `D`, ответ 7.
- Вывод (не прогон): если S1 снимет строку кадра, имя в `z1` придётся давать уровню
  DATA, который сегодня имён под `const` не отвечает (`d1`).

`z1`:

```text
1 eval_structural code 0x259a3b604c0(Call) parent 0x259a3cfdca0(-)
2 launch_prepared code 0x259a3b604c0(Call) parent 0x259a3cfdca0(-) | data 0x259a3cfdca0(-) parent 0x259a3b60cd0(@)
    built data of the first entry = 0x259a3cfdca0
    built D\[0]return = 0x259a3cfe000
    built D\[1]const = 0x259a3cfe530
    built D\[1]const\[0]Inner = 0x259a3cfeeb0
    built D\[1]const\[0]Inner\[0]return = 0x259a3cf8e70
    built D\[2]Call = 0x259a3b604c0
    built D\[2]Call\[0]return = 0x259a3b60810
    built D\[2]Call\[0]return\[0]Inner = 0x259a3b60b60
3 invoke_data_value code 0x259a3b604c0(Call) parent 0x259a3cfdca0(-) | data 0x259a3cfdca0(-) parent 0x259a3b60cd0(@)
6 call_candidates name Inner
    <- 6 call_candidates status 0 candidates 0
7 operand_read name Inner
8 select_binding name Inner | scope 0x259a3b604c0(Call)
9 input_row name Inner
    <- 9 input_row row 0x259a3b750c0
    <- 8 select_binding 0x259a3cfeeb0(Inner) parent 0x259a3cfe530(const)
    <- 7 operand_read status 0
10 eval_structural code 0x259a3cfeeb0(Inner) parent 0x259a3cfe530(const)
11 launch_prepared code 0x259a3cfeeb0(Inner) parent 0x259a3cfe530(const) | data 0x259a3cfe530(const) parent 0x259a3cfdca0(-)
    <- 11 launch_prepared status 5
    <- 10 eval_structural status 5
    <- 3 invoke_data_value status 5
    <- 2 launch_prepared status 5
    <- 1 eval_structural status 5
exit 1
```

`z2`:

```text
1 eval_structural code 0x1f1db938f10(Call) parent 0x1f1db93dca0(-)
2 launch_prepared code 0x1f1db938f10(Call) parent 0x1f1db93dca0(-) | data 0x1f1db93dca0(-) parent 0x1f1db940980(@)
    built data of the first entry = 0x1f1db93dca0
    built D\[0]return = 0x1f1db93e000
    built D\[1]Inner = 0x1f1db93e530
    built D\[1]Inner\[0]return = 0x1f1db93eeb0
    built D\[2]Call = 0x1f1db938f10
    built D\[2]Call\[0]return = 0x1f1db9404c0
    built D\[2]Call\[0]return\[0]Inner = 0x1f1db940810
3 invoke_data_value code 0x1f1db938f10(Call) parent 0x1f1db93dca0(-) | data 0x1f1db93dca0(-) parent 0x1f1db940980(@)
5 call_candidates name Inner
    <- 5 call_candidates status 0 candidates 0
6 operand_read name Inner
7 work_data_find_scope name Inner | owner 0x1f1db93dca0(-)
8 data_find_scope name Inner | owner 0x1f1db93dca0(-)
    <- 8 data_find_scope count 1 at 1
    <- 7 work_data_find_scope count 1 at 1
10 work_data_find_scope name Inner | owner 0x1f1db93dca0(-)
11 data_find_scope name Inner | owner 0x1f1db93dca0(-)
    <- 11 data_find_scope count 1 at 1
    <- 10 work_data_find_scope count 1 at 1
13 select_binding name Inner | scope 0x1f1db938f10(Call)
14 input_row name Inner
    <- 14 input_row row 0x0
15 work_data_find_scope name Inner | owner 0x1f1db93dca0(-)
16 data_find_scope name Inner | owner 0x1f1db93dca0(-)
    <- 16 data_find_scope count 1 at 1
    <- 15 work_data_find_scope count 1 at 1
    <- 13 select_binding 0x1f1db93e530(Inner) parent 0x1f1db93dca0(-)
    <- 6 operand_read status 0
18 eval_structural code 0x1f1db93e530(Inner) parent 0x1f1db93dca0(-)
19 launch_prepared code 0x1f1db93e530(Inner) parent 0x1f1db93dca0(-) | data 0x1f1db93dca0(-) parent 0x1f1db940980(@)
20 invoke_data_value code 0x1f1db93e530(Inner) parent 0x1f1db93dca0(-) | data 0x1f1db93dca0(-) parent 0x1f1db940980(@)
    <- 20 invoke_data_value status 0
    <- 19 launch_prepared status 0
    <- 18 eval_structural status 0
    <- 3 invoke_data_value status 0
    <- 2 launch_prepared status 0
    <- 1 eval_structural status 0
exit 0
```

## 4. Программы черновика 10

Вы переписали `f1_two_k` и добавили три программы после моей первой сборки; я собрал и
протрассировал и их (`build-03`, `trace-06`).

| Программа | interp | выход бинарника | `entry N` / `N+1` | native SHA-256 | forced SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `f1_two_k` | ответ 3 | 1 | 0 / не 0 | `8a43c592e2fdca6ba14702094cfdcf4cc532f8e52078f9b95e500c618213248d` | `b586eab930c6dc7f75077c0c69098ae10066d664199da7d9b25b2b3356aeca3d` |
| `f1_before` | ответ 3 | 1 | 0 / не 0 | `8cc513ee4d72476862efdb39fde64bbf9a0844fd98bea2d1835af9a991ef6e99` | `fbe534cd2f0aa86e83bee9a874c352adabc0434fab5a684d76a235e7a88850da` |
| `f1_outer` | 5 | 5 | 0 / не 0 | `da81120c40a5380a4f48db11db93d60c73c7672ba26311bf331dffd84703c3e5` | `4a6ccb7a547f55489936cb75a4b4a31c59c5d8184eca93a2c9a3d292367f56a0` |
| `k1_own_name` | 7 | 7 | 0 / не 0 | `e09e5b5eeebc27fd7c0b02978cac8a7a8288d724e18c54f612ec52bb17d5f17c` | `0e200e646c5a845be48b5201098a1db6d769176f41df40336440d5e9bc8c20f9` |

- `f1_two_k` (норма 12): `Mid` получает 3 — две строки `K`, строка кадра не выбирается,
  уровни DATA дают 0; порядок записи нигде не участвует.
- `f1_before` (норма — отказ): ответ тоже 3 при тех же двух строках, то есть отказ
  сегодня не от порядка.
- `f1_outer` (норма 5): строки кадра для `K` сначала нет, уровни `D` дают 0, и
  `lmx_graph_lexical_binding` отдаёт ссылочное место снаружи `D`; ответ 5 — значение
  `K` из R0. Какой вызов внутри него даёт значение, не трассировал.
- `k1` (норма 7): имя даёт строка кадра — тот же механизм, что делает имя в `a1`
  видимым вперёд.

Начало и конец `f1_two_k`:

```text
1 eval_structural code 0x1c91aae8f00(Mid) parent 0x1c91aaedca0(-)
3 invoke_data_value code 0x1c91aae8f00(Mid) parent 0x1c91aaedca0(-) | data 0x1c91aaedca0(-) parent 0x1c91a9733e0(@)
8 operand_read name K
9 work_data_find_scope name K | owner 0x1c91aaedca0(-)
    <- 9 work_data_find_scope count 0 at 5
11 work_data_find_scope name K | owner 0x1c91aaedca0(-)
    <- 11 work_data_find_scope count 0 at 5
13 select_binding name K | scope 0x1c91aae8f00(Mid)
14 input_row name K
    <- 14 input_row row 0x0
15 work_data_find_scope name K | owner 0x1c91aaedca0(-)
    <- 15 work_data_find_scope count 0 at 5
24 work_data_find_scope name K | owner 0x1c91aaedca0(-)
    <- 24 work_data_find_scope count 0 at 5
27 work_data_find_scope name K | owner 0x1c91a9733e0(@)
    <- 27 work_data_find_scope count 0 at 2
30 work_data_find_scope name K | owner 0x1c91aae9300(L2)
    <- 30 work_data_find_scope count 0 at 7
```

Конец трассы:

```text
    <- 94 lexical_binding 0
    <- 8 operand_read status 3
    <- 3 invoke_data_value status 3
    <- 2 launch_prepared status 3
    <- 1 eval_structural status 3
exit 0
```

`f1_outer`:

```text
3 eval_structural code 0x16b819804e0(Before) parent 0x16b81abeef0(-)
    built data of the first entry = 0x16b81abeef0
    built D\[0]return = 0x16b81ab8ee0
    built D\[1]Before = 0x16b819804e0
    built D\[1]Before\[0]return = 0x16b81980830
    built D\[1]Before\[0]return\[0]- = 0x16b81980b80
    built D\[2]const = 0x16b81981300
    built D\[2]const\[0]K = 0x16b81abe8c0
    built D\[3]Mid = 0x16b81abed70
    built D\[3]Mid\[0]return = 0x16b81abd230
    built D\[3]Mid\[0]return\[0]- = 0x16b81abd580
    built D\[4]const = 0x16b81983740
    built D\[4]const\[0]K = 0x16b81983a90
10 operand_read name K
15 select_binding name K | scope 0x16b819804e0(Before)
16 input_row name K
    <- 16 input_row row 0x0
24 lexical_binding name K | scope 0x16b819804e0(Before)
    <- 24 lexical_binding 0x16b81997020 kind 6
32 input_row name K
    <- 32 input_row row 0x16b81995a80
    <- 15 select_binding 0x16b81997020 kind 6
33 input_row name K
    <- 33 input_row row 0x16b81995a80
34 select_binding name K | scope 0x16b819804e0(Before)
35 input_row name K
    <- 35 input_row row 0x0
43 lexical_binding name K | scope 0x16b819804e0(Before)
    <- 43 lexical_binding 0x16b81997020 kind 6
51 input_row name K
    <- 51 input_row row 0x16b81995a80
    <- 34 select_binding 0x16b81997020 kind 6
    <- 10 operand_read status 0
    <- 3 eval_structural status 0
exit 0
```

`k1`:

```text
1 work_data_find_scope name K | owner 0
2 data_find_scope name K | owner 0
    <- 2 data_find_scope count 0 at 0
    <- 1 work_data_find_scope count 0 at 0
3 eval_structural code 0x1e02a7f8f00(Read) parent 0x1e02a7fdc90(-)
4 launch_prepared code 0x1e02a7f8f00(Read) parent 0x1e02a7fdc90(-) | data 0x1e02a7fdc90(-) parent 0x1e02a660f90(@)
    built data of the first entry = 0x1e02a7fdc90
    built D\[0]return = 0x1e02a7fdff0
    built D\[1]const = 0x1e02a7fe520
    built D\[1]const\[0]K = 0x1e02a7feea0
    built D\[2]Read = 0x1e02a7f8f00
    built D\[2]Read\[0]return = 0x1e02a6604c0
    built D\[2]Read\[0]return\[0]- = 0x1e02a660810
5 invoke_data_value code 0x1e02a7f8f00(Read) parent 0x1e02a7fdc90(-) | data 0x1e02a7fdc90(-) parent 0x1e02a660f90(@)
8 operand_read name K
9 select_binding name K | scope 0x1e02a7f8f00(Read)
10 input_row name K
    <- 10 input_row row 0x1e02a676680
    <- 9 select_binding 0x1e02a7feea0(K) parent 0x1e02a7fe520(const)
    <- 8 operand_read status 0
    <- 5 invoke_data_value status 0
    <- 4 launch_prepared status 0
    <- 3 eval_structural status 0
exit 0
```

## Вне задания

- При переносе тестов: фактический голым именем Structure
  (`mix_case\os_mix(3, State)`) в `graph_trans run` отвечает 5, и с формалом
  `State: state`, и с `@State: state`. Трассы не снимал.
- Однострочная группа с `;` после фрейма со скобками оборачивает следующих соседей в
  анонимные группы — то же наблюдение, что у вас в разделе 0.

## SHA-256

| Файл | SHA-256 |
| --- | --- |
| `sonnet/s1base/run_s1.py` | `cb35fc0b977f4177362eeb6f72cca42482985807d9fe06128e201a768a875e49` |
| `sonnet/s1base/s1_trace.py` | `1248f9cf59cafef0f2607098efdc024fff9c4776575b41ea6c205e083f17d538` |
| `sonnet/s1base/trace_s1.py` | `a21368d60ba2f8039e46c7e2edb75d38a226741c977b28120e865864c9c2b1f4` |
| `sonnet/s1base/z1_bare_const.lm2` | `17b5197ce7fe184014a5d4d3d0e3e0cc60af64daffc0e07b0d048f96c32db2e5` |
| `sonnet/s1base/z2_bare_plain.lm2` | `8b9dde6bff2936d8e8c07d562fb347225f286ead4bd7bbe978fe0481fe13a7b2` |
| `opus/s1-controls/a1_short_before.lm2` | `607eb37dec7614e1f5f05e0e6783e7a0323cedb12beb86e75ca1c0bc7ffdda3b` |
| `opus/s1-controls/a2_path_before.lm2` | `5abf1c4a30fec1a7e02ad19cc5bbc93d8a51dcd86e70547919c00e94380a6c67` |
| `opus/s1-controls/a3_short_after.lm2` | `1e3da24fc68e83446bd4ef144fea8ec7021d88dc0ff22cb27d423bc1c080f6d4` |
| `opus/s1-controls/a4_code_early.lm2` | `b32da66b16ce574fc2703c22af20c14f0fa4796eaa380956834d380fcba16b73` |
| `opus/s1-controls/b1_box.lm2` | `33c1648d9f1cb755f89f1179aa3408c212f20ac44342122e11ab4c4d4a1a63f4` |
| `opus/s1-controls/c1_detached.lm2` | `074a0a53631ca1b455970d98bb7fdf48969130febe58ff1fb5e8152eb945dac3` |
| `opus/s1-controls/d1_grandchild.lm2` | `3d4821eb6c5071019923a2384fd05ae85dd7c18e081fd1417175f8d68b686633` |
| `opus/s1-controls/e1_inner.lm2` | `8f4d50ad7fb60146ff9fe7bf1c4269873e053378552c375061421df1649d0b7b` |
| `opus/s1-controls/f1_before.lm2` | `10581562d3abd04c4ef756ab2f7511a70c6e059754ea7b636aeba6d97f8d2f92` |
| `opus/s1-controls/f1_outer.lm2` | `0c27b5dc5a294ba3b522d8ee3a3318db028439ff1092f7e06b5e3c8b08a93126` |
| `opus/s1-controls/f1_two_k.lm2` | `c819c99b8a051d6f41a3b0a57d40bedc73ac48c81784a5068bcf28a69075a467` |
| `opus/s1-controls/k1_own_name.lm2` | `b09fe98767f3f6018d955c66b0587192d49b7d1d2468ef50d6f7296d57fdc30f` |
| `trace-05/a1_short_before.trace.txt` | `df2e473f5fcb0c097cdd4d9b5011fa6c006e090520715dc4f909b1dd93bb5d12` |
| `trace-05/a2_path_before.trace.txt` | `ae9baadf505a01513d57eafe360ebdd37c64d720acc3a8b036c40d16a762497f` |
| `trace-05/a3_short_after.trace.txt` | `2a9e9e50f6f3bd5c57fb359e77dcb8423b433c031808b56256d7643c69b6c877` |
| `trace-05/a4_code_early.trace.txt` | `4d8fb63c890bcf94607a89923aaa617c44cb71cedd64b9f0593ff3994eb101d4` |
| `trace-05/b1_box.trace.txt` | `5d8e68ee33af1096f9a40f74e37e4f29d271ccea90cc1952585e908305431d8c` |
| `trace-05/c1_detached.trace.txt` | `04941355331ab39a09fbdea9f28972761ded1c22f51732593d6a3cdb1523125f` |
| `trace-05/d1_grandchild.trace.txt` | `4a1eb495ea35326739a9449376d54fd1df82685b1ded50c5f16c4de843c80e98` |
| `trace-05/e1_inner.trace.txt` | `7d44a8985225a689b4d3088f439b707911cd73cbd7121b21d189a428d80e6a7a` |
| `trace-05/f1_two_k.trace.txt` | `192d513455c80f98ca925233dde02f208d372122bcf10485c3a917eeaf6202b8` |
| `trace-05/z1_bare_const.trace.txt` | `8dcbf174dc18ed84c981acc3d3e1b331e424734497084e85c337e7b92f8a64a1` |
| `trace-05/z2_bare_plain.trace.txt` | `06f65ce609e794ebef6eed7225b202b2d4c5314a41362939662146680bb72ab9` |
| `trace-06/f1_before.trace.txt` | `2289c9ae8e043b90a3f1a031404181fa0835dfe53619bc233065aa4810f307ce` |
| `trace-06/f1_outer.trace.txt` | `718ed3272357bf14e83e16bb07467b20cbb062ed02ba1e7c6d615fc8ee8e7a95` |
| `trace-06/f1_two_k.trace.txt` | `c783a3a3e04f4ac0745e949689ffbf991f464088dcb42e880999b887e2713e07` |
| `trace-06/k1_own_name.trace.txt` | `8e13c7e99590c489405ea0421a4fc4e40ed284a4db407f85da0824bb388f4615` |
