# Astra на окончательном дереве 234 (mac-haiku, 2 января 2027)

Инструмент: `build/mac-haiku/astra-234/gen/3/lmx`, копия `build/texts/r234/gen/3` (C: `fcbb5128cb8d124c`). Цепочка: `dev/k3-work/mac-haiku/astra-234/chain.sh`, одно задание окна, шаги в `build/mac-haiku/astra-234/steps.txt`. Все шаги вернули код 0.

| Шаг | Что | Результат |
|---|---|---|
| turns | check-turns.sh (`run-turns2.sh`) | turns 100 / 1000 / 10000: сборок столько же (100, 1000, 10000); peak_held 297107, peak_used 277520, одинаково на всех трёх |
| idle | `instr-idle.sh`, idle_l11, три прогона `./lmx` под `/usr/bin/time -l`, инструкции всего процесса | 12 368 822 667; 12 355 787 020; 12 375 713 886. Медиана 12 368 822 667, разброс 0.2 % |
| judge each_over_turn | `run-judge2.sh` EachOverTurn.run | «plain 15, with a turn in the source 15 (15 and 15 are right); each:at before 0 after 0, a word of nobody made and left 11»; exit 0 |
| judge leap_over_run | `run-judge2.sh` LeapOverRun.run | «answer 2 (100 is the catch), runs that stand 0»; exit 0. Не расхождение (mac-opus, 2 января): 100 было бы перескоком ошибки через интерпретатор; верный признак — «runs that stand 0», он есть |
| judge idle_l11 | `run-judge2.sh` IdleLarge.run | «live 100000 allocated 1205816 collected 1205817 canonical 0»; exit 0. `collected` на 1 больше `allocated` — признак хода, в котором ничего нового не создано (так задумано, mac-opus). Число команд десяти пустых границ — в сравнении ниже |
| leap | `run-judge2.sh` LeapOverRun.run (отдельный прогон) | то же, что judge leap: «answer 2 (100 is the catch), runs that stand 0» — это верный результат, не расхождение. Сравнения с 233M нет: инструмента 233M нет в `build/mac/t233m` |
| cpu | `run-cpu2.sh`, зонд idle_wait.lm2 (ждёт письмо, которое не придёт) | 1 мс: real 0.38 s, user 0.00, sys 0.00. 10000 мс: real 10.39 s, user 0.00, sys 0.00. CPU процесса за 10 с ожидания: 0.00 s. Код зонда 1 в обоих прогонах: `await` вернул ok; на замер не влияет, зонд не разбираю (mac-opus) |

Нагрузка в окне во время cpu: задание mac-opus «URGENT 234hn on macOS» (jobs 4, 880 МиБ) и задание examples «sys.resize mend» (jobs 1, 650 МиБ). Списки окна до и после: `build/mac-haiku/astra-234/window-before-cpu.txt` и `window-after-cpu.txt`.

Пакет (25 строк) и иммутабельная таблица на этом инструменте: `PACKAGE-234.tsv` и `IMMUTABLE-234.tsv` в этой папке.

- Пакет: 24 из 25 PASS. Не прошёл `ca_turns` в обеих формах (старой и с `Count\make`): exit 0, «a call of what is not one method of the program is not interpreted yet».
- Иммутабельная таблица: 3 из 34 PASS. Буквенные строки прогнаны в старой форме BookDriver (код 0 там не ответ ядра), после этого переписаны в AcceptanceDriver и ещё не прогнаны. 13 строк отвергнуты инструментом кодом 15 («A call of a callable reached by a step is not written yet in this position»), `imm_R5_write_place` — кодом 11.

## Probes of 2 January 2027 (same tree)

- ca_turns (migrate.pl, entry Count\start, AcceptanceRelay form): PASS, expected 60. In the package it replaces the Count make form: the package is 25 of 25 PASS on this tree.
- idle boundaries: see IDLE-BOUNDARIES.txt in this folder. The ten empty boundaries cost about 17 to 39 million instructions of about 12.36 billion per run; the spread inside a variant is about 20 to 40 million, so the difference is within the noise.
