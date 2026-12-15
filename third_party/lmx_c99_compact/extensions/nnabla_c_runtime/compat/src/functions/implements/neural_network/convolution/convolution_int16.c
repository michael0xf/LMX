/* LMX overlay for Sony NNabla C Runtime, Apache-2.0.
 * Fixed convolution uses the upstream generic accessor implementation: avoids
 * in-place bias rescaling, absent-bias dereference and integer shift overflow.
 * Native int16 tensors remain supported; this path prioritizes correctness.
 */
#include "convolution_internal.h"
rt_function_error_t exec_convolution_int16(rt_function_t *f) {
  return exec_convolution_generic(f);
}
