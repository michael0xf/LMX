# Control systems

Control systems — the PID library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `control`.

A PID controller retains state between measurements. Set its gains, sample period `T` and limits, call `PIDController_Init`, then pass the setpoint and measurement to `PIDController_Update` at each step.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PID | [Help](../../docs/core_catalog/bindings/control_extra_pid.help.lm2) | [Adapters](../../docs/core_catalog/bindings/control.lm2#L4) | Discrete PID control with derivative filtering, integration limits and output clamps. |

<a id="purpose-operations"></a>
## Feedback control

`Init` clears the accumulated integral, measurement history and output. `Update` computes `setpoint − measurement`, updates the state and returns the control output.

| Arguments | Meaning and use |
| --- | --- |
| `pid` | PID state. Before updating, set `Kp`, `Ki`, `Kd`, sample period `T` in seconds and output/integrator limits. |
| `setpoint`, `measurement` | Target and measured values; error is `setpoint − measurement`, and the result is the new control output. |

- [`control\PIDController_Init`](../../docs/core_catalog/bindings/control.lm2#L35)

  **Call shape [`PIDController_Init`](../../docs/core_catalog/bindings/control.lm2#L35):**

  ```lm2
  control\pid\PIDController_Init(input_pid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [PID.c:3](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=en#line-3)

  Source: [PID.h:36](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_pid.md#method-capi_3b81ddd5a532c191).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller) · [Repository: pid: PIDController_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)

- [`control\PIDController_Update`](../../docs/core_catalog/bindings/control.lm2#L26)

  **Call shape [`PIDController_Update`](../../docs/core_catalog/bindings/control.lm2#L26):**

  ```lm2
  control\pid\PIDController_Update(input_pid input_setpoint input_measurement)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [PID.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=en#line-16)

  Source: [PID.h:37](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_pid.md#method-capi_939f3e869425716a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller) · [Repository: pid: PIDController_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

<a id="example-capi_939f3e869425716a"></a>
### Call template: `control\PIDController_Update`

Update a proportional-only controller with gain 2, setpoint 3 and measurement 1.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @control\pid\PIDController: pid
        float: setpoint
        float: measurement
        return: float
        run:
            return: control\PIDController_Update(pid setpoint measurement)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `pid` | A PIDController with Kp = 2, Ki = 0, Kd = 0, tau = 1, T = 1, output/integral limits [-10, 10], initialized by PIDController_Init before each test. |
| `setpoint` | `3.0` — Desired setpoint. |
| `measurement` | `1.0` — Measured value. |

Conditions of this example:

- Reset controller state before repeating the test; T and tau keep the derivative denominator nonzero.

The check expects the native result: `4.0 ± 0.000001`.

[LMX example](../../docs/core_catalog/bindings/control_extra_pid.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/control_extra_pid.help.lm2#L72)

Test execution status: `NOT_RUN`.
