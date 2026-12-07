# Заморозка прежней линии: проверка записи и состав стадии (раздел 1 плана этапа 0)

Исполнитель: Haiku. Задание: Opus, после приёмки H30. Только чтение git-истории; в репозиторий добавлены этот файл,
[`FREEZE-FILES.tsv`](FREEZE-FILES.tsv) (полный список 1945 файлов стадии) и
[`freeze_inventory.py`](freeze_inventory.py), который строит список из git-объектов:
`python -I -B lmx-dev/redesign/haiku/stage-0/freeze_inventory.py` (воспроизводит все числа ниже).

Заморозка: `493f3d277` (fable, 6 декабря 2026, 07:05), «The kernel redesign of 6 Dec»; раздел 1 [плана](../../../../design/stage-0/PLAN.md).
Проверки выполнены на HEAD между `af9be74f7` (журнал решений Opus и Haiku) и `874979b4e` (VERIFICATION Opus); между ними меняется только `lmx-dev/kernel-draft/VERIFICATION.md`, вне путей заморозки и наложения.

## 1. Запись заморозки

| Проверка | Команда | Результат |
| --- | --- | --- |
| Пути `selfbuild`, `l1src`, `l2src`, `lm1` после заморозки | `git log 493f3d277..HEAD -- selfbuild l1src l2src lm1` | **пусто** (0 коммитов) |
| Пути наложения, которые рецепт называет (строки 53, 56, 90–91): база `tree1c`, слои `l1_3` трёх исполнителей, `pointer_forms/<e>` (`src`, `tools`), `pointer_forms/<e>/s5` | `git log 493f3d277..HEAD -- <путь>` для каждого | **пусто** для всех (0 коммитов) |
| Сам рецепт [`start_pf_s5.sh`](../../../../dev/leaf_writer/opus/l1/start_pf_s5.sh) | то же | 1 коммит: [`25b4208a1`](../../../../dev/leaf_writer/opus/l1/start_pf_s5.sh) (sonnet, 6 декабря 12:07) заменил вызов `check_dedent.py` на `check_dedent.py --former-p0` (строка 92). Состав входов он не меняет, это флаг проверки |
| `host.sh` на заморозке | `git show 493f3d277:dev/leaf_writer/opus/l1/host.sh` | существует; `LW_EXTRA_OVERLAY` в нём не задан, по рецепту по умолчанию пусто |

Пути наложения на заморозке: `dev/pointer_forms/sonnet/src` и `sonnet/s5`, `helper/s5`, `haiku/s5`; `helper` и `haiku` без `src`/`tools`.
Рецепт на заморозке отличается от текущего только строкой 92 (флаг `--former-p0`).

## 2. Состав стадии, как её собирает рецепт на `493f3d277`

**Расхождение с планом.** Раздел 1 [плана](../../../../design/stage-0/PLAN.md) называет базой `selfbuild/src`. Рецепт использует
базой `dev/leaf_writer/opus/l1/tree1c` (32 файла, свой `inputs.sha256` с 1937 строками, строки 53 и 90 рецепта). `selfbuild/`
даёт содержимое для 1557 строк этого манифеста, но сам не является базой: его `inputs.sha256` отличается от манифеста `tree1c`
в 104 строках (102 пути с другим хешем, `tests/dyn/graph_leaf_rows.lm2` только в `tree1c`, `src/l2src/lmx_platform.lm2` только в `selfbuild`).

Правила сборки взяты из [`overlay_tree.py`](../../../../dev/leaf_writer/opus/l1/overlay_tree.py): поздний слой заменяет ранний;
файл вне манифеста допустим только если объявлен в `NEW-FILES.txt` своего слоя. Проверено: ни один слой не нарушил правило.

| Слой (порядок рецепта) | Путь на `493f3d277` | Файлов в слое |
| --- | --- | ---: |
| база `tree1c` | `dev/leaf_writer/opus/l1/tree1c` | 32 |
| `l1_3/sonnet` | `dev/leaf_writer/sonnet/l1_3` | 11 |
| `l1_3/helper` | `dev/leaf_writer/helper/l1_3` | 3 |
| `l1_3/haiku` | `dev/leaf_writer/haiku/l1_3` | 17 |
| `pf/sonnet` | `dev/pointer_forms/sonnet` (только `src/`, `tools/`) | 13 |
| `s5/sonnet` | `dev/pointer_forms/sonnet/s5` | 345 |
| `s5/helper` | `dev/pointer_forms/helper/s5` | 3 |
| `s5/haiku` | `dev/pointer_forms/haiku/s5` | 1 |

**Итог: 1945 файлов стадии.**

- **369 из git-слоёв и базы:** `tree1c` 12, `l1_3/haiku` 6, `pf/sonnet` 7, `s5/sonnet` 336, `s5/helper` 2, `s5/haiku` 1,
  новые файлы `s5/sonnet` (объявлены в `NEW-FILES.txt`) 5.
