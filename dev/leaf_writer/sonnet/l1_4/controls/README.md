# Контроли статусного канала машинной функции (SPEC-L1-4, раздел 5)

Sonnet, 1 декабря 2026. Ожидания записаны до прогонов на новом трансляторе. Только перевод, без C-компилятора:
`python -I -B dev/leaf_writer/sonnet/l1_4/controls/run_status.py L2TRANS STAGE_SRC OUTDIR`.

Прежний фронтенд (`coder-p0a402-feh01`): строки с отказом `a machine function raises a name: it has no status channel
yet` — база; `status_unhandled` уже сейчас отказывается правилом раздела 15 (`unhandled throw: range`).
