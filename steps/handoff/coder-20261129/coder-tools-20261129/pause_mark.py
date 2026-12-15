# Working tool of coder: the lines of the hand-over about the time of the state, about the crons and about the pause.
# Every text must be found exactly once; a refusal writes nothing.
#   python -I pause_mark.py REPO prepare HH:MM [EARLIER_HH:MM]   the time of the state (the first run replaced 01:57 and
#                                                               the heading's 01:55; the foreign directory named)
#   python -I pause_mark.py REPO done HH:MM EARLIER_HH:MM        the pause is taken: the crons are marked deleted (after
#                                                               CronList showed none left), the author's clarification
#                                                               is quoted verbatim
import io
import sys

repo, mode, clock = sys.argv[1:4]
path = repo + "/from_coder.md"
text = io.open(path, encoding="utf-8", newline="").read()


def swap(old, new):
    global text
    if text.count(old) != 1:
        raise SystemExit("PAUSE-MARK-REFUSED: the text is found %d times: %r" % (text.count(old), old[:80]))
    text = text.replace(old, new)


TITLE = u"# Передача от coder — 2026-11-29, %s (Сан-Паулу;"
STATE = u"Состояние записано в %s SP;"
HEAD_OLD = u"## Состояние на %s SP 29 ноября 2026 — ПАУЗА с 03:00 (самое свежее;"
CRONS_TITLE = u"`14f13d66` (02:21), `9a5f3d05` (02:54), `d079321f` (03:00); при паузе удалить все четыре.\n"
PAUSE_TITLE = u"ПАУЗА в 03:00 SP 29 ноября по приказу автора (через Sol, `SOL-CODER-PAUSE-0300-20261129`);"
CRONS_ITEM = (u"окно lmx-dev закрыто; четыре cron сеанса (`994e87e6`, `14f13d66`, `9a5f3d05`, `d079321f`) удаляются при паузе в 03:00\n"
              u"   (строка помечается «удалены» в 03:00).\n")
FOREIGN = u"`steps/witnesses/used-scope-20261020/reference-producer117.patch`. Машинный lock свободен,"
if mode == "prepare":
    earlier = sys.argv[4] if len(sys.argv) > 4 else None
    swap(TITLE % (earlier or u"01:57"), TITLE % clock)
    swap(STATE % (earlier or u"01:57"), STATE % clock)
    swap(HEAD_OLD % (earlier or u"01:55"), HEAD_OLD % clock)
    if earlier is None:
        swap(FOREIGN, u"`steps/witnesses/used-scope-20261020/reference-producer117.patch`, `tools/lmx_dev/native/` (появился к 02:31 SP)."
                      u" Машинный lock свободен,")
elif mode == "done":
    earlier = sys.argv[4]
    swap(TITLE % earlier, TITLE % clock)
    swap(STATE % earlier, STATE % clock)
    swap(HEAD_OLD % earlier, u"## Состояние на %s SP 29 ноября 2026 — ПАУЗА ВЗЯТА (самое свежее;" % clock)
    swap(PAUSE_TITLE,
         u"ПАУЗА ВЗЯТА в %s SP 29 ноября (приказ автора через Sol, `SOL-CODER-PAUSE-0300-20261129`: пауза с 03:00; уточнён\n"
         u"автором в этом сеансе около 02:41 SP: пауза ровно в 03:00 не обязательна, в приоритете довести текущий шаг до конца);" % clock)
    swap(CRONS_TITLE,
         u"`14f13d66` (02:21), `9a5f3d05` (02:54), `d079321f` (03:00); все четыре удалены: `14f13d66` сработал в 02:21 и снялся сам,\n"
         u"остальные три сняты в 02:41 SP; список cron пуст.\n"
         u"\n"
         u"Уточнение автора в этом сеансе около 02:41 SP (дословно: «пауза ровно с 3 часов не обязательна -- в приоритете довести\n"
         u"текущий шаг до конца»): текущий шаг — сверка подготовки A4 к передаче — доведён до конца (найден и перегенерирован\n"
         u"устаревший патч, сверены все подготовленные печати; раздел «A4» ниже), новых цепочек и срезов не начиналось, пауза\n"
         u"взята в %s SP.\n" % clock)
    swap(CRONS_ITEM,
         u"окно lmx-dev закрыто; все четыре cron сеанса (`994e87e6`, `14f13d66`, `9a5f3d05`, `d079321f`) удалены, список cron пуст.\n")
else:
    raise SystemExit("PAUSE-MARK-REFUSED: unknown mode " + mode)
io.open(path, "w", encoding="utf-8", newline="").write(text)
print("pause mark %s %s: written" % (mode, clock))
