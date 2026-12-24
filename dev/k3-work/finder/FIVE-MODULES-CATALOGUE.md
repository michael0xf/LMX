# Каталог пяти модулей перед удалением (база c3282ae20; только чтение)

Запрос haiku по поручению Opus. Все попадания — в `FIVE-MODULES-CATALOGUE.tsv` (63 строки: модуль, группа, file:line, текст). Поиск: `git grep -n -w NAME c3282ae20 -- lmx-dev/kernel-3/kernel lmx-dev/kernel-3/tests lmx-dev/kernel-3/programs tools`; собственный файл модуля исключён. Папки `libraries/` в базе нет.

| модуль (файл) | группы, объявленные модулем | попадания вне своего файла | где в списке модулей | тесты (acceptance_cases.tsv) |
| --- | --- | --- | --- | --- |
| `kernel/array_snapshot.lm2` | `ArraySnapshot:` (стр. 6) | 45 строк по `ArraySnapshot`: `tests/array_commit.lm2` (36, 46, 52), `tests/array_snapshot.lm2` (12–203, 20 строк), `tests/array_snapshot_oom.lm2` (44, 49, 113), `tests/array_snapshot_reason.lm2` (42–140, 19 строк); слово `array_snapshot` — в `tools/layout_src.sh:23` и `acceptance_cases.tsv:24` | `tools/layout_src.sh:23` (компонент `records`); в `layout.lm2` имён модулей нет | 3 своих: `array_snapshot.lm2` (стр. 24, `ArraySnapshotCheck\run`), `array_snapshot_oom.lm2` (стр. 26), `array_snapshot_reason.lm2` (стр. 25); плюс `array_commit.lm2` (стр. 23) — см. ниже |
| `kernel/array_commit.lm2` | `ArrayCommit:` (стр. 6) | 5 строк `ArrayCommit`, все в `tests/array_commit.lm2:76, 78, 80, 89, 98`; слово `array_commit` — `tools/layout_src.sh:23`, `acceptance_cases.tsv:23` | `tools/layout_src.sh:23` (компонент `records`) | `array_commit.lm2` (стр. 23, `ArrayCommitCheck\run`) |
| `kernel/frame_types.lm2` | `FrameTypes:` (стр. 9) | 2 строки `FrameTypes` в `tests/repair_graph.lm2:43, 44`; слово `frame_types` — `tools/layout_src.sh:22` | `tools/layout_src.sh:22` (компонент `types`) | нет теста с именем модуля; `repair_graph.lm2` (стр. 173) вызывает его |
| `kernel/syntax_graph.lm2` | `SyntaxGraph:` (стр. 4) | 3 строки `SyntaxGraph` в `tests/repair_graph.lm2:14, 25, 49`; слово `syntax_graph` — `tools/layout_src.sh:26` | `tools/layout_src.sh:26` (компонент `graph`) | `repair_graph.lm2` (стр. 173, `RepairGraphCheck\run`) |
| `kernel/record_words.lm2` | `RecordWords:` (стр. 7) | нет (кроме собственного файла); слово `record_words` — `tools/layout_src.sh:23` | `tools/layout_src.sh:23` (компонент `records`) | нет |

## Тесты: что вызывают кроме групп своего модуля

Тесты в `lmx-dev/kernel-3/tests/`; «свой» — группа модуля, которую тест проверяет. Группа самого теста (`ArraySnapshotCheck:` стр. 3, `ArraySnapshotOOMCheck:` стр. 5, `ArraySnapshotReasonCheck:` стр. 4, `ArrayCommitCheck:` стр. 1, `RepairGraphCheck:` стр. 2) не считается.

- **`array_snapshot.lm2`** (226 строк) — проверяет `ArraySnapshot`. **Вызывает другое:** `Records\` (стр. 42, 110, 168), `Ownership\` (14, 27, 90), `Arena\` (48, 54, 216), `Graph\arena_parent_count` (100–102), `Message\chunk_size` (7, 23), `ExecutionRoots\` (64, 67, 71), `RuntimeRecords\` (35, 103, 188), `Types\` (109, 159), `Arrays\arena_description_parent_count_source` (160), `Collection\arena_thread` (214), `ArrayCheck\arena_first_known_first_second_known_second` (158). **Проверяет что-то ещё: да.**
- **`array_snapshot_oom.lm2`** (128 строк) — **вызывает другое:** `Ownership\` (18–20), `Records\` (41, 47, 96), `Arena\` (53, 59), `Message\canonical_chunk_size` (11, 15, 16), `Thread\item\make_current` (10), `ExecutionRoots\` (93, 104), `RuntimeRecords\` (34), `Checkpoint\scratch_arena\mark` (90), `Checkpoint\arena_point\revert` (106). **Да.**
- **`array_snapshot_reason.lm2`** (142 строки) — **вызывает другое:** `Ownership\` (15–17), `Records\` (122–123), `Arena\` (78, 84), `Graph\arena_parent_count` (34), `Message\` (8, 12, 13), `ExecutionRoots\` (119, 130), `RuntimeRecords\` (33, 35, 36), `Checkpoint\scratch_arena\mark` (116), `Checkpoint\arena_point\revert` (130). **Да.**
- **`array_commit.lm2`** (102 строки) — проверяет `ArrayCommit`, но **вызывает `ArraySnapshot\arena_token_to_int\release` (стр. 52) и `ArraySnapshot\arena_source_snapshot_token_to_int\capture` (`capture` стр. 36; `release` стр. 46 и 52), то есть другой модуль (`array_snapshot`)**. Также `Records\` (74, 91), `Ownership\` (13), `Arena\` (85), `Graph\arena_parent_count` (22–24), `Message\` (6, 9), `ExecutionRoots\` (39, 40, 43), `RuntimeRecords\` (25–27), `Collection\arena_thread` (83). **Да — и зависит от `array_snapshot`.**
- **`repair_graph.lm2`** (52 строки) — проверяет `SyntaxGraph` и `FrameTypes` (оба — модули к удалению). **Вызывает другое:** `Records\` (11, 12, 41), `Arena\` (6, 51), `Graph\arena_parent_count` (21, 38), `Types\` (7, 10, 41), `Modifiers\` (29, 31, 33), `Names\` (13, 15, 48). **Да.**

## Тесты модулей `frame_types` и `record_words`

По имени модуля и группы теста нет: `frame_types` — только `repair_graph.lm2` (через `FrameTypes\frame_arena_element_axes\create`, стр. 43–44); `record_words` — ни одного теста.

## Что означают находки для удаления

- `array_commit` — единственный из пяти модулей с вызовом другого из пяти (`ArraySnapshot`, `tests/array_commit.lm2:36, 46, 52`). Удалять `array_snapshot` одновременно с `array_commit` или переносить эту проверку.
- `frame_types` и `syntax_graph` проверяются одним тестом `repair_graph.lm2`, который также вызывает модули `Modifiers`, `Names`, `Types`, `Graph`, `Records`.
- `record_words`: в tracked-дереве (`kernel`, `tests`, `programs`, `tools`) имя группы `RecordWords` не встречается нигде, кроме собственного файла. Кандидат на удаление; не проверял, собирается ли группа из строк (например, через `sys.` или имя, склеенное из частей).
