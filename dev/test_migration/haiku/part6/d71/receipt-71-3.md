# Расписка Haiku: строки 21–30: четыре node/dynamic/occurrence и шесть named-строк и nested (SONNET-HAIKU-TESTMIG-20261129-71)

| строка | партия | база | попытка | значения | класс | маршрут / вопрос |
| --- | --- | --- | --- | --- | --- | --- |
| node_inner_write.lm3 | g1 | PASS (ok) | run/exit 0 PASS | first 4, second 9, cell 14 совпали с .expected | A | правило 21: node\total во вложенном sub inner -> outer_case\total (node = область outer_case) |
| node_vs_dynamic.lm3 | g2 | PASS (ok) | run/exit 0 PASS | r 2510 совпало с .expected | A | правило 17: принимающее x объявлено dynamic: int: x в области probe_case; node\x -> Store\x (правило 16/21) |
| own_effects.lm3 | g2 | PASS (ok) | run/exit 0 PASS | first 36, after_first 1, second 36, after_second 2, altered 7, preserved 5 совпали с .expected | A | правило 1–3: a, mytest, alter в области; mytest(a: 5) -> mytest(a_case\a(5)) (запись ресивера a: по правилу 9, вызов с актуалом) |
| occurrence_index.lm3 | g2 | PASS (ok) | run/exit 0 PASS | seen 3, seen_in_code 3 совпали с .expected | A | правило 9/36: Holder в DATA main_case; записи Model: a b / Model: c d e записаны как Model(a b) / Model(c d e) (физические вхождения сохранены); индекс [1] читается путём Holder\[1]Model |
| named_duplicate.lm3 | g1 | build 5 | run 5 | не сравнивались (отказ) | B | фаза сместилась: база build 5, перевод run 5 (код совпал); контроль с одним именем PASS (-71); повторное именованное c := (дубль) |
| named_mixed_duplicate.lm3 | g1 | build 5 | run 5 | не сравнивались (отказ) | B | фаза сместилась: база build 5, перевод run 5 (код совпал); контроль с одним именем PASS (-71); позиционный и именованный c |
| named_positional_after.lm3 | g1 | build 5 | run 5 | не сравнивались (отказ) | B | фаза сместилась: база build 5, перевод run 5 (код совпал); контроль с одним именем PASS (-71); позиционный после именованного a := |
| named_unknown.lm3 | g1 | build 5 | run 5 | не сравнивались (отказ) | B | фаза сместилась: база build 5, перевод run 5 (код совпал); контроль с одним именем PASS (-71); неизвестное имя z |
| named_required.lm3 | g1 | run 5 | run 5 | не сравнивались (отказ) | B | код 5 совпал с базой, но контроль с x и y тоже отказывает 5: причина не в имени y; не локализовано (-71) |
| nested_expressions.lm3 | g1 | PASS (ok) | run 3 | не сравнивались (отказ) | B | код 3: типизированный формал @: p Point принимает запись Candidate в choose_case\choose(Candidate) — база принимает; без этой строки PASS (-71) |

Классы: A 4, B 6

## Попытки (SHA-256)

- c934a67f33d02ed09504dd2a37885e832f5b11977964630e31f4c845c79ede9c  part6/attempts/g1/node_inner_write.lm3
- 70069d13704959103f7091664ff29d25d0de2fbb86a19641c9ec8d13ddcdf50c  part6/attempts/g2/node_vs_dynamic.lm3
- efed4f36146f95214d5a99a0c030bb4b1b38bf58cab4cc4a55656305b0c22ecb  part6/attempts/g2/own_effects.lm3
- a2489b8fd151854766607065da3b77e135bd4020ae0d769db3336266374295d2  part6/attempts/g2/occurrence_index.lm3
- 9c5932cc0f5b0f66bd410b130cfc36a2ab5e1eee16469c2a2df130d7a11799b4  part6/attempts/g1/named_duplicate.lm3
- 41cb83d3949ad79d5300b019b7a47fa9d620287ad02b40f0eacc7f722ef226dd  part6/attempts/g1/named_mixed_duplicate.lm3
- f5c615e58277b014a7284b3c745d7614d79249cdfa795c41bc06e8d8e013eeb8  part6/attempts/g1/named_positional_after.lm3
- abd7ae003f6bd929d1073bafba0f7a7be7f84896b725f9a3e864372018e11330  part6/attempts/g1/named_unknown.lm3
- 551ece14127aa8da9d6d1b38cc714329f94773cba48f3e7144ffd3de4791e507  part6/attempts/g1/named_required.lm3
- 037f9b94356be358529b716f5d891206073857beefb4e952e58569d7207c0ee9  part6/attempts/g1/nested_expressions.lm3
