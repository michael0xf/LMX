# Файлы .lm2 в незакоммиченных папках terra-d1-pub2 (проверка по содержимому)

Поручение Opus, только чтение. Ничего не удалено и не изменено.

## Три папки dev/k3-frames/terra/collision-assertions-gate-* (worktree terra-d1-pub2)

| папка/файл | blob | где такой же текст | вывод |
|---|---|---|---|
| 9e16/collision_assertions.lm2 | bc11e337 | коммит 9e16aa53f (предок origin/main, 15.12) | есть в истории |
| 9e16/definition_collision_check.lm2 | = main dev/k3-frames/terra/definition_collision_check.lm2 | main | то же, что на main |
| 9e16/definition_unreached_check.lm2 | = main | main | то же |
| aaa5/collision_assertions.lm2 | = main | main | то же |
| aaa5/definition_collision_check.lm2 | = main | main | то же |
| aaa5/definition_unreached_check.lm2 | = main | main | то же |
| aaa5/frame_name_check.lm2 | = main | main | то же |
| d7a/collision_assertions.lm2 | bc11e337 | коммит 9e16aa53f | есть в истории (тот же текст, что 9e16) |
| d7a/definition_collision_check.lm2 | 16fa60fc | коммит d7a681ee3 (предок main, 15.12) | есть в истории; на main текст новее (120 строк против 113) |
| d7a/definition_unreached_check.lm2 | = main | main | то же |

Итог: ни один .lm2 из трёх папок не существует только там. Все тексты либо совпадают с main, либо есть в коммитах 9e16aa53f и d7a681ee3. Поздние версии main новее: например, в main добавлены строки `fourth :int FrameNameCheck\run()` (коммит aaa533347). Тексты в папках — более ранние черновики.

## Другие деревья terra-* и luna-*

Не завершено: проход по всем деревьям (git status / hash по каждому файлу) выходил за лимит 120 с и был остановлен. Результата по ним нет.
