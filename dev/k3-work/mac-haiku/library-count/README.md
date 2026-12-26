# library-count (mac-haiku): что известно и на что смотреть

1. Читатель ядра 218 принимает все 46 файлов `docs/spec/patterns/LMX_Fn_Receivers/src` (38 в `src/`, 8 в `src/regex/`): `check_file`, фаза syntax, accepted. Это только чтение.
2. Из 12 пакетов, которые успел прогнать на 217 (`build/mac-haiku/library-count/run-r1-203530.log`, остановлен), ни один не переведён: код 11 у 10, код 15 у двух (`coreComparisonGroups`, `coreStandardFunctional`).
3. `include: "file.lmx"` не работает: ядро пишет «an include of a file is not written yet» (`unit.lm2:308`).
4. Папка из нескольких модулей как пакет не находит имён через точку (`LMXFn.fill\...`). Рабочая форма для проверки: однофайловый пакет, папка и файл называются одинаково (`pkgs/fill/fill.lm2`), вызов `fill.FxArrayFill\fill(...)`.
5. Однофайловый пакет находит имя, но перевод упирается в зависимости: `fill.lmx` копирует `FxSeqInfo\get\throws` и `FxSeqStore\write\throws`, оба объявлены в `sequences_core.lmx`.
6. Другие зависимости: `FxStdCut` в `coreStandardFunctional.lmx`, `FxApply` в `generic_runtime.lmx`, `FxSeqRead` в `sequences_core.lmx`.
7. Порядок файлов не построен. Первое, что стоит сделать: выписать, какие имена каждый файл берёт из других (`throws:`, `copy(@(...))`, вызовы), и строить порядок по этим рёбрам.
8. Код 11 в строках прогона — отказ по правилу (например, `throws` вызываемого метода не объявлен у вызывающего); код 15 — ненаписанная форма (например, копия `throws` из другого файла).
9. Готово, но не запускалось: `run_library.py` (TOOL и KERNEL из окружения; по умолчанию ядро 218 без патча массива) и `chain218_lib.sh` (поколения и прогон по 46 пакетам). Пакеты и пробы создаёт `make_packages.py`; аргументы в пробах угаданы по первой строке входов, это проба, а не проверка смысла.
10. Ядро и поколения для библиотеки: `build/mac-haiku/array-count/clean218` (git archive 05ae3c39d2, без патча) и `build/mac-haiku/tool218/lmx` (семя 218, собрано clang с флагами мак-цели). Библиотеку передаём Astra-1.
