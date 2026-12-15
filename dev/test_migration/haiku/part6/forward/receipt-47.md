# Расписка Haiku: ранние вызовы, правило 47 (SONNET-HAIKU-TESTMIG-20261129-47, -50, -51)

Основа: батч s2, dev/test_migration/haiku/batches/s2/selfbuild/tests/os_twins. Контроль — прежний текст с голым ранним именем.
Положительный вариант строится только там, где база видима в месте вызова: именованная Structure D, объемлющая обе области (уровень D добавлен ради базы).
Ожидаемый выход: 7 (win). `node` не используется как база (правило 21, -50).

| исходник | контроль | положительный | класс | маршрут и наблюдение |
| --- | --- | --- | --- | --- |
| calls_unit_below_unit | run answered 3 | PASS (выход 7), D с обеими областями | A | ранний вызов из тела области по пути от D; уровень D добавлен |
| method_above_unit | PASS (выход 7): голое имя области не отказывает | PASS (выход 7), D\os_twice_case\os_twice(v) | B | наблюдение старой связки (-50): путь от области, объявленной ниже, проходит; уровень D добавлен |
| root_colon_above_unit | run answered 3 | не строится | B | раннее обращение из R0 не выражается (-51) |
| root_vertical_above_unit | run answered 3 | не строится | B | раннее обращение из R0 не выражается (-51) |
| named_call_below_unit | run answered 3 | не строится | B | раннее обращение из R0 не выражается (-51); call: Counter — старая форма |
| calls_unit_below_os | run answered 3 | не строится | B | пометка os: внутри именованной Structure не принимается (отказ 3) (-51) |
| method_above_os | не прогонялся (-51) | не строится | B | пометка os: (-51) |
| root_colon_above_os | run answered 3 | не строится | B | пометка os: (-51) |
| root_vertical_above_os | run answered 3 | не строится | B | пометка os: (-51) |
| named_call_below_os | run answered 3 | не строится | B | пометка os: (-51); call: Counter — старая форма |

Файлы: *.ctrl.lm2 — контроли (прежние тексты s2); calls_unit_below_unit.dpos.lm2 и method_above_unit.dpos.lm2 — положительные варианты с D.
