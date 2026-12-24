# Каталог для helper [82cb23] (finder, main, только чтение; строки обрезаны до 160 знаков)

## 1. Ключевые слова в tools/lmx_dev (LMX_CASE_PACKAGES, LMX_PACKAGES, LMX_LIBRARIES, packages:, prepare_case, target_row, lmx_target, own_row, LMX_CSOURCES, CFLAGS)
Всего строк: 116 (файл HELPER-TOOLS-KEYWORDS.txt рядом). По файлам:

| файл | строк |
|---|---:|
| tools/lmx_dev/acceptance_cases.tsv |36 |
| tools/lmx_dev/acceptance_by_tool_wsl.sh |22 |
| tools/lmx_dev/target_row.sh |13 |
| tools/lmx_dev/prepare_case.sh |8 |
| tools/lmx_dev/daily_wsl.sh |8 |
| tools/lmx_dev/tool_check_wsl.sh |5 |
| tools/lmx_dev/form_gate_wsl.sh |5 |
| tools/lmx_dev/natives_by_tool_wsl.sh |3 |
| tools/lmx_dev/native_syntax.py |3 |
| tools/lmx_dev/generations_wsl.sh |3 |
| tools/lmx_dev/bounds_check_wsl.sh |3 |
| tools/lmx_dev/tool_checks.py |2 |
| tools/lmx_dev/tests/test_native_syntax.py |1 |
| tools/lmx_dev/syntax_build_wsl.sh |1 |
| tools/lmx_dev/README.md |1 |
| Binary file tools/lmx_dev/__pycache__/tool_checks.cpython-314.pyc matches |1 |
| Binary file tools/lmx_dev/__pycache__/native_syntax.cpython-314.pyc matches |1 |

## 2. Флаги -I в tools/lmx_dev/*.sh и tools/*.sh

    tools/lmx_dev/acceptance_by_tool_wsl.sh:96:[ -d "$CHECKOUT/third_party/sljit/sljit_src" ] && CFLAGS="$CFLAGS -I$CHECKOUT/third_party/sljit/sljit_src"
    tools/lmx_dev/acceptance_by_tool_wsl.sh:97:[ -d "$LMX_LIBRARIES/decnumber" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/decnumber"
    tools/lmx_dev/acceptance_by_tool_wsl.sh:98:[ -d "$LMX_LIBRARIES/sqlite3" ] && CFLAGS="$CFLAGS -I$LMX_LIBRARIES/sqlite3"
    tools/lmx_dev/target_row.sh:5:# as the folder of the components is. LMX_CSOURCES gets their paths, to be built beside the product's C; CFLAGS gets -I of each of
    tools/lmx_dev/target_row.sh:33:        case " $CFLAGS " in *" -I$lmx_folder "*) ;; *) CFLAGS="$CFLAGS -I$lmx_folder" ;; esac
    tools/lmx_dev/win32_check.sh:29:    if ! "$W32/x86_64-win32-tcc" -B"$W32/rt" -I"$W32/include-tcc" -I"$W32/rt/include" -I"$W32/rt/include/winapi" -L"$W32/rt" -L"

## 3. Файлы *.sources, *.defines, lmx.build вне build/ и build2/
Таблица: HELPER-SOURCES-DEFINES-BUILD.tsv (83 файла: 68 *.sources, 1 *.defines, 14 lmx.build). Для *.sources ключей нет: строка = имя файла (отметка: plain names); для lmx.build ключи — вид platform.switches / platform.libraries.

## 4. Папки third_party/ и библиотек: lm2, c, h
Таблица: HELPER-LIBRARIES-FOLDERS.tsv (274 папки; third_party/lmx_c99_compact/vendor — 186 папок; папки libraries/ в корне checkout нет, есть libraries/ внутри dev/k3-work/* и docs/spec/comparision/*).

## 5. acceptance_cases.tsv: строки, где note начинается с packages: или file/entry/note содержит sqlite, decnumber, numbers, sljit, sodium
Всего: 52 строки (с note packages: — 34). Полный текст строк с номерами в HELPER-ACCEPTANCE-PACKAGES.txt.

## 6. sodium_vectors и sodium_rights (tracked + не игнорируемые)

    dev/k3-work/mac-haiku/libraries/sodium/ACCEPTANCE-ROWS.tsv:2:# mac-haiku, 24 December 2026. The rows are not yet rows of the acceptance driver: the rights check
    dev/k3-work/mac-haiku/libraries/sodium/ACCEPTANCE-ROWS.tsv:3:sodium_rights	docs/com.mtk.map/rights/check/check.lm2	MixRightsCheck\start\run	0	packages: sodium; 
    dev/k3-work/mac-haiku/libraries/sodium/ACCEPTANCE-ROWS.tsv:4:sodium_vectors	../programs/sodium_vectors.lm2	SodiumVectors\run	0	packages: sodium; the vectors of 
    dev/k3-work/mac-haiku/libraries/sodium/README.md:13:- `programs/sodium_vectors.lm2` — векторы в L2 (LMX) через модуль `Sodium`, 13 пров
    dev/k3-work/mac-haiku/libraries/sodium/README.md:16:- `ACCEPTANCE-ROWS.tsv` — строки для таблицы: `sodium_rights` и `sodium_vectors`. Пок�
    dev/k3-work/mac-haiku/libraries/sodium/README.md:21:- `sodium_vectors`: exit 0 — все 13 проверок совпали. Отрицательные кон�
    dev/k3-work/mac-haiku/libraries/sodium/README.md:59:- `programs/sodium_vectors.sources` — копия `sodium.sources`. Как пакет `sqlite` отдаёт
    dev/k3-work/mac-haiku/libraries/sodium/programs/sodium_vectors.lm2:4:# programs/sodium_vectors.lm2 (mac-haiku, 24 December 2026): the vectors of the sodium pack
    dev/k3-work/mac-haiku/libraries/sodium/run_vectors.sh:2:# dev/k3-work/mac-haiku/libraries/sodium/run_vectors.sh (mac-haiku, 24 December 2026): the vectors progr
    dev/k3-work/mac-haiku/libraries/sodium/run_vectors.sh:15:cp "$D/sodium.lm2" "$D/programs/sodium_vectors.lm2" "$P/src/modules/" || exit 2
