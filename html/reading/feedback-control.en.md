<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Observation and control](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-measurements) · [How controllers exchange compact messages over a shared bus](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-connection-feedback-control) · [How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-connection-feedback-control) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-feedback-control)

**Back to the full reference:** [PIDController\_Init](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.md&lang=en#method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.md&lang=en#method-capi_939f3e869425716a) · [PIDController\_Init](../read.html?doc=html/operators/control.en.md&lang=en#reading-method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=html/operators/control.en.md&lang=en#reading-method-capi_939f3e869425716a)

<a id="reading-content"></a>

# How feedback guides a system towards a target

Feedback measures the result of an action and compares it with a target. A PID controller uses that error to continually adjust the control effort.

## Target and measurement produce an error

The setpoint defines the target; the measurement describes the current value. Their difference is the error. A controller turns it into an action, such as changing heater power. The process responds at its own rate, and a sensor reports the result. Delays in this loop can make overly aggressive reactions unstable.

<a id="reading-connection-sensor-fusion"></a>

[Sensor fusion](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-content) can provide a controller with a state estimate from several imperfect measurements.

![A closed feedback loop](images/feedback-control-1.en.svg)

The measured result returns to the target comparison, closing the feedback loop.

<a id="reading-quote-1"></a>

PID places repeated measurement and adjustment within a feedback loop.

> continuous control and automatic adjustment

[Source: PID controller](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Three terms view error differently

The proportional term responds to present error. The integral term accumulates past error and can remove persistent offsets. The derivative term considers change rate and can damp rapid motion. Gains depend on units and update timing. They must suit the actual process, not merely be copied from a similarly named device.

<a id="reading-connection-differential-equations"></a>

A process model often uses [differential equations](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-content), connecting controller action to state change.

![Three PID contributions](images/feedback-control-2.en.svg)

The terms use present error, accumulated error and change rate in different ways.

<a id="reading-quote-2"></a>

Integral and derivative actions use accumulated error and change rate to complement the present-error response.

> the cumulative sum of past errors

[Source: PID controller](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text).


## Real actuators have limits

A heater cannot deliver negative power or exceed its maximum. Under saturation, the integral may keep accumulating; anti-windup limits the consequences. Derivative action is noise-sensitive and often needs filtering. Evaluate target changes, disturbances and actuator limits to observe overshoot, settling and recovery into the operating range.

<a id="reading-connection-fieldbus"></a>

A [fieldbus](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-content) connects sensors and actuators, making communication timing part of the control loop.

<a id="reading-sources"></a>

## Sources, translations and rights

<a id="reading-source-1"></a>

1. **PID controller** — [cited passage](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text), [contributors and revision history](https://en.wikipedia.org/wiki/PID_controller?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Block quotations reproduce the indicated short excerpt; the surrounding explanation is newly written.

<a id="reading-source-2"></a>

2. **PID controller** — [cited passage](https://en.wikipedia.org/w/index.php?title=PID_controller&oldid=1385048010#mw-content-text), [contributors and revision history](https://en.wikipedia.org/wiki/PID_controller?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Block quotations reproduce the indicated short excerpt; the surrounding explanation is newly written.

The new explanations, translations and SVG illustrations on this page were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page and the listed sources, link the licence, and identify your changes. All diagrams are original; no third-party images were copied.

<details>
<summary>All related material retained from the reference (8)</summary>

External manuals, DevDocs entries, source files and repositories retain their own licences. DevDocs combines documentation from different projects: consult the corresponding upstream terms. Listing a resource here does not relicense its documentation or code.

- [LMX adapter: control.lm2:18](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-18)
- [LMX adapter: control.lm2:32](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcontrol.lm2&lang=en#line-32)
- [C source: PID.h:36 (pid: PIDController\_Init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-36)
- [C source: PID.h:37 (pid: PIDController\_Update)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fpid%2FPID.h&lang=en#line-37)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: PID controller](https://en.wikipedia.org/wiki/PID_controller)
- [Repository: pid: PIDController\_Init](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L36)
- [Repository: pid: PIDController\_Update](https://github.com/pms67/PID/blob/b871f94ebbeba8879304af916bfd63b07630f270/PID.h#L37)

</details>

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Observation and control](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-measurements) · [How controllers exchange compact messages over a shared bus](../read.html?doc=html/reading/fieldbus.en.md&lang=en#reading-connection-feedback-control) · [How noisy measurements combine into a better state estimate](../read.html?doc=html/reading/sensor-fusion.en.md&lang=en#reading-connection-feedback-control) · [How numerical solvers follow a system from its rate of change](../read.html?doc=html/reading/differential-equations.en.md&lang=en#reading-connection-feedback-control)

**Back to the full reference:** [PIDController\_Init](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.md&lang=en#method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=docs/core_catalog/bindings/help/control_extra_pid.md&lang=en#method-capi_939f3e869425716a) · [PIDController\_Init](../read.html?doc=html/operators/control.en.md&lang=en#reading-method-capi_3b81ddd5a532c191) · [PIDController\_Update](../read.html?doc=html/operators/control.en.md&lang=en#reading-method-capi_939f3e869425716a)
