# The utility that registers operators into the kernel from sources (fable_pc, 28 December 2026; plan item 48 b; a design, no code yet)

D, mine. **Read:** the author's words below; semantics 6.2; DECISIONS «graph-is-built-before-translation»,
«published-compact-build-has-the-loader» (:478-486); the drafts — `docs/spec/patterns/LMX_Fn_Receivers/`
OPERATOR_REGISTRATION_MIGRATION.md, src/operator_registration.lmx, src/public_registrations.lmx, the head of src/public_operands.lmx;
`lmx-dev/libraries/install/compact/SDK.md` (whole), `lmx-dev/libraries/api/lmx_module.h` (whole), `api/operations.inc` :20-60;
`lmx-dev/kernel-3/kernel/native_rows.lm2` :411-440 (`installed`); fifth's answers of 28 December (WALK-NOTES section 89);
finder's `dev/k3-work/finder/REGISTER-UTILITY-DRAFTS-20261228.md`. **Not read:** install.lm2 beyond finder's lines, the
writer, the stub, splice.lm2. **Nothing run.**

## The author's words (28 December, my chat, slips corrected)

«Смысл регистрации — операторы уходят в ядро. То есть этот процесс должен быть вообще отдельным. К моменту сборки ничего больше
не проверяется.» — «Одно но: регистрация — это не сборка ядра. Регистрация — это отдельный процесс. В работающей программе мы
регистрируем новый оператор, он становится частью транслятора и интерпретатора, после чего мы собираем что хотим с этими
операторами; в этом примере вообще нет компиляции — один sljit.» — «То есть понятно, что зеркально надо сделать утилиту
регистрации в ядро из исходников — тут уже компиляция, но желательно без пересборки ядра.»

And of 27 December (DECISIONS :478): «Lmx commander не вообще всё … там нет компиляторов и python — только загрузчик для них»;
the loader is one for C libraries, modules of LMX and ready programs; the embeddable LMX «получает модули по мере надобности».

## What the two halves are

(a) **At run** (coder and sonnet, 232): a running program stores records into its `sys.operators`; the builder reads the table
when a text is built; the text runs on the interpreter or through `sys.translate` (SLJIT). No compilation.
(b) **The utility**: the same registration, made once from sources, whose result stays with the kernel — the operators'
methods compiled, the kernel itself not rebuilt.

## What exists already (the drafts and the kernel)

- The translator turns the methods a text reaches into C; a product is a binary and the built graph printed back beside it;
  at start the stub reads that text and `NativeRows` binds machine code to nodes by a constant table of paths, for two
  modules — the kernel's and the program's (the word `lm_program__`, native_rows.lm2 :421-436).
- The loader installs packages of the kinds `lmx`, `c99`, `tool`, `app` from a folder or a signed list (install.lm2 :125;
  lmx_loader.h: `lmx_loader_check`, `lmx_loader_apply`). It also installs the C compilers (his words of 27 December). The kinds
  are explained in no document.
- A native library can be loaded into the process: `module.attach` (api/operations.inc: `dlopen` / `LoadLibraryExW`, the
  symbol `lmx_module_v1`). Its ABI 1 is «in-process scalar module»: an entry is `int (*call)(const long *args, long *out)` —
  made for C adapters, not for methods of LMX with frames and TYPEs. So the loading exists; the calling convention for
  compiled methods of LMX does not go through it.
- Nothing loads an installed package by itself at start (finder: no such code in the kernel or in install.lm2).

## The design: «register in the utility's own run, write what came of it, compile that, install it»

1. **The utility is a running program**, so its registration is half (a) and nothing else: it reads the sources, calls the
   registration they name (for Astra's library `RegisterPublicOperators\register()` and the publications), and its own
   `sys.operators` is filled. No second mechanism of registration.
2. **It writes what came of it** as the text of a package: the operators' methods, the Structures the registration made (the
   adapters of `asOperand`), and the records of the table as written content of `sys.operators` (`operation :@ @(Owner\method)`,
   `template :lmx @(…)`). This is the writer that already prints the built graph beside a product.
3. **It compiles that text**: the translator gives C for the package's methods as a module of its own (a third word beside
   the kernel's and `lm_program__`), the C compiler installed by the loader makes a shared library. Here is the compilation
   he names; the kernel's own C is not touched.
4. **It installs the package** through the loader: the text, the library and a line of the list that names the exact kernel
   it was made for (`needs`). A package made for another kernel is refused by words: its C knows that kernel's layouts.
