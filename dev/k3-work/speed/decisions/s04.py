ITEMS = [
("array-address-types", "Составная форма типа без основы — законченный тип: `[](3)`, `[]@`, `[5]@`, `[](2)@(3)`", "`[](2)@(3)` — то же, что `[][]@@@`.", []),
("type-prefix-forms", "Число в скобках при префиксе — счётчик: протяжённость оси, число осей или глубина указателя, но не длина", "", ["type-prefix-forms-3"]),
("type-prefix-forms-2", "Группа после префикса — счётчик, а не основа типа: в `@(N)Lib\\T` `(N)` задаёт глубину указателя", "", []),
("grammar-graph-methods", "У Array без типа элемента размер элемента — `sizeof(unsigned char)`", "", []),
("typeref-structure", "В записи `{type value}` поле типа — адрес описания типа; пользовательская Structure описывает себя сама", "", []),
("data-and-assignment-6", "Именованный примитивный лист достижим по имени: после `i :int 5` в `S` это `S\\i`", "", []),
]
GONE = [("step-by-name-by-the-address-of-the-name-3", "уже в пункте fable_pc за 26 декабря о типе значения, прочитанного через шаг по имени"), ("step-by-name-by-the-address-of-the-name-4", "там же")]
RENAME = {"array-address-types": "type-form-without-base", "type-prefix-forms": "count-is-not-a-length", "type-prefix-forms-2": "group-after-prefix-is-a-count", "grammar-graph-methods": "untyped-array-element-is-a-byte", "typeref-structure": "type-is-the-address-of-its-description", "data-and-assignment-6": "named-primitive-leaf"}
