<details>
<summary>Related materials (6)</summary>

- [C source: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36)
- [C source: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller)
- [Repository: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Repository: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Observation and control](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-measurements) · [How controllers exchange compact messages over a shared bus](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-connection-feedback-control) · [How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-connection-feedback-control) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-feedback-control) · [How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-connection-feedback-control) · [How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en#reading-connection-feedback-control)

<a id="reading-content"></a>

# How feedback guides a system towards a target

Feedback measures the result of an action and compares it with a target. A heater, for example, receives a new command after the temperature is measured. A PID controller forms that command from the current error, accumulated error and rate of change.

## The measurement closes the loop

The setpoint is the desired value and the measurement the observed value. Their difference is the error. A controller computes a command for an actuator, the device that applies the action. A sensor measures the new result, completing the feedback loop.

The process does not respond instantly. Delays separate a command from the next observation, so an overly strong correction may arrive after the state has already changed. Control therefore depends on the dynamics of the whole loop.

<a id="reading-connection-fieldbus"></a>

A [fieldbus, a device communication network](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-content), carries observations and commands. Its delays belong to the same feedback loop as the response time of a heater or motor.

<a id="reading-connection-sensor-fusion"></a>

[Sensor fusion combines several observations](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-content) into a state estimate for a controller. Its timing and uncertainty matter if the command is to address the current process.

<a id="reading-figure-1"></a>

![A closed feedback loop](images/feedback-control-1.en.svg)

The measured result returns to the target comparison, closing the feedback loop.

<a id="reading-quote-1"></a>

PID places repeated measurement and adjustment within a feedback loop.

> continuous control and automatic adjustment

[continuous control and automatic adjustment…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

Changing the setpoint from 21 to 19 degrees when the room is at 18 reduces the error from three degrees to one. The sensor is still sending [the same measurement](fieldbus.en.md#reading-content).


<a id="reading-example-measure-feedback-control"></a>

### How far below the target?

A greenhouse is at 18 degrees. We want 21. First find the error, the target temperature minus the measured temperature.

```lmx
target :int 21
actual :int 18
return: target - actual
```

The error is +3.

Full example: [reading\_measurements.lm2](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Freading_measurements.lm2&lang=en#line-21).

<a id="reading-figure-7"></a>

![Temperature above, error below](images/feedback-control-7.en.svg)

At 22 degrees it changes sign. A negative error tells us that the greenhouse is above the target.

## Three views of the same error

PID stands for proportional–integral–derivative. The proportional term scales the current error. The integral term accumulates it over time and helps remove steady-state error, the residual discrepancy after the response settles. The derivative term responds to the rate of change; some implementations use the measurement so a setpoint jump does not produce a sharp kick.

The gains Kp, Ki and Kd set the strengths of these contributions. Overshoot means the controlled value passes beyond the target. Tuning seeks a useful balance of response speed, stability and acceptable overshoot for the actual process.

<a id="reading-connection-filters"></a>

Derivative action responds to fast noise as well. A [filter processes neighbouring values or signal history](../read.html?doc=html/reading/filters.en.md&lang=en#reading-content) to reduce noise, but its delay also enters the feedback loop.

<a id="reading-figure-2"></a>

![Three PID contributions](images/feedback-control-2.en.svg)

The terms use present error, accumulated error and change rate in different ways.

<a id="reading-quote-2"></a>

Integral and derivative actions use accumulated error and change rate to complement the present-error response.

> the cumulative sum of past errors

[the cumulative sum of past errors…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

Suppose the errors at one-second intervals are +3, +2 and −1 degrees. They sum to +4. [Integration](../read.html?doc=html/reading/integration.en.md&lang=en#reading-content) by the rectangle rule with a one-second step gives 4 degree-seconds. The last error reduced the accumulated value.


## A command cannot remove a power limit

Saturation occurs when an actuator reaches its limit. A heater at maximum power cannot respond to an even larger command. If the integral continues growing, the controller may keep demanding unavailable action long after conditions change. This is windup.

Anti-windup limits or corrects the accumulated contribution. One approach is conditional integration: accumulation is suspended under conditions where it would worsen recovery from saturation. Below, Ki and Kd are zero so proportional response and clipping, limiting the command to a range, can be observed separately.

<a id="reading-figure-3"></a>

![Demand above the limit adds no power](images/feedback-control-3.en.svg)

The illustrative heater increases power up to 100%, then the curve stays flat while requested power rises. If the integral keeps accumulating there, the demanded action remains unavailable; anti-windup limits or corrects that contribution.

<a id="reading-quote-4"></a>

> Another common anti-windup strategy is based on conditional integration.

[Another common…](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html#:~:text=Another%20common%20anti-windup%20strategy).


<a id="reading-example-feedback-control-lmx-1"></a>

### Set gains, period and limits

pid is zeroed, so Ki=Kd=0. Set Kp=2, sampling period T=1 and output limits from zero to eight.

```lmx
pid\Kp := 2
pid\T := 1
pid\tau := 1
pid\limMin := 0
pid\limMax := 8
pid\limMinInt := 0
pid\limMaxInt := 0
control.PIDController_Init(@pid)
```

This prepares proportional control within a PID structure. The accumulated integral term does not participate here.

Full example: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=en#line-9).

<a id="reading-figure-4"></a>

![Set gains, period and limits](images/feedback-control-4.en.svg)

Kp is two, T is one, and output is limited to zero through eight.

## Calculating the response to a large error

Setpoint 25 and measurement 20 give error five. With Kp = 2, the request is ten, but the allowed output is limited to eight. The returned eight is an applicable command, not a temperature the system has already reached.

In the complete process, time passes after the command, the object changes and the sensor supplies another measurement. Here two supplied readings let us check the computation without modelling the heating process.

<a id="reading-connection-differential-equations"></a>

To see how a command changes temperature, we need a process model. An [ODE, an equation for the state’s rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-content), can connect power with the temperature trajectory.

<a id="reading-connection-elementary-functions"></a>

A simple thermal model can use an [exponential, change proportional to the current discrepancy](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-content). This connects the command to a later measurement through elapsed time.

<a id="reading-example-feedback-control-lmx-2"></a>

### A large error reaches the limit

The prepared controller receives target 25 and measurement 20.

```lmx
Standard\assert(control.PIDController_Update(@pid 25 20) = 8)
```

The calculation gives `2 × (25 − 20) = 10` and the output reaches its limit of 8. Now replace the measurement 20 with 21 under the same initial conditions. The requested value becomes 8 and the output is again 8.

Two different errors produced the same output. To understand the controller’s behaviour, it helps to record the [input measurement](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-content) too.

Full example: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=en#line-17).

<a id="reading-figure-5"></a>

![A large error reaches the limit](images/feedback-control-5.en.svg)

The request 2×5=10 is clipped to eight.

## Controller memory is tied to time

The sampling period, the interval between updates, participates in the integral and derivative terms. If calls become less frequent, the previous period no longer describes the experiment. Controller state holds accumulated and previous values; reset clears that memory and changes later responses. Different PID controllers need separate states.

In the second observation, measurement is 24, error is one and command two fits within the range. This short example checks the reduction of action near the target; a complete PID response also depends on memory, noise and delays.

<a id="reading-quote-3"></a>

> A separate instance structure must be defined for each PID Controller.

[A separate instance structure must be defined for…](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html#:~:text=A%20separate%20instance%20structure%20must%20be%20defined%20for%20each%20PID%20Controller.).


<a id="reading-example-feedback-control-lmx-3"></a>

### Output decreases near the target

The target remains 25; the new measurement 24 is closer to it.

```lmx
Standard\assert(control.PIDController_Update(@pid 25 24) = 2)
```

Command 2 × (25 − 24) = 2 is within the limit, so clipping leaves it unchanged.

Full example: [more\_science\_bounded\_heater\_control.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_bounded_heater_control.lm3&lang=en#line-18).

<a id="reading-figure-6"></a>

![Output decreases near the target](images/feedback-control-6.en.svg)

Error one gives output two, without clipping.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Observation and control](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-measurements) · [How controllers exchange compact messages over a shared bus](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-connection-feedback-control) · [How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-connection-feedback-control) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-feedback-control) · [How powers, roots and trigonometry connect numerical quantities](../read.html?doc=html/reading/elementary-functions.en.md&lang=en#reading-connection-feedback-control) · [How filtering and resampling reshape signals and control unwanted components](../read.html?doc=html/reading/filters.en.md&lang=en#reading-connection-feedback-control)

**Back to the full reference:** [PIDController\_Init](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.md&lang=en#method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.md&lang=en#method-capi_939f3e869425716a) · [PIDController\_Init](../read.html?doc=html/operators/control.en.md&lang=en#reading-method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=html/operators/control.en.md&lang=en#reading-method-capi_939f3e869425716a)

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. PID controller — [continuous control and automatic adjustment…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

<a id="reading-source-2"></a>

2. PID controller — [the cumulative sum of past errors…](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).

<a id="reading-source-3"></a>

3. CMSIS-DSP: PID state — [A separate instance structure must be defined for…](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html#:~:text=A%20separate%20instance%20structure%20must%20be%20defined%20for%20each%20PID%20Controller.).

<a id="reading-source-4"></a>

4. MathWorks: anti-windup control — [Another common…](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html#:~:text=Another%20common%20anti-windup%20strategy).

<details>
<summary>Related materials (6)</summary>

- [C source: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36)
- [C source: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller)
- [Repository: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Repository: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

</details>


Wikipedia contributors: [PID controller — contributors and revision history](https://en.wikipedia.org/wiki/PID_controller?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Arm / CMSIS-DSP contributors: [CMSIS-DSP: PID state](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html). [Source terms](https://arm-software.github.io/CMSIS-DSP/main/group__PID.html).

The MathWorks, Inc.: [MathWorks: anti-windup control](https://www.mathworks.com/help/simulink/slref/anti-windup-control-using-a-pid-controller.html).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
