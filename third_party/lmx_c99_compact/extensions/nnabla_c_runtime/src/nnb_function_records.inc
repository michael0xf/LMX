/* Generated from the pinned function_context.c cases; API aliases retained. */
  case NN_FUNCTION_AFFINE: {
    const nn_function_affine_t *p = (const nn_function_affine_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_affine_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_CONVOLUTION_0: {
    const nn_function_convolution_t *p = (const nn_function_convolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_CONVOLUTION: {
    const nn_function_convolution_t *p = (const nn_function_convolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, channel_last) + sizeof(p->channel_last))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_convolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_DEPTHWISE_CONVOLUTION: {
    const nn_function_depthwise_convolution_t *p = (const nn_function_depthwise_convolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_depthwise_convolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_depthwise_convolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_depthwise_convolution_t, multiplier) + sizeof(p->multiplier))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_depthwise_convolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_depthwise_convolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_DECONVOLUTION_0: {
    const nn_function_deconvolution_t *p = (const nn_function_deconvolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_DECONVOLUTION_1: {
    const nn_function_deconvolution_t *p = (const nn_function_deconvolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, channel_last) + sizeof(p->channel_last))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_DECONVOLUTION: {
    const nn_function_deconvolution_t *p = (const nn_function_deconvolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, channel_last) + sizeof(p->channel_last))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, output_padding) + sizeof(p->output_padding))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_deconvolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->output_padding, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MAX_POOLING_0: {
    const nn_function_max_pooling_t *p = (const nn_function_max_pooling_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, ignore_border) + sizeof(p->ignore_border))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, kernel) + sizeof(p->kernel))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->kernel, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MAX_POOLING: {
    const nn_function_max_pooling_t *p = (const nn_function_max_pooling_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, channel_last) + sizeof(p->channel_last))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, ignore_border) + sizeof(p->ignore_border))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, kernel) + sizeof(p->kernel))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_max_pooling_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->kernel, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_AVERAGE_POOLING_0: {
    const nn_function_average_pooling_t *p = (const nn_function_average_pooling_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, channel_last) + sizeof(p->channel_last))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, ignore_border) + sizeof(p->ignore_border))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, kernel) + sizeof(p->kernel))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->kernel, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_AVERAGE_POOLING: {
    const nn_function_average_pooling_t *p = (const nn_function_average_pooling_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, channel_last) + sizeof(p->channel_last))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, ignore_border) + sizeof(p->ignore_border))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, including_pad) + sizeof(p->including_pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, kernel) + sizeof(p->kernel))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_average_pooling_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->kernel, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SUM_POOLING_0: {
    const nn_function_sum_pooling_t *p = (const nn_function_sum_pooling_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, ignore_border) + sizeof(p->ignore_border))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, kernel) + sizeof(p->kernel))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->kernel, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SUM_POOLING: {
    const nn_function_sum_pooling_t *p = (const nn_function_sum_pooling_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, channel_last) + sizeof(p->channel_last))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, ignore_border) + sizeof(p->ignore_border))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, kernel) + sizeof(p->kernel))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_sum_pooling_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->kernel, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_UNPOOLING_0: {
    const nn_function_unpooling_t *p = (const nn_function_unpooling_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_unpooling_t, kernel) + sizeof(p->kernel))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->kernel, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_UNPOOLING: {
    const nn_function_unpooling_t *p = (const nn_function_unpooling_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_unpooling_t, channel_last) + sizeof(p->channel_last))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_unpooling_t, kernel) + sizeof(p->kernel))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->kernel, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SIGMOID: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SWISH: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_TANH: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_RELU: {
    const nn_function_relu_t *p = (const nn_function_relu_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_relu_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_LEAKY_RELU_0: {
    const nn_function_leaky_relu_t *p = (const nn_function_leaky_relu_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_leaky_relu_t, alpha) + sizeof(p->alpha))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_LEAKY_RELU: {
    const nn_function_leaky_relu_t *p = (const nn_function_leaky_relu_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_leaky_relu_t, alpha) + sizeof(p->alpha))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_leaky_relu_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SOFTMAX: {
    const nn_function_softmax_t *p = (const nn_function_softmax_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_softmax_t, axis) + sizeof(p->axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_ELU: {
    const nn_function_elu_t *p = (const nn_function_elu_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_elu_t, alpha) + sizeof(p->alpha))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SELU: {
    const nn_function_selu_t *p = (const nn_function_selu_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_selu_t, alpha) + sizeof(p->alpha))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_selu_t, scale) + sizeof(p->scale))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_CRELU: {
    const nn_function_crelu_t *p = (const nn_function_crelu_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_crelu_t, axis) + sizeof(p->axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_CELU: {
    const nn_function_celu_t *p = (const nn_function_celu_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_celu_t, alpha) + sizeof(p->alpha))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_celu_t, axis) + sizeof(p->axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_PRELU: {
    const nn_function_prelu_t *p = (const nn_function_prelu_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_prelu_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BATCH_NORMALIZATION_0: {
    const nn_function_batch_normalization_t *p = (const nn_function_batch_normalization_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, axes) + sizeof(p->axes))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, batch_stat) + sizeof(p->batch_stat))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, decay_rate) + sizeof(p->decay_rate))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, eps) + sizeof(p->eps))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->axes, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BATCH_NORMALIZATION: {
    const nn_function_batch_normalization_t *p = (const nn_function_batch_normalization_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, axes) + sizeof(p->axes))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, batch_stat) + sizeof(p->batch_stat))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, decay_rate) + sizeof(p->decay_rate))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, eps) + sizeof(p->eps))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, no_bias) + sizeof(p->no_bias))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_normalization_t, no_scale) + sizeof(p->no_scale))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->axes, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MEAN_SUBTRACTION: {
    const nn_function_mean_subtraction_t *p = (const nn_function_mean_subtraction_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_mean_subtraction_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_mean_subtraction_t, update_running_mean) + sizeof(p->update_running_mean))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SUM: {
    const nn_function_sum_t *p = (const nn_function_sum_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_sum_t, axes) + sizeof(p->axes))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_sum_t, keep_dims) + sizeof(p->keep_dims))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->axes, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_ADD2: {
    const nn_function_add2_t *p = (const nn_function_add2_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_add2_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SUB2_0: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SUB2: {
    const nn_function_sub2_t *p = (const nn_function_sub2_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_sub2_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MUL2_0: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MUL2: {
    const nn_function_mul2_t *p = (const nn_function_mul2_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_mul2_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_DIV2_0: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_DIV2: {
    const nn_function_div2_t *p = (const nn_function_div2_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_div2_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_POW2_0: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_POW2: {
    const nn_function_pow2_t *p = (const nn_function_pow2_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_pow2_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_ADD_SCALAR_0: {
    const nn_function_add_scalar_t *p = (const nn_function_add_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_add_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_ADD_SCALAR: {
    const nn_function_add_scalar_t *p = (const nn_function_add_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_add_scalar_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_add_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MUL_SCALAR_0: {
    const nn_function_mul_scalar_t *p = (const nn_function_mul_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_mul_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MUL_SCALAR: {
    const nn_function_mul_scalar_t *p = (const nn_function_mul_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_mul_scalar_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_mul_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_POW_SCALAR_0: {
    const nn_function_pow_scalar_t *p = (const nn_function_pow_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_pow_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_POW_SCALAR: {
    const nn_function_pow_scalar_t *p = (const nn_function_pow_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_pow_scalar_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_pow_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_R_SUB_SCALAR: {
    const nn_function_r_sub_scalar_t *p = (const nn_function_r_sub_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_r_sub_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_R_DIV_SCALAR: {
    const nn_function_r_div_scalar_t *p = (const nn_function_r_div_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_r_div_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_R_POW_SCALAR: {
    const nn_function_r_pow_scalar_t *p = (const nn_function_r_pow_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_r_pow_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SIGN: {
    const nn_function_sign_t *p = (const nn_function_sign_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_sign_t, alpha) + sizeof(p->alpha))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MINIMUM2: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MAXIMUM2: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MINIMUM_SCALAR: {
    const nn_function_minimum_scalar_t *p = (const nn_function_minimum_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_minimum_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MAXIMUM_SCALAR: {
    const nn_function_maximum_scalar_t *p = (const nn_function_maximum_scalar_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_maximum_scalar_t, val) + sizeof(p->val))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_ABS: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_EXP: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_LOG: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_IDENTITY: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BATCH_MATMUL: {
    const nn_function_batch_matmul_t *p = (const nn_function_batch_matmul_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_batch_matmul_t, transpose_a) + sizeof(p->transpose_a))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_batch_matmul_t, transpose_b) + sizeof(p->transpose_b))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_ROUND: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_CONCATENATE: {
    const nn_function_concatenate_t *p = (const nn_function_concatenate_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_concatenate_t, axis) + sizeof(p->axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SPLIT: {
    const nn_function_split_t *p = (const nn_function_split_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_split_t, axis) + sizeof(p->axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_STACK: {
    const nn_function_stack_t *p = (const nn_function_stack_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_stack_t, axis) + sizeof(p->axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SLICE: {
    const nn_function_slice_t *p = (const nn_function_slice_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_slice_t, start) + sizeof(p->start))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_slice_t, step) + sizeof(p->step))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_slice_t, stop) + sizeof(p->stop))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->start, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->step, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stop, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_PAD: {
    const nn_function_pad_t *p = (const nn_function_pad_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_pad_t, constant_value) + sizeof(p->constant_value))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_pad_t, mode) + sizeof(p->mode))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_pad_t, pad_width) + sizeof(p->pad_width))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad_width, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_TRANSPOSE: {
    const nn_function_transpose_t *p = (const nn_function_transpose_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_transpose_t, axes) + sizeof(p->axes))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->axes, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_FLIP: {
    const nn_function_flip_t *p = (const nn_function_flip_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_flip_t, axes) + sizeof(p->axes))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->axes, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_SHIFT: {
    const nn_function_shift_t *p = (const nn_function_shift_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_shift_t, border_mode) + sizeof(p->border_mode))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_shift_t, shifts) + sizeof(p->shifts))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->shifts, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_RESHAPE_0: {
    const nn_function_reshape_t *p = (const nn_function_reshape_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_reshape_t, shape) + sizeof(p->shape))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->shape, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_RESHAPE: {
    const nn_function_reshape_t *p = (const nn_function_reshape_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_reshape_t, inplace) + sizeof(p->inplace))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_reshape_t, shape) + sizeof(p->shape))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->shape, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MATRIX_DIAG: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_MATRIX_DIAG_PART: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_DROPOUT_0: {
    const nn_function_dropout_t *p = (const nn_function_dropout_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_dropout_t, p) + sizeof(p->p))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_dropout_t, seed) + sizeof(p->seed))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_DROPOUT: {
    const nn_function_dropout_t *p = (const nn_function_dropout_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_dropout_t, p) + sizeof(p->p))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_dropout_t, seed) + sizeof(p->seed))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_SIGMOID: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_TANH: {
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_CONNECT_AFFINE_0: {
    const nn_function_binary_connect_affine_t *p = (const nn_function_binary_connect_affine_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_affine_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_CONNECT_AFFINE: {
    const nn_function_binary_connect_affine_t *p = (const nn_function_binary_connect_affine_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_affine_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_affine_t, quantize_zero_to) + sizeof(p->quantize_zero_to))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_CONNECT_CONVOLUTION_0: {
    const nn_function_binary_connect_convolution_t *p = (const nn_function_binary_connect_convolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_CONNECT_CONVOLUTION: {
    const nn_function_binary_connect_convolution_t *p = (const nn_function_binary_connect_convolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, quantize_zero_to) + sizeof(p->quantize_zero_to))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_connect_convolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_WEIGHT_AFFINE_0: {
    const nn_function_binary_weight_affine_t *p = (const nn_function_binary_weight_affine_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_affine_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_WEIGHT_AFFINE: {
    const nn_function_binary_weight_affine_t *p = (const nn_function_binary_weight_affine_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_affine_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_affine_t, quantize_zero_to) + sizeof(p->quantize_zero_to))) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_WEIGHT_CONVOLUTION_0: {
    const nn_function_binary_weight_convolution_t *p = (const nn_function_binary_weight_convolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
  case NN_FUNCTION_BINARY_WEIGHT_CONVOLUTION: {
    const nn_function_binary_weight_convolution_t *p = (const nn_function_binary_weight_convolution_t *)f;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, base_axis) + sizeof(p->base_axis))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, dilation) + sizeof(p->dilation))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, group) + sizeof(p->group))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, pad) + sizeof(p->pad))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, quantize_zero_to) + sizeof(p->quantize_zero_to))) return LMX_NNABLA_NNB_INVALID;
    if (!record_fits(v, f, offsetof(nn_function_binary_weight_convolution_t, stride) + sizeof(p->stride))) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->dilation, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->pad, NULL)) return LMX_NNABLA_NNB_INVALID;
    if (!list_data(v, p->stride, NULL)) return LMX_NNABLA_NNB_INVALID;
    return LMX_NNABLA_NNB_OK;
  }
