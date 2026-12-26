# Пакет для 225: catch (mac-haiku, 26 декабря 2026)

**BASE = 34ffc4039**: ядро 224 — kernel-3 из b194e2387 с 39 файлами `dev/k3-work/opus/join224/kernel` поверх.

## Порядок применения к `kernel/` (в этом порядке)
1. `dev/k3-work/mac-haiku/catch-223/apply_raise5.py` — пункт 7 без счётчика. Заменяет все отказы интерпретатора «a dereference of a null pointer» (на BASE — 21 место) и проверяет, что ни одного не осталось. sha256 `37c4ff810d3a5c3ea10cdf780fa07279b2460fbc4c5803345c4b251f131e4893`
2. `dev/k3-work/mac-haiku/catch-223/group/apply_group4.py` — группа v4 (places группы в catch; проверка рамки). sha256 `6dce4bbed72ab11458fcb08c1188ecc5b90d2e0b610953b480465a3c2318fbe5`

## Поколения
- Патч обоих на BASE: `GENERATIONS EQUAL`, sha256 продукта `df066a62ad680ac96bfa4e1aca3b3a6d215f993d82e15ddedd8088ab03c93150`.
- Без патча на BASE: `GENERATIONS EQUAL`, sha256 `b10d6895df0baee8995519367e8b5984ff00da9a76e8bf2df681fc8b38917501`.

## Десять строк, которые меняются (base 224 → патч; все ожидаемые; таблица `ten-rows.tsv`)
| строка | дорога | тест | вход | база | патч |
| --- | --- | --- | --- | --- | --- |
| n2_caller_catch_interpreted | интерпретатор | catch-223/proof/n2_caller_catch_interpreted.lm2 | - | 126 | 0 |
| s1852_01a_interpreted | интерпретатор | catch-223/twins/s1852_01a_interpreted.lm2 | - | 126 | 0 |
| s1852_01c_interpreted | интерпретатор | catch-223/twins/s1852_01c_interpreted.lm2 | - | 126 | 0 |
| t1_division_interpreted | интерпретатор | catch-223/translator/twins/t1_division_interpreted.lm2 | - | 126 | 0 |
| t2_remainder_interpreted | интерпретатор | catch-223/translator/twins/t2_remainder_interpreted.lm2 | - | 126 | 0 |
| t5_null_read_interpreted | интерпретатор | catch-223/translator/twins/t5_null_read_interpreted.lm2 | - | 126 | 0 |
| t6_null_write_interpreted | интерпретатор | catch-223/translator/twins/t6_null_write_interpreted.lm2 | - | 126 | 0 |
| s1834_02a_interpreted | интерпретатор | catch-223/twins/s1834_02a_interpreted.lm2 | - | 126 | 0 |
| tr-s1834_02a | переводчик | cloud-fable-3/programs/s1834_02a.lm2 | Probe\run | 11 (отказ) | 0 |
| merge_null_catch_interpreted | интерпретатор | catch-223/join224/merge_null_catch_interpreted.lm2 | - | 126 | 0 |

Остальные строки таблицы (`results/acceptance-224.tsv`, 58 строк, `compare224.py`) совпадают с базой 223 или с патчем не меняются. Строки двух тестов SIGABRT (`decl_zero_method`, `leap_uncaught`) — одно и то же прерывание: в таблице 134 и `abort`, в Python `-6`.

## Что не входит
- `tr-merge_null_catch`: нативный код падает (SIGABRT) на базе и на патче одинаково, договор C; в строки не кладём.
- Пункт 10 (`(k)v`, `--`, `+=`, const) — отдельный пакет, после правок переводчика и интерпретатора.