5. **A kernel that has the translator and the interpreter takes its installed operator packages at start**, before it builds
   any text: it reads the package's text into its graph (as the stub reads a program's text), loads the library, and binds
   rows to nodes by the same `installed`, extended to the package's word. The table's records arrive as DATA of that text:
   nothing is executed and nothing is checked — «к моменту сборки ничего больше не проверяется». A product started by its
   own text (no translator, no interpreter) reads none.
6. **Programs built by that kernel**: on the C road the operator's method is reached by the walk like any method the program
   names, and its C goes into the product — a product does not depend on the package's library. In the kernel's own process
   (the interpreter, code made by SLJIT) the method is called by its row in the library.

## The choices, each with what decides it

- **C or SLJIT in the utility:** C. «тут уже компиляция»; the compilers come through the loader (27 December).
- **Executed at each start or read as data:** read as data. The registration runs once, in the utility; the start only
  reads (his «ничего больше не проверяется»; no code of a package runs at start).
- **How the library's code reaches the kernel's methods** (the one engineering choice I cannot close by reading): (i) the
  library carries its own translation of the kernel methods it reaches, as a product does, and works on the kernel's data by
  the arena handed to it — no symbols imported, the cost is duplicated code and an exact match of kernel version;
  (ii) the kernel exports its methods and the library imports them — one copy, but three platforms' linkers and an import
  table on Windows. I lean to (i): it is what a product already is, built as a library. To be judged by a trial, not by me.
- **Where the installed packages lie and how the kernel finds them:** the loader's own places (install.lm2 :323
  `~/.lmx-modules`, :442 `.lmx-installed`); the kernel asks the loader's list, it does not search folders by itself.

## What it waits for

Half (a) (the storage and the builder reading it); the interpreter on the registration's forms (`sys.resize` of the table,
`merge`; for Astra's publications the bridge `FxKernel` — `callable` and the rest); and three unchecked facts of fifth's:
the writer on records held by Array cells and on merge copies; a method put into a field at run is not in the translator's
aimed list; a machine address in a field not declared with a method is printed as a number.

## Slices, each with its judge

1. A library of ONE operator and one `register` call: the utility's run fills the table; the written text read back gives
   the same table (printed twice, equal). No compilation yet.
2. A fresh kernel reads that text as an installed package at start; a text using the operator builds and runs on the
   interpreter. Still no compilation: the package of kind `lmx` alone.
3. The package's C and library; rows bound at start; the same text gives the same answer with the method running as machine
   code; a program translated to C by that kernel carries the operator and runs without the library.
4. A package made for another kernel is refused by the loader's words.
5. Astra's thirteen registrations, then the 209 publications, as the bridge allows.

## Told to the author as mine, for him to turn

The result of the utility is a package beside the kernel, taken at every start; the registration's code runs once, in the
utility; a compiled program carries the operators it uses and needs no package at run.

## The compiler is not the utility's business (the author, 28 December, my chat, slips corrected)

To Opus's point «a user of the embeddable build has no C compiler»: «ну если у него нет, то зачем ему регистрировать
сборкой? У нас установщик написан (надеюсь), Астра писала; установщик устанавливает компиляторы, какие нужны, и python. Но это
совершенно независимый процесс; если его не делали, то и регистрировать компиляцией не получится — это понятно».
**So:** installing a compiler is a process of its own, the installer's; the utility neither installs one nor calls the
installer. Where no compiler is installed, the compiled slice of the utility refuses by words that say so and that
registration at run (half a) needs none. The first two slices (no compilation) do not ask for a compiler at all.
**The fact behind his «надеюсь»** (read by me, 28 December): the installer is written — lmx-dev/libraries/install; its
published list modules.lmx holds `gcc` (3 entries), `clang` (5), `tcc` (5), `python` (12), `lmx-tool`, `embedded`,
`commander-window`, `toy`; README.md :40-58 gives `./mix install add gcc 15.2.0-1 --online --yes` and says that `lmx-tool`
names its compiler by `needs: "gcc@15.2.0-1"`. Whether each entry installs and runs on each platform today I have not run.

**Confirmed by the author (28 December, my chat):** «Да, транслятор не нужен там, где нет компилятора — всё верно». So the
translator to C goes with a compiler (the installer's list says the same: `lmx-tool` names its compiler by `needs`); where
neither is installed, registration is half (a) only, and the utility's compiled slice has nothing to run on.
