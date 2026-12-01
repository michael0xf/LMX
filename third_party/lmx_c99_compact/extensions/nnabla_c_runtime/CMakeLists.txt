cmake_minimum_required(VERSION 3.19)
if(CMAKE_SOURCE_DIR STREQUAL CMAKE_CURRENT_SOURCE_DIR)
  project(LMX_NNabla_C_Runtime VERSION 1.38.0 LANGUAGES C)
  set(LMX_VENDOR_DIR "${CMAKE_CURRENT_SOURCE_DIR}/../../vendor")
  option(LMX_STRICT_C99 "Compile with ISO C99 constraints" ON)
endif()
if(NOT COMMAND lmx_c99_target)
  function(lmx_c99_target target)
    set_target_properties(${target} PROPERTIES C_STANDARD 99 C_STANDARD_REQUIRED YES C_EXTENSIONS NO)
    if(LMX_STRICT_C99 AND CMAKE_C_COMPILER_ID MATCHES "GNU|Clang")
      target_compile_options(${target} PRIVATE -pedantic-errors)
    endif()
  endfunction()
endif()
option(LMX_NNABLA_C_RUNTIME_BUILD_TESTS "Build NNabla inference and contract checks" OFF)
option(LMX_NNABLA_C_RUNTIME_SANITIZERS "Use ASan and UBSan for NNabla checks" OFF)
set(_nnr_vendor "${LMX_VENDOR_DIR}/nnabla_c_runtime")
set(_nnr_view "${CMAKE_CURRENT_BINARY_DIR}/c99_view")
include(cmake/NNablaView.cmake)
add_library(lmx_nnabla_c_runtime STATIC
  "${_nnr_view}/src/functions/implements/activation/celu.c"
  "${_nnr_view}/src/functions/implements/activation/crelu.c"
  "${_nnr_view}/src/functions/implements/activation/elu.c"
  "${_nnr_view}/src/functions/implements/activation/leakyrelu.c"
  "${_nnr_view}/src/functions/implements/activation/prelu.c"
  "${_nnr_view}/src/functions/implements/activation/relu.c"
  "${_nnr_view}/src/functions/implements/activation/selu.c"
  "${_nnr_view}/src/functions/implements/activation/sigmoid.c"
  "${_nnr_view}/src/functions/implements/activation/softmax.c"
  "${_nnr_view}/src/functions/implements/activation/swish.c"
  "${_nnr_view}/src/functions/implements/activation/tanh.c"
  "${_nnr_view}/src/functions/implements/arithmetic/add2.c"
  "${_nnr_view}/src/functions/implements/arithmetic/add_scalar.c"
  "${_nnr_view}/src/functions/implements/arithmetic/arithmetic.c"
  "${_nnr_view}/src/functions/implements/arithmetic/arithmetic_fixed.c"
  "${_nnr_view}/src/functions/implements/arithmetic/arithmetic_generic.c"
  "${_nnr_view}/src/functions/implements/arithmetic/div2.c"
  "${_nnr_view}/src/functions/implements/arithmetic/mul2.c"
  "${_nnr_view}/src/functions/implements/arithmetic/mul_scalar.c"
  "${_nnr_view}/src/functions/implements/arithmetic/pow2.c"
  "${_nnr_view}/src/functions/implements/arithmetic/pow_scalar.c"
  "${_nnr_view}/src/functions/implements/arithmetic/r_div_scalar.c"
  "${_nnr_view}/src/functions/implements/arithmetic/r_pow_scalar.c"
  "${_nnr_view}/src/functions/implements/arithmetic/r_sub_scalar.c"
  "${_nnr_view}/src/functions/implements/arithmetic/sub2.c"
  "${_nnr_view}/src/functions/implements/array/concatenate.c"
  "${_nnr_view}/src/functions/implements/array/flip.c"
  "${_nnr_view}/src/functions/implements/array/matrix_diag.c"
  "${_nnr_view}/src/functions/implements/array/matrix_diag_part.c"
  "${_nnr_view}/src/functions/implements/array/pad.c"
  "${_nnr_view}/src/functions/implements/array/reshape.c"
  "${_nnr_view}/src/functions/implements/array/shift.c"
  "${_nnr_view}/src/functions/implements/array/slice.c"
  "${_nnr_view}/src/functions/implements/array/split.c"
  "${_nnr_view}/src/functions/implements/array/stack.c"
  "${_nnr_view}/src/functions/implements/array/transpose.c"
  "${_nnr_view}/src/functions/implements/logical/maximum2.c"
  "${_nnr_view}/src/functions/implements/logical/maximum_scalar.c"
  "${_nnr_view}/src/functions/implements/logical/minimum2.c"
  "${_nnr_view}/src/functions/implements/logical/minimum_scalar.c"
  "${_nnr_view}/src/functions/implements/logical/sign.c"
  "${_nnr_view}/src/functions/implements/math/abs.c"
  "${_nnr_view}/src/functions/implements/math/batch_matmul.c"
  "${_nnr_view}/src/functions/implements/math/exp.c"
  "${_nnr_view}/src/functions/implements/math/identity.c"
  "${_nnr_view}/src/functions/implements/math/log.c"
  "${_nnr_view}/src/functions/implements/math/round.c"
  "${_nnr_view}/src/functions/implements/neural_network/affine/affine.c"
  "${_nnr_view}/src/functions/implements/neural_network/affine/affine_fixed16.c"
  "${_nnr_view}/src/functions/implements/neural_network/affine/affine_fixed8.c"
  "${_nnr_view}/src/functions/implements/neural_network/affine/affine_generic.c"
  "${_nnr_view}/src/functions/implements/neural_network/average_pooling.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/binary_connect_convolution.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/binary_weight_convolution.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/convolution.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/convolution_common.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/convolution_float.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/convolution_generic.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/convolution_int16.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/convolution_int8.c"
  "${_nnr_view}/src/functions/implements/neural_network/convolution/depthwise_convolution.c"
  "${_nnr_view}/src/functions/implements/neural_network/deconvolution.c"
  "${_nnr_view}/src/functions/implements/neural_network/max_pooling.c"
  "${_nnr_view}/src/functions/implements/neural_network/pooling.c"
  "${_nnr_view}/src/functions/implements/neural_network/sum_pooling.c"
  "${_nnr_view}/src/functions/implements/neural_network/unpooling.c"
  "${_nnr_view}/src/functions/implements/normalization/batch_normalization.c"
  "${_nnr_view}/src/functions/implements/normalization/mean_subtraction.c"
  "${_nnr_view}/src/functions/implements/quantization/binary_connect_affine.c"
  "${_nnr_view}/src/functions/implements/quantization/binary_sigmoid.c"
  "${_nnr_view}/src/functions/implements/quantization/binary_tanh.c"
  "${_nnr_view}/src/functions/implements/quantization/binary_weight_affine.c"
  "${_nnr_view}/src/functions/implements/reduction/sum.c"
  "${_nnr_view}/src/functions/implements/stochasticity/dropout.c"
  "${_nnr_view}/src/functions/implements/unimplemented.c"
  "${_nnr_view}/src/functions/utilities/accessor.c"
  "${_nnr_view}/src/functions/utilities/fixedpoint.c"
  "${_nnr_view}/src/functions/utilities/list.c"
  "${_nnr_view}/src/functions/utilities/shape.c"
  "${_nnr_view}/src/runtime/runtime.c"
  "${_nnr_view}/src/runtime/runtime_internal.c"
  "${_nnr_view}/src/runtime/function_context.c"
  src/nnb_checked.c
)
add_library(LMX::nnabla_c_runtime ALIAS lmx_nnabla_c_runtime)
lmx_c99_target(lmx_nnabla_c_runtime)
target_compile_definitions(lmx_nnabla_c_runtime PRIVATE LMX_NNABLA_INTERNAL_NAMES=1)
target_include_directories(lmx_nnabla_c_runtime PUBLIC "${_nnr_view}/include" "${CMAKE_CURRENT_SOURCE_DIR}/include")
if(NOT MSVC)
  target_link_libraries(lmx_nnabla_c_runtime PUBLIC m)
