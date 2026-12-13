# 037. Application Controller

One place decides transitions between screens.

## Example

On screen 1, successful validation moves to screen 2; failure leaves screen 1 active.

**Result** — 2 after a successful transition; (screen=1, valid=0) returns 1.

Two screens and one event. History, session restoration, back navigation, and transport-request routing are added separately.

## LMX

```lmx
Navigation:
    int:
        screen := 1
        valid
    return: int
    submit:
        if: node\int\screen = 1 && valid != 0
            node\int\screen := 2
        return: node\int\screen
    demo:
        node\int\screen := 1
        return: submit(valid := 1)
```

Call `Navigation\demo()`. node\screen holds the state of a particular navigation owner; in a multi-user service, this is a separate session Message, rather than a global variable.

[Separate listing](examples/lmx/037_application_controller.lm3)

## TypeScript

```typescript
class Navigation {
    private screen = 1;
    submit(valid: boolean) {
        if (this.screen === 1 && valid) this.screen = 2;
        return this.screen;
    }
}
function demo() { return new Navigation().submit(true); }
```

Call `demo()`; DOM and an HTTP server are outside the core.

[Separate listing](examples/typescript/037_application_controller.ts)

## C#

```csharp
static class Example {
    sealed class Navigation {
        int screen = 1;
        public int Submit(bool valid) {
            if (screen == 1 && valid) screen = 2;
            return screen;
        }
    }
    public static int Demo() => new Navigation().Submit(true);
}
```

Call `Example.Demo()`.

[Separate listing](examples/csharp/037_application_controller.cs)

## Comparison

The purpose of the pattern is to concentrate transition rules. None of the three versions automatically transitions whenever any model field changes.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 162 | 12 |
| TypeScript | 165 | 8 |
| C# | 177 | 10 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Application Controller](https://martinfowler.com/eaaCatalog/applicationController.html) — Centralizing application navigation and flow.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
