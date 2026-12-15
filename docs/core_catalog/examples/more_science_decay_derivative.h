#ifndef LMX_WORKED_SCIENCE_DECAY_DERIVATIVE_H
#define LMX_WORKED_SCIENCE_DECAY_DERIVATIVE_H
static int more_science_decay_derivative(double time, double *state,
                                         double *derivative, void *data)
{
    (void)time; (void)data;
    derivative[0] = -state[0];
    return 0;
}
#endif
