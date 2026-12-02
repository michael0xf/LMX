# 015. Microkernel / Plug-in

A stable core provides an extension point with a replaceable implementation.

## Shared scenario

Install the x*2 plugin and run it for 5; then install x*3 and repeat without changing the core.

**Expected observation:** 10 + 15 = 25.

**Comparison scope:** The scenario's core. Dynamic DLL/JAR loading, sandboxing, ABI/version negotiation, and module unloading are not implemented. The microkernel pattern is broader than the in-process core shown.

## LMX

```lmx
Plugins:
    int: value
    return: int
    twice:
        return: value * 2
    thrice:
        return: value * 3

Kernel:
    @: extension @Plugins\twice
    @: implementation
    int: value
    return: int
    install:
        node\extension := implementation
        return: 1
    execute:
        return: node\extension(value := value)
    demo:
        install(implementation := @Plugins\twice)
        int: first execute(value := 5)
        install(implementation := @Plugins\thrice)
        return: first + execute(value := 5)
```

Call Kernel\demo(). The extension reference to an existing method changes. This is neither editing of an executable body nor hidden compilation.

[Separate listing](examples/lmx/015_microkernel.lm3)

## Java

```java
import java.util.function.IntUnaryOperator;
class Example {
    static class Kernel {
        IntUnaryOperator extension = x -> x * 2;
        void install(IntUnaryOperator implementation) { extension = implementation; }
        int execute(int value) { return extension.applyAsInt(value); }
    }
    static int demo() {
        Kernel kernel = new Kernel();
        int first = kernel.execute(5);
        kernel.install(x -> x * 3);
        return first + kernel.execute(5);
    }
}
```

Core listing; external call Example.demo(), if defined. External ports are described in the scenario's scope.

[Separate listing](examples/java/015_microkernel.java)

## Go

```go
package main
type Kernel struct { extension func(int) int }
func (k *Kernel) Install(implementation func(int) int) { k.extension = implementation }
func (k *Kernel) Execute(value int) int { return k.extension(value) }
func demo() int {
    k := &Kernel{extension: func(x int) int { return x * 2 }}
    first := k.Execute(5)
    k.Install(func(x int) int { return x * 3 })
    return first + k.Execute(5)
}
```

Package listing; external call demo(), if defined. main and the transport host are excluded from the measurement.

[Separate listing](examples/go/015_microkernel.go)

## LMX walkthrough

Call Kernel\demo(). The extension reference to an existing method changes. This is neither editing of an executable body nor hidden compilation.

## Comparison

The comparison covers a minimal extension point; a registry of multiple names and discovery are unnecessary for one point. All implementations use replaceable behavior.

### Small notation variants

Positional arguments can be written as named arguments, and a Boolean return can use if/return. Such local changes to notation and calls to already displayed leaf methods are not repeated as full listings.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 364 | 22 |
| Java | 356 | 14 |
| Go | 326 | 10 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A stable core provides an extension point with replaceable implementation.

**Scenario.** Install an x*2 plugin and run 5; then install x*3 and repeat without changing the core.

**Expected observation.** 10 + 15 = 25.

**LMX.** Call Kernel\demo(). extension changes to an existing method. This neither edits a method body nor triggers hidden compilation.

**Comparison.** This compares one minimal extension point. A multi-name registry and discovery are unnecessary for this single point; every implementation has replaceable behavior.

**Scope and limitations.** DLL/JAR loading, sandboxing, ABI/version negotiation, and unloading are not implemented. Microkernel is broader than this in-process core.

### Dependencies and execution boundaries

- **LMX:** Call Kernel\demo(). extension changes to an existing method. This neither edits a method body nor triggers hidden compilation.
- **Java:** Core listing; call Example.demo() when supplied. External ports are described in the scenario boundary.
- **Go:** Package listing; call demo() when supplied. main and the transport host are excluded.

## Sources

- [Eclipse — Notes on the Plug-in Architecture](https://www.eclipse.org/articles/Article-Plug-in-architecture/plugin_architecture.html) — Practical organization of a core and extension points.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
