# sys.compile / sys.translate in the author's words: what is compiled is a concrete tree of calls (in my English); no sentence of his on several entries (mac-sonnet, 23 December 2026)

**B** = `LMX_blog/` (origin/main 22dcf47ec). **R** = removed on 2 December (`git show 3324c44b8^:LMX_blog/<file>`).
**H** = `html/LMX_semantics.en.md`, not verbatim speech of his. Searched: his own words only, and H.

## (1) The argument of compile, and what «compiled» covers

- **B 2026-12-08-record-when-it-compiles.md:45-46 «Компиляция происходит только по явно у вызову , там у нас оператор даже есть -- то есть конкретное дерево вызовов компилируется а не "все исходники"»**
- B 2026-12-16-names-restricted-only-where-compiled.md:10 «… не компилируемые (по дереву вызовов) структуры … компиляцию делать только по вызовам»
- B 2026-12-08-fromlmx-and-compile.md:7-9 «… А компиляция это что типа sys\compile (поищите) и это другое действие и логично его тоже уже сразу делать , чтобы транслятор и sljit потом шли по одному пути»
- R 2026-11-15-explicit-compilation.md:79 «… (предлагаю называть компиляцией сборку чистого графа с трансяцией и коспиляцией)?»
- R 2026-11-13.md:103 «компиляцию обычных структур в native через общий с методами механизм, без ограничения data = code и без лишней инфраструктуры.»
- R 2026-11-23.md:151 «… такую функции никак не скомпилировать до нахождения вызова, то есть хоть какого-то объявления.»
- R 2026-11-18.md:388 «… его память будем обновлять только явной компиляцией всего графа» (of the memory of `implements`; here he speaks of compiling the whole graph)

**No sentence of his names the argument of `sys.compile` or `sys.translate`** (a Structure's address, an Array of them).

H: :3770 and :3789 `sys.compile(@S)`; :3774 «Semantic checking follows the calls being compiled and their data requirements. Other graph records remain data.»; :3381 «Compilation of a selected Structure uses the common body and frame mechanism»; :3808 «A known direct C call is part of its compiled caller. … explicitly compile a common unit containing the needed callers and targets.»

## (2) Several entries of one program

**I found none of his**, in B or R. H only: :88 «A source file is itself a Structure. Its execution starts at the beginning of that root; `Main` and `start` are ordinary names, not alternative entry points.»; :3406 «A method description stored in DATA does not by itself become an entry point.»; :3802 «Compiling does not launch the application's entry.»

## endturn, tests, registration

- B 2026-12-18-names-only-in-tool-threads-native-default.md:51 «Нативный код знает только компиляцию на  endtrurn, а интерпретатор вы ещё не делаете -- это отдельный актор, который нужен как минимум для полноценной компиляции (для test).»
- B 2026-12-06-no-locks-in-arenas.md:47 «… У нас описан механизм компиляции на лету -- там надо endturn сделать чтобы аппрувить. …»
- R 2026-11-18.md:346 «… интерпретатор запускается только на чистом графе, выполняя все ресиверы test, _перед_ компиляцией на Си и в дальнейшем в runtime та же схема … очередной цикл генерации Си и компиляции делается только по обговоренному в доках механизму на endturn. …»
- R 2026-11-18.md:352 «1- да, ошибка test и компиляции нет, а разве полрная сборка бинарника на заканчивается компилцией?»
- On registration of native code I found no sentence of his beyond R 2026-11-15-explicit-compilation.md:17 «… основным хранилищем дескрипторов native сделать таблицы для ресивера call -- чтобы он сам мог искать в своих таблицах наличие native для какой-то структуры» (a proposal he asked to have studied).

## The three you hold

Confirmed: 18 December, B 2026-12-18-names-only…:51 (above). 20 December, both in B 2026-12-20-graph-is-built-before-native-code.md:12 «Компилятор берет только чистый граф и ничего ни про какие кадры не знает -- он удаляет старую нативную реализаию целиком» and :16 «ничего ни про какие _чужие_ … нативные реаизации компилятор не знает, сам-то он как и интерпретатор откомпилирован».
