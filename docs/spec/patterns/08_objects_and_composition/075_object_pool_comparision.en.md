# 075. Object Pool

A pool lends a resource temporarily and accepts it back for reuse.

## Example

A pool with capacity 1: acquire a resource, have the second take rejected, return the first, and obtain the same reference.

**Result** — 1 means first=again and busy=null.

One trusted client and one valid return. Validation of foreign/duplicate returns, resource reset, timeout, and guaranteed release on exception are not implemented here.

## LMX

```lmx
Resource:
    int: id := 7

Pool:
    @: free := @Resource
    @: item
    return: @
    take:
        @: result := node\@\free
        node\@\free := 0
        return: result
    give:
        node\@\free := item
        return: item

Demo:
    return: int
    run:
        Pool\@\free := @Resource
        @: first := Pool\take()
        @: busy := Pool\take()
        Pool\give(item := first)
        @: again := Pool\take()
        return: first = again && busy = 0
```

Call `Demo\run()`. Pool belongs to one Message and serves sequential requests. For concurrent clients, take/give are invoked through the owner's mail protocol, not through direct writes to free from outside.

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

## Comparison

All variants show identity reuse, busy state, and return. Automatic cleanup of an LMX arena does not replace release of an external resource.

## Source size

| Language | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX | 268 | 22 |
| Java | 350 | 14 |
| Python | 280 | 16 |

Each count includes all non-whitespace characters, including comments. [Counting rules](../COMPARISON_METHODOLOGY.en.md).

## Sources

- [Apache Commons Pool — lifecycle and pooling interfaces](https://commons.apache.org/proper/commons-pool/) — The acquire/reuse/return lifecycle of a resource.

[Calls and binding](../../LMX_semantics.en.md#binding-places) · [Examples of LMX semantics](../../LMX_semantics_guide.en.md)
