# Скрипты проекта: TOOL, CONTENT, DEAD (опись finder на 591 файл)

Запрос opus (пункт 19 плана, «все скрипты в lm3»). Опись — `dev/k3-work/finder/SCRIPTS-TO-LM3.tsv` (finder), таблица — `SCRIPTS-TO-LM3-SORTED.tsv` рядом. Ничего не удалено и не переименовано, только помечено.

## Способ

- **TOOL** — колонка «started by» назвала живой файл (документ, драйвер, инструмент, другой скрипт). В колонке «who» — первый такой файл.
- **CONTENT** — пример или образец книги (`docs/spec/patterns`, `comparision`, `examples`, `reference`; `tests/doc_examples`, `tests/spec_revision_examples`, `tests/draft_examples`), данные каталога сайта (`docs/core_catalog`, кроме `tools`), код сайта (`html/*`, `lmx-dev/js-parser`), экспонаты (`docs/c99_archive`, `docs/com.mtk.map`).
- **DEAD** — finder отметил «left over? nothing living names it» (живой файл не называет). Последний коммит — в таблице.

**Оговорка.** «Started by» — это «назван в живом файле», не «запускается сегодня». Поэтому TOOL — верхняя граница «кто-то запускает»; кто именно запускает, по колонке не видно. Для TOOL проверяй драйверы сам (`tools/lmx_dev/*.sh`, `AGENTS.md`).

## Счёт по слову

| слово | файлов |
|---|---|
| TOOL | 320 |
| CONTENT | 199 |
| DEAD | 72 |
| всего | 591 |

## Счёт по папкам

| папка | TOOL | CONTENT | DEAD | всего |
|---|---|---|---|---|
| claude | 1 | 0 | 2 | 3 |
| claude_chat | 8 | 0 | 2 | 10 |
| docs/c99_archive | 0 | 3 | 0 | 3 |
| docs/com.mtk.map | 0 | 3 | 0 | 3 |
| docs/core_catalog | 81 | 19 | 51 | 151 |
| docs/spec | 18 | 138 | 0 | 156 |
| docs/tools | 4 | 0 | 0 | 4 |
| fable_chat | 1 | 0 | 0 | 1 |
| html | 0 | 13 | 0 | 13 |
| include_languages | 2 | 0 | 0 | 2 |
| lmx-dev | 2 | 0 | 0 | 2 |
| lmx-dev/js-parser | 0 | 15 | 0 | 15 |
| lmx-dev/redesign | 81 | 0 | 0 | 81 |
| lmx-dev/review | 6 | 0 | 0 | 6 |
| memory | 1 | 0 | 0 | 1 |
| tests | 4 | 0 | 0 | 4 |
| tests/catch_groups | 1 | 0 | 0 | 1 |
| tests/doc_examples | 0 | 4 | 0 | 4 |
| tests/draft_examples | 0 | 1 | 0 | 1 |
| tests/l2 | 2 | 0 | 0 | 2 |
| tests/parser | 9 | 0 | 0 | 9 |
| tests/required_actual | 2 | 0 | 0 | 2 |
| tests/spec_revision_examples | 0 | 3 | 0 | 3 |
| tests/viewer | 7 | 0 | 15 | 22 |
| tools | 13 | 0 | 0 | 13 |
| tools/astra_mcp | 10 | 0 | 0 | 10 |
| tools/lmx_dev | 67 | 0 | 2 | 69 |

## Что не сделано

- Не проверено, что TOOL-скрипт запускается сегодня (нет запусков).
- Слова CONTENT для `tests/viewer` (22 файла) не разобраны: 15 мёртвых помечены DEAD, 7 живых — TOOL по «started by».
- `lmx-dev/redesign` (81) — все TOOL по «started by»; это, похоже, скрипты миграции, их «живость» в сегодняшней работе не проверена.
