# pl1: локальная запись по индексу, из которой C не собирается

Текст `pl1min.lm2`: `box :lmx @Box`, затем `box[1] := @Box`. Переводчик его принимает и пишет C, но TinyCC не собирает
это C: `cannot convert 'void *' to 'struct KernelLmx'` (lmx.c:96707). Ожидаемый код программы: 0.

Прогоны через `dev/k3-work/texts/window/window.py`, переводчик: self-built поколения 3.

- 213 + moveField v3 (`build/mac-haiku/k213/gen-equal`): `PL1MIN | TCC ... error: cannot convert 'void *' to 'struct KernelLmx'`,
  exit 1 (not built by TinyCC), 0 of 1 PASS.
- чистое 213 (`build/mac-haiku/k213/gen-clean-gen`): см. строку ниже; результат дописывается после прогона.

Мак-опус назвал ту же ошибку у себя (его сообщение 25 декабря): этот текст — минимальный из моих проб, без строки `include:`.
