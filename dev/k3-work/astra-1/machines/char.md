# З1. Почему `conversion_rule` возвращает 4

На Linux x86-64 два варианта переводчика ядра 221, собранные GCC 14.2.0
с обычным `char` и с `-funsigned-char`, выдали для этой программы побайтно
одинаковые `lmx.c` и `lmx.lmx`. Результат меняется при компиляции одного и
того же C самой программы.

| Компилятор программы | Обычный `char` | `-funsigned-char` | Ожидание [приёмки](../../../../tools/lmx_dev/acceptance_cases.tsv#L273) |
| --- | ---: | ---: | ---: |
| GCC 14.2.0 | 0 | 4 | 0 |
| TinyCC 0.9.27 | 0 | 4 | 0 |

[§ 17 L2](../../../../docs/spec/L2_spec_ru.md#lowlevel-scope) сохраняет знаковость
`char` целевой платформы. [types.lm2, 471–474](../../../../lmx-dev/kernel-3/kernel/types.lm2#L471)
определяет её по значению `(int)(char)-1`. Когда знаки аргументов различны,
[conversion_table.lm2, 211–216](../../../../lmx-dev/kernel-3/kernel/conversion_table.lm2#L211)
сразу выбирает смену знака. До сравнения рангов дело доходит только при одинаковых знаках.
[Тест, строки 14–24](../../../../lmx-dev/kernel-3/tests/conversion_rule.lm2#L14)
ожидает для двух пар результат знакового `char` на любой машине.

| Индекс с нуля | Преобразование | Эталон и знаковый `char` | Беззнаковый `char` |
| ---: | --- | --- | --- |
| 20 | `char` → `int` | 1, расширение | 3, смена знака |
| 41 | `int` → `char` | 2, сужение | 3, смена знака |

Код 4 означает первое несовпадение с массивом `kinds`. Для проверки остальных
пар во временной копии теста строка 24 возвращала `pair + 10`. TinyCC с
`-funsigned-char` дал 30. После замены только `kinds[20]` на 3 получено 51,
после такой же замены `kinds[41]` получен 0. Все 76 пар прошли, включая
проверки допуска. Исправления требует эталон этих двух пар с учётом знака
`char` на целевой машине. Тест и ядро в репозитории оставлены без изменений.

## Повтор на Linux x86-64

Из корня репозитория на `18faae8e54`. В `BASE` и `UNSIGNED` задайте абсолютные
пути к двум каталогам с `lmx`, `lmx.c`, `lmx.lmx` и `lmx.build` ядра 221.
Ожидаемые коды программы по порядку равны 0 и 4.

```sh
set -eu
K="$PWD/lmx-dev/kernel-3"
W=$(mktemp -d)
S="$W/sources"
LMX_CASE_WAY=short sh tools/lmx_dev/prepare_case.sh "$K" "$S" \
    "$K/tests/conversion_rule.lm2" 'ConversionRuleCheck\run'
mkdir "$W/base" "$W/unsigned"
"$BASE/lmx" "$S/recipe.lm2" "$S" "$S/program.lm2" "$W/base"
"$UNSIGNED/lmx" "$S/recipe.lm2" "$S" "$S/program.lm2" "$W/unsigned"
cmp "$W/base/lmx.c" "$W/unsigned/lmx.c"
cmp "$W/base/lmx.lmx" "$W/unsigned/lmx.lmx"
. tools/lmx_dev/target_row.sh
lmx_target "$BASE/lmx.build" ""
for flag in '' -funsigned-char; do
    gcc $CFLAGS $flag -o "$W/base/lmx" "$W/base/lmx.c" $LIBS
    rc=0
    "$W/base/lmx" || rc=$?
    printf '%s -> %s\n' "${flag:-default}" "$rc"
done
```
