# 015. Microkernel / Plug-in

A stable core provides an extension point with a replaceable implementation.

## Example

Install the x*2 plugin and run it for 5; then install x*3 and repeat without changing the core.

**Result** — 10 + 15 = 25.

Dynamic DLL/JAR loading, sandboxing, ABI/version negotiation, and module unloading are not implemented. The microkernel pattern is broader than the in-process core shown.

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
    @:
        extension := @Plugins\twice
        implementation
    int: value
    return: int
    install:
        node\@\extension := implementation
        return: 1
    execute:
        return: node\@\extension(value)
    demo:
        install(implementation := @Plugins\twice)
        int: first := execute(value := 5)
        install(implementation := @Plugins\thrice)
        return: first + execute(value := 5)
```

Call `Kernel\demo()`. The extension reference to an existing method changes. This is neither editing of an executable body nor hidden compilation.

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

[Separate listing](examples/go/015_microkernel.go)

## Comparison

The comparison covers a minimal extension point; a registry of multiple names and discovery are unnecessary for one point. All implementations use replaceable behavior.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 363 | 23 |
| Java | 356 | 14 |
| Go | 326 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Eclipse — Notes on the Plug-in Architecture](https://www.eclipse.org/articles/Article-Plug-in-architecture/plugin_architecture.html) — Practical organization of a core and extension points.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
