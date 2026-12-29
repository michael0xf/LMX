# execution-roots: the execution roots of an arena are a dense table (233)

The author, 28 December 2026: «address -> name это таблица … доводите граф до состояния по ТЗ»; 29 December: «доведите таблицы графа до состояния по ТЗ». Form: dev/k3-actors/fable/NAME-TABLE-FORM-20261228.md and
fable_pc's answer of 29 December. Coder's inventory of the tables had missed this chain.

`python3 apply.py KERNEL3` over base232 (232K) and assign-array-field. For each retained value there stood a Structure {value, next} and a record of the pointer. Now a row is one address of one Array (`@`, hashed); the
handle is the address. It is a table of roots: the collection marks from every address and takes no row away. The first retention makes the table. A second retention of one address is refused: the kernel has four calls
of retain (callback.lm2 :34 and :212, executor.lm2 :120, executor_mail.lm2 :261), each for a value of its own.

A checkpoint keeps the addresses as they stood, not only the Array and the count: a value released and another retained after the point leave both as they were; and a table first made inside a trial, empty again at
its end, must not refuse the return (tests/memory.lm2 asks that). KernelLinkFields goes; the two tests that measured it by the way measure ServiceFields.

State (29 December, macOS): three generations equal, C 49b7fbb0fb62f281, 48, pointers clean. Its 213 rows (Threads, letters, the collection, checkpoints, the executor), by the third generation: 213 of 213. Not run: the whole table, and Linux.
