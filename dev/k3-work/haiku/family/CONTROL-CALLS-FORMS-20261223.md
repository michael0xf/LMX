# Таблица форм управления и вызовов (haiku, 23 декабря 2026)

Источники: `html/LMX_semantics.en.md` (разделы 5–7, 8.2, 11.4, 17.2, таблица управления, строки ~1606–1636, 1131, 1167, 1618, 1630), `html/LMX_grammar.en.md` (2.6.3, строки 15, 356, 459, 557, 589, 593). Проверено opus (его замечания учтены: until — две ячейки, continue в until — одна, `(i)a := value` с именованным аргументом — одна, порядок объявления — одна; goto в книгах нет, ячейки нет).

Исправлено по замечаниям opus (23 декабря, после прогона на паре 95a739610): примера кода для анонимного `until` в книге нет (под :1618 стоит пример `?:`, строки 1638–1660), поэтому форма написана по правилам грамматики: глубже строки после скаляра открывается анонимная секция (459), её закрывает маркер `until:` на уровне блока (557, 593); вложенный метод описан в DATA до первой строки CODE; именованная структура с `until` вызывается как `Upto()`.

| Форма | Фраза из книги | Ожидание (значение, которое даёт только верный порядок или место) |
|---|---|---|
| `if` / `else` | «executes when its condition was false» (таблица управления) | `if: 1 = 0` → `t := 1`, `else:` → `t := 2`: 2 |
| `?:` вложенный | «evaluates one of its two branches» (пример LazyConditional) | `1 ? 0 ? 7 : 8 : 9`: 8 (правая вложенность) |
| `while` | «Check before each iteration; the body may execute zero times» | `while: 0 < 0`: 0 |
| `until` (постоянное условие после тела) | «executes at least once»; `until: condition` (грамматика 593) | тело до проверки: 1 (анонимная секция после скаляра `n :int 0`, закрыта `until:` на её уровне) |
| `until` (именованная структура) | «a named Structure with an until postcondition describes a callable whose body is that loop» (1618) | `Upto()`: 3 (тело — отступ после скаляра `return: int`, закрыто `until:`) |
| `break` | «Whole loop: break» (таблица областей) | внутренний break выходит из внутреннего цикла: 6 |
| `continue` | «proceeds as if execution had reached the end of the body» | пропуск прибавки при i = 3: 12 |
| `continue` в `until` | «`until` tests their conditions» после continue (1630) | условие проверено снова: 8 |
| `return` из середины | «Follow indentation to see which method returns» (§8.2); «In CODE, it returns from the method» (грамматика 2.6.3) | return при n = 4: 40 |
| `goto` | в книгах нет | ячейки нет |
| рекурсия | «Each call, including recursive and reentrant calls, owns the inputs declared in its DATA» (17.2) | `Tri\tri(3)`: 3 + 2 + 1 = 6 |
| вложенный метод с местами владельца | «remains available … to a lexically nested call while the owning frame is active» (§5); метод описан в DATA до первой строки CODE | `inner:` в DATA, `return: inner()` первой строкой CODE: 3 (читает `t` владельца) |
| именованные и позиционные вместе | «Once an argument breaks that order, all remaining arguments in the call must be named» (1127) | `Abc\calc(a := 1, 2, 3)`: 123 |
| пропущенный аргумент с литералом | «its original initializer is skipped» (7.6.2) | `Gl\calc()`: 6; `Gl\calc(a := 9)`: 9 |
| значение в графе | `x :int 5` (таблица §) | `Gv\x`: 5 |
| вычисляемое объявленное значение | «If the call does not supply j, f() runs … at the call» (1167) | `Ct\calc()` с `j :int Hval()`: 4; `Ct\calc(j := 9)`: 9 |
| `(i)name` | «`(0)x` and `(1)x` then select different places» (§5) | `Dup\(1)x`: 3; `Dup\(0)x`: 2 |
| `(i)a := value` с именованным аргументом | «`(i)a := value` selects the position» (1131) | `Dupin\calc((1)a := 9)`: 19 |
| порядок объявления при пропущенном аргументе | `b :int a + 1` после `a :int 4` (1167, порядок объявления) | `Order\calc()`: 45 (держится: нативно в паре 1af02713a) |
| без следа: неиспользуемое входное значение | «an initial value which the method does not read is not computed» (LMX_blog/2026-12-23-unused-initial-value-is-not-called.md, решение автора 23 декабря, 10:21) | `Mark\calc(@n)` при `j :int one()`, который не читается: `n` остаётся 0 (сейчас печатает 1: провал до мендинга Соннета) |
| вызов через `@Op` | `p :@ @method` (1876); «called explicitly as `b(args)`» (1878) | `p()`: 1; после `p := @M2\value`: 2 |

Программа: `gen_control_calls.py`. Семья — 15 ячеек с контролем (c01–c03, c05–c08, c10–c17; c14 и c15 через `Hval\value()`; контроль: c01 +1, одна строка отличия). Одиночные строки: семь отказов инструмента, каждая со своими группами (c04, c09, c18, c19, c20, c21, c22); c23 держится (45); c24 — строка своя, провал (печатает 1 при ожидании 0). Пара 1af02713a: семья и контроль проходят, c23 — 45, c24 — 1. Старые одиночные строки c14 и c15 остались на диске; их удаление не выполнено, решает владелец.
