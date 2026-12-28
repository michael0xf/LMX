# inner-declaration-all

Правило (docs/spec/LMX_semantics.en.md:1221): «A declaration *executed inside an expression* retains ordinary declaration/admission and scope rules; its value is the value assigned.» Объявление внутри выражения — то же объявление, что на отдельной строке; его значение — присвоенное значение.

Ответы восьми программ — по правилу: то же, что дало бы объявление отдельной строкой перед выражением. Программы не запускались и не собирались. Флаг «1» значит: программа возвращает 1, если чтение объявленного места прошло.

Файл — ответ — почему:
- decl_char.lm2 — 131 — `c :char 65` внутри n: значение 65, n = 1 + 65 = 66; `return: n + c` = 66 + 65 = 131.
- decl_widths.lm2 — 11 — `s :short 2` и `z :size_t 3` внутри n: n = 1 + 2 + 3 = 6; `return: n + s + z` = 6 + 2 + 3 = 11. `l` читается строкой позже и на ответ не влияет.
- decl_bool.lm2 — 1 — флаг: `b :bool true` внутри b2, чтение `c2 :bool b` на следующей строке. Литерал `true` не сверен со спецификацией.
- decl_float.lm2 — 1 — флаг: `f :float 1.5` внутри g, чтение `h :float f`. Литерал 1.5 не сверен.
- decl_pointer.lm2 — 1 — флаг: указатель `p :@int` внутри q, чтение `r :@int p` как значения. Разыменование не написано.
- decl_pointer_structure.lm2 — 1 — флаг: указатель `p :@Point` внутри q, чтение `r :@Point p`.
- decl_bigint.lm2 — 1 — флаг: `b :bigint 7` внутри c2, чтение `d2 :bigint b`. Литерал 7 для bigint не сверен.
- decl_decimal.lm2 — 1 — флаг: `d :decimal 7` внутри e2, чтение `f2 :decimal d`. Литерал 7 для decimal не сверен.
- call_operand_read_after.lm2 — вопрос у opus — `f(1 + (v :int 2))` и чтение v после вызова: по :1217 присваивание в actual пишет место вызова; ответ не берём до решения opus.
- call_operand_value.lm2 — вопрос у opus — тот же вызов, ответ из значения вызова; ответ не берём до решения opus по :1217.
