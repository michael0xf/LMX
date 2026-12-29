# Отказы переводчика в судье экземпляров (a3 f28, 70 программ)

Прогон первый, `results-v1`: переводчик отказал 35 программам, все отказы словами. Буквенная дорога в этом прогоне: 12 PASS, остальные 23 — 126 со словами или числа (разбор ниже). Сведение по словам; слова сокращены до сути, полная строка — в `results-v1.tsv` (колонка words).

| # | слова отказа (суть) | программ | какие программы | чего не хватает массиву экземпляров в 233 |
|---|---|---|---|---|
| 1 | a whole element of an Array of Structures held by value | 17 | inst_decl_arr, inst_decl_out, inst_grow_arr, inst_grow_out, inst_listbare_arr, inst_listbare_out, inst_listptr_arr, inst_listptr_out, inst_regrow_arr, inst_regrow_meth, inst_regrow_nest, inst_regrow_out (xs); inst_inner_arr, inst_inner_out, inst_text_arr, inst_text_nest, inst_text_out (ys) | элемент массива структур, взятый по значению целиком |
| 2 | a computed step after a step that runs | 6 | inst_decl_in, inst_inner_in (100); inst_grow_in, inst_regrow_in (xs); inst_listbare_in, inst_listptr_in (Model) | вычисляемый шаг пути после шага, который исполняется |
| 3 | an operation whose operands only a conversion joins \ | 4 | inst_decl_nest, inst_grow_nest, inst_listbare_nest, inst_listptr_nest | операция с путём через приведение (\\) у вложенной структуры |
| 4 | This kind of path step is not written yet. set | 3 | inst_decl_meth, inst_grow_meth, inst_inner_meth | вызов метода вложенной структуры как шаг пути |
| 5 | A square that is not an index, here the extent [2] before a TYPE | 2 | inst_listbare_meth, inst_listptr_meth | квадратные скобки с размером перед типом в списке элементов |
| 6 | a place of a group of methods behind a pointer to its Structure | 1 | inst_text_meth | метод группы за указателем на структуру |
| 7 | a named block that has no value stands where a value is due | 1 | inst_inner_nest | именованный блок без значения там, где нужно значение (Outer) |
| 8 | A name that is not declared here is not written yet (link) | 1 | inst_text_in | имя внутреннего указателя link, объявленного вне места |

Итого: 17 + 6 + 4 + 3 + 2 + 1 + 1 + 1 = 35.

## Буквенная дорога в этом прогоне
- PASS (100): 12 строк (все буквенные инстанции без отказа на этом прогоне).
- 126 со словами «a call of a post was not made: …» — 17: инстанция не выполнена, слова в выводе переводчика (не интерпретировано).
- Числа, не 100, без слов — 6 (разбор: это строки с проверкой 2 и 3, которые мы исправили по правилу merge: у каждого экземпляра своя `out`; см. ниже).

## Молча неверных у судьи — ни одной
По разбору mac-opus: проверка 2 в `*_out_letter` и вызов метода `set` в `*_meth` были записаны неверно, ядро право. После исправления (вызов возвращает 107, путь A остаётся 3; `out` у каждого экземпляра своя) молча неверных строк у судьи нет.

## Вложенный шаг через указатель (coder)
По просьбе mac-opus: у переводчика вложенный шаг через указатель — программы `*_nest` (inst_decl_nest, inst_grow_nest, inst_listbare_nest, inst_listptr_nest, inst_regrow_nest, inst_text_nest, inst_inner_nest). Отмечены по имени; ожидание 100 не менялось; работа по ним — у coder.

## Отказы интерпретатора (буквенная дорога, код 126): 17 программ

Сведение по словам из `results/results-a3-corrected.tsv` (колонка words). Прогон не нужен: слова уже в файле. Все 17 — код 126 со словами.

| слова отказа (суть) | программ | какие программы |
|---|---|---|
| a computed step after a step that runs is not interpreted yet | 6 | inst_decl_in_letter, inst_grow_in_letter, inst_inner_in_letter, inst_listbare_in_letter, inst_listptr_in_letter, inst_regrow_in_letter |
| a call of what is not one method of the program is not interpreted yet | 6 | inst_decl_meth_letter, inst_grow_meth_letter, inst_inner_meth_letter, inst_listbare_meth_letter, inst_listptr_meth_letter, inst_regrow_meth_letter |
| a path whose Structure is not found is not interpreted yet | 3 | inst_inner_arr_letter, inst_inner_nest_letter, inst_inner_out_letter |
| a name that no place of the method has is not interpreted yet | 1 | inst_text_in_letter |
| a dereference of a null pointer | 1 | inst_text_out_letter |

Итого: 17 программ с отказом интерпретатора.
