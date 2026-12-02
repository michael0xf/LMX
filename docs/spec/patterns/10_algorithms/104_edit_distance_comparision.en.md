# 104. Levenshtein distance / edit distance

Find the minimum number of insertions, deletions, and substitutions between two sequences of arbitrary tokens.

## Contract and useful result

left and right are finite random-access sequences; same(a,b) is a supplied stable, total equality predicate that does not modify inputs. Any actual types, including records, are supported through the existing callback admission mechanism. Insertion, deletion, and substitution each cost 1; a match costs 0. One nonnegative integer is returned; no edit script is constructed. same is called exactly n*m times, iterating over left first and right inside; it is not called if either side is empty. Text is represented beforehand by identical tokens: the emoji example operates on explicitly specified tokens and does not assume equivalence between UTF-16 code units, bytes, Unicode scalar values, or graphemes. Text is not normalized.

## Why these languages

Python is a natural reference for sequences and NLP; JavaScript is a reference for client-side processing of user text and tokens. Both examples accept arrays and an explicit comparator, so string encoding does not substitute a different task.

## Algorithm, sources, and cost

The textbook Introduction to Information Retrieval gives the dynamic-programming minimum recurrence for insertion, deletion, and substitution, with an O(n*m) bound. Here, the same recurrence is generalized from string characters to tokens with explicitly supplied equality.

