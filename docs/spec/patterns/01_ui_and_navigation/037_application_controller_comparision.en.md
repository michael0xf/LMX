# 037. Application Controller

One place decides transitions between screens.

## Shared scenario

On screen 1, successful validation moves to screen 2; failure leaves screen 1 active.

**Expected observation:** 2 after a successful transition; (screen=1, valid=0) returns 1.

**Comparison scope:** The scenario's core. Two screens and one event. History, session restoration, back navigation, and transport-request routing are added separately.

## LMX

```lmx
Navigation:
    int: screen 1
    int: valid
    return: int
    submit:
        if: node\screen = 1 && valid != 0
            node\screen := 2
        return: node\screen
    demo:
        node\screen := 1
        return: submit(valid := 1)
```

Call Navigation\demo(). node\screen holds the state of a particular navigation owner; in a multi-user service, this is a separate session Message, rather than a global variable.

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

External call demo(); DOM and an HTTP server are outside the core.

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

External call Example.Demo(); a graphical toolkit and web host are outside the core.

[Separate listing](examples/csharp/037_application_controller.cs)

## LMX walkthrough

Call Navigation\demo(). node\screen holds the state of a particular navigation owner; in a multi-user service, this is a separate session Message, rather than a global variable.

## Comparison

The purpose of the pattern is to concentrate transition rules. None of the three versions automatically transitions whenever any model field changes.

## Size of the displayed source

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 148 | 11 |
| TypeScript | 165 | 8 |
| C# | 177 | 10 |

The measurement includes all displayed code and comments; only whitespace is excluded. This is the listing size, rather than speed or full system size. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite failure lists and shared Throws/copy(@Throws) an LMX advantage: each method's possible outcomes are visible. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

One place decides navigation between screens.

**Scenario.** On screen 1 a valid submission goes to screen 2; invalid input stays on screen 1.

**Expected observation.** 2 after a successful transition; (screen=1, valid=0) returns 1.

**LMX.** Call Navigation\demo(). node\screen belongs to one navigation owner; a multi-user service uses a separate session Message, not a global variable.

**Comparison.** The pattern centralizes transition decisions. None of the variants automatically navigates on arbitrary model mutation.

**Scope and limitations.** Two screens and one event. History, session restoration, back navigation, and transport routing require additional logic.

### Dependencies and execution boundaries

- **LMX:** Call Navigation\demo(). node\screen belongs to one navigation owner; a multi-user service uses a separate session Message, not a global variable.
- **TypeScript:** Call demo(); the DOM and HTTP server are outside the core.
- **C#:** Call Example.Demo(); a GUI toolkit and web host are outside the core.

## Sources

- [Martin Fowler — Application Controller](https://martinfowler.com/eaaCatalog/applicationController.html) — Centralizing application navigation and flow.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Verification

The documentation archive contains no LMX runtime; execution is not claimed. Applicable separate checks of comparison-language implementations and sources are recorded in the [general report](../VALIDATION.md).
