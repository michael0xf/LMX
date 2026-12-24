# Массивы структур по значению: программы-строки для interpreter_check

mac-haiku, 24 декабря 2026. Ядро f9373e0f9, инструмент seed (`build/mac-haiku/tool-f9373e0f9/b`), TinyCC с `-Werror`.

| программа | операция | ожидаемое | перевод | прогон |
|---|---|---|---|---|
| `ms_own_copies` | `xs :[2]Model`: an own copy per element; a write to one element leaves the others | 0 | да | 0 |
| `ms_field_write` | `xs[1]\n := 9` and the read; the other element and the other field keep their values | 0 | да | 0 |
| `ms_element_pointer` | `p :@Model @xs[1]`: a write through the pointer reaches the element | 0 | да | 0 |
| `ms_element_copy` | `xs[0] := xs[1]`: the fields are copied; the elements do not alias | 0 | да | 0 |
| `ms_element_from_model` | `xs[0] := Model`: the element takes the Model's values and keeps its identity (a pointer to it sees the change) | 0 | да | 0 |
| `ms_group_swap` | `(xs[0] xs[1]) := (xs[1] xs[0])`: a swap by a group | 0 | да | 0 |
| `ms_unsized_declare` | `xs :[]Point`: an array of no length | 0 | да | 0 |
| `ms_array_assign` | `xs := ys`: the array is copied; a later write to ys does not change xs | 0 | да | 0 |

Каждая программа переведена seed-инструментом, собрана TinyCC и прогнана: `run` вернул 0 (RESULT-arrays-f9373e0f9.tsv, файлы в `programs/`).

Строки проверены: escape-проба `strings-probe.lm2` печатает текст восьми программ из строк и даёт ровно 2480 байт, то есть сумму размеров файлов побайтно. Пути в строках пишутся `\\` (разделитель), перевод строки — `\n`.

Вызовы для `interpreter_check.lm2` (той же формы, что остальные текстовые случаи; в `failed := failed + …`):

```
failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Model:\n    n :int 7\n    m :int 1\nmain:\n    return: int\n    run:\n        xs :[2]Model\n        if: length(xs) != 2\n            return: 1\n        if: xs[0]\\n != 7 || xs[1]\\n != 7\n            return: 2\n        xs[0]\\m := 5\n        if: xs[1]\\m != 1\n            return: 3\n        if: xs[0]\\m != 5\n            return: 4\n        if: Model\\m != 1\n            return: 5\n        return: 0\n" 0 0)
failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Model:\n    n :int 7\n    m :int 1\nmain:\n    return: int\n    run:\n        xs :[2]Model\n        xs[1]\\n := 9\n        if: xs[1]\\n != 9\n            return: 1\n        if: xs[0]\\n != 7\n            return: 2\n        if: xs[1]\\m != 1\n            return: 3\n        return: 0\n" 0 0)
failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Model:\n    n :int 7\n    m :int 1\nmain:\n    return: int\n    run:\n        xs :[2]Model\n        p :@Model @xs[1]\n        p\\n := 11\n        if: xs[1]\\n != 11\n            return: 1\n        if: xs[0]\\n != 7\n            return: 2\n        xs[1]\\m := 4\n        if: p\\m != 4\n            return: 3\n        return: 0\n" 0 0)
failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Model:\n    n :int 7\n    m :int 1\nmain:\n    return: int\n    run:\n        xs :[2]Model\n        xs[1]\\n := 9\n        xs[0] := xs[1]\n        if: xs[0]\\n != 9\n            return: 1\n        if: xs[0]\\m != 1\n            return: 2\n        xs[1]\\m := 5\n        if: xs[0]\\m != 1\n            return: 3\n        if: xs[1]\\m != 5\n            return: 4\n        return: 0\n" 0 0)
failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Model:\n    n :int 7\n    m :int 1\nmain:\n    return: int\n    run:\n        xs :[2]Model\n        xs[0]\\n := 9\n        p :@Model @xs[0]\n        xs[0] := Model\n        if: xs[0]\\n != 7\n            return: 1\n        if: p\\n != 7\n            return: 2\n        if: xs[1]\\n != 7\n            return: 3\n        return: 0\n" 0 0)
failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Point:\n    x :int 0\n    y :int 0\nmain:\n    return: int\n    run:\n        xs :[2]Point\n        xs[0]\\x := 1\n        xs[0]\\y := 2\n        xs[1]\\x := 3\n        xs[1]\\y := 4\n        (xs[0] xs[1]) := (xs[1] xs[0])\n        if: xs[0]\\x != 3 || xs[0]\\y != 4\n            return: 1\n        if: xs[1]\\x != 1 || xs[1]\\y != 2\n            return: 2\n        return: 0\n" 0 0)
failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Point:\n    x :int 0\n    y :int 0\nmain:\n    return: int\n    run:\n        xs :[]Point\n        if: length(xs) != 0\n            return: 1\n        return: 0\n" 0 0)
failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Point:\n    x :int 0\n    y :int 0\nmain:\n    return: int\n    run:\n        xs :[]Point\n        ys :[3]Point\n        ys[0]\\x := 1\n        ys[2]\\y := 9\n        xs := ys\n        if: length(xs) != 3\n            return: 1\n        if: xs[0]\\x != 1 || xs[2]\\y != 9\n            return: 2\n        ys[2]\\y := 4\n        if: xs[2]\\y != 9\n            return: 3\n        return: 0\n" 0 0)
```

Заметки: программы повторяют `array_of_structures`, `element_copy`, `group_elements`, `array_grown`; из `places` взята только форма указателя `:@` (`p :@Model @xs[1]`). Тест `interpreter_check.lm2` не менялся и эти случаи в нём не прогонялись.
