# Черновик автора `array_expression_ops.lmx` инструментом 230: что отказывает (examples, 28 декабря 2026)

черновик: docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx

Как проверено: инструмент `build/mac/g230/3/lmx` (C 73117ebe616d); копия библиотеки с временными публичными именами на каждый метод черновика (в самой библиотеке этих имён
нет: методы черновика из программы не достать, это тоже пробел); на каждый метод программа с одним вызовом. Инструмент называет только первые отказы: после починки
покажутся следующие. Ничего не исполнялось.

Переводятся без отказов: FxArrayFirstStart\make, FxArrayIndexDefaults\numeric, FxArrayIndexDefaults\effects (3 из 20).

## Причины

| Слова отказа | Где (сколько методов) |
| --- | --- |
| A statement that is a bare word is not written yet. | 15: `FxArrayAssignPrepared\assign`, `FxArrayDepthBase\apply`, `FxArrayDepthCell\at`, `FxArrayDepth\apply` … |
| a call through a field of a method that takes a place of an owner above it | 5: `FxArrayDepthBase\apply`, `FxArrayDepthCell\at`, `FxArrayInputsAt\at`, `FxArrayResultTree\make` … |
| the unit as the walk left it is refused by L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice | 4: `FxArrayBuild\build`, `FxArrayDepthBase\apply`, `FxArrayResultTree\make`, `FxMatrixPower\power` |
| A field named as an operand is not written yet in this position. | 4: `FxArrayAssignPrepared\assign`, `FxArrayDepthCell\at`, `FxArrayInputsAt\at`, `FxArraySnapshot\capture` |
| a step through a bare `@` with no written value of a known model: declare the place with its model, `p :@X` | 2: `FxArrayBuild\build`, `FxMatrixPower\power` |
| a call through a field of a method that takes a place of an owner above it build | 1: `FxArrayBuild\build` |
| A call of a method reached through a path is not written yet. | 1: `FxFusePrepared\run` |
| a call through a field of a method that takes a place of an owner above it power | 1: `FxMatrixPower\power` |

## По методам

| Метод | Выход | Первые отказы |
| --- | --- | --- |
| `FxArrayExpressionFill\fill` | 11 | A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxCallFailure; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayResultTree\make` | 11 | the unit as the walk left it is refused by L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice; a call through a field of a method that takes a place of an owner above it make; A statement that is a bare word is not written yet. FxArity |
| `FxArrayBuild\build` | 11 | a step through a bare `@` with no written value of a known model: declare the place with its model, `p :@X` layout; the unit as the walk left it is refused by L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice; a call through a field of a method that takes a place of an owner above it build |
| `FxArrayInputsAt\at` | 15 | a call through a field of a method that takes a place of an owner above it at; A field named as an operand is not written yet in this position. make; A statement that is a bare word is not written yet. FxArity |
| `FxArrayElementCell\at` | 11 | A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxCallFailure; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayElementwise\apply` | 11 | A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxCallFailure; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayDepthBase\apply` | 11 | the unit as the walk left it is refused by L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice; a call through a field of a method that takes a place of an owner above it apply; A statement that is a bare word is not written yet. FxArity |
| `FxArrayDepthCell\at` | 11 | a call through a field of a method that takes a place of an owner above it at; A field named as an operand is not written yet in this position. make; A statement that is a bare word is not written yet. FxArity |
| `FxArrayDepth\apply` | 11 | A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxCallFailure; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayIndexedCell\at` | 11 | A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxCallFailure; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayIndexed\apply` | 11 | A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxCallFailure; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayProduct\multiply` | 11 | A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxCallFailure; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayFirstStart\make` | 0 | — |
| `FxArrayInitialStart\make` | 11 | A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxCallFailure; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayIndexDefaults\numeric` | 0 | — |
| `FxArrayIndexDefaults\effects` | 0 | — |
| `FxArraySnapshot\capture` | 11 | A field named as an operand is not written yet in this position. make; A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxArrayAssignPrepared\assign` | 11 | A field named as an operand is not written yet in this position. make; A statement that is a bare word is not written yet. FxArity; A statement that is a bare word is not written yet. FxKernelFailure |
| `FxFusePrepared\run` | 11 | a call through a field of a method that takes a place of an owner above it run; A call of a method reached through a path is not written yet. record; A statement that is a bare word is not written yet. FxArity |
| `FxMatrixPower\power` | 11 | a step through a bare `@` with no written value of a known model: declare the place with its model, `p :@X` identity; the unit as the walk left it is refused by L1Unit: a cast TYPE that is not one system TYPE name is not written in this slice; a call through a field of a method that takes a place of an owner above it power |
