# Расписка Haiku: ранние вызовы, правило 47 (SONNET-HAIKU-TESTMIG-20261129-47, -50)

Основа: батч s2, dev/test_migration/haiku/batches/s2/selfbuild/tests/os_twins. Контроль — прежний текст с голым ранним именем.
Положительный вариант — база: именованная Structure D, объемлющая обе области (уровень D добавлен ради базы).
Ожидаемый выход: 7 (win). `node` не используется как база (правило 21, -50).

| исходник | контроль (голое раннее имя) | положительный вариант | уровень, добавленный ради базы | наблюдение |
| --- | --- | --- | --- | --- |
| calls_unit_below_unit | run answered 3 | PASS (выход 7) | D со всем содержимым, вызов D\helper_case\helper(v) | ранний вызов из тела области по пути от D работает |
| method_above_unit | PASS (выход 7), голое имя областью: os_twice_case\os_twice(v) | PASS (выход 7) с D\os_twice_case\os_twice(v) | D с обеими областями | наблюдение (старая связка): путь от области, объявленной ниже, проходит без D |
| root_colon_above_unit | run answered 3 | exit 4 (не локализовано) | D | вызов-значение в DATA записи D даёт 4; с объявлением выше тоже 4 |
| root_vertical_above_unit | run answered 3 | exit 4 (не локализовано) | D | то же |
| named_call_below_unit | run answered 3 | exit 4 (не локализовано) | D, Counter внутри D | вызов-значение в DATA Counter даёт 4; call: Counter — старая форма |
| calls_unit_below_os | run answered 3 | exit 3: os: внутри D не принимается | — | база для os-близнецов не найдена |
| method_above_os | наблюдение: area-путь проходит (как method_above_unit) | не строилось | — | os: внутри D не принимается |
| root_colon_above_os | run answered 3 | не строилось | — | os: внутри D не принимается |
| root_vertical_above_os | run answered 3 | не строилось | — | то же |
| named_call_below_os | run answered 3 | не строилось | — | то же; call: Counter — старая форма |

Открыто: (1) вызов-значение в DATA именованной Structure даёт 4 при любом положении callee; (2) os: внутри именованной Structure даёт 3; (3) root-вызов не имеет именованной базы. Варианты с node (отказ 3) удалены как неверные (-50).
Файлы: *.ctrl.lm2 — контроли (совпадают с текущими текстами s2); *.dpos.lm2 — положительные варианты с D.
