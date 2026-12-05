# Control systems

Control systems — the PID library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `control`.

A PID controller retains state between measurements. Set its gains, sample period `T` and limits, call `PIDController_Init`, then pass the setpoint and measurement to `PIDController_Update` at each step.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| PID | [Help](../../docs/core_catalog/bindings/control_extra_pid.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_pid.lm3) | Discrete PID control with derivative filtering, integration limits and output clamps. |

<a id="purpose-operations"></a>
## Feedback control

`Init` clears the accumulated integral, measurement history and output. `Update` computes `setpoint − measurement`, updates the state and returns the control output.

| Arguments | Meaning and use |
| --- | --- |
| `pid` | PID state. Before updating, set `Kp`, `Ki`, `Kd`, sample period `T` in seconds and output/integrator limits. |
| `setpoint`, `measurement` | Target and measured values; error is `setpoint − measurement`, and the result is the new control output. |

- [`control\PIDController_Init`](../../docs/core_catalog/bindings/control_extra_pid.lm3#L27)
- [`control\PIDController_Update`](../../docs/core_catalog/bindings/control_extra_pid.lm3#L39)

<a id="example-capi_939f3e869425716a"></a>
### Example: `control\PIDController_Update`

Update a proportional-only controller with gain 2, setpoint 3 and measurement 1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_control_extra_pid\capi_939f3e869425716a(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `pid` | A PIDController with Kp = 2, Ki = 0, Kd = 0, tau = 1, T = 1, output/integral limits [-10, 10], initialized by PIDController_Init before each test. |
| `setpoint` | `3.0` — Desired setpoint. |
| `measurement` | `1.0` — Measured value. |

Conditions of this example:

- Reset controller state before repeating the test; T and tau keep the derivative denominator nonzero.

The example check expects: `4.0`.

[LMX example](../../docs/core_catalog/bindings/control_extra_pid.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/control_extra_pid.help.lmx#L69)


[All operator groups](../operators.en.md)
