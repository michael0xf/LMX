# liquid-dsp — liquid.h: symsync_crcf_is_locked … windowf_write

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)

Group: `audio\dsp`.

<a id="library-acoustic-liquid-dsp"></a>
## liquid-dsp

Streaming filters, modulation, resampling and signal-processing primitives. Stateful DSP objects have matching create/destroy operations and retain sample history between calls.

[Library help](../../docs/core_catalog/bindings/acoustic_liquid_dsp.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/acoustic_liquid_dsp.lm3) · [Operation catalog](../../docs/core_catalog/catalog/acoustic_liquid_dsp.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`audio\dsp\symsync_crcf_is_locked`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked. `int symsync_crcf_is_locked ( symsync_crcf _q )` |
| [`audio\dsp\symsync_crcf_lock`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | Lock the symbol synchronizer's loop control `int symsync_crcf_lock ( symsync_crcf _q )` |
| [`audio\dsp\symsync_crcf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | Print symsync object's parameters to stdout `int symsync_crcf_print ( symsync_crcf _q )` |
| [`audio\dsp\symsync_crcf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | Reset symsync internal state `int symsync_crcf_reset ( symsync_crcf _q )` |
| [`audio\dsp\symsync_crcf_set_del`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | Set synchronizer internal delta step size `int symsync_crcf_set_del ( symsync_crcf _q , float _del )` |
| [`audio\dsp\symsync_crcf_set_lf_bw`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | `int symsync_crcf_set_lf_bw ( symsync_crcf _q , float _bt )` |
| [`audio\dsp\symsync_crcf_set_output_rate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | Set synchronizer output rate (samples/symbol) `int symsync_crcf_set_output_rate ( symsync_crcf _q , unsigned int _k_out )` |
| [`audio\dsp\symsync_crcf_set_rate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | Set synchronizer internal resampling rate `int symsync_crcf_set_rate ( symsync_crcf _q , float _rate )` |
| [`audio\dsp\symsync_crcf_unlock`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5553) | Unlock the symbol synchronizer's loop control `int symsync_crcf_unlock ( symsync_crcf _q )` |
| [`audio\dsp\symsync_rrrf_copy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Copy object including all internal objects and state `symsync_rrrf symsync_rrrf_copy ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Create synchronizer object from external coefficients `symsync_rrrf symsync_rrrf_create ( unsigned int _k , unsigned int _M , float * _h , unsigned int _h_len )` |
| [`audio\dsp\symsync_rrrf_create_kaiser`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Create symsync using Kaiser filter interpolator. `symsync_rrrf symsync_rrrf_create_kaiser ( unsigned int _k , unsigned int _m , float _beta , unsigned int _M )` |
| [`audio\dsp\symsync_rrrf_create_rnyquist`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Create square-root Nyquist symbol synchronizer from prototype `symsync_rrrf symsync_rrrf_create_rnyquist ( int _type , unsigned int _k , unsigned int _m , float _beta , unsigned int _M )` |
| [`audio\dsp\symsync_rrrf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Destroy symsync object, freeing all internal memory `int symsync_rrrf_destroy ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_execute`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Execute synchronizer on input data array `int symsync_rrrf_execute ( symsync_rrrf _q , float * _x , unsigned int _nx , float * _y , unsigned int * _ny )` |
| [`audio\dsp\symsync_rrrf_get_del`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Get synchronizer internal delta step size `float symsync_rrrf_get_del ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_get_rate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Get synchronizer internal resampling rate `float symsync_rrrf_get_rate ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_get_tau`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | `float symsync_rrrf_get_tau ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_is_locked`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Check the lock state of the symbol synchronizer's loop control, returning 1 if the object is locked, 0 if unlocked. `int symsync_rrrf_is_locked ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_lock`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Lock the symbol synchronizer's loop control `int symsync_rrrf_lock ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Print symsync object's parameters to stdout `int symsync_rrrf_print ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Reset symsync internal state `int symsync_rrrf_reset ( symsync_rrrf _q )` |
| [`audio\dsp\symsync_rrrf_set_del`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Set synchronizer internal delta step size `int symsync_rrrf_set_del ( symsync_rrrf _q , float _del )` |
| [`audio\dsp\symsync_rrrf_set_lf_bw`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | `int symsync_rrrf_set_lf_bw ( symsync_rrrf _q , float _bt )` |
| [`audio\dsp\symsync_rrrf_set_output_rate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Set synchronizer output rate (samples/symbol) `int symsync_rrrf_set_output_rate ( symsync_rrrf _q , unsigned int _k_out )` |
| [`audio\dsp\symsync_rrrf_set_rate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Set synchronizer internal resampling rate `int symsync_rrrf_set_rate ( symsync_rrrf _q , float _rate )` |
| [`audio\dsp\symsync_rrrf_unlock`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L5548) | Unlock the symbol synchronizer's loop control `int symsync_rrrf_unlock ( symsync_rrrf _q )` |
| [`audio\dsp\symtrack_cccf_adjust_frequency`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Adjust internal NCO by requested frequency `int symtrack_cccf_adjust_frequency ( symtrack_cccf _q , float _dphi )` |
| [`audio\dsp\symtrack_cccf_adjust_phase`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Adjust internal NCO by requested phase `int symtrack_cccf_adjust_phase ( symtrack_cccf _q , float _phi )` |
| [`audio\dsp\symtrack_cccf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Create symtrack object, specifying parameters for operation `symtrack_cccf symtrack_cccf_create ( int _ftype , unsigned int _k , unsigned int _m , float _beta , int _ms )` |
| [`audio\dsp\symtrack_cccf_create_default`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Create symtrack object using default parameters. `symtrack_cccf symtrack_cccf_create_default ( )` |
| [`audio\dsp\symtrack_cccf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Destroy symtrack object, freeing all internal memory `int symtrack_cccf_destroy ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_execute`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Execute synchronizer on single input sample `int symtrack_cccf_execute ( symtrack_cccf _q , liquid_float_complex _x , liquid_float_complex * _y , unsigned int * _ny )` |
| [`audio\dsp\symtrack_cccf_execute_block`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | execute synchronizer on input data array `int symtrack_cccf_execute_block ( symtrack_cccf _q , liquid_float_complex * _x , unsigned int _nx , liquid_float_complex * _y , unsigned int * _ny )` |
| [`audio\dsp\symtrack_cccf_get_bandwidth`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Get symtrack internal bandwidth `float symtrack_cccf_get_bandwidth ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_get_beta`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Get symtrack filter excess bandwidth factor `float symtrack_cccf_get_beta ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_get_ftype`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Get symtrack filter type `int symtrack_cccf_get_ftype ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_get_k`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Get symtrack samples per symbol `unsigned int symtrack_cccf_get_k ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_get_m`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Get symtrack filter semi-length \[symbols\] `unsigned int symtrack_cccf_get_m ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_get_modscheme`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Get symtrack modulation scheme `int symtrack_cccf_get_modscheme ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Print symtrack object's parameters `int symtrack_cccf_print ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Reset symtrack internal state `int symtrack_cccf_reset ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_set_bandwidth`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Set symtrack internal bandwidth `int symtrack_cccf_set_bandwidth ( symtrack_cccf _q , float _bw )` |
| [`audio\dsp\symtrack_cccf_set_eq_cm`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Set symtrack equalization strategy to constant modulus (default) `int symtrack_cccf_set_eq_cm ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_set_eq_dd`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Set symtrack equalization strategy to decision directed `int symtrack_cccf_set_eq_dd ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_set_eq_off`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | `int symtrack_cccf_set_eq_off ( symtrack_cccf _q )` |
| [`audio\dsp\symtrack_cccf_set_modscheme`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7792) | Set symtrack modulation scheme `int symtrack_cccf_set_modscheme ( symtrack_cccf _q , int _ms )` |
| [`audio\dsp\symtrack_rrrf_adjust_frequency`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Adjust internal NCO by requested frequency `int symtrack_rrrf_adjust_frequency ( symtrack_rrrf _q , float _dphi )` |
| [`audio\dsp\symtrack_rrrf_adjust_phase`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Adjust internal NCO by requested phase `int symtrack_rrrf_adjust_phase ( symtrack_rrrf _q , float _phi )` |
| [`audio\dsp\symtrack_rrrf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Create symtrack object, specifying parameters for operation `symtrack_rrrf symtrack_rrrf_create ( int _ftype , unsigned int _k , unsigned int _m , float _beta , int _ms )` |
| [`audio\dsp\symtrack_rrrf_create_default`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Create symtrack object using default parameters. `symtrack_rrrf symtrack_rrrf_create_default ( )` |
| [`audio\dsp\symtrack_rrrf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Destroy symtrack object, freeing all internal memory `int symtrack_rrrf_destroy ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_execute`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Execute synchronizer on single input sample `int symtrack_rrrf_execute ( symtrack_rrrf _q , float _x , float * _y , unsigned int * _ny )` |
| [`audio\dsp\symtrack_rrrf_execute_block`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | execute synchronizer on input data array `int symtrack_rrrf_execute_block ( symtrack_rrrf _q , float * _x , unsigned int _nx , float * _y , unsigned int * _ny )` |
| [`audio\dsp\symtrack_rrrf_get_bandwidth`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Get symtrack internal bandwidth `float symtrack_rrrf_get_bandwidth ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_get_beta`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Get symtrack filter excess bandwidth factor `float symtrack_rrrf_get_beta ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_get_ftype`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Get symtrack filter type `int symtrack_rrrf_get_ftype ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_get_k`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Get symtrack samples per symbol `unsigned int symtrack_rrrf_get_k ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_get_m`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Get symtrack filter semi-length \[symbols\] `unsigned int symtrack_rrrf_get_m ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_get_modscheme`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Get symtrack modulation scheme `int symtrack_rrrf_get_modscheme ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Print symtrack object's parameters `int symtrack_rrrf_print ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Reset symtrack internal state `int symtrack_rrrf_reset ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_set_bandwidth`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Set symtrack internal bandwidth `int symtrack_rrrf_set_bandwidth ( symtrack_rrrf _q , float _bw )` |
| [`audio\dsp\symtrack_rrrf_set_eq_cm`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Set symtrack equalization strategy to constant modulus (default) `int symtrack_rrrf_set_eq_cm ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_set_eq_dd`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Set symtrack equalization strategy to decision directed `int symtrack_rrrf_set_eq_dd ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_set_eq_off`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | `int symtrack_rrrf_set_eq_off ( symtrack_rrrf _q )` |
| [`audio\dsp\symtrack_rrrf_set_modscheme`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7786) | Set symtrack modulation scheme `int symtrack_rrrf_set_modscheme ( symtrack_rrrf _q , int _ms )` |
| [`audio\dsp\synth_crcf_adjust_frequency`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_adjust_frequency ( synth_crcf _q , float _df )` |
| [`audio\dsp\synth_crcf_adjust_phase`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_adjust_phase ( synth_crcf _q , float _dphi )` |
| [`audio\dsp\synth_crcf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `synth_crcf synth_crcf_create ( const liquid_float_complex * _table , unsigned int _length )` |
| [`audio\dsp\synth_crcf_despread`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_despread ( synth_crcf _q , liquid_float_complex * _x , liquid_float_complex * _y )` |
| [`audio\dsp\synth_crcf_despread_triple`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_despread_triple ( synth_crcf _q , liquid_float_complex * _x , liquid_float_complex * _early , liquid_float_complex * _punctual , liquid_float_complex * _late )` |
| [`audio\dsp\synth_crcf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_destroy ( synth_crcf _q )` |
| [`audio\dsp\synth_crcf_get_current`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `liquid_float_complex synth_crcf_get_current ( synth_crcf _q )` |
| [`audio\dsp\synth_crcf_get_frequency`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | get/set/adjust internal frequency/phase `float synth_crcf_get_frequency ( synth_crcf _q )` |
| [`audio\dsp\synth_crcf_get_half_next`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `liquid_float_complex synth_crcf_get_half_next ( synth_crcf _q )` |
| [`audio\dsp\synth_crcf_get_half_previous`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `liquid_float_complex synth_crcf_get_half_previous ( synth_crcf _q )` |
| [`audio\dsp\synth_crcf_get_length`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `unsigned int synth_crcf_get_length ( synth_crcf _q )` |
| [`audio\dsp\synth_crcf_get_phase`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `float synth_crcf_get_phase ( synth_crcf _q )` |
| [`audio\dsp\synth_crcf_mix_block_down`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | Rotate input vector down by SYNTH angle (stepping) `void synth_crcf_mix_block_down ( synth_crcf _q , liquid_float_complex * _x , liquid_float_complex * _y , unsigned int _n )` |
| [`audio\dsp\synth_crcf_mix_block_up`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | Rotate input vector up by SYNTH angle (stepping) `void synth_crcf_mix_block_up ( synth_crcf _q , liquid_float_complex * _x , liquid_float_complex * _y , unsigned int _n )` |
| [`audio\dsp\synth_crcf_mix_down`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | Rotate input sample down by SYNTH angle (no stepping) `void synth_crcf_mix_down ( synth_crcf _q , liquid_float_complex _x , liquid_float_complex * _y )` |
| [`audio\dsp\synth_crcf_mix_up`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | Rotate input sample up by SYNTH angle (no stepping) `void synth_crcf_mix_up ( synth_crcf _q , liquid_float_complex _x , liquid_float_complex * _y )` |
| [`audio\dsp\synth_crcf_pll_set_bandwidth`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_pll_set_bandwidth ( synth_crcf _q , float _bandwidth )` |
| [`audio\dsp\synth_crcf_pll_step`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_pll_step ( synth_crcf _q , float _dphi )` |
| [`audio\dsp\synth_crcf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_reset ( synth_crcf _q )` |
| [`audio\dsp\synth_crcf_set_frequency`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_set_frequency ( synth_crcf _q , float _f )` |
| [`audio\dsp\synth_crcf_set_phase`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_set_phase ( synth_crcf _q , float _phi )` |
| [`audio\dsp\synth_crcf_spread`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_spread ( synth_crcf _q , liquid_float_complex _x , liquid_float_complex * _y )` |
| [`audio\dsp\synth_crcf_step`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10099) | `void synth_crcf_step ( synth_crcf _q )` |
| [`audio\dsp\triangular`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L7982) | `float triangular ( unsigned int _i , unsigned int _wlen , unsigned int _n )` |
| [`audio\dsp\tvmpch_cccf_copy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | Copy object including all internal objects and state `tvmpch_cccf tvmpch_cccf_copy ( tvmpch_cccf _q )` |
| [`audio\dsp\tvmpch_cccf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | Create time-varying multi-path channel emulator object, specifying the number of coefficients, the standard deviation of coefficients, and the coherence time. `tvmpch_cccf tvmpch_cccf_create ( unsigned int _n , float _std , float _tau )` |
| [`audio\dsp\tvmpch_cccf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | Destroy channel object, freeing all internal memory `int tvmpch_cccf_destroy ( tvmpch_cccf _q )` |
| [`audio\dsp\tvmpch_cccf_execute`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | `int tvmpch_cccf_execute ( tvmpch_cccf _q , liquid_float_complex * _y )` |
| [`audio\dsp\tvmpch_cccf_execute_block`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | Apply channel impairments on a block of samples `int tvmpch_cccf_execute_block ( tvmpch_cccf _q , liquid_float_complex * _x , unsigned int _n , liquid_float_complex * _y )` |
| [`audio\dsp\tvmpch_cccf_execute_one`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | Execute filter on one sample, equivalent to push() and execute() `int tvmpch_cccf_execute_one ( tvmpch_cccf _q , liquid_float_complex _x , liquid_float_complex * _y )` |
| [`audio\dsp\tvmpch_cccf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | Print channel object internals to standard output `int tvmpch_cccf_print ( tvmpch_cccf _q )` |
| [`audio\dsp\tvmpch_cccf_push`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | Push sample into emulator `int tvmpch_cccf_push ( tvmpch_cccf _q , liquid_float_complex _x )` |
| [`audio\dsp\tvmpch_cccf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1294) | Reset channel object's state, clearing internal buffers `int tvmpch_cccf_reset ( tvmpch_cccf _q )` |
| [`audio\dsp\unscramble_data`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10566) | `void unscramble_data ( unsigned char * _x , unsigned int _len )` |
| [`audio\dsp\unscramble_data_soft`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L10567) | `void unscramble_data_soft ( unsigned char * _x , unsigned int _len )` |
| [`audio\dsp\wdelaycf_copy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1134) | Copy object including all internal objects and state `wdelaycf wdelaycf_copy ( wdelaycf _q )` |
| [`audio\dsp\wdelaycf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1134) | Create delay buffer object with a particular number of samples of delay `wdelaycf wdelaycf_create ( unsigned int _delay )` |
| [`audio\dsp\wdelaycf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1134) | Destroy delay buffer object, freeing internal memory `int wdelaycf_destroy ( wdelaycf _q )` |
| [`audio\dsp\wdelaycf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1134) | Print delay buffer object's state to stdout `int wdelaycf_print ( wdelaycf _q )` |
| [`audio\dsp\wdelaycf_push`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1134) | Push new sample into delay buffer object `int wdelaycf_push ( wdelaycf _q , liquid_float_complex _v )` |
| [`audio\dsp\wdelaycf_read`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1134) | Read delayed sample at the head of the buffer and store it to the output pointer `int wdelaycf_read ( wdelaycf _q , liquid_float_complex * _v )` |
| [`audio\dsp\wdelaycf_recreate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1134) | Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object `wdelaycf wdelaycf_recreate ( wdelaycf _q , unsigned int _delay )` |
| [`audio\dsp\wdelaycf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1134) | Reset object's internal state `int wdelaycf_reset ( wdelaycf _q )` |
| [`audio\dsp\wdelayf_copy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1133) | Copy object including all internal objects and state `wdelayf wdelayf_copy ( wdelayf _q )` |
| [`audio\dsp\wdelayf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1133) | Create delay buffer object with a particular number of samples of delay `wdelayf wdelayf_create ( unsigned int _delay )` |
| [`audio\dsp\wdelayf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1133) | Destroy delay buffer object, freeing internal memory `int wdelayf_destroy ( wdelayf _q )` |
| [`audio\dsp\wdelayf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1133) | Print delay buffer object's state to stdout `int wdelayf_print ( wdelayf _q )` |
| [`audio\dsp\wdelayf_push`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1133) | Push new sample into delay buffer object `int wdelayf_push ( wdelayf _q , float _v )` |
| [`audio\dsp\wdelayf_read`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1133) | Read delayed sample at the head of the buffer and store it to the output pointer `int wdelayf_read ( wdelayf _q , float * _v )` |
| [`audio\dsp\wdelayf_recreate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1133) | Re-create delay buffer object, adjusting the delay size, preserving the internal state of the object `wdelayf wdelayf_recreate ( wdelayf _q , unsigned int _delay )` |
| [`audio\dsp\wdelayf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1133) | Reset object's internal state `int wdelayf_reset ( wdelayf _q )` |
| [`audio\dsp\windowcf_copy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Copy object including all internal objects and state `windowcf windowcf_copy ( windowcf _q )` |
| [`audio\dsp\windowcf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Create window buffer object of a fixed length. `windowcf windowcf_create ( unsigned int _n )` |
| [`audio\dsp\windowcf_debug_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Print window object to stdout (with extra information) `int windowcf_debug_print ( windowcf _q )` |
| [`audio\dsp\windowcf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Destroy window object, freeing all internally memory `int windowcf_destroy ( windowcf _q )` |
| [`audio\dsp\windowcf_index`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Index single element in buffer at a particular index This retrieves the \\(i^{th}\\) sample in the window, storing the output value in \_v. `int windowcf_index ( windowcf _q , unsigned int _i , liquid_float_complex * _v )` |
| [`audio\dsp\windowcf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Print window object to stdout `int windowcf_print ( windowcf _q )` |
| [`audio\dsp\windowcf_push`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end. `int windowcf_push ( windowcf _q , liquid_float_complex _v )` |
| [`audio\dsp\windowcf_read`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Read the contents of the window by returning a pointer to the aligned internal memory array. `int windowcf_read ( windowcf _q , liquid_float_complex * * _v )` |
| [`audio\dsp\windowcf_recreate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Recreate window buffer object with new length. `windowcf windowcf_recreate ( windowcf _q , unsigned int _n )` |
| [`audio\dsp\windowcf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Reset window object (initialize to zeros) `int windowcf_reset ( windowcf _q )` |
| [`audio\dsp\windowcf_write`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1077) | Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster. `int windowcf_write ( windowcf _q , liquid_float_complex * _v , unsigned int _n )` |
| [`audio\dsp\windowf_copy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Copy object including all internal objects and state `windowf windowf_copy ( windowf _q )` |
| [`audio\dsp\windowf_create`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Create window buffer object of a fixed length. `windowf windowf_create ( unsigned int _n )` |
| [`audio\dsp\windowf_debug_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Print window object to stdout (with extra information) `int windowf_debug_print ( windowf _q )` |
| [`audio\dsp\windowf_destroy`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Destroy window object, freeing all internally memory `int windowf_destroy ( windowf _q )` |
| [`audio\dsp\windowf_index`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Index single element in buffer at a particular index This retrieves the \\(i^{th}\\) sample in the window, storing the output value in \_v. `int windowf_index ( windowf _q , unsigned int _i , float * _v )` |
| [`audio\dsp\windowf_print`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Print window object to stdout `int windowf_print ( windowf _q )` |
| [`audio\dsp\windowf_push`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Shifts a single sample into the right side of the window, pushing the oldest (left-most) sample out of the end. `int windowf_push ( windowf _q , float _v )` |
| [`audio\dsp\windowf_read`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Read the contents of the window by returning a pointer to the aligned internal memory array. `int windowf_read ( windowf _q , float * * _v )` |
| [`audio\dsp\windowf_recreate`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Recreate window buffer object with new length. `windowf windowf_recreate ( windowf _q , unsigned int _n )` |
| [`audio\dsp\windowf_reset`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Reset window object (initialize to zeros) `int windowf_reset ( windowf _q )` |
| [`audio\dsp\windowf_write`](../../third_party/lmx_c99_compact/vendor/liquid_dsp/include/liquid.h#L1076) | Write array of elements onto window buffer Effectively, this is equivalent to pushing each sample one at a time, but executes much faster. `int windowf_write ( windowf _q , float * _v , unsigned int _n )` |

[All operator groups](../operators.en.md) · [Signal processing](audio-dsp.en.md)
