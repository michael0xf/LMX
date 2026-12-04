# Авторские файлы, вынесенные из `build2/` 4 декабря 2026

Opus, 4 декабря 2026, по правилу автора: в `build2/` не должно быть ни разработки, ни её веток, разработка ведётся в
`dev/`. В git из `build2/` не попадает ничего, кроме Си-отпечатка ядра (`seed/`).

Что сделано:
- рабочие папки агентов и копии (ветви, порты, повторы, сухие прогоны) — 105 папок — перенесены из `build2/` в архив вне
  репозитория `C:/Nyasha_Planet/LMX_build2_archive_20261204/` (список — `MOVED-FROM-BUILD2.txt` там же); девять
  git-worktree из `build2/codex_fix250generationchain01/wt/` перенесены туда же командой `git worktree move`
  (`codex_fix250generationchain01-wt/`), их незакоммиченные правки сохранены;
- папка `buold_temp/` из корня репозитория перенесена в тот же архив;
- из перенесённых рабочих папок сюда скопированы только авторские файлы, которых нет в git: скрипты (`.py`, `.sh`,
  `.ps1`, `.js`), заметки (`.md`), патчи (`.patch`) до 300 КБ; из `buold_temp/` — авторские пробы, отобранные Haiku
  (`dev/repo_audit/haiku/MOVE-PLAN.tsv`), без исполняемых файлов, объектов, журналов, L1 и расписок.
Файлы, чьи байты уже есть в HEAD, не копировались. Пробы `.lm2`/`.lm3`,
  ожидания и выводы прогонов остались в архиве: по расширению их не отличить от порождённых.

Опись и решения — `dev/repo_audit/haiku/AUDIT.md`, `MOVE-PLAN.md`. Новая разработка ведётся сразу в
`dev/<тема>/<агент>/`; эта папка — разовый перенос, а не место работы.

| папка из `build2/` | агент | файлов |
| --- | --- | ---: |
| `astra-explicit-refs-20261203-04` | astra | 1 |
| `astra-tensor-20261127` | astra | 46 |
| `buold_temp` | codex (Sol) | 106 |
| `codex-s1k04-verify-uqq1go01` | codex (Sol) | 1 |
| `codex-s2k01-verify-otclk1pm` | codex (Sol) | 1 |
| `helper-28nov2-audit-20261128` | ? | 1 |
| `sol-address-array-type-20261127` | codex (Sol) | 18 |
| `sol-arrow-haiku` | haiku | 2 |
| `sol-assignment-plan-haiku` | haiku | 1 |
| `sol-assignment-result-sonnet` | sonnet | 3 |
| `sol-c-operators-sonnet` | sonnet | 4 |
| `sol-comma-probes-sonnet` | sonnet | 3 |
| `sol-compile-diagnostics-haiku` | haiku | 1 |
| `sol-compiled-args-haiku` | haiku | 1 |
| `sol-compiled-args-sonnet` | sonnet | 1 |
| `sol-compiled-carry-haiku` | haiku | 1 |
| `sol-compiled-carry-sonnet` | sonnet | 1 |
| `sol-compiled-compound-haiku` | haiku | 2 |
| `sol-compiled-compound-sonnet` | sonnet | 1 |
| `sol-compiled-signature-haiku` | haiku | 3 |
| `sol-declaration-controls-haiku` | haiku | 1 |
| `sol-declaration-native-sonnet` | sonnet | 3 |
| `sol-declaration-scope-sonnet` | sonnet | 3 |
| `sol-dense-literal-haiku` | haiku | 1 |
| `sol-dense-literal-sonnet` | sonnet | 3 |
| `sol-expression-compact-update-haiku` | haiku | 2 |
| `sol-expression-update-haiku` | haiku | 1 |
| `sol-expression-update-sonnet` | sonnet | 6 |
| `sol-grammar-base-taj2874w` | codex (Sol) | 21 |
| `sol-joined-actual-review-sonnet` | sonnet | 1 |
| `sol-machine-call-assign-20261129` | codex (Sol) | 1 |
| `sol-opened-admission-haiku` | haiku | 3 |
| `sol-opened-admission-sonnet` | sonnet | 11 |
| `sol-p0-selfbuild-haiku` | haiku | 2 |
| `sol-required-actual-sonnet` | sonnet | 5 |
| `sol-scope-audit-6mQIUJ7R` | codex (Sol) | 147 |
| `sol-scope-inert-sonnet` | sonnet | 9 |
| `sol-signature-sonnet` | sonnet | 6 |
| `sol-static-admission-haiku` | haiku | 1 |
| `sol-static-admission-sonnet` | sonnet | 3 |
| `sol-structural-writes-haiku` | haiku | 1 |
| `sol-sys-compile-haiku` | haiku | 1 |
| `sol-sys-compile-sonnet` | sonnet | 3 |
| `sol-sys-lexical-sonnet` | sonnet | 3 |
| `sol-sys-operand-haiku` | haiku | 1 |
| `sol-sys-operand-sonnet` | sonnet | 5 |
| `sol-typed-expression-tree-sonnet` | sonnet | 4 |
| `sol-typed-operand-paths-sonnet` | sonnet | 3 |
| `sol-typed-updates-haiku` | haiku | 1 |
| `sol-typed-updates-sonnet` | sonnet | 10 |
| `sonnet-s1base` | sonnet | 15 |
| `sonnet-s2` | sonnet | 8 |
| `sonnet-s3-20261129` | sonnet | 1 |
| `sonnet-traces-20261129` | sonnet | 1 |
