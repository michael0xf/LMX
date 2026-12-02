# 074. Null Object

A neutral implementation fulfills the same contract, removing the need for null checks in the client.

## Common scenario

Perform work with value=10 and logging disabled through an object with empty behavior.

**Expected observation:** 10; the logger is called once and does not modify state.

**Comparison boundary:** Scenario core. Empty behavior is valid only for optional logging. Such an object should not be used to conceal a required payment or write failure.

## LMX

```lmx
Silent:
    int: value
    write:
        return

Client:
    int: value
    @: log @Silent\write
    return: int
    execute:
        log(value := value)
        return: value
    demo:
        return: execute(value := 10)
```

Call Client\demo(). Silent\write is an existing procedure method; neither initialized null-reference 0 nor uninit is substituted for it.

[Standalone listing](examples/lmx/074_null_object.lm3)

## Java

```java
import java.util.function.IntConsumer;
class Example {
    static final IntConsumer SILENT = value -> {};
    static int execute(int value, IntConsumer log) {
        log.accept(value);
        return value;
    }
    static int demo() { return execute(10, SILENT); }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/074_null_object.java)

## Python

```python
def silent(value):
    pass

def execute(value, log=silent):
    log(value)
    return value

def demo():
    return execute(10)
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/074_null_object.py)

## LMX analysis

Call Client\demo(). Silent\write is an existing procedure method; neither initialized null-reference 0 nor uninit is substituted for it.

## Comparison

A neutral callable is sufficient when the contract consists of a single operation. This is a functional implementation of Null Object, without requiring a separate class.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 139 | 13 |
| Java | 205 | 9 |
| Python | 98 | 7 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A neutral implementation satisfies the same contract so the client needs no null check.

**Scenario.** Run work with value=10 and logging disabled by a neutral implementation.

**Expected observation.** 10; the logger is called once and changes no state.

**LMX.** Call Client\demo(). Silent\write is an existing procedure; neither initialized null 0 nor uninit substitutes for it.

**Comparison.** A neutral callable is sufficient for a one-operation contract. This is a functional Null Object without a mandatory wrapper class.

**Scope and limitations.** Neutral behavior is suitable for an optional log. It should not hide a required payment or persistence failure.

### Dependencies and execution boundaries

- **LMX:** Call Client\demo(). Silent\write is an existing procedure; neither initialized null 0 nor uninit substitutes for it.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Martin Fowler — Special Case](https://martinfowler.com/eaaCatalog/specialCase.html) — A neutral object with the expected interface in place of null.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
