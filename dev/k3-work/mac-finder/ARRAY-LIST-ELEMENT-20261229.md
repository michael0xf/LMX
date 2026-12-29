# Массив элементом списка массива большей размерности (29 декабря 2026)

Только поиск. Источники: `html/LMX_semantics.en.md`, `html/LMX_semantics.ru.md`, `docs/spec/ARRAY_STORAGE.en.md`, `docs/spec/ARRAY_EXPRESSIONS.en.md`, `docs/spec/ARRAY-SHAPE-ALGORITHM-20261223` (в дереве такого файла нет: `docs/spec/` — ищется по имени, не найден), `dev/k3-actors/fable/WALK-NOTES-20261222.md`. Цитаты короткие.

| форма | есть в тексте | файл:строка | фраза (коротко) |
|---|---|---|---|
| `xs :[1][3][2]int [a]` при `a :[3][2]int` | частично | `docs/spec/ARRAY_EXPRESSIONS.en.md:83` | «`[arr2]` contains one whole arr2 reference. It does not flatten or copy arr2, request broadcasting, or add a dimensional claim to its element.» — то есть элемент списка-ссылка, не уплощается; что «[a]» в типе `[1][3][2]int` допустим как список целого массива, прямо не сказано |
| `m :[2][3]int [u v]` при `u :[3]int` | частично | `docs/spec/ARRAY_STORAGE.en.md:750` | «The grouping of a written list is its nested groups; the grouping of a typed Array is its axes. A flat source has no grouping, so the receiver's extents part its elements.» — про вложенные группы списка, а не про переменные `u`, `v` как строки |
| вложенный литерал `[[1 2] [3 4]]` | да | `docs/spec/ARRAY_EXPRESSIONS.en.md:83` | «Both `[1 2; 3 4]` and `[[1 2] [3 4]]` are admitted row forms…» |
| то же | да | `docs/spec/ARRAY_STORAGE.en.md:315`, `:606` | пример `var32 :[3][2]int [[1 2] [3 4] [5 6]]`; `[][]int: [[1 2] [3 4] [5 6]]` |
| то же, неверная форма | да | `docs/spec/ARRAY_STORAGE.en.md:714` | `[2][3]int: [[1 2] [3 4] [5 6]]` — «Invalid explicit rows: their `[3,2]` form contradicts written `[2,3]`» |
| список массивов `[]@[]int` | да | `docs/spec/ARRAY_STORAGE.en.md:24` | «`[]@[]int` remains an ordinary composition of reference and Array requirements.» (прежнее описание `[][]int` как отдельного вида отменено) |
| sys.resize / добавление массива элементом | нет (для элемента-массива) | `docs/spec/ARRAY_STORAGE.en.md:240–243` | про resize: «Dynamic resize respects all specified axis constraints. A fixed Array's length cannot be changed through resize…»; «an Array of another arena, a fixed Array, or a failed allocation is an error» — о длине и арене, не о массиве как элементе |

## Что текст молчит
- `[u v]` с переменными-массивами как строки матрицы: прямой фразы нет (есть только `[arr2]`-ссылка).
- Вставка массива элементом через `sys.resize`/`sys.reserve`: текст описывает рост длины и арену, но не говорит, что элемент — массив большей размерности.
- В `WALK-NOTES-20261222.md` (строка 1120) — только «an element of `[]Model` is a Structure»; о массивах-элементах там ничего нового не нашлось.
