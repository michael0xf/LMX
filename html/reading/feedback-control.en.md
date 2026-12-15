<details>
<summary>Related materials (8)</summary>

- [LMX adapter: control.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-18)
- [LMX adapter: control.lm2:32](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-32)
- [C source: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36)
- [C source: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller)
- [Repository: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Repository: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Observation and control](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-measurements) · [How controllers exchange compact messages over a shared bus](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-connection-feedback-control) · [How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-connection-feedback-control) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-feedback-control)

<a id="reading-content"></a>

# How feedback guides a system towards a target

Feedback measures the result of an action and compares it with a target. A PID controller combines present error, accumulated error and its rate of change to continually adjust the control effort.

## Target and measurement produce an error

The setpoint defines the target; the measurement describes the current value. Their difference is the error. A controller turns it into an action, such as changing heater power. The process responds at its own rate, and a sensor reports the result. Delays in this loop can make overly aggressive reactions unstable.

<a id="reading-connection-sensor-fusion"></a>

[Sensor fusion](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-content) can provide a controller with a state estimate from several imperfect measurements.

<a id="reading-figure-1"></a>

![A closed feedback loop](images/feedback-control-1.en.svg)

The measured result returns to the target comparison, closing the feedback loop.

<a id="reading-quote-1"></a>

PID places repeated measurement and adjustment within a feedback loop.

> continuous control and automatic adjustment

[continuous control and automatic adjustment…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Three terms view error differently

The proportional term responds to present error. The integral term accumulates past error and can remove persistent offsets. The derivative term considers change rate and can damp rapid motion. Gains depend on units and update timing. They must suit the actual process, not merely be copied from a similarly named device.

<a id="reading-connection-differential-equations"></a>

A process model often uses [differential equations](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-content), connecting controller action to state change.

<a id="reading-figure-2"></a>

![Three PID contributions](images/feedback-control-2.en.svg)

The terms use present error, accumulated error and change rate in different ways.

<a id="reading-quote-2"></a>

Integral and derivative actions use accumulated error and change rate to complement the present-error response.

> the cumulative sum of past errors

[the cumulative sum of past errors…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Real actuators have limits

A heater cannot deliver negative power or exceed its maximum. At that limit, the integral may keep accumulating. Anti-windup limits or corrects the accumulated contribution so the controller does not keep demanding unavailable control effort. Derivative action is noise-sensitive and often needs filtering. Evaluate target changes, disturbances and actuator limits to observe overshoot, where the controlled value passes beyond its target, along with settling and recovery into the operating range.

<a id="reading-connection-fieldbus"></a>

A [fieldbus](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-content) connects sensors and actuators, making communication timing part of the control loop.

<a id="reading-figure-3"></a>

![Demand above the limit adds no power](images/feedback-control-3.en.svg)

The illustrative heater increases power up to 100%, then the curve stays flat while requested power rises. If the integral keeps accumulating there, the demanded action remains unavailable; anti-windup limits or corrects that contribution.

<a id="reading-example-feedback-control-lmx-1"></a>

### Set gains, period and limits

pid is declared and zeroed, so Ki=Kd=0.

```lmx
pid\Kp := 2
pid\T := 1
pid\tau := 1
pid\limMin := 0
pid\limMax := 8
pid\limMinInt := 0
pid\limMaxInt := 0
control\PIDController_Init(@pid)
```

Kp is two, T is one, and output is limited to zero through eight.

Example and operations: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=en#line-9) · [control\\PIDController\_Init](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-37).

<a id="reading-figure-4"></a>

![Set gains, period and limits](images/feedback-control-4.en.svg)

Kp is two, T is one, and output is limited to zero through eight.

## A power limit shows up in two numbers

In the heater example, setpoint 25 and measurement 20 give error 5. With Kp = 2, the proportional request is 10, but the actuator limit clips output to 8. When measurement reaches 24, the request falls to 2 and fits the allowed range. Ki and Kd are zero here, deliberately separating proportional response from the memory of the other PID terms.

<a id="reading-quote-3"></a>

> A separate instance structure must be defined for each PID Controller.

[A separate instance structure must be defined for…](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html#:~:text=A%20separate%20instance%20structure%20must%20be%20defined%20for%20each%20PID%20Controller.).


<a id="reading-example-feedback-control-lmx-2"></a>

### A large error reaches the limit

The prepared PID receives setpoint 25 and measurement 20.

```lmx
Standard\assert(control\PIDController_Update(@pid 25 20) = 8)
```

The request 2×5=10 is clipped to eight.

Example and operations: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=en#line-17) · [control\\PIDController\_Update](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-27).

<a id="reading-figure-5"></a>

![A large error reaches the limit](images/feedback-control-5.en.svg)

The request 2×5=10 is clipped to eight.

## Controller state needs a time scale

The sampling period, the interval between updates, enters the integral and derivative terms. If updates become half as frequent, the previous period cannot silently remain correct. Anti-windup limits integral accumulation while the actuator is saturated. Reset clears state and consequently changes later responses. Start with a known model and recorded signal so error, output and limits can be inspected over time.

<a id="reading-example-feedback-control-lmx-3"></a>

### Output decreases near the target

The same controller receives the new measurement 24.

```lmx
Standard\assert(control\PIDController_Update(@pid 25 24) = 2)
```

Error one gives output two, without clipping.

Example and operations: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=en#line-18) · [control\\PIDController\_Update](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-27).

<a id="reading-figure-6"></a>

![Output decreases near the target](images/feedback-control-6.en.svg)

Error one gives output two, without clipping.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Observation and control](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-measurements) · [How controllers exchange compact messages over a shared bus](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-connection-feedback-control) · [How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-connection-feedback-control) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-feedback-control)

**Back to the full reference:** [PIDController\_Init](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.md&lang=en#method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.md&lang=en#method-capi_939f3e869425716a) · [PIDController\_Init](../read.html?doc=html/operators/control.en.md&lang=en#reading-method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=html/operators/control.en.md&lang=en#reading-method-capi_939f3e869425716a)

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. PID controller — [continuous control and automatic adjustment…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

<a id="reading-source-2"></a>

2. PID controller — [the cumulative sum of past errors…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

<a id="reading-source-3"></a>

3. CMSIS-DSP: PID state — [A separate instance structure must be defined for…](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html#:~:text=A%20separate%20instance%20structure%20must%20be%20defined%20for%20each%20PID%20Controller.).

<details>
<summary>Related materials (8)</summary>

- [LMX adapter: control.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-18)
- [LMX adapter: control.lm2:32](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-32)
- [C source: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36)
- [C source: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller)
- [Repository: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Repository: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

</details>


Wikipedia contributors: [PID controller — contributors and revision history](https://en.wikipedia.org/wiki/PID_controller?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Arm / CMSIS-DSP contributors: [CMSIS-DSP: PID state](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html). [Source terms](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
