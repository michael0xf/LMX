# Control systems

Control systems — the PID library.

[All operator groups](../operators.en.md)

Group: `control`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| PID | [Help](../../docs/core_catalog/bindings/control_extra_pid.help.lmx) | [Adapters](../../docs/core_catalog/bindings/control_extra_pid.lm3) | [Catalog](../../docs/core_catalog/catalog/control_extra_pid.lmx) |

<a id="purpose-operations"></a>
## Feedback control

- [`control\PIDController_Init`](../../docs/core_catalog/catalog/control_extra_pid.lmx#L41)
- [`control\PIDController_Update`](../../docs/core_catalog/catalog/control_extra_pid.lmx#L42)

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

[Example and result check](../../docs/core_catalog/bindings/control_extra_pid.help.lmx)

[All operator groups](../operators.en.md)