- **1576 строк манифеста, которых нет ни в базе, ни в слоях.** По рецепту их даёт база этапа сборки (`build2/opus-s3/stage-s3-01`
  или seed), `overlay_tree.py`, строки 61–66. Здесь каждая строка разрешена в git по хешу манифеста:
  - 1557 — `selfbuild/` с тем же хешем;
  - 15 — отслеживаемые копии в `seed/base/…` или `seed/linux/base/…` с тем же хешем;
  - **4 — нет источника в git:** `tests/graph/marks_code_dynamic_read.expected`, `tests/graph/marks_code_dynamic_read.lm3`,
    `tests/graph/marks_data_dynamic_read.expected`, `tests/graph/marks_data_dynamic_read.lm3`. Их содержимое есть только в базе сборки.

**Файлы вне манифеста, которых нет в новых:** `NEW-FILES.txt` и `inputs.sha256` (база), `tests/dyn/graph_place_spec.lm2` (в `tree1c`,
не перечислен в манифесте). Сам `inputs.sha256` рецепт пересчитывает: хеши всех перечисленных файлов, которые есть в дереве, и строки для 5 новых файлов;
в `FREEZE-FILES.tsv` стоит копия из `tree1c`.

**Конфликты путей:** 47 — 20 «база → слой» (замены, на которые рассчитана схема) и 27 «слой → слой». Пары:

| Замены | Число |
| --- | ---: |
| `tree1c` → `l1_3/sonnet` | 9 |
| `l1_3/haiku` → `s5/sonnet` | 8 |
| `pf/sonnet` → `s5/sonnet` | 6 |
| `l1_3/sonnet` → `pf/sonnet` | 5 |
| `tree1c` → `l1_3/haiku` | 4 |
| `tree1c` → `s5/sonnet` | 4 |
| `l1_3/sonnet` → `s5/sonnet` | 4 |
| `tree1c` → `l1_3/helper` | 3 |
| `l1_3/helper` → `s5/helper` | 2 |
| `l1_3/helper` → `s5/sonnet` | 1 |
| `l1_3/haiku` → `s5/haiku` | 1 |

Рецепт (строки 59–61) говорит «one holder per file» только о десяти файлах, перенесённых в `tree1c` и слой `s5`. Для остальных 27
переопределений между слоями исполнителей правила нет (см. вопрос 3).

## 3. Сверка с MODULE-LEDGER (135 модулей)

Реестр [`MODULE-LEDGER.md`](../MODULE-LEDGER.md) перечисляет 135 модулей в каталогах `src/l2src` и `tools`, построенных по
стадии `build2/opus-lw/stage-win-s5-19/` (каталог сборки, не в git). Сравнение по полным путям `каталог/имя.lm2`:

- на заморозке стадия содержит **115** модулей; реестр — **135**; совпадают **115**;
- **20 модулей реестра отсутствуют на заморозке**;
- модулей на заморозке, которых нет в реестре, **нет**.

Те 20 модулей — все `src/l2src/lmx_unit_*.lm2`:

`lmx_unit_ahs_check_arena_hot_subsequence`, `lmx_unit_cer_roots_check_graph_call_explicit_roots`,
`lmx_unit_cf_frames_check_graph_call_frames`, `lmx_unit_fd_mapped_check_graph_fn_data_typed`,
`lmx_unit_gcn_check_graph_copy_names`, `lmx_unit_gda_check_graph_dense_array`, `lmx_unit_gi_check_graph_input_pass`,
`lmx_unit_glr_check_graph_leaf_rows`, `lmx_unit_gm_check_graph_mutation`, `lmx_unit_gmr_check_graph_merge_receivers`,
`lmx_unit_gn_lifetime_check_graph_name_lifetime`, `lmx_unit_go_owner_check_graph_place_owner`,
`lmx_unit_gp_private_check_graph_private_binding`, `lmx_unit_graph_place_spec_check_graph_place_spec`,
`lmx_unit_gs_working_check_graph_scalar_working`, `lmx_unit_gsr_check_graph_structure_result`,
`lmx_unit_gt_check_graph_typed_terminal`, `lmx_unit_gv_values_check_graph_call_values`,
`lmx_unit_gw_call_word_check_graph_call_word`, `lmx_unit_wc_graph_context_check_graph_context_ownership`.

На `493f3d277` в git нет ни одного файла `lmx_unit_*` ни под каким путём. Реестр описывает более позднюю сборку, а не заморозку;
эти модули нельзя относить к заморозке без решения Opus.

## 4. Открытые вопросы для Opus

1. **Четыре строки без источника в git** (`tests/graph/marks_*.expected` и `.lm3`). Нужны ли они в заморозке, и откуда берём
   содержимое: из базы сборки или из seed? В git их нет.
2. **База.** План называет `selfbuild/src`, рецепт — `dev/leaf_writer/opus/l1/tree1c`. Какой из двух записывать как основу заморозки?
3. **27 переопределений «слой → слой».** Это намеренные версии (поздний слой побеждает) или нарушение «одного держателя на файл»?
4. **20 модулей реестра (`lmx_unit_*`)** — после заморозки. Относить ли реестр к заморозке или к более поздней стадии?
5. **Рецепт менялся после заморозки** (`25b4208a1`, флаг `--former-p0`). Состав не меняется; если заморозка должна совпадать с
   рецептом побайтно, это надо записать в план.

Все числа воспроизводятся командой из начала файла; полный список — в [`FREEZE-FILES.tsv`](FREEZE-FILES.tsv).
