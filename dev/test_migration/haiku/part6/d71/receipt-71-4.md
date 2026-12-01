# Расписка Haiku: строки 31–40 (часть g1–g2) (SONNET-HAIKU-TESTMIG-20261129-71)

| строка | партия | база | попытка | значения | класс | маршрут / вопрос |
| --- | --- | --- | --- | --- | --- | --- |
| named_arguments.lm3 | g1 | PASS (ok) | run/exit 0 PASS | значения совпали с .expected (16 полей) | A | правило 1–3: a, tst, tick, inside, set в области; запись a: 5 -> a_case\a(5) (правило 9/11); DATA main в main_case; take(p := Data) принят |
| ordinary_nested_methods.lm3 | g2 | exit 1 ans3 | run 3 | не сравнивались (отказ 3) | B | код 3 как у базы (тест ждёт успех): причина — двухоперандный call(D; C) (правило 30); без этой строки PASS; State переведён в State_case с вложенными leaf и bump; State\[1]bump -> State_case\bump_case\n (-71) |
| own_error.lm3 | g2 | run 6 | run 6 | не сравнивались (отказ 6 деления на ноль) | C | контроль own_error.control.lm3 (1 / 1 вместо 1 / 0) PASS; отказ 6 в той же фазе run, как у базы (-71) |
| own_initializer.lm3 | g2 | exit 1 ans5 | run 5 | не сравнивались (отказ 5) | B | код 5 как у базы; вердикт exit 1 — тест ждёт успех; причина не локализована (инициализатор DATA с вызовом tick() в cached_case) |
| own_publication.lm3 | g2 | PASS (ok) | PASS | first 21, published 1, second 21 совпали с .expected | A | правило 1–3: pair и work в области; work\data\x -> work_case\x; позиционный pair(x; work_case\x) |
| p0_argument_structure.lm3 | g2 | PASS (ok) | run/exit 0 PASS | retained 7, unpacked 7 совпали с .expected | A | правило 1–3: take_value (@: value Q) и take_field в областях; Q в DATA main_case; запись (int: x 7) сохранена как аргумент |
| p0_method_data.lm3 | g2 | PASS (ok) | run/exit 0 PASS | result 6, stored 6 совпали с .expected | A | правило 1–3: fn main () int с DATA Outer, y, result в области main_case; data\result -> main_case\result; return: int после DATA |
| path_context_alias_after_call.lm2 | g2 | PASS (ok) | run/exit 0 PASS | seen 1, done 9 совпали с .expected | A | правило 16/21: shared%B%Observed -> Observed; touch в области touch_case |
| path_context_alias_chain.lm2 | g2 | PASS (ok) | run/exit 0 PASS | Holder x 1, Target y 7, Source x 9 совпали с .expected | A | правило 21/25: top (alias shared) -> явные пути к корневым записям Holder, Source, Target |
| path_context_alias_reassigned.lm2 | g2 | PASS (ok) | run/exit 0 PASS | First x 1, Second x 9 совпали с .expected | A | правило 9: @: w First в DATA main_case; переназначение w := Second и запись w\x явным путём |

Классы: A 7, B 2, C 1

## Попытки (SHA-256)

- 2fc97255ca21eee21a91cc666af325da5cb890f1475f3ed107c959964d76f91d  part6/attempts/g1/named_arguments.lm3
- 81436812a7699dfa2e78964210dd50b90fcba917a53558150655a0c7bf7a843c  part6/attempts/g2/ordinary_nested_methods.lm3
- c89c17ce83de0066feffd69f5154a6eda39f1b9d5ba0e90d5b0d92d641a30b93  part6/attempts/g2/own_error.lm3
- 15f39f72de0fb44ae47f1db9e2efee5c5ec78118cd7a4a467ad853647df0de32  part6/attempts/g2/own_initializer.lm3
- 1dba46d6220ca7d39e0c554a0b74770d63736627083ba67c3a4ee8fb6355c36c  part6/attempts/g2/own_publication.lm3
- af19639b2b3623d7210fb015775b271a0f1f4bca88f79beada6942fa0913a248  part6/attempts/g2/p0_argument_structure.lm3
- a83ec7b798ba5fcd3eb80935442f235788908de77ffbecd6ab0b71826aa1b685  part6/attempts/g2/p0_method_data.lm3
- df1a1f54383b2c49fc32cdf1702c304d0eee5f447f1f3cfff9e58cea28752415  part6/attempts/g2/path_context_alias_after_call.lm2
- 4bf9954a7536b5fb821255bd8f25f2388c5060ef8cd60d45fa6b2891b45849ed  part6/attempts/g2/path_context_alias_chain.lm2
- 718b25e0cee4548e2e93a9c4c3a8647c12f84f17ff29d40e991d428996952a76  part6/attempts/g2/path_context_alias_reassigned.lm2
