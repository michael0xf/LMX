# Отказные формы из refusals-06613c4ca.tsv: что говорит книга

Поручение haiku. Поиск только чтения, решений нет. Книги: `html/LMX_semantics.en.md` (основная), `html/LMX_grammar.en.md` (искал теми же словами; больших совпадений не дало).

Колонка «вывод»: «законна по книге» — предложение прямо делает форму законной; «нет предложения» — ни одно предложение не говорит ни «законна», ни «запрещена»; «ближайшее» — не решает, но относится к теме.

| case | файл:строка | предложение дословно | вывод |
|---|---|---|---|
| test_expression | LMX_semantics.en.md:1468 | A stored `test:` form remains data. It runs for the corresponding `satisfies` check or in the build-test phase. | ближайшее; про выражение рядом с эталоном нет |
| test_unreadable | LMX_semantics.en.md:1468 | (то же) | ближайшее; про Frame, который не отличить от проверки, нет |
| type_word_input | — | нет предложения (системные TYPE-имена на входе не описаны) | нет предложения |
| shape_local | LMX_semantics.en.md:2409 | The first source of one merge supplies the model layout. | ближайшее; про локаль-указатель на исходную структуру нет |
| pointer_other | LMX_semantics.en.md:1501 | An Array formal receives copied elements; a pointer formal retains a shared target, an alias. | ближайшее; про цель другой раскладки нет |
| pointer_return_other | — | нет предложения | нет предложения |
| pointer_return_field | — | нет предложения | нет предложения |
| pointer_field_initial | LMX_semantics.en.md:1167 | The selected implementation supplies the initial value for a new place of its own. | ближайшее; про ссылку как начальное значение поля графа нет |
| computed_field | LMX_semantics.en.md:447 | A computed description preserves its source expressions and lexical bindings. | ближайшее; про вычисляемое поле и чтение как значение нет |
| view_refused | LMX_semantics.en.md:709 | A standalone View is an ordinary Array whose system parent specifies its source and access context. | ближайшее; про вид числа нет |
| os_branch_absent | — | нет предложения (слова `os:` в книгах не найдены) | нет предложения |
| os_branch_signature | — | нет предложения | нет предложения |
| os_branch_other | — | нет предложения | нет предложения |
| refused_structure_zeros | — | нет предложения | нет предложения |
| walk_v3_refused_p2_pointer | LMX_semantics.en.md:1822 | Pointer depth counts successive pointer levels; Array rank counts its axes. | ближайшее; семейство P2 через указатель не описано |
| refused_same_fields_field | LMX_semantics.en.md:1501 | (см. pointer_other) | ближайшее; про адрес равных полей нет |
| refused_same_fields_return | — | нет предложения | нет предложения |
| refused_same_fields_initial | — | нет предложения | нет предложения |
| refused_structure_array | — | нет предложения (Array структур по значению не описан) | нет предложения |
| method_table_by_path | LMX_semantics.en.md:1881 | `p :@ @method` declares a pointer to the known method Structure without calling it. | ближайшее; таблица ссылок на методы по пути не описана |
| refused_structure_element | — | нет предложения | нет предложения |
| int_pow | LMX_semantics.en.md:2317 | Powers, negative or fractional exponents, `0 ** 0`, numerical failures and write atomicity follow the selected numeric and write contracts. | ближайшее; отсылает к контракту, законность не решает |
| double_pow | LMX_semantics.en.md:2317 | (то же) | ближайшее; отсылает к контракту |
| refused_computed_default_address | — | нет предложения | нет предложения |
| arrays_pointer_depth_m11 | LMX_semantics.en.md:1822 | (см. walk_v3) | ближайшее; объявление указателя глубины 2 по счётчику не описано |
| control_calls_c04 | LMX_semantics.en.md:1618 | An anonymous `until` body runs in the current activation. | законна по книге (анонимный until в текущей активации) |
| control_calls_c09 | LMX_semantics.en.md:1618 | The same headed form in CODE calls its head and supplies actual arguments under the common call rules. | ближайшее; вложенный метод, вызванный из CODE владельца, прямо не назван |
| control_calls_c18 | LMX_semantics.en.md:1883 | A stored callable pointer `b` is called explicitly as `b(args)` or `b: args`. | законна по книге (вызов через указатель на метод) |
| control_calls_c19 | LMX_semantics.en.md:1881 | `p := @otherMethod` changes its target when the types are compatible. | законна по книге (после переназначения) |
| control_calls_c20 | LMX_semantics.en.md:1618 | A named Structure with an `until` postcondition describes a callable whose body is that loop. | законна по книге (именованный until как вызываемое) |
| control_calls_c21 | LMX_semantics.en.md:1630 | After `continue` the loop proceeds as if execution had reached the end of the body. Thus … `while` and `until` test their conditions. | законна по книге (continue в until) |
| control_calls_c22 | LMX_semantics.en.md:475 | Once a same-named place appears on the same level, an ambiguous reference requires `(number)name`. | законна по книге (форма с номером вхождения) |
| refused_array_field_text | — | нет предложения | нет предложения |
| registry_mixed | LMX_semantics.en.md:2767 | Tables and registries are ordinary data Structures. | ближайшее; смесь метода и объявления в реестре не описана |
| path_through_root | LMX_semantics.en.md:450 | 5.5.1. Structures and variables (заголовок раздела) | ближайшее; путь через указатель-поле графа не описан |
| refused_throws_expression | LMX_semantics.en.md:1673 | `throws` lists failure names, not exception types. | ближайшее; throws внутри большего выражения не описан |

Итог по 36 строкам: законна по книге — 6 (control_calls_c04, c18, c19, c20, c21, c22). Нет предложения вообще — 17. Ближайшее, но не решает — 13. Статусы «законна» — по прямым словам книги; сами acceptance-заметки («not written yet») здесь не оценивались.

Ограничение: `os:` в книгах не найден вовсе; грамматику искал по тем же словам, полного чтения не делал.