endif()
set_target_properties(lmx_nnabla_c_runtime PROPERTIES POSITION_INDEPENDENT_CODE ON)
if(LMX_NNABLA_C_RUNTIME_SANITIZERS AND CMAKE_C_COMPILER_ID MATCHES "GNU|Clang")
  target_compile_options(lmx_nnabla_c_runtime PUBLIC -fsanitize=address,undefined -fno-omit-frame-pointer)
  target_link_options(lmx_nnabla_c_runtime PUBLIC -fsanitize=address,undefined)
endif()
if(LMX_NNABLA_C_RUNTIME_BUILD_TESTS)
  enable_testing()
  foreach(_test IN ITEMS inference_nnb bounds_lifetime affine_fixed_repeat kernel_reference convolution_types convolution_allocation)
    add_executable(lmx_nnabla_${_test} "tests/${_test}.c")
    lmx_c99_target(lmx_nnabla_${_test})
    target_link_libraries(lmx_nnabla_${_test} PRIVATE LMX::nnabla_c_runtime)
    add_test(NAME nnabla_c_runtime.${_test} COMMAND lmx_nnabla_${_test})
    set_tests_properties(nnabla_c_runtime.${_test} PROPERTIES TIMEOUT 30)
  endforeach()
  add_test(NAME nnabla_c_runtime.convolution_mixed COMMAND lmx_nnabla_kernel_reference mixed)
  add_executable(lmx_nnabla_example "${CMAKE_CURRENT_SOURCE_DIR}/../../examples/collection/nnabla_c_runtime_inference.c")
  lmx_c99_target(lmx_nnabla_example)
  target_link_libraries(lmx_nnabla_example PRIVATE LMX::nnabla_c_runtime)
  add_test(NAME nnabla_c_runtime.example COMMAND lmx_nnabla_example)
endif()
