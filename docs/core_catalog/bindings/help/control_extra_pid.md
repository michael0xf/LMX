# control_extra:pid — method reference

Pinned source version: `snapshot b871f94ebbeb`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

**Call shape [`PIDController_Init`](../control.lm2#L35):**

```lm2
control\pid\PIDController_Init(input_pid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [PID.c:3](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=en#line-3)

Source: [PID.h:36](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller) · [Repository: pid: PIDController_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)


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

**Call shape [`PIDController_Update`](../control.lm2#L26):**

```lm2
control\pid\PIDController_Update(input_pid input_setpoint input_measurement)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [PID.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.c&lang=en#line-16)

Source: [PID.h:37](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller) · [Repository: pid: PIDController_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)
