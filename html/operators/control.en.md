# Control systems

[All operator groups](../operators.en.md)

Group: `control`.

<a id="library-control-extra-pid"></a>
## pid

Discrete PID control with derivative filtering, integration limits and output clamps. Each caller-owned controller retains prior error, measurement and integrator state.

[Library help](../../docs/core_catalog/bindings/control_extra_pid.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/control_extra_pid.lm3) · [Operation catalog](../../docs/core_catalog/catalog/control_extra_pid.lmx)

### Example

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
| `pid` | A PIDController with Kp = 2, Ki = 0, Kd = 0, tau = 1, T = 1, output/integral limits \[-10, 10\], initialized by PIDController\_Init before each test. |
| `setpoint` | `3.0` — Desired setpoint. |
| `measurement` | `1.0` — Measured value. |

Conditions of this example:

- Reset controller state before repeating the test; T and tau keep the derivative denominator nonzero.

Expected value used by the example check: `4.0`.

[Example, result check and source references](../../docs/core_catalog/bindings/control_extra_pid.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`control\PIDController_Init`](../../third_party/lmx_c99_compact/vendor/pid/PID.h#L36) | `void PIDController_Init ( PIDController * pid )` |
| [`control\PIDController_Update`](../../third_party/lmx_c99_compact/vendor/pid/PID.h#L37) | `float PIDController_Update ( PIDController * pid , float setpoint , float measurement )` |

[All operator groups](../operators.en.md)
