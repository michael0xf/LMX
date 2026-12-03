# Воспроизведение и перенос изменений в общую s5

На общей `s5i03` проверен перенос из `c3index1`. Три коммита в порядке применения — `b6e198df4` (lmx-link), `340f3f51b` (copy, merge и DATA), `c641d454c` (индексация). Совпали хеши всех 1 939 входов. Ниже приведены команды для повторения перехода от `a4e`. Для следующего изменения в общей линии используйте базу `s5i03`. [Команда сборки](../../../../to_fable2_fast_build.md#s5-quick) · [Проверенная передача](../../../../from_opus.md)

В частную `c1abs1` входят шаг 29.12.5 из `c5source1` и изменения `copy`, `merge` и скалярного формала
из шага 29.11.2. Скрипт накладывает проверенные файлы шага 5 на `tree-a4e`, сверяет манифест и
применяет патчи шага 2. Для каждого из шести изменённых файлов приведены исходный и итоговый SHA-256
и путь, из которого штатная сборка s5 берёт его содержимое.
[Пакет шага 5](../p2912/integration-a4e/README.md) · [Карта шести файлов](integration-files.tsv)

<a id="selected-scope"></a>
## Частная проверка области вызова

Для воспроизведения `scscope9` примените к `s5i03` четыре патча в указанном порядке. SHA-256 итогового манифеста — `d89ccc6f59a8b03c99b92755be3f243b4bac7d685c328d31eb33ba734ab27e75`. Команды выполняются из корня LMX в Git Bash.

```bash
set -eu
base=build2/opus-lw/head-s5i03/tree
job=$(mktemp -d build2/scope-replay-XXXXXX)
kit=dev/pointer_forms/codex/p2911
mkdir -p "$job/overlay/src/l2src" "$job/overlay/tools" "$job/overlay/tests/dyn"
for file in src/l2src/{l2_graph_build,l2_graph_tool,lmx_graph,lmx_graph_run}.lm2 tools/build.lm2 tests/dyn/graph_private_binding.lm2; do
  cp "$base/$file" "$job/overlay/$file"
done
git apply --directory="$job/overlay" "$kit/selected-levels.patch"
git apply --directory="$job/overlay" "$kit/selected-call-occurrences.patch"
git apply --directory="$job/overlay" "$kit/selected-call-sources.patch"
git apply --directory="$job/overlay" "$kit/selected-call-chain.patch"
python -I -B dev/leaf_writer/opus/l1/overlay_tree.py "$PWD" "$base" "$job/tree" "$job/overlay"
sha256sum "$job/tree/inputs.sha256"
label="${job##*/}"
bash dev/leaf_writer/opus/l1/lw_build.sh "$label" "$PWD/$job/tree" s5i03
bash dev/leaf_writer/opus/l1/lw_selftests.sh "$label" s5i03
```

`python -I -B dev/pointer_forms/codex/p2911/check_scope.py GRAPH NEW_DIR` проверяет один и тот же исходник при построении, вызове и выдаче L1. `GRAPH` — полный путь к `graph_trans-prod.exe`. При ошибке компиляции проверяются имя переменной и отсутствие выходного файла. В [контроле соседней `D:`](selected_sibling.lm3) три входа делят один граф. Для каждого входа сохраняются отдельный журнал и результат трансляции. [Результаты](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/selected-sibling.tsv)

Для отдельной проверки старой строки `declaration_site_overlap` передайте `--header-overlap` в `check_scope.py`. Источник и полный ожидаемый граф берутся из `selfbuild/tests/graph`. Обе части заголовка `fn` образуют одну DATA, поэтому повтор `x` даёт код 2 при запуске и перед выдачей L1 в обоих режимах. Обычный запуск `check_scope.py` также включает этот случай. [Сверка двух сборок](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/header-overlap.tsv)

`python -I -B dev/pointer_forms/codex/p2911/check_emitted_methods.py GRAPH NEW_DIR` выбирает вход параметром команды `emit`. В L1 сопоставляются определения тел, вызовы `lmx_native_install` и номера исходных полей. Оба объявления сохраняются в данных. Для входа `Case\keep` ожидается ноль нативных тел двух объявленных методов, для `Case\take` — только `used`. Отдельная команда `run` проверяет значения 42 и 7. [Исходник](selected_emit_methods.lm3) · [Результаты scscope9](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/emitted-methods-scscope9.tsv)

`python -I -B dev/pointer_forms/codex/p2911/check_call_sources.py GRAPH NEW_DIR` проверяет [вызов из индекса](selected_index_call.lm3) и [перепривязку указателя](selected_rebind.lm2). В протоколе указаны фаза, имя повторной переменной, состояние поля и наличие L1. [Поимённые результаты](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/call-source-phases.tsv)

С флагом `--chain` та же команда проверяет вызов через `Relay` и два физических присваивания перед ним. `D[2] := Good[2]` заменяет вторую запись `v` полем `w`. `D[3] := Good[3]` помещает в слот `D` метод `Good\Run`, который читает `v` из `Good`. [Программа](selected_call_chain.lm3) · [Результаты](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/selected-call-chain.tsv)

`python -I -B dev/pointer_forms/codex/p2911/prepare_occurrence_rows.py GRAPH NEW_DIR` готовит восемь строк для `graph-check`. Ожидания задают конечное значение поля, число вызовов индекса и код отказа при неверном типе или выходе за границу. [Исходник](occurrence_expr.lm3) · [Результаты интерпретации, native и forced](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/occurrence-expression-modes.tsv)

`python -I -B dev/pointer_forms/codex/p2911/prepare_occurrence_rows.py --chain GRAPH NEW_DIR` готовит четыре положительных входа через `Relay`. Для каждого сохраняется полный ожидаемый граф, включая замену поля в `D` у `Use\replace_field`.

`python -I -B dev/pointer_forms/codex/p2911/check_selected_admission.py GRAPH NEW_DIR` сначала сверяет содержимое чистого графа, затем запускает разные входы и проверяет выдачу L1 в обоих режимах. Для положительных контролей скрипт убирает лишнее поле у `fn` либо заменяет единственное требование модели. [Описание метода](selected_fn_admission.lm3) · [Типизированная связь](selected_reference_admission.lm3) · [Результаты](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/selected-admission.tsv)

## Частный повтор

Запускайте в Git Bash из корня LMX на машине с полной стадией `c1data1` и базой S3.
Команды создадут новое дерево и новую метку. `lw_build.sh` выберет производителей по манифесту.
После успешной сборки `lw_selftests.sh` проверит ядро.

```bash
label="copy-check-$(date -u +%Y%m%d-%H%M%S)"
tree="$PWD/build2/tree-$label"
python -I -B dev/pointer_forms/codex/p2911/replay_copy.py presence "$tree" &&
  bash dev/leaf_writer/opus/l1/lw_build.sh "$label" "$tree" c1data1 &&
  bash dev/leaf_writer/opus/l1/lw_selftests.sh "$label" c1data1
```

Для сверки входов достаточно выполнить строку с `python` после задания `label` и `tree`.
Ожидаемые SHA-256 файла `inputs.sha256` приведены ниже.

| Дерево | SHA-256 |
| --- | --- |
| Принятое `a4e` | `7cebf02a327fe6661ba0cbb6d8f286cc0bf4eaaf160b3923cdcf3231bc2dc962` |
| После шага 29.12.5 | `705de609b946a9dc3bb0fbdcba7a2df99ea5425d6bc8ba81be064fc9c0da3ed0` |
| После шага 29.11.2 | `91d350fe1c12827c08f69b7c3c6452a46aea467ce3a6c4fe2f84e671dfb7aa10` |

## Перенос назначенным писателем s5

После решения автора писатель переносит шаг 29.12.5 по его карте и сверяет манифест `c5source1`.
Затем берёт шесть файлов `tree_path` из дерева `presence`, ставит каждый по его `writer_path` и
фиксирует изменения в Git. Штатная сборка использует зафиксированный коммит.

```bash
bash dev/leaf_writer/opus/l1/start_pf_s5.sh NEW_LABEL --quick a4e
```

Для приёмки сверяются итоговый манифест, 19 самопроверок, целевые программы и
результаты `bash dev/leaf_writer/opus/l1/run_lw_parts.sh NEW_LABEL`.
Команды для PowerShell, признаки окончания и расположение журналов даны в инструкции для всех агентов.
[Короткая сборка](../../../../to_fable2_fast_build.md#s5-quick)

На копии общего коммита `50642a97c5a32d242af4a48a778baeebf9b3f06e` три последовательных состояния
штатного наложения дали приведённые выше манифесты. Во всех трёх случаях сверено содержимое каждого
из 1 939 файлов с собранной стадией. Штатный контроль отступов сообщил ноль глубоких перепадов.
[Протокол переноса](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/writer-transfer-c1abs1.tsv) ·
[Проект и проверки](../../../../design/revision-20261201/STEP2-SHALLOW-COPY.md#передача-типизированного-отсутствия-на-c1abs1)

На частной c1abs1 в широком прогоне прошли 385 исходных эталонов. В 42 поимённых миграциях
проверены исходники или уточнённые ожидания. С ними прошли 414 программ, включая все 394
ранее успешных на a4e. [Поимённая сверка](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/c1abs1-wide.tsv)

## Воспроизведение индекса через указатель

Для шага 29.11.3 замените `presence` в команде частного повтора на `pointer-index` и
выберите новую метку. На этой стадии изменены четыре файла относительно `c1abs1`.
В `tools/build.lm2` изменён список функций общего заголовка, поэтому сборщик для этого перехода
выбирает полную цепочку инструментов. Перенос на копии общего коммита `4be096f8b` воспроизвёл
все 1 939 файлов `c3index1`, а проверка отступов дала ноль глубоких перепадов.
SHA-256 манифеста — `6cc4d12e0d88fb6b20d86561f6bf28308a5f22d72bdf8528b0857177819f3b85`.
[Четыре файла для писателя](pointer-index-integration-files.tsv) ·
[Протокол четырёх стадий](../../../../steps/witnesses/opus-2911-shallow-copy-20261203/writer-transfer-c3index1.tsv) ·
[Правило индексации](../../../../design/revision-20261201/STEP3-LMX-ARRAY-ACCESS.md)
