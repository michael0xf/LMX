# DOC-RU-EN-BLOCKS-20261222

Haiku, 22 December 2026. The lmx blocks of every `html/**/*.ru.md` page that holds them, against the blocks of its `.en.md` twin, one for one, byte for byte. Read only: nothing is run, nothing is changed. A difference that is only in comments (a Russian comment) is named apart, in the second table. The English text is normative: `docs/spec/LMX_semantics.en.md`, line 7: «The English text is normative; the Russian version follows it.» So each difference is the Russian block against the English one, and the English decides.

Russian pages with lmx blocks: 93; compared with an English twin that has blocks: 91. Blocks compared: 421; identical bytes: 420; differ only in comments: 1; differ in code: 0; pages whose block counts differ or that have no twin block: 2; English pages with blocks that the Russian lacks: 0.

## 1. Blocks that differ in code (the English decides)

| Russian page | block | first line (en) | first line (ru) | what differs |
|---|---|---|---|---|
| none | | | | |

## 2. Blocks that differ only in comments (Russian comment text, named apart)

| Russian page | block | first line (en) | comments | first differing comment |
|---|---|---|---|---|
| `html/LMX_semantics.ru.md` | 30 | CoordinateModel: | comment 1 of 3 differs | en `# view refers to Scrambled under the CoordinateModel requirement.` / ru `# view ссылается на Scrambled с требованием CoordinateModel.` |

## 3. Pages whose twin has no such block (the Russian has a block that the English does not)

| Russian page | Russian blocks | English twin | what is missing |
|---|---|---|---|
| `html/textbook/Save.ru.md` | Russian has 5 lmx block(s) | no English twin file: `html/textbook/Save.en.md` | blocks 1–5 have no English twin |
| `html/textbook/textbook.ru.md` | Russian has 35 lmx block(s) | no English twin file: `html/textbook/textbook.en.md` | blocks 1–35 have no English twin |

## 4. English pages with blocks that the Russian twin does not have

| English page | English blocks | Russian twin | what is missing |
|---|---|---|---|
| none | | | |

