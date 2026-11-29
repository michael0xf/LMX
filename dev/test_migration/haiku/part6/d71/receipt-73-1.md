# Расписка Haiku: -73: private_binding A (один вариант), own_effects B (SONNET-HAIKU-TESTMIG-20261129-71)

| строка | партия | база | попытка | значения | класс | маршрут / вопрос |
| --- | --- | --- | --- | --- | --- | --- |
| private_binding.lm3 | g3 | PASS (ok) | run/exit 0 PASS (один вариант) | private_result 2110 и library_source 10 совпали с .expected; public_result 2110 и header_result 2010 — дубли вариантов, в историю (-73) | A | правило 20: действующий вариант — лексическое чтение x у Library (10) и явный путь Library\x; дубли вариантов CodePublic и DataPrivate в историю; предлагаемое имя по лексической привязке: lexical_library_read.lm3 |
| own_effects.lm3 | g2 | PASS (ok) | run/exit 0 PASS (именованный вариант) | первые шесть значений совпали у именованного варианта mytest(a := a_case\a(5)); позиционный вызов с именем формала не проверяется (-73) | B | правило 9/11: запись mytest(a: 5) — позиционный вызов с именем, совпадающим с формалом a; перевод даёт либо positional a(5) (имя потеряно), либо именованный a := a(5) (другой вызов); форма не выражена |

Классы: A 1, B 1

## Попытки (SHA-256)

- daaffbddf87ff26b1076236587325cba4e3157523edef2877cb4405fe49c9c65  part6/attempts/g3/private_binding.lm3
- f043ba861e31a39b246af6b06eeef7367bd347526360b62cbb8485bf22dd7c0c  part6/attempts/g2/own_effects.lm3
