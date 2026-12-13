# 024. Domain Model

Place the business invariant alongside the domain state.

## Example

An account with 100 units accepts debit(30), then debit(80). Only a nonnegative amount within the remaining balance is permitted.

**Result** — The first operation leaves 70; the second ends with Funds/an exception and leaves 70.

Integer units eliminate rounding. Concurrent access requires a Message owner or a chosen synchronization mechanism; the example is single-threaded.

## LMX

```lmx
Account:
    int:
        balance := 100
        amount
    return: int
    debit:
        throws: Funds
        if: amount < 0 || amount > node\int\balance
            throw: Funds()
        node\int\balance -= amount
        return: node\int\balance
```

node\balance is the explicit domain state of the selected instance. An ordinary balance := ... would change the local call location.

[Standalone listing](examples/lmx/024_domain_model.lm3)

## Python

```python
class Account:
    def __init__(self, balance=100): self.balance = balance
    def debit(self, amount):
        if amount < 0 or amount > self.balance: raise ValueError('funds')
        self.balance -= amount
        return self.balance
```

[Standalone listing](examples/python/024_domain_model.py)

## C#

```csharp
using System;
public sealed class Account(int balance=100) {
    public int Balance { get; private set; } = balance;
    public int Debit(int amount) {
        if (amount < 0 || amount > Balance) throw new InvalidOperationException("funds");
        Balance -= amount;
        return Balance;
    }
}
```

[Standalone listing](examples/csharp/024_domain_model.cs)

## Comparison

The data and the rule belong to one domain component in every language; there is no database dependency.

## Source size

| Language | Non-whitespace characters | Nonempty lines |
| --- | ---: | ---: |
| LMX | 154 | 11 |
| Python | 179 | 6 |
| C# | 224 | 9 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Martin Fowler — Domain Model](https://martinfowler.com/eaaCatalog/domainModel.html) — Pattern definition and boundaries.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
