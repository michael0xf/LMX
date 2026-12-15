// Copyright 2018,2019,2020,2021 Sony Corporation.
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

#include "convolution_internal.h"

#include "../../../utilities/list.h"
#include "../../../utilities/shape.h"

#include <assert.h>
#include <math.h>
#include <nnablart/config.h>
#include <nnablart/functions.h>

#ifdef CONFIG_CONVOLUTION

#define X (0)      // x input
#define WEIGHT (1) // weight
#define BIAS (2)   // bias
#define Y0 (0)     // y0 output
#define ALPHA (-1) // ALPHA

// Convolution
rt_function_error_t allocate_convolution_local_context(rt_function_t *f) {
  int i, all_float = 1;
  rt_function_error_t result;
  convolution_local_context_t *c;
  if (!f || !f->local_context) return RT_FUNCTION_ERROR_INVALID_SHAPE;
  c = f->local_context;
  if (c->channel_last) return RT_FUNCTION_ERROR_UNIMPLEMENTED;
  result = allocate_convolution_local_context_common(f, X, WEIGHT, BIAS, ALPHA, Y0);
  if (result != RT_FUNCTION_ERROR_NOERROR) return result;
  for (i=0; i<f->num_of_inputs; ++i)
    if (f->inputs[i]->type != NN_DATA_TYPE_FLOAT) all_float = 0;
  for (i=0; i<f->num_of_outputs; ++i)
    if (f->outputs[i]->type != NN_DATA_TYPE_FLOAT) all_float = 0;
  f->exec_func = all_float ? exec_convolution : exec_convolution_generic;
  return RT_FUNCTION_ERROR_NOERROR;
}

rt_function_error_t free_convolution_local_context(rt_function_t *f) {
  return free_convolution_local_context_common(f);
}

#endif /* CONFIG_CONVOLUTION */
