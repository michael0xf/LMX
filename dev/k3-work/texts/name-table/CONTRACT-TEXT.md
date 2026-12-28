# The table address -> name: how the contract must stand (28 December 2026; the author's order: «address-> name это таблица … доводите граф до состояния по ТЗ»)

Contract: docs/spec/kernel-implementation.{ru,en}.md, 5.1 and #no-service-structures. Not laid: to be agreed with fable_pc, who writes the form of the table.

**What the kernel does today** (records.lm2, arena_association\row): for every named address a Structure of its own: the word of its TYPE, a header, a storage of two pointers, and two pointer records, each with a TYPE and a word of its own. 88 bytes a row by opus's count, and the table holds only the address of that Structure.

**How it could be read so.** 5.1 says "the table `{address, name}`" and never says what a row is made of. #no-service-structures says the service tables "are built on the same Lmx and are part of the graph". Read together: each row is an Lmx, a Structure.

**The text proposed.**

5.1, after the first sentence:
- ru: «Это одна таблица: плотный массив строк. Строка — два адреса, адрес значения и адрес канонической строки имени, и ничего больше: ни Structure, ни заголовка, ни TypeRef, ни отдельной записи у строки нет.»
- en: "It is one table: a dense array of rows. A row is two addresses, that of the value and that of the canonical name string, and nothing more: a row has no Structure, no header, no TypeRef and no record of its own."

#no-service-structures, after «… являются частью графа.» / "… are part of the graph.":
- ru: «На Lmx устроена таблица целиком: один заголовок и одно плотное хранилище на все строки. Отдельная Structure на строку не создаётся.»
- en: "It is the table as a whole that is built on Lmx: one header and one dense storage for all its rows. No Structure is made for a row."

The table of native descriptors (#native-table) is called "of the same kind" already, so the same holds for it with no word added.

**Left to fable_pc:** the search by address (order or hashing, free places, growth), and whether the contract names a limit of memory for a row.
