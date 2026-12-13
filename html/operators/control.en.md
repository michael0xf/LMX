# Control systems

Control systems — the PID library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `control`.

A PID controller retains state between measurements. Set its gains, sample period `T` and limits, call `PIDController_Init`, then pass the setpoint and measurement to `PIDController_Update` at each step.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PID | [Help](../../docs/core_catalog/bindings/control_extra_pid.help.lm2) · [Example](../../docs/core_catalog/bindings/help/control_extra_pid.md#example) | [Adapters](../../docs/core_catalog/bindings/control.lm2#L4) | Discrete PID control with derivative filtering, integration limits and output clamps. |

<a id="purpose-operations"></a>
## Feedback control

`Init` clears the accumulated integral, measurement history and output. `Update` computes `setpoint − measurement`, updates the state and returns the control output.

| Arguments | Meaning and use |
| --- | --- |
| `pid` | PID state. Before updating, set `Kp`, `Ki`, `Kd`, sample period `T` in seconds and output/integrator limits. |
| `setpoint`, `measurement` | Target and measured values; error is `setpoint − measurement`, and the result is the new control output. |

- [`control\PIDController_Init`](../../docs/core_catalog/bindings/control.lm2#L37)

  **Call shape [`PIDController_Init`](../../docs/core_catalog/bindings/control.lm2#L37):**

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

  **C implementation:** [PID.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=en#line-3)

  Source: [PID.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36) · [LMX adapter: control.lm2:32](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-32)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_pid.md#method-capi_3b81ddd5a532c191).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller) · [C source: PID.h:36 (pid: PIDController_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36) · [LMX adapter: control.lm2:32](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-32)

- [`control\PIDController_Update`](../../docs/core_catalog/bindings/control.lm2#L27)

  **Call shape [`PIDController_Update`](../../docs/core_catalog/bindings/control.lm2#L27):**

  ```lm2
  control\pid\PIDController_Update(input_pid input_setpoint input_measurement)
  ```

  **C implementation:** [PID.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=en#line-16)

  Source: [PID.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37) · [LMX adapter: control.lm2:17](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_pid.md#method-capi_939f3e869425716a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller) · [C source: PID.h:37 (pid: PIDController_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37) · [LMX adapter: control.lm2:17](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-17)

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

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=en&ref=main#line-1)

<a id="example-capi_939f3e869425716a"></a>
### LMX example · `PIDController_Update`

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

[`PIDController_Update`](../../docs/core_catalog/bindings/help/control_extra_pid.md#method-capi_939f3e869425716a) · [Reference inputs](../../docs/core_catalog/bindings/control_extra_pid.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/control_extra_pid.help.lm2#L72)

**Practical examples**

- [A bounded heater control signal](../../docs/core_catalog/bindings/help/control_extra_pid.md#scenario-more_science_bounded_heater_control)
