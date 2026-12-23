# Таблица форм управления и вызовов (haiku, 23 декабря 2026)

Источники: `html/LMX_semantics.en.md` (разделы 5–7, 8.2, 11.4, 17.2, таблица управления, строки ~1606–1636, 1131, 1167, 1618, 1630), `html/LMX_grammar.en.md` (2.6.3, строка 593). Проверено opus (его замечания учтены: until — две ячейки, continue в until — одна, `(i)a := value` с именованным аргументом — одна, порядок объявления — одна; goto в книгах нет, ячейки нет).

| Форма | Фраза из книги | Ожидание (значение, которое даёт только верный порядок или место) |
|---|---|---|
| `if` / `else` | «executes when its condition was false» (таблица управления) | `if: 1 = 0` → `t := 1`, `else:` → `t := 2`: 2 |
| `?:` вложенный | «evaluates one of its two branches» (пример LazyConditional) | `1 ? 0 ? 7 : 8 : 9`: 8 (правая вложенность) |
| `while` | «Check before each iteration; the body may execute zero times» | `while: 0 < 0`: 0 |
| `until` (постоянное условие после тела) | «executes at least once»; `until: condition` (грамматика 593) | тело до проверки: 1 |
| `until` (именованная структура) | «a named Structure with an until postcondition describes a callable whose body is that loop» (1618) | вызов `Upto\step()`: 3 |
| `break` | «Whole loop: break» (таблица областей) | внутренний break выходит из внутреннего цикла: 6 |
| `continue` | «proceeds as if execution had reached the end of the body» | пропуск прибавки при i = 3: 12 |
| `continue` в `until` | «`until` tests their conditions» после continue (1630) | условие проверено снова: 8 |
| `return` из середины | «Follow indentation to see which method returns» (§8.2); «In CODE, it returns from the method» (грамматика 2.6.3) | return при n = 4: 40 |
| `goto` | в книгах нет | ячейки нет |
| рекурсия | «Each call, including recursive and reentrant calls, owns the inputs declared in its DATA» (17.2) | `Tri\tri(3)`: 3 + 2 + 1 = 6 |
| вложенный метод с местами владельца | «remains available … to a lexically nested call while the owning frame is active» (§5) | `inner()` читает `t` владельца: 3 |
| именованные и позиционные вместе | «Once an argument breaks that order, all remaining arguments in the call must be named» (1127) | `Abc\calc(a := 1, 2, 3)`: 123 |
| пропущенный аргумент с литералом | «its original initializer is skipped» (7.6.2) | `Gl\calc()`: 6; `Gl\calc(a := 9)`: 9 |
| значение в графе | `x :int 5` (таблица §) | `Gv\x`: 5 |
| вычисляемое объявленное значение | «If the call does not supply j, f() runs … at the call» (1167) | `Ct\calc()` с `j :int Hval()`: 4; `Ct\calc(j := 9)`: 9 |
| `(i)name` | «`(0)x` and `(1)x` then select different places» (§5) | `Dup\(1)x`: 3; `Dup\(0)x`: 2 |
| `(i)a := value` с именованным аргументом | «`(i)a := value` selects the position» (1131) | `Dupin\calc((1)a := 9)`: 19 |
| порядок объявления при пропущенном аргументе | `b :int a + 1` после `a :int 4` (1167, порядок объявления) | `Order\calc()`: 45 |
| вызов через `@Op` | `p :@ @method`; «called explicitly as `b(args)`» (11.4) | `p()`: 1; после `p := @M2\value`: 2 |

Программа: `gen_control_calls.py`, одна программа `ControlCalls` из 23 ячеек и контроль (c01 2 → 3). Перевод — на паре после join124.
