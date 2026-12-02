# Lingvamyxa (LMX)

In LMX, data and code share the same building blocks. A record, a table and an executable expression are all made of structures. Structures can nest inside one another and refer to structures elsewhere, forming a graph.

For example, the declaration `int: x 10` introduces an integer field named `x` with the value `10`. A body nested in the same scope can refer to that field by name.

The [grammar](../docs/spec/LMX_grammar.en.md) explains how to read the notation. The [semantics](../docs/spec/LMX_semantics.en.md) explains what those structures mean and how a program runs.

[Project repository](https://github.com/michael0xf/LMX)
