# Общие ссылки в тексте sys.toLmx (mac-sonnet, поручение Opus по странице fable_pc)

Страница: `dev/k3-actors/fable/SHARED-REFERENCES-IN-SAVED-TEXT-20261223.md`. Случаи mac-haiku: `dev/k3-work/mac-haiku/tests/shared_ref_{1..5}.lm2`.

## Красное состояние на 1a47c49fa+b3ae4db17 (прогнано 23 декабря, `scratchpad/refs/run.sh`)

- 1–3 (два указателя на одно, цикл двух, ссылка вверх): текст — `p :@X 4379071112`, `next :@B 4672665944`, `owner :@Parent 5217948192`: указатель печатается машинным адресом числом.
- 4 (клетка с чужой Structure): `Source` напечатан дважды.
- 5 (указатель вне сохраняемого): `sys.toLmx` вернул 0, места не назвал.

Исправления, нужные самим тестам (сделаны только в копиях): `Graph\arena_bytes_parent_count\create` не существует — брать `Literal\arena_bytes_count\text`; `find(arena rootStruct "Root")` → `find(arena root "Root")`; в случае 4 имя `source` занято строкой; `aim`/`read_target` должны писать и читать САМУ запись (`(cast: (@@) cell)`), не `cell\storage`.

## Срезы

1. Writer пишет указатель с целью как `@путь` (1, 2, 3, 5). 2. Builder доводит `@путь` до `{@T адрес}` — место согласовать с coder. 3. Клетка с чужой Structure по `parent` (4).
