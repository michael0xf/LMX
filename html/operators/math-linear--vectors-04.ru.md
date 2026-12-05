# Векторы — 4

Векторы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_linmath.lm3) | [Каталог](../../docs/core_catalog/catalog/base_linmath.lmx) |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_cglm.lmx) |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx) |

<a id="purpose-vectors"></a>
## Векторы

Компоненты векторов, арифметика, нормы, направления и произведения.

- [`math\linear\glms_vec3_add`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2640)
- [`math\linear\glms_vec3_addadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2641)
- [`math\linear\glms_vec3_adds`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2642)
- [`math\linear\glms_vec3_addsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2643)
- [`math\linear\glms_vec3_angle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2644)
- [`math\linear\glms_vec3_broadcast`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2645)
- [`math\linear\glms_vec3_center`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2646)
- [`math\linear\glms_vec3_clamp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2647)
- [`math\linear\glms_vec3_cross`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2648)
- [`math\linear\glms_vec3_crossn`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2649)
- [`math\linear\glms_vec3_distance`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2650)
- [`math\linear\glms_vec3_distance2`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2651)
- [`math\linear\glms_vec3_div`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2652)
- [`math\linear\glms_vec3_divs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2653)
- [`math\linear\glms_vec3_dot`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2654)
- [`math\linear\glms_vec3_eq`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2655)
- [`math\linear\glms_vec3_eq_all`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2656)
- [`math\linear\glms_vec3_eq_eps`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2657)
- [`math\linear\glms_vec3_eqv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2658)
- [`math\linear\glms_vec3_eqv_eps`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2659)
- [`math\linear\glms_vec3_faceforward`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2660)
- [`math\linear\glms_vec3_fill`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2661)
- [`math\linear\glms_vec3_flipsign`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2662)
- [`math\linear\glms_vec3_floor`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2663)
- [`math\linear\glms_vec3_fract`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2664)
- [`math\linear\glms_vec3_hadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2665)
- [`math\linear\glms_vec3_isinf`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2666)
- [`math\linear\glms_vec3_isnan`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2667)
- [`math\linear\glms_vec3_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2668)
- [`math\linear\glms_vec3_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2669)
- [`math\linear\glms_vec3_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2670)
- [`math\linear\glms_vec3_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2671)
- [`math\linear\glms_vec3_max`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2672)
- [`math\linear\glms_vec3_maxadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2673)
- [`math\linear\glms_vec3_maxsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2674)
- [`math\linear\glms_vec3_maxv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2675)
- [`math\linear\glms_vec3_min`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2676)
- [`math\linear\glms_vec3_minadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2677)
- [`math\linear\glms_vec3_minsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2678)
- [`math\linear\glms_vec3_minv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2679)
- [`math\linear\glms_vec3_mix`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2680)
- [`math\linear\glms_vec3_mixc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2681)
- [`math\linear\glms_vec3_mods`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2682)
- [`math\linear\glms_vec3_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2683)
- [`math\linear\glms_vec3_muladd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2684)
- [`math\linear\glms_vec3_muladds`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2685)
- [`math\linear\glms_vec3_mulsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2686)
- [`math\linear\glms_vec3_mulsubs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2687)
- [`math\linear\glms_vec3_negate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2688)
- [`math\linear\glms_vec3_norm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2689)
- [`math\linear\glms_vec3_norm2`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2690)
- [`math\linear\glms_vec3_norm_inf`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2691)
- [`math\linear\glms_vec3_norm_one`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2692)
- [`math\linear\glms_vec3_normalize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2693)
- [`math\linear\glms_vec3_one`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2694)
- [`math\linear\glms_vec3_ortho`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2695)
- [`math\linear\glms_vec3_pack`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2696)
- [`math\linear\glms_vec3_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2697)
- [`math\linear\glms_vec3_proj`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2698)
- [`math\linear\glms_vec3_reflect`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2699)
- [`math\linear\glms_vec3_refract`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2700)
- [`math\linear\glms_vec3_rotate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2701)
- [`math\linear\glms_vec3_rotate_m3`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2702)
- [`math\linear\glms_vec3_rotate_m4`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2703)
- [`math\linear\glms_vec3_scale`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2704)
- [`math\linear\glms_vec3_scale_as`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2705)
- [`math\linear\glms_vec3_sign`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2706)
- [`math\linear\glms_vec3_smoothinterp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2707)
- [`math\linear\glms_vec3_smoothinterpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2708)
- [`math\linear\glms_vec3_smoothstep`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2709)
- [`math\linear\glms_vec3_smoothstep_uni`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2710)
- [`math\linear\glms_vec3_sqrt`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2711)
- [`math\linear\glms_vec3_step`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2712)
- [`math\linear\glms_vec3_stepr`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2714)
- [`math\linear\glms_vec3_steps`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2715)
- [`math\linear\glms_vec3_sub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2716)
- [`math\linear\glms_vec3_subadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2717)
- [`math\linear\glms_vec3_subs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2718)
- [`math\linear\glms_vec3_subsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2719)
- [`math\linear\glms_vec3_swizzle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2720)
- [`math\linear\glms_vec3_unpack`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2721)
- [`math\linear\glms_vec3_zero`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2722)
- [`math\linear\glms_vec4`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2723) — Инициализировать `vec4` из `vec3`.
- [`math\linear\glms_vec4_`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2725)
- [`math\linear\glms_vec4_abs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2726)
- [`math\linear\glms_vec4_add`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2727)
- [`math\linear\glms_vec4_addadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2728)
- [`math\linear\glms_vec4_adds`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2729)
- [`math\linear\glms_vec4_addsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2730)
- [`math\linear\glms_vec4_broadcast`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2731)
- [`math\linear\glms_vec4_clamp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2732)
- [`math\linear\glms_vec4_copy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2733)
- [`math\linear\glms_vec4_copy3`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2734)
- [`math\linear\glms_vec4_cubic`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2735)
- [`math\linear\glms_vec4_distance`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2736)
- [`math\linear\glms_vec4_distance2`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2737)
- [`math\linear\glms_vec4_div`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2738)
- [`math\linear\glms_vec4_divs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2739)
- [`math\linear\glms_vec4_dot`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2740)
- [`math\linear\glms_vec4_eq`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2741)
- [`math\linear\glms_vec4_eq_all`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2742)
- [`math\linear\glms_vec4_eq_eps`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2743)
- [`math\linear\glms_vec4_eqv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2744)
- [`math\linear\glms_vec4_eqv_eps`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2745)
- [`math\linear\glms_vec4_fill`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2746)
- [`math\linear\glms_vec4_floor`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2747)
- [`math\linear\glms_vec4_fract`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2748)
- [`math\linear\glms_vec4_hadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2749)
- [`math\linear\glms_vec4_isinf`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2750)
- [`math\linear\glms_vec4_isnan`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2751)
- [`math\linear\glms_vec4_isvalid`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2752)
- [`math\linear\glms_vec4_lerp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2753)
- [`math\linear\glms_vec4_lerpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2754)
- [`math\linear\glms_vec4_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2755)
- [`math\linear\glms_vec4_max`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2756)
- [`math\linear\glms_vec4_maxadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2757)
- [`math\linear\glms_vec4_maxsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2758)
- [`math\linear\glms_vec4_maxv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2759)
- [`math\linear\glms_vec4_min`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2760)
- [`math\linear\glms_vec4_minadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2761)
- [`math\linear\glms_vec4_minsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2762)
- [`math\linear\glms_vec4_minv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2763)
- [`math\linear\glms_vec4_mix`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2764)
- [`math\linear\glms_vec4_mixc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2765)
- [`math\linear\glms_vec4_mods`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2766)
- [`math\linear\glms_vec4_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2767)
- [`math\linear\glms_vec4_muladd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2768)
- [`math\linear\glms_vec4_muladds`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2769)
- [`math\linear\glms_vec4_mulsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2770)
- [`math\linear\glms_vec4_mulsubs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2771)
- [`math\linear\glms_vec4_negate`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2772)
- [`math\linear\glms_vec4_norm`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2773)
- [`math\linear\glms_vec4_norm2`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2774)
- [`math\linear\glms_vec4_norm_inf`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2775)
- [`math\linear\glms_vec4_norm_one`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2776)
- [`math\linear\glms_vec4_normalize`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2777)
- [`math\linear\glms_vec4_one`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2778)
- [`math\linear\glms_vec4_pack`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2779)
- [`math\linear\glms_vec4_print`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2780)
- [`math\linear\glms_vec4_reflect`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2781)
- [`math\linear\glms_vec4_refract`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2782)
- [`math\linear\glms_vec4_scale`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2783)
- [`math\linear\glms_vec4_scale_as`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2784)
- [`math\linear\glms_vec4_sign`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2785)
- [`math\linear\glms_vec4_smoothinterp`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2786)
- [`math\linear\glms_vec4_smoothinterpc`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2787)
- [`math\linear\glms_vec4_smoothstep`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2788)
- [`math\linear\glms_vec4_smoothstep_uni`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2789)
- [`math\linear\glms_vec4_sqrt`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2790)
- [`math\linear\glms_vec4_step`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2791)
- [`math\linear\glms_vec4_stepr`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2793)
- [`math\linear\glms_vec4_steps`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2794)
- [`math\linear\glms_vec4_sub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2795)
- [`math\linear\glms_vec4_subadd`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2796)
- [`math\linear\glms_vec4_subs`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2797)
- [`math\linear\glms_vec4_subsub`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2798)
- [`math\linear\glms_vec4_swizzle`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2799)
- [`math\linear\glms_vec4_ucopy`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2800)
- [`math\linear\glms_vec4_unpack`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2801)
- [`math\linear\glms_vec4_zero`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2802)
- [`math\linear\v2d_add`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L80)
- [`math\linear\v2d_div_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L81)
- [`math\linear\v2d_dot`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L82)
- [`math\linear\v2d_mul_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L83)
- [`math\linear\v2d_norm`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L84)
- [`math\linear\v2d_normalize`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L85)
- [`math\linear\v2d_rotate`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L86)
- [`math\linear\v2d_sub`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L87)
- [`math\linear\v3d_add`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L88)
- [`math\linear\v3d_cross`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L89)
- [`math\linear\v3d_div_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L90)
- [`math\linear\v3d_dot`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L91)
- [`math\linear\v3d_mul_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L92)
- [`math\linear\v3d_norm`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L93)
- [`math\linear\v3d_normalize`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L94)
- [`math\linear\v3d_sub`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L95)
- [`math\linear\vec2_add`](../../docs/core_catalog/catalog/base_linmath.lmx#L83)
- [`math\linear\vec2_dup`](../../docs/core_catalog/catalog/base_linmath.lmx#L84)
- [`math\linear\vec2_len`](../../docs/core_catalog/catalog/base_linmath.lmx#L85)
- [`math\linear\vec2_max`](../../docs/core_catalog/catalog/base_linmath.lmx#L86)
- [`math\linear\vec2_min`](../../docs/core_catalog/catalog/base_linmath.lmx#L87)
- [`math\linear\vec2_mul_inner`](../../docs/core_catalog/catalog/base_linmath.lmx#L88)
- [`math\linear\vec2_norm`](../../docs/core_catalog/catalog/base_linmath.lmx#L89)
- [`math\linear\vec2_scale`](../../docs/core_catalog/catalog/base_linmath.lmx#L90)
- [`math\linear\vec2_sub`](../../docs/core_catalog/catalog/base_linmath.lmx#L91)
- [`math\linear\vec3_add`](../../docs/core_catalog/catalog/base_linmath.lmx#L92)
- [`math\linear\vec3_dup`](../../docs/core_catalog/catalog/base_linmath.lmx#L93)
- [`math\linear\vec3_len`](../../docs/core_catalog/catalog/base_linmath.lmx#L94)
- [`math\linear\vec3_max`](../../docs/core_catalog/catalog/base_linmath.lmx#L95)
- [`math\linear\vec3_min`](../../docs/core_catalog/catalog/base_linmath.lmx#L96)
- [`math\linear\vec3_mul_cross`](../../docs/core_catalog/catalog/base_linmath.lmx#L97)
- [`math\linear\vec3_mul_inner`](../../docs/core_catalog/catalog/base_linmath.lmx#L98)
- [`math\linear\vec3_norm`](../../docs/core_catalog/catalog/base_linmath.lmx#L99)
- [`math\linear\vec3_reflect`](../../docs/core_catalog/catalog/base_linmath.lmx#L100)
- [`math\linear\vec3_scale`](../../docs/core_catalog/catalog/base_linmath.lmx#L101)
- [`math\linear\vec3_sub`](../../docs/core_catalog/catalog/base_linmath.lmx#L102)
- [`math\linear\vec4_add`](../../docs/core_catalog/catalog/base_linmath.lmx#L103)
- [`math\linear\vec4_dup`](../../docs/core_catalog/catalog/base_linmath.lmx#L104)
- [`math\linear\vec4_len`](../../docs/core_catalog/catalog/base_linmath.lmx#L105)
- [`math\linear\vec4_max`](../../docs/core_catalog/catalog/base_linmath.lmx#L106)
- [`math\linear\vec4_min`](../../docs/core_catalog/catalog/base_linmath.lmx#L107)
- [`math\linear\vec4_mul_cross`](../../docs/core_catalog/catalog/base_linmath.lmx#L108)
- [`math\linear\vec4_mul_inner`](../../docs/core_catalog/catalog/base_linmath.lmx#L109)
- [`math\linear\vec4_norm`](../../docs/core_catalog/catalog/base_linmath.lmx#L110)
- [`math\linear\vec4_reflect`](../../docs/core_catalog/catalog/base_linmath.lmx#L111)
- [`math\linear\vec4_scale`](../../docs/core_catalog/catalog/base_linmath.lmx#L112)
- [`math\linear\vec4_sub`](../../docs/core_catalog/catalog/base_linmath.lmx#L113)

<a id="example-capi_5c0df10b87cda4a9"></a>
### Пример: `math\linear\vec2_len`

Вычисление евклидовой длины вектора (3,4).

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_linmath\capi_5c0df10b87cda4a9(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `v` | Доступный для чтения нативный объект `vec2` ровно из двух элементов `float`: `[3.0, 4.0]`. |

В проверке примера ожидается: `5.0`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_linmath.help.lmx)

<a id="example-capi_0200870c1a405c7c"></a>
### Пример: `math\linear\v2d_dot`

Скалярное произведение векторов (1,2) и (3,4) даёт 11 в формате Q16.16.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_numeric_extra_libfixmatrix\capi_0200870c1a405c7c(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_a` | Живой `v2d` с `x = 65536` и `y = 131072` в сырых единицах `fix16_t`. |
| `arg_b` | Живой `v2d` с `x = 196608` и `y = 262144` в сырых единицах `fix16_t`. |

Условия примера:

- Оба вектора заимствуются и остаются неизменными после `v2d_dot`.

В проверке примера ожидается: `720896`.

[Пример и проверка результата](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
