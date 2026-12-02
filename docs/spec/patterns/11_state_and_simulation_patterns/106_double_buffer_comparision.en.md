# 106. Double Buffer

Synchronous updates of a cellular field: the current generation is read in full before the next is published.

In Nystrom's Double Buffer, the readable current state is separated from the next state being prepared; swapping occurs after writing is complete. Here, the mechanism is shown using a one-dimensional binary automaton with a wraparound boundary. [Author's description](https://gameprogrammingpatterns.com/double-buffer.html).

## Language pair

C++ shows explicit ownership of two arrays and swapping their buffers; Go expresses the same roles through slices and multiple assignment. Both languages suit simulation-state implementation without a hidden graphics API.

## Shared contract

The input `cells` is an arbitrary finite array of zeros and ones; `steps` is the number of generations. All sizes and integer arguments are considered within the common exact `int32` range; this is the comparison domain, not a definition of the width of LMX `int`.

For each cell in the next generation, the sum of **two neighbors from the previous generation** is taken modulo 2. In a ring of length 1 or 2, the left and right neighbors may coincide; they are two terms, not a set of unique neighbors. An empty array remains empty. Zero steps returns an independent copy of the input.

`steps < 0` yields `InvalidSteps`; all cells are then checked, and any value outside `{0,1}` yields `InvalidCell`, even when `steps = 0`. An invalid step count takes precedence over an invalid cell. Input is unchanged on either success or failure. Each call creates its own state.

Both LMX variants and both reference languages have two state arrays. During a generation, only `current` is read and only `next` is written; their roles are then swapped. Functional traversal may create additional `range` index arrays; it does not promise the same cumulative allocation as the procedural loop. After return, the final array belongs to the result.

**Reference observation.** `[1,0,0,0,0]`, one step → `[0,1,0,0,1]`; three steps → `[0,1,1,1,1]`. For `[1]`, one step yields `[0]`. Invalid data does not affect the original array.

## LMX: shared mechanism

This file is included exactly once in each selected variant. A complete variant consists of the shared part and one of the two clients below; its boundary is not limited to the client call.

```lmx
Buffers:
    @: current 0
    @: next 0

BufferMake:
    []int: cells
    int: steps
    return: @
    make:
        throws: InvalidSteps InvalidCell copy(@sys\resize\throws)
        if: steps < 0
            throw: InvalidSteps()
        int: i 0
        while: i < length(cells)
            if: cells[i] != 0 && cells[i] != 1
                throw: InvalidCell()
            i += 1
        []int: current [copy(cells)]
        []int: next []
        sys\resize(next; length(cells))
        @: state (@: current 0; @: next 0)
        state\current := @current
        state\next := @next
        return: state

Ring:
    @Buffers: state
    int: index
    return: int
    value:
        @: source state\current
        int: left index - 1
        int: right index + 1
        if: left < 0
            left := length(source) - 1
        if: right = length(source)
            right := 0
        return: (source[left] + source[right]) % 2

Publish:
    @Buffers: state
    return: @
    swap:
        (state\current state\next) := (state\next state\current)
        return: state
```

[Shared source](examples/lmx/shared/106_double_buffer.lm3).

## LMX — procedural

```lmx
Evolve:
    []int: cells
    int: steps
    return: @
    run:
        throws: copy(@BufferMake\make\throws)
        @: state BufferMake\make(cells; steps)
        int: tick 0
        while: tick < steps
            int: i 0
            while: i < length(cells)
                state\next[i] := Ring\value(state; i)
                i += 1
            Publish\swap(state)
            tick += 1
        return: state\current
```

[Procedural client](examples/lmx/procedural/106_double_buffer.lm3) + [shared part](examples/lmx/shared/106_double_buffer.lm3).

## LMX — functional

```lmx
Fill:
    @Buffers: state
    int: index
    return: @
    cell:
        state\next[index] := Ring\value(state; index)
        return: state

Generation:
    @Buffers: state
    int: tick
    return: @
    advance:
        throws: copy(@foldl\throws) copy(@range\throws)
        foldl(range(0; length(state\current)); state; @Fill\cell)
        return: Publish\swap(state)

Evolve:
    []int: cells
    int: steps
    return: @
    run:
        throws: copy(@BufferMake\make\throws) copy(@foldl\throws) copy(@range\throws)
        @: initial BufferMake\make(cells; steps)
        @: state foldl(range(0; steps); initial; @Generation\advance)
        return: state\current
```

[Functional client](examples/lmx/106_double_buffer.lm3) + [shared part](examples/lmx/shared/106_double_buffer.lm3).

## LMX analysis

The shared file contains creation of the two arrays, the cell rule, and the role swap. The procedural variant explicitly traverses generations and indices. The functional variant expresses both traversals through the existing `foldl`: the inner accumulator is the state with two buffers, and the outer traversal is the sequence of generations. `Fill\cell` changes only the target buffer; the index array traversed by `foldl` is unchanged.

Here, “functional” means composition of traversals, not purity without effects: the pattern's observable contract includes publication and buffer reuse. Replacing the mechanism with a new immutable array for each generation would impose a different memory policy. That substitution is not included in the comparison.

Operational call after root startup: `Evolve\run([1 0 0 0 0]; 1)`. The swap `(state\current state\next) := state\next state\current` uses ordinary left-group binding; no special new handling of parentheses is introduced.

## C++

```cpp
#include <cstddef>
#include <stdexcept>
#include <vector>

std::vector<int> evolve(const std::vector<int>& cells, int steps) {
    if (steps < 0) throw std::invalid_argument("InvalidSteps");
    for (int cell : cells)
        if (cell != 0 && cell != 1) throw std::invalid_argument("InvalidCell");
    auto current = cells;
    std::vector<int> next(cells.size());
    for (int tick = 0; tick < steps; ++tick) {
        for (std::size_t i = 0; i < cells.size(); ++i) {
            auto left = i == 0 ? cells.size() - 1 : i - 1;
            auto right = i + 1 == cells.size() ? 0 : i + 1;
            next[i] = (current[left] + current[right]) % 2;
        }
        current.swap(next);
    }
    return current;
}
```

[Full source](examples/cpp/106_double_buffer.cpp).

## Go

```go
package main

import "errors"

func evolve(cells []int, steps int) ([]int, error) {
	if steps < 0 {
		return nil, errors.New("InvalidSteps")
	}
	for _, cell := range cells {
		if cell != 0 && cell != 1 {
			return nil, errors.New("InvalidCell")
		}
	}
	current, next := make([]int, len(cells)), make([]int, len(cells))
	copy(current, cells)
	for tick := 0; tick < steps; tick++ {
		for i := range cells {
			left, right := i-1, i+1
			if left < 0 {
				left = len(cells) - 1
			}
			if right == len(cells) {
				right = 0
			}
			next[i] = (current[left] + current[right]) % 2
		}
		current, next = next, current
	}
	return current, nil
}
```

[Full source](examples/go/106_double_buffer.go).

## Comparison

This compares implementation of the mechanism itself, not a call to an invented core evolve operator. C++ `vector::swap`, Go multiple assignment, and LMX group assignment swap the roles of two prepared arrays. Go `copy` and LMX `[copy(cells)]` explicitly create independent initial state. The order of updates to an individual cell does not affect its neighbors until the next generation.

## Boundary and limitations

One sequential state owner. Buffer swapping is not claimed to be atomic across threads. There is no display, VSync, GPU synchronization, locking, hardware performance check, or promise of tear-free output. The code illustrates generation publication, not a graphics driver.

Calls, test-input parsing, assertions, and result serialization are in test adapters. They are consistently excluded from the boundary of the mechanism being compared. Memory costs and system resource-allocation failures are not compared through a portable error code.

## Validation

[Shared fixtures and expected results](tests/fixture_expectations.json), [executable run](tests/validate.py), [report](tests/validation_results.json). The reference implementations run on the tool versions stated in the report. For the new LMX listings, **parser: NOT_RUN; runtime: NOT_RUN**: the working archive does not provide the LMX parser or runtime. Agreement between sources, Markdown, and JSON is checked separately and is not claimed as syntax validation.

## English explanation

A binary ring evolves synchronously from two neighbours of the previous generation. Every call owns two buffers and leaves its input unchanged. Validate negative steps before cell values. Empty and one-/two-cell rings are covered. Ordered folds preserve the mutable two-buffer lifecycle; they are not advertised as allocation-free or pure.



## Sources

- [Robert Nystrom — Double Buffer](https://gameprogrammingpatterns.com/double-buffer.html) — Current and next state, completing writes before swapping.
- [Go specification — appending to and copying slices](https://go.dev/ref/spec#Appending_to_and_copying_slices) — Copying slice elements instead of aliasing the same backing array.

LMX specification: [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [comparison rules](../COMPARISON_RULES.md). Shared operations used: [collections.lmx](../LMX_Fn_Receivers/src/collections.lmx), [coreStandardFunctional.lmx](../LMX_Fn_Receivers/src/coreStandardFunctional.lmx), [coreStandardNumeric.lmx](../LMX_Fn_Receivers/src/coreStandardNumeric.lmx), [name publication](../LMX_Fn_Receivers/src/public.lmx).

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 917 | 58 |
| LMX — functional | 1166 | 66 |
| C++ | 516 | 19 |
| Go | <span style="color:#176233"><u>478</u></span> | 28 |

For each LMX form, all of its source_files are counted, including shared definitions exactly once. All declarations and Throws contribute to the size. Green underlining marks the minimum complete comparable listing; equal minima are highlighted together.
