# Eталоны для пункта 71 на дереве 234 (mac-haiku, 30 December 2026; сборка по prepare.sh снята, mac)

Программы и строки: `turns` (check-turns.sh: строка `launch collections 1` точно); `nested`, `scalar`, `pending`, `models`, `idle-drop`
(строки `interpreter_*_turn` и `turn_idle_drop`: выход 0); строки yield_each, interp, collect, post_form — из подготовленной таблицы (cases.tsv).

Три строки mac-opus (judge):
- each_over_turn: печатает `plain 15, with a turn in the source 15 (15 and 15 are right)`; выход 0 только если оба числа 15.
  Строка `each:at before … after … a word of nobody made and left …` — имя each:at не должно теряться.
- leap_over_run: печатает `answer 100 (100 is the catch), runs that stand 0`; выход = число прогонов в арене, 0 верно.
- idle_l11: счёт команд IdleLarge.run (idle/check-idle.sh --count-only) для дерева 234 и дерева before; тот же счёт должен совпасть с before в
  части, которой патч не касается (разница — только за счёт правки).

Idle на Linux (GCC -O0, для сравнения, не эталон для Mac): before c0e35a877bcc68f0 — 233 204 189; после (отсрочка по времени) ff6d8c22ad8d147c — 234 070 707.
before подтверждено mac: build/mac/t233m/3/lmx (233M = выпущенное ядро d17032612, до сборщика).
Для Mac эталоном служит счёт дерева before, запущенного здесь же, а не числа Linux.

Процессорное время: ожидание письма 10 с; эталон — около нуля, сравнивается с контрольной программой на 1 мс.
Хеш lmx.c второго поколения на Linux: ff6d8c22ad8d147c938f15ee3b4850c4f55f615b0019e2d85a150eb185bd4d09 (Mac может дать иной).
