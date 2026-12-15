// Copyright 2020,2021 Sony Corporation.
// Copyright 2021 Sony Group Corporation.
//
// Licensed under the Apache License, Version 2.0 (the "License");
// you may not use this file except in compliance with the License.
// You may obtain a copy of the License at
//
//     http://www.apache.org/licenses/LICENSE-2.0
//
// Unless required by applicable law or agreed to in writing, software
// distributed under the License is distributed on an "AS IS" BASIS,
// WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
// See the License for the specific language governing permissions and
// limitations under the License.

#include "affine_internal.h"
#include <nnablart/functions.h>
#include <stdint.h>
#include <string.h>

/* LMX compatibility: keep model constants immutable across forwards.  Products
 * use int64_t: an int-sized fan-in of signed 16-bit products fits in int64_t.
 * Conversion retains C99 truncation toward zero and saturation. */
static int8_t lmx_affine_saturate8(int64_t value) {
  if (value > INT8_MAX) return INT8_MAX;
  if (value < INT8_MIN) return INT8_MIN;
  return (int8_t)value;
}

static int8_t lmx_affine_rescale8(int64_t value, int from_bits, int to_bits) {
  const int shift = from_bits - to_bits;
  if (shift >= 0) {
    value /= INT64_C(1) << shift;
  } else {
    const int64_t factor = INT64_C(1) << -shift;
    /* Check the final 8-bit range before multiplication, including when the
     * dot product itself is much wider than the destination. */
    if (value > INT8_MAX / factor) return INT8_MAX;
    if (value < INT8_MIN / factor) return INT8_MIN;
    value *= factor;
  }
  return lmx_affine_saturate8(value);
}

rt_function_error_t exec_affine_fixed8(rt_function_t *f) {
  affine_private_t *p =
      (affine_private_t *)((affine_local_context_t *)f->local_context)->data;
  const int8_t *input = (const int8_t *)p->input->data;
  const int8_t *weight = (const int8_t *)p->weight->data;
  const int8_t *bias = p->bias ? (const int8_t *)p->bias->data : NULL;
  const int8_t *alpha = p->alpha ? (const int8_t *)p->alpha->data : NULL;
  int8_t *output = (int8_t *)p->output->data;
  const int product_bits = (int)p->input->fp_pos + (int)p->weight->fp_pos;
  const int output_bits = (int)p->output->fp_pos;
  int i, j, k;

  memset(output, 0, sizeof(*output) * p->output_size);
  for (k = 0; k < p->base_loop_size; ++k) {
    const int input_offset = k * p->input_loop_size;
    const int output_offset = k * p->output_loop_size;
    for (j = 0; j < p->output_loop_size; ++j) {
      const int weight_offset = j * p->input_loop_size;
      int64_t sum = 0;
      int8_t value;
      for (i = 0; i < p->input_loop_size; ++i)
        sum += (int64_t)input[input_offset + i] * weight[weight_offset + i];
      value = lmx_affine_rescale8(sum, product_bits, output_bits);
      if (alpha)
        value = lmx_affine_rescale8((int64_t)value * alpha[j],
                                     (int)p->alpha->fp_pos, 0);
      if (bias) {
        const int shift = (int)p->bias->fp_pos - output_bits;
        int64_t b = bias[j];
        /* Bias is at most 8 bits, so either rescale direction (0..15 bits)
         * fits in int64_t. Do not narrow it before adding the signed output. */
        if (shift >= 0) b /= INT64_C(1) << shift;
        else b *= INT64_C(1) << -shift;
        value = lmx_affine_saturate8((int64_t)value + b);
      }
      output[output_offset + j] = value;
    }
  }
  return RT_FUNCTION_ERROR_NOERROR;
}
