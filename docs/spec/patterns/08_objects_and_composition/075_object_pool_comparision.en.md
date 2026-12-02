# 075. Object Pool

A pool lends a resource temporarily and accepts it back for reuse.

## Common scenario

A pool with capacity 1: acquire a resource, have the second take rejected, return the first, and obtain the same reference.

**Expected observation:** 1 means first=again and busy=null.

**Comparison boundary:** Scenario core. One trusted client and one valid return. Validation of foreign/duplicate returns, resource reset, timeout, and guaranteed release on exception are not implemented here.

## LMX

```lmx
Resource:
    int: id 7

Pool:
    @: free @Resource
    @: item
    return: @
    take:
        @: result node\free
        node\free := 0
        return: result
    give:
        node\free := item
        return: item

Demo:
    return: int
    run:
        Pool\free := @Resource
        @: first Pool\take()
        @: busy Pool\take()
        Pool\give(item := first)
        @: again Pool\take()
        return: first = again && busy = 0
```

Call Demo\run(). Pool belongs to one Message and serves sequential requests. For concurrent clients, take/give are invoked through the owner's mail protocol, not through direct writes to free from outside.

[Standalone listing](examples/lmx/075_object_pool.lm3)

## Java

```java
class Example {
    static class Resource { final int id = 7; }
    static class Pool {
        Resource free = new Resource();
        Resource take() { Resource result = free; free = null; return result; }
        void give(Resource item) { free = item; }
    }
    static int demo() {
        Pool pool = new Pool(); Resource first = pool.take();
        Resource busy = pool.take(); pool.give(first);
        Resource again = pool.take();
        return first == again && busy == null ? 1 : 0;
    }
}
```

External call: Example.demo(); main and printing are not counted.

[Standalone listing](examples/java/075_object_pool.java)

## Python

```python
class Resource:
    id = 7

class Pool:
    def __init__(self):
        self.free = Resource()
    def take(self):
        result, self.free = self.free, None
        return result
    def give(self, item):
        self.free = item

def demo():
    pool = Pool()
    first, busy = pool.take(), pool.take()
    pool.give(first)
    again = pool.take()
    return int(first is again and busy is None)
```

External call: demo(); all classes and functions shown are included in the measurement.

[Standalone listing](examples/python/075_object_pool.py)

## LMX analysis

Call Demo\run(). Pool belongs to one Message and serves sequential requests. For concurrent clients, take/give are invoked through the owner's mail protocol, not through direct writes to free from outside.

## Comparison

All variants show identity reuse, busy state, and return. Automatic cleanup of an LMX arena does not replace release of an external resource.

### Minor notation variants

Positional arguments can be written as named arguments, and a Boolean return can be expressed using if/return. Such local changes to notation and calls to leaf methods already shown are not repeated as complete listings.

## Size of the source shown

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 268 | 22 |
| Java | 350 | 14 |
| Python | 280 | 16 |

The count includes all code and comments shown; only whitespace characters are excluded. This measures listing size, not speed or the size of the complete system. [Methodology](../COMPARISON_METHODOLOGY.ru.md).

The author considers explicit finite lists of failures and the shared Throws/copy(@Throws) an advantage of LMX: they make it clear which method produces which outcomes. The main sizes and ratios retain the entire text. All declarations, arguments, and references to the shared error bank are counted in full.

## English explanation

A pool lends a resource and accepts it back for reuse.

**Scenario.** A capacity-one pool: acquire, refuse a second acquisition, return the first, and acquire the same reference.

**Expected observation.** 1 means first=again and busy=null.

**LMX.** Call Demo\run(). Pool belongs to one Message and handles requests serially. Concurrent clients use the owner’s Message protocol for take/give rather than writing free directly.

**Comparison.** All versions show identity reuse, occupancy, and return. LMX arena collection does not replace release of a foreign resource.

**Scope and limitations.** One trusted client and one valid return. Foreign/double-return validation, resource reset, timeouts, and exception-safe release are not implemented.

### Dependencies and execution boundaries

- **LMX:** Call Demo\run(). Pool belongs to one Message and handles requests serially. Concurrent clients use the owner’s Message protocol for take/give rather than writing free directly.
- **Java:** Call Example.demo(); main and printing are excluded.
- **Python:** Call demo(); all shown classes and functions are counted.

## Sources

- [Apache Commons Pool — lifecycle and pooling interfaces](https://commons.apache.org/proper/commons-pool/) — The acquire/reuse/return lifecycle of a resource.

**LMX specification:** [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [guide](../../LMX_semantics_guide.en.md).

## Validation

The documentation archive does not contain the LMX runtime; execution is not claimed. Applicable standalone checks of the reference languages and source files are recorded in the [overall report](../VALIDATION.md).