[Manning / Raghavan / Schütze: edit distance](https://nlp.stanford.edu/IR-book/html/htmledition/edit-distance-1.html).

Exactly n*m calls to same, O(n*m+n+m) total steps accounting for empty sides and the initial row, and O(m) simultaneously needed DP-row elements. Each row is newly created, so cumulative allocation is O(n*m); reclamation of completed rows depends on the runtime. The functional outer fold also creates a range of length n, and the inner one a range of length m: the functional form's logical additional space is O(n+m), not unconditionally O(m).

Python min and JavaScript Math.min do not hide the DP: all three candidates are computed in the listing. LMX already has generic min/minimum in the core; the single shared EditCell shows ordinary branches so the procedural style does not acquire a functional traversal through a helper.

## LMX: shared contract of the two forms

The shared EditCell computes one cell. The procedural form uses two while loops and explicitly fills the initial row; the functional form uses nested foldl over range. The latter retains a private current row and writes the cell result to avoid copying a growing prefix at every step. The code neither restricts tokens to int nor substitutes built-in string comparison for the supplied same.

The selected driver is part of the fixture, not a special entry point. The root starts as an L3 Thread without DATA; the ordinary call specified below is performed after startup. Shared methods are available in the same graph. Working data is passed as explicit arguments; the callback receives a state reference through a bound partial prefix.

| Style | Ordinary call after startup |
| --- | --- |
| Procedural | `EditDistance\run(left; right; same)` |
| Functional | `EditDistance\run(left; right; same)` |

### Shared preparation and step implementation

[Source](examples/lmx/common/104_edit_distance.lm3). This is a necessary part of both complete listings; its cost does not disappear in the comparison.

```lmx
EditState:
    @: left 0
    @: right 0
    @: same 0
    @: previous 0
    @: current 0
    int: i 0

EditPrepare:
    @: left
    @: right
    @: same
    return: @
    make:
        @: state (@: left 0; @: right 0; @: same 0; @: previous 0; @: current 0; int: i 0)
        state\left := left
        state\right := right
        state\same := same
        return: state

EditCell:
    @: state
    int: west
    int: j
    return: int
    value:
        throws: copy(@FxSeqRead\read\throws) copy(@FxApply\apply\throws) copy(@FxSeqPredicate\truth\throws) ReceiverIndex
        @: first FxSeqRead\read(state\left; state\i - 1)
        @: second FxSeqRead\read(state\right; j - 1)
        @: flag FxApply\apply(state\same; FxTwo\make(first; second))
        int: cost 1
        if: FxSeqPredicate\truth(flag) != 0
            cost := 0
        int: best state\previous[j] + 1
        if: west + 1 < best
            best := west + 1
        if: state\previous[j - 1] + cost < best
            best := state\previous[j - 1] + cost
        return: best
```

## LMX — procedural

[Source](examples/lmx/procedural/104_edit_distance.lm3); the shared part above is required.

```lmx
EditDistance:
    @: left
    @: right
    @: same
    return: int
    run:
        throws: copy(@FxSeqAllocate\make\throws) copy(@EditCell\value\throws)
        @: state EditPrepare\make(left; right; same)
        int: m length(right)
        state\previous := FxSeqAllocate\make([]int; m + 1)
        int: j 0
        while: j <= m
            state\previous[j] := j
            j += 1
        state\i := 1
        while: state\i <= length(left)
            state\current := FxSeqAllocate\make([]int; m + 1)
            state\current[0] := state\i
            j := 1
            while: j <= m
                state\current[j] := EditCell\value(state; state\current[j - 1]; j)
                j += 1
            state\previous := state\current
            state\i += 1
        return: state\previous[m]
```

## LMX — functional

[Source](examples/lmx/104_edit_distance.lm3); the shared part above is required.

```lmx
EditWrite:
    @: state
    int: west
    int: j
    return: int
    cell:
        throws: copy(@EditCell\value\throws)
        state\current[j] := EditCell\value(state; west; j)
        return: state\current[j]

EditRow:
    @: state
    @: previous
    int: i
    return: @
    build:
        throws: copy(@FxSeqAllocate\make\throws) copy(@range\throws) copy(@foldl\throws) copy(@partial\throws) ReceiverIndex
        state\previous := previous
        state\i := i
        state\current := FxSeqAllocate\make([]int; length(state\right) + 1)
        state\current[0] := i
        foldl(range(1; length(state\right) + 1); (i record); partial(@EditWrite\cell; (state)))
        return: state\current

EditDistance:
    @: left
    @: right
    @: same
    return: int
    run:
        throws: copy(@range\throws) copy(@foldl\throws) copy(@partial\throws) ReceiverIndex
        @: state EditPrepare\make(left; right; same)
        @: initial range(0; length(right) + 1)
        @: previous \foldl(range(1; length(left) + 1); (initial record); partial(@EditRow\build; (state)))
        return: previous[length(right)]
```

## Python

[Full source](examples/python/104_edit_distance.py).

```python
from operator import eq


def edit_distance(left, right, same=eq):
    previous = list(range(len(right) + 1))
    for i, first in enumerate(left, 1):
        current = [i]
        for j, second in enumerate(right, 1):
            cost = 0 if same(first, second) else 1
            current.append(min(previous[j] + 1, current[-1] + 1,
                               previous[j - 1] + cost))
        previous = current
    return previous[-1]
```

## JavaScript

[Full source](examples/javascript/104_edit_distance.js).

```javascript
function editDistance(left, right, same = (a, b) => a === b) {
    let previous = Array.from({length: right.length + 1}, (_, index) => index);
    for (let i = 1; i <= left.length; ++i) {
        const current = [i];
        for (let j = 1; j <= right.length; ++j) {
            const cost = same(left[i - 1], right[j - 1]) ? 0 : 1;
            current.push(Math.min(previous[j] + 1, current[j - 1] + 1,
                                  previous[j - 1] + cost));
        }
        previous = current;
    }
    return previous[right.length];
}

module.exports = {editDistance};
```

## Reference scenarios

All fixed cases for this task from [cases.json](tests/cases.json) are shown below; the algorithm also accepts other valid inputs.

| Case | Input | Expected result |
| --- | --- | --- |
| `edit_empty` | `{"left":[],"right":[]}` | `0` |
| `edit_insert` | `{"left":[],"right":["a","b"]}` | `2` |
| `edit_kitten` | `{"left":["k","i","t","t","e","n"],"right":["s","i","t","t","i","n","g"]}` | `3` |
| `edit_unicode_tokens` | `{"left":["я","🙂","好"],"right":["я","好"]}` | `1` |
| `edit_records` | `{"left":[{"key":1,"label":"a"},{"key":2,"label":"b"}],"right":[{"key":1,"label":"different"},{"key":3,"label":"c"}],"comparator":"key"}` | `1` |

## Comparative publication and validation

The complete sizes of both LMX forms have been recalculated from the current sources and are listed below. Shared parts are included exactly once in every boundary that uses them; all declarations and Throws are retained.

The programs in other languages were checked with a [reproducible runner](tests/run_foreign.py), fixed cases, and 120 generated inputs per task. The [execution report](tests/validation.json) distinguishes this from unconfirmed LMX execution. Callback and resource failures are not replaced with fictitious success; violation of explicitly listed preconditions is not a claimed error-recovery API.

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 1197 | 62 |
| LMX — functional | 1530 | 70 |
| Python | <span style="color:#176233"><u>296</u></span> | 11 |
| JavaScript | 388 | 14 |

For each LMX form, all of its source_files are counted, including shared definitions exactly once. All declarations and Throws contribute to the size. Green underlining marks the minimum complete comparable listing; equal minima are highlighted together.
