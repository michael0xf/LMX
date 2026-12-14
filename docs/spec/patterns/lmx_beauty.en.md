# The Beauty of LMX: The Operation Above, the Expression Below

13 December 2026. [Русская версия](lmx_beauty.ru.md).

The [Interpreter](23_interpreter_comparison.md) uses **162** non-whitespace characters in LMX and **185** in Python. The difference is 23 characters. A more visible difference is where each solution defines addition and where it writes the formula.

The task is to retain `(x + 3) + x`, evaluate it at `x = 2` and `x = 5`, and add the results. These are `7`, `13`, and finally `20`. The LMX input is called `n`; the computation is the same.

## The Operation Above, the Expression Below

The complete application listing from the [Interpreter comparison](23_interpreter_comparison.md):

```lmx
operands:
    T :lmx
    T: left right
    required: left right
    return: T
    add:
        return: left + right
    example:
        n :int
        return: int
        calculate:
            return: add(add(n 3) n)
        demo:
            return: calculate(2) + calculate(5)
```

Calling `operands\example\demo()` gives 20. The first input `T` receives the common type. Both operands and the result use this type. Here `required` requires both sides. The nested method `calculate` finds `add` by lexical lookup.

The formula remains recognizable. Seeing the two additions requires no translation of nested constructors into arithmetic notation. The language’s common expression mechanism provides parsing and execution; the user supplies the new operand’s body and uses its ordinary name.

## Why the Short Python Version Takes Mental Unpacking

The Python version in the [same comparison](23_interpreter_comparison.md) looks like this:

```python
def number(value):
    return lambda x: value

def variable():
    return lambda x: x

def add(left, right):
    return lambda x: left(x) + right(x)

def demo():
    v = variable()
    tree = add(add(v, number(3)), v)
    return tree(2) + tree(5)
```

The reading difficulty comes from familiar names referring to things at a different level:

| Notation | What it means in this example |
|---|---|
| `number(3)` | Create a function that will return `3` when called later. |
| `variable()` | Create a function that will return the argument passed to it when called later. |
| `add(left, right)` | Create a function that will later call `left` and `right` and add their results. |
| `tree(2)` | Run the assembled computation with the argument `2`. |

So `v` here is a function. `number(3)` also returns a function. When the expression is being built, `add(...)` does not yet add anything. There is no separate, explicit “tree” object in this Python listing: `tree` is a composite function that retains connections to other functions.

The compact `lambda` creates a function object; its body runs when the function is called later. The [Python reference](https://docs.python.org/3/reference/expressions.html#lambda) relates this form to an ordinary function definition that returns the value of an expression.

To see how our `add` works, we can expand this notation:

```python
def add(left_calculator, right_calculator):
    def calculate(x):
        left_value = left_calculator(x)
        right_value = right_calculator(x)
        return left_value + right_value

    return calculate
```

A new function is created, retaining access to two other functions. After `add` returns, the new function continues to use them. This is how the closure works in this example.

Now the line:

```python
tree = add(add(v, number(3)), v)
```

reads as follows: assemble a sum evaluator; on the left, place another sum evaluator that combines reading the variable with producing the constant three; on the right, place another reading of the variable.

The entire algorithm is present in the listing. However, the reader needs to keep both **building the future computation** and **running it later** in mind at the same time. The names `number`, `variable`, and `add` do not, on their own, reveal this distinction. The compact notation encompasses creating functions, retaining connections to names in the enclosing scope, and deferred execution.

An experienced Python reader may recognize this construction immediately. Nevertheless, the character count does not tell us how much prior knowledge that recognition requires.

## What the Size Includes

| Main listing | Non-whitespace characters | All characters | Lines |
| --- | ---: | ---: | ---: |
| LMX | 162 | 281 | 14 |
| Python | 185 | 247 | 13 |

The difference is 23 characters, or 12.43% of the Python count. With indentation and line breaks the LMX listing uses 34 more characters.

The count includes the entire `operands` header, including the result type and the requirement for both operands.

The type descriptor and explicit named `depth` follow ordinary call rules. User operator notation requires registration of a unary or binary form in `sys.operators` and has the highest expression priority. Unary notation is adjacent; binary notation is space-separated. `required` checks mandatory inputs.

## Why the Other Versions Look Different Too

In the selected implementations, the same expression is represented in different ways:

| Languages | How the computation is represented |
|---|---|
| Python, C++, Go | Functions that retain connections to child computations and call them. |
| Java, C# | `Number`, `Variable`, and `Add` objects with an `eval` / `Eval` method. |
| TypeScript | Objects with an `eval` method that uses retained connections. |
| Rust | `enum` variants and recursive evaluation through `match`. |
| LMX | An ordinary language expression with a lexically available user-defined operand. |

This describes the specific listings in the [comparison file](23_interpreter_comparison.md). Java, C#, and Rust show the nodes and traversal quite explicitly. However, the formula itself must still be reconstructed from constructors and supporting notation. In Python, C++, and Go, building the computation is additionally expressed through returned functions.

Python also allows an ordinary arithmetic formula to be written directly. In this collection, its example implements a separate representation of the expression to be evaluated. LMX uses its own expression mechanism for the task shown: a new method becomes part of familiar notation.

## Architectural Beauty: A Shared Mechanism Works for the User

For this example, LMX did not require separate user-written constructs for “a number as an evaluator,” “a variable as an evaluator,” and “a sum as an evaluator factory.” The graph of the `calculate` body already retains the structure of the computation. Two calls pass different input values while preserving the written expression.

Ordinary lexical lookup makes `add` visible inside `calculate`. This example uses ordinary calls; their graph already retains the structure of the computation.

This fits the intent behind LMX: to derive different capabilities from a small number of shared mechanisms. In this example, an ordinary method, its DATA, name resolution, and the expression mechanism together provide a user-defined operand. To read an expression that uses this operand, it is enough to see the formula itself.

The type descriptor and explicit named `depth` follow ordinary call rules. User operator notation requires registration of a unary or binary form in `sys.operators` and has the highest expression priority. Unary notation is adjacent; binary notation is space-separated. `required` checks mandatory inputs.

## Brevity, Clarity, and Substance

A character count answers one precise question: how many characters a particular piece of notation takes. Two further questions help assess an example:

- How directly does the notation reveal the flow of the computation?
- Which properties and conventions are explicitly expressed in those characters?

In this revision, LMX has both the shortest listing by non-whitespace count and recognizable mathematical notation. Its readability still comes from the arrangement: the operation, its shared header, and the expression using it are explicitly connected.

An LMX reader can work from top to bottom: see the source of the shared fields, the result and operation body, then the expression and its two calls. If `left`, `right`, or the settings need explanation, the complete template is shown alongside.

**The operation is defined above. An expression using it is written below.**

The shorter version continues to explain the language’s intent: a shared mechanism is available to the user, while its application remains a readable expression.

## References

- [Interpreter: complete examples in eight languages and the counting method](23_interpreter_comparison.md).
- [Operands, arguments, and precedence](../LMX_semantics.en.md#operand-receiver).
- [Binding, DATA, and structural calls](../LMX_semantics.en.md#structural-call).
- [General overview of the language comparison](about_languages_comparision.en.md).
- [Python Language Reference: Lambdas](https://docs.python.org/3/reference/expressions.html#lambda).
