# 108. Fixed Timestep Game Loop

A time accumulator separates fixed simulation steps from frame boundaries.

In the fixed-step Game Loop variant, accumulated time is consumed by individual updates, and the remainder carries over to the next frame. This is the mechanism from [Nystrom's chapter](https://github.com/munificent/game-programming-patterns/blob/master/book/game-loop.markdown). Here, it is separated from the clock and reproduced on a finite stream of deltas.

## Language pair

C++ represents simulation updates in an engine; JavaScript represents updates between browser frames. For a reproducible comparison, both receive prepared time deltas; the platform event loop and clock remain outside the example boundary.

## Shared contract

Input: a positive integer `step` and an arbitrary finite array of integer `deltas`, using the same time unit. Arguments lie within the common `int32` range. `step <= 0` yields `InvalidStep`. Deltas are checked from left to right: a negative delta yields `InvalidElapsed`, and a sum exceeding `2147483647` yields `TimeOverflow`. All input is validated before the first update; multiple errors follow the stated order.

Initial state: `ticks = position = velocity = lag = 0`. For a frame, its delta is added to `lag`. While at least `step` remains, a **separate** update runs: `velocity = (velocity + 1) % 7`, `position = (position + velocity) % 97`, `ticks += 1`, `lag -= step`. This is a simple finite simulation, not substitution of a precomputed tick count.

After each input frame, an independent snapshot `(ticks, position, velocity, lag)` is returned. A zero delta also produces a snapshot. Empty input yields an empty array. A repeated call starts new state. In LMX, the internal `step` field is also retained in the snapshot; the comparison's observable projection consists of the four listed fields, and the same `step` is available to every implementation as input.

After every frame, `0 <= lag < step` and `ticks * step + lag = sum of processed deltas`. Changing the partition of total time into frames preserves the final simulation state, while naturally changing the number of intermediate snapshots. The sum limit preserves the precision of the common integers and counters; it does not restrict the example to a few predetermined values.

**Reference observation.** `step=10`, `deltas=[6,4,25,0,5]` → `(0,0,0,6)`, `(1,1,1,0)`, `(3,6,3,5)`, `(3,6,3,5)`, `(4,10,4,0)`. A frame may trigger zero, one, or several updates. Early snapshots do not change as later frames are processed.

## LMX: shared mechanism

This file is included exactly once in each selected variant. A complete variant consists of the shared part and one of the two clients below; its boundary is not limited to the client call.

```lmx
SimulationState:
    int: step 0
    int: lag 0
    int: ticks 0
    int: position 0
    int: velocity 0

SimulationMake:
    int: step
    []int: deltas
    return: @
    make:
        throws: InvalidStep InvalidElapsed TimeOverflow
        if: step <= 0
            throw: InvalidStep()
        int: total 0
        int: i 0
        while: i < length(deltas)
            int: elapsed deltas[i]
            if: elapsed < 0
                throw: InvalidElapsed()
            if: elapsed > 2147483647 - total
                throw: TimeOverflow()
            total += elapsed
            i += 1
        @: state (merge(@SimulationState; ()))
        state\step := step
        return: state

Tick:
    @SimulationState: state
    return: @
    update:
        state\velocity := (state\velocity + 1) % 7
        state\position := (state\position + state\velocity) % 97
        state\ticks += 1
        state\lag -= state\step
        return: state
```

[Shared source](examples/lmx/shared/108_fixed_timestep.lm3).

## LMX — procedural

```lmx
Frames:
    int: step
    []int: deltas
    return: @
    run:
        throws: copy(@SimulationMake\make\throws) copy(@sys\resize\throws)
        @: state SimulationMake\make(step; deltas)
        []@: output []
        sys\resize(output; length(deltas))
        int: frame 0
        while: frame < length(deltas)
            state\lag += deltas[frame]
            while: state\lag >= step
                Tick\update(state)
            @: snapshot (merge(state; ()))
            output[frame] := snapshot
            frame += 1
        return: output
```

[Procedural client](examples/lmx/procedural/108_fixed_timestep.lm3) + [shared part](examples/lmx/shared/108_fixed_timestep.lm3).

## LMX — functional

```lmx
TickFold:
    @SimulationState: state
    int: index
    return: @
    advance:
        return: Tick\update(state)

Frame:
    @SimulationState: state
    int: elapsed
    return: @
    advance:
        throws: copy(@foldl\throws) copy(@range\throws)
        @: next (merge(state; ()))
        next\lag += elapsed
        foldl(range(0; next\lag / next\step); next; @TickFold\advance)
        return: FxStdPair\make(next; next)

Frames:
    int: step
    []int: deltas
    return: @
    run:
        throws: copy(@SimulationMake\make\throws) copy(@mapAccumL\throws)
        @: initial SimulationMake\make(step; deltas)
        @: result mapAccumL(deltas; initial; @Frame\advance)
        return: result\second
```

[Functional client](examples/lmx/108_fixed_timestep.lm3) + [shared part](examples/lmx/shared/108_fixed_timestep.lm3).

## LMX analysis

The shared part specifies input validation and one actual `Tick\update`. The procedural code explicitly manages two loops and saves a state copy after each frame. The functional form uses the existing `mapAccumL`, `foldl`, and `range`: the accumulator passes between frames, and each range index invokes the same `Tick\update` exactly once.

`Frame\advance` first copies the numerical state, so the previous frame's output does not change. Its result, `FxStdPair\make(next; next)`, is the existing pair `(new accumulator, frame result)` expected by `mapAccumL`; this is not a new built-in function. The next callback works on a copy again. For positive integers, `next\lag / next\step` specifies the number of complete updates; the result and transition order are preserved.

Operational call after root startup: `Frames\run(10; [6 4 25 0 5])`. No separate `Main` is introduced. The functional form does not reduce the steps to a closed-form formula: a formula is used only by the independent test oracle.

## C++

```cpp
#include <cstdint>
#include <stdexcept>
#include <vector>

struct FrameState {
    std::int32_t ticks = 0, position = 0, velocity = 0, lag = 0;
};

std::vector<FrameState> frames(std::int32_t step, const std::vector<std::int32_t>& deltas) {
    if (step <= 0) throw std::invalid_argument("InvalidStep");
    std::int32_t total = 0;
    for (auto elapsed : deltas) {
        if (elapsed < 0) throw std::invalid_argument("InvalidElapsed");
        if (elapsed > 2147483647 - total) throw std::overflow_error("TimeOverflow");
        total += elapsed;
    }
    FrameState state;
    std::vector<FrameState> output;
    for (auto elapsed : deltas) {
        state.lag += elapsed;
        while (state.lag >= step) {
            state.velocity = (state.velocity + 1) % 7;
            state.position = (state.position + state.velocity) % 97;
            ++state.ticks;
            state.lag -= step;
        }
        output.push_back(state);
    }
    return output;
}
```

[Full source](examples/cpp/108_fixed_timestep.cpp).

## JavaScript

```javascript
export function frames(step, deltas) {
    if (step <= 0) throw new RangeError("InvalidStep");
    let total = 0;
    for (const elapsed of deltas) {
        if (elapsed < 0) throw new RangeError("InvalidElapsed");
        if (elapsed > 2147483647 - total) throw new RangeError("TimeOverflow");
        total += elapsed;
    }
    const state = {ticks: 0, position: 0, velocity: 0, lag: 0};
    return deltas.map(elapsed => {
        state.lag += elapsed;
        while (state.lag >= step) {
            state.velocity = (state.velocity + 1) % 7;
            state.position = (state.position + state.velocity) % 97;
            ++state.ticks;
            state.lag -= step;
        }
        return {...state};
    });
}
```

[Full source](examples/javascript/108_fixed_timestep.mjs).

## Comparison

The comparison covers the fixed-step accumulator, actual state transition, and snapshot output for every frame. C++ uses an explicit loop; JavaScript uses map for frames and a loop for updates; LMX provides both styles. No variant replaces the required effects with computation of the total step count. Validation against an independent formula detects errors in velocity, position, remainder, and update count.

## Boundary and limitations

This is a finite, deterministic game-loop fragment. It does not obtain wall-clock time, register requestAnimationFrame, guarantee real-time behavior, or implement sleep, an FPS cap, interpolation, input, or rendering. There is no catch-up limit or loss of accumulated time here; adding such a limit would require a different contract. Execution may take a long time for an enormous valid step count.

Calls, test-input parsing, assertions, and result serialization are in test adapters. They are consistently excluded from the boundary of the mechanism being compared. Memory costs and system resource-allocation failures are not compared through a portable error code.

## Validation

[Shared fixtures and expected results](tests/fixture_expectations.json), [executable run](tests/validate.py), [report](tests/validation_results.json). The reference implementations run on the tool versions stated in the report. For the new LMX listings, **parser: NOT_RUN; runtime: NOT_RUN**: the working archive does not provide the LMX parser or runtime. Agreement between sources, Markdown, and JSON is checked separately and is not claimed as syntax validation.

## English explanation

A finite delta stream feeds a fixed-step accumulator. Each whole step performs a real state transition; each input frame produces an independent snapshot. Preflight rejects invalid time data before updates. Conservation of elapsed time and a closed-form simulation oracle are tested. The example does not implement clock scheduling, rendering, frame pacing, interpolation, or a real-time guarantee.



## Sources

- [Robert Nystrom — Game Loop, original author repository](https://github.com/munificent/game-programming-patterns/blob/master/book/game-loop.markdown) — The lag accumulator, fixed updates, and carrying over the remainder.
- [ECMAScript — Array.prototype.map](https://tc39.es/ecma262/multipage/indexed-collections.html#sec-array.prototype.map) — One result for each processed array element.

LMX specification: [CORE](../../CORE.md), [semantics](../../LMX_semantics.en.md), [comparison rules](../COMPARISON_RULES.md). Shared operations used: [collections.lmx](../LMX_Fn_Receivers/src/collections.lmx), [coreStandardFunctional.lmx](../LMX_Fn_Receivers/src/coreStandardFunctional.lmx), [coreStandardNumeric.lmx](../LMX_Fn_Receivers/src/coreStandardNumeric.lmx), [name publication](../LMX_Fn_Receivers/src/public.lmx).

## Complete source size

| Form | Non-whitespace characters | Non-empty lines |
| --- | ---: | ---: |
| LMX — procedural | 942 | 54 |
| LMX — functional | 1106 | 61 |
| C++ | 713 | 28 |
| JavaScript | <span style="color:#176233"><u>501</u></span> | 20 |

For each LMX form, all of its source_files are counted, including shared definitions exactly once. All declarations and Throws contribute to the size. Green underlining marks the minimum complete comparable listing; equal minima are highlighted together.
