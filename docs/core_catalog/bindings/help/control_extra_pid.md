# control_extra:pid — method reference

Pinned source version: `snapshot b871f94ebbeb`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_3b81ddd5a532c191"></a>
## `PIDController_Init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pid` | `PIDController *` | Parameter of the source C declaration. |

```c
void PIDController_Init ( PIDController * pid )
```

**Native result:** `void`.

**Call shape:**

```lm2
control\pid\PIDController_Init(pid := input_pid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [PID.h:36](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_939f3e869425716a"></a>
## `PIDController_Update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pid` | `PIDController *` | Parameter of the source C declaration. |
| `setpoint` | `float` | Parameter of the source C declaration. |
| `measurement` | `float` | Parameter of the source C declaration. |

```c
float PIDController_Update ( PIDController * pid , float setpoint , float measurement )
```

**Native result:** `float`.

**Call shape:**

```lm2
control\pid\PIDController_Update(pid := input_pid; setpoint := input_setpoint; measurement := input_measurement)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [PID.h:37](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
