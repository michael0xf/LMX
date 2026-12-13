# control_extra:pid — method reference

Pinned source version: `snapshot b871f94ebbeb`. License: MIT.

<a id="example"></a>
## LMX example · `PIDController_Update`

Set the proportional gain to 2 and both other gains to zero. Set the time step and filter constant to 1, the output limits to −10 and 10, then call `PIDController_Init`.

```lm2
ProportionalResponse:
    @control\pid\PIDController: controller
    return: float
    run:
        float: desired := 3.0
        float: actual := 1.0
        return: control\pid\PIDController_Update(controller desired actual)
```

The target is 3 and the measurement is 1. The error of 2 multiplied by the gain gives an output of 4.

[`PIDController_Update`](#method-capi_939f3e869425716a)

## Practical examples

- [A bounded heater control signal](#scenario-more_science_bounded_heater_control)

## Function examples

[`PIDController_Init`](#worked-capi_3b81ddd5a532c191)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_3b81ddd5a532c191"></a>
## `PIDController_Init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pid` | `@PIDController` | PID controller with proportional/integral/derivative gains, filter and sampling settings, limits and previous-error/integrator state. † |

```c
void PIDController_Init ( PIDController * pid )
```

**Native result:** `void`.

**Call shape [`PIDController_Init`](../control.lm2#L37):**

```lm2
control\pid\PIDController_Init(input_pid)
```

<a id="worked-capi_3b81ddd5a532c191"></a>
**LMX example · `PIDController_Init`**

Call `PIDController_Init` only after a settings change.

```lm2
if: settingsChanged
    control\pid\PIDController_Init(pid)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

**C implementation:** [PID.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=en#line-3)

Source: [PID.h:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36) · [LMX adapter: control.lm2:32](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-32)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller) · [C source: PID.h:36 (pid: PIDController_Init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36) · [LMX adapter: control.lm2:32](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-32)


<a id="method-capi_939f3e869425716a"></a>
## `PIDController_Update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pid` | `@PIDController` | PID controller with proportional/integral/derivative gains, filter and sampling settings, limits and previous-error/integrator state. † |
| `setpoint` | `float` | Desired value of the controlled quantity used to form the control error. † |
| `measurement` | `float` | Current measured value of the controlled quantity, subtracted from the setpoint. † |

**LMX result type:** `float`.

```c
float PIDController_Update ( PIDController * pid , float setpoint , float measurement )
```

**Native result:** `float`.

**Call shape [`PIDController_Update`](../control.lm2#L27):**

```lm2
control\pid\PIDController_Update(input_pid input_setpoint input_measurement)
```

**C implementation:** [PID.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=en#line-16)

Source: [PID.h:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37) · [LMX adapter: control.lm2:17](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-17)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller) · [C source: PID.h:37 (pid: PIDController_Update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37) · [LMX adapter: control.lm2:17](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-17)

<a id="scenario-more_science_bounded_heater_control"></a>
**A bounded heater control signal**

The temperature setpoint is 25 and the measurement is 20. For a clear first step, enable only proportional control with gain 2 and bound its output to [0,8].

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/control.lm2"

BoundedHeaterControl:
    return: int
    run:
        control\pid\PIDController: pid
        Standard\memset(@pid 0 sizeof(pid))
        pid\Kp := 2
        pid\T := 1
        pid\tau := 1
        pid\limMin := 0
        pid\limMax := 8
        pid\limMinInt := 0
        pid\limMaxInt := 0
        control\PIDController_Init(@pid)
        Standard\assert(control\PIDController_Update(@pid 25 20) = 8)
        Standard\assert(control\PIDController_Update(@pid 25 24) = 2)
        Standard\puts("heater commands = 8, 2")
        return: 0
```

An error of 5 would request 10, so the controller limits the command to 8. At the next measurement of 24, the command is 2.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=en&ref=main#line-1)
