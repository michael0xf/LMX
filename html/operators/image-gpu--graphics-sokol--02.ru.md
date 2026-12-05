# Sokol — sokol/sokol_time.h … sokol/util/sokol_shape.h

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)

Группа: `image\gpu`.

<a id="library-graphics-sokol"></a>
## Sokol

Sokol объединяет независимые однофайловые утилиты. Пример использует sokol_args без создания графического контекста.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_sokol.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_sokol.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `sokol/sokol_time.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\stm_diff`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L130) | `SOKOL_TIME_API_DECL uint64_t stm_diff ( uint64_t new_ticks , uint64_t old_ticks )` |
| [`image\gpu\stm_laptime`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L132) | `SOKOL_TIME_API_DECL uint64_t stm_laptime ( uint64_t * last_time )` |
| [`image\gpu\stm_ms`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L135) | `SOKOL_TIME_API_DECL double stm_ms ( uint64_t ticks )` |
| [`image\gpu\stm_now`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L129) | `SOKOL_TIME_API_DECL uint64_t stm_now ( void )` |
| [`image\gpu\stm_ns`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L137) | `SOKOL_TIME_API_DECL double stm_ns ( uint64_t ticks )` |
| [`image\gpu\stm_round_to_common_refresh_rate`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L133) | `SOKOL_TIME_API_DECL uint64_t stm_round_to_common_refresh_rate ( uint64_t frame_ticks )` |
| [`image\gpu\stm_sec`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L134) | `SOKOL_TIME_API_DECL double stm_sec ( uint64_t ticks )` |
| [`image\gpu\stm_setup`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L128) | `SOKOL_TIME_API_DECL void stm_setup ( void )` |
| [`image\gpu\stm_since`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L131) | `SOKOL_TIME_API_DECL uint64_t stm_since ( uint64_t start_ticks )` |
| [`image\gpu\stm_us`](../../third_party/lmx_c99_compact/vendor/sokol/sokol_time.h#L136) | `SOKOL_TIME_API_DECL double stm_us ( uint64_t ticks )` |

#### `sokol/util/sokol_cmdbuf.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\scb_apply_bindings`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L428) | `SOKOL_CMDBUF_API_DECL void scb_apply_bindings ( scb_cmdbuf cb , const sg_bindings * bindings )` |
| [`image\gpu\scb_apply_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L426) | `SOKOL_CMDBUF_API_DECL void scb_apply_pipeline ( scb_cmdbuf cb , sg_pipeline pip )` |
| [`image\gpu\scb_apply_scissor_rect`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L422) | `SOKOL_CMDBUF_API_DECL void scb_apply_scissor_rect ( scb_cmdbuf cb , int x , int y , int width , int height , bool origin_top_left )` |
| [`image\gpu\scb_apply_scissor_rectf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L424) | `SOKOL_CMDBUF_API_DECL void scb_apply_scissor_rectf ( scb_cmdbuf cb , float x , float y , float width , float height , bool origin_top_left )` |
| [`image\gpu\scb_apply_uniforms`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L430) | `SOKOL_CMDBUF_API_DECL void scb_apply_uniforms ( scb_cmdbuf cb , int ub_slot , const sg_range * data )` |
| [`image\gpu\scb_apply_viewport`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L418) | `SOKOL_CMDBUF_API_DECL void scb_apply_viewport ( scb_cmdbuf cb , int x , int y , int width , int height , bool origin_top_left )` |
| [`image\gpu\scb_apply_viewportf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L420) | `SOKOL_CMDBUF_API_DECL void scb_apply_viewportf ( scb_cmdbuf cb , float x , float y , float width , float height , bool origin_top_left )` |
| [`image\gpu\scb_destroy_cmdbuf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L411) | `SOKOL_CMDBUF_API_DECL void scb_destroy_cmdbuf ( scb_cmdbuf cb )` |
| [`image\gpu\scb_dispatch`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L438) | `SOKOL_CMDBUF_API_DECL void scb_dispatch ( scb_cmdbuf cb , int num_groups_x , int num_groups_y , int num_groups_z )` |
| [`image\gpu\scb_dispatch_indirect`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L440) | `SOKOL_CMDBUF_API_DECL void scb_dispatch_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )` |
| [`image\gpu\scb_draw`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L432) | `SOKOL_CMDBUF_API_DECL void scb_draw ( scb_cmdbuf cb , int base_element , int num_elements , int num_instances )` |
| [`image\gpu\scb_draw_ex`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L434) | `SOKOL_CMDBUF_API_DECL void scb_draw_ex ( scb_cmdbuf cb , int base_element , int num_elements , int num_instances , int base_vertex , int base_instance )` |
| [`image\gpu\scb_draw_indirect`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L436) | `SOKOL_CMDBUF_API_DECL void scb_draw_indirect ( scb_cmdbuf cb , sg_buffer buf , int offset )` |
| [`image\gpu\scb_make_cmdbuf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L409) | `SOKOL_CMDBUF_API_DECL scb_cmdbuf scb_make_cmdbuf ( const scb_cmdbuf_desc * desc )` |
| [`image\gpu\scb_query_cmdbuf_info`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L445) | `SOKOL_CMDBUF_API_DECL scb_cmdbuf_info scb_query_cmdbuf_info ( scb_cmdbuf cb )` |
| [`image\gpu\scb_query_cmdbuf_state`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L443) | `SOKOL_CMDBUF_API_DECL scb_resource_state scb_query_cmdbuf_state ( scb_cmdbuf cb )` |
| [`image\gpu\scb_reset`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L415) | `SOKOL_CMDBUF_API_DECL void scb_reset ( scb_cmdbuf cb )` |
| [`image\gpu\scb_setup`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L404) | `SOKOL_CMDBUF_API_DECL void scb_setup ( const scb_desc * desc )` |
| [`image\gpu\scb_shutdown`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L406) | `SOKOL_CMDBUF_API_DECL void scb_shutdown ( void )` |
| [`image\gpu\scb_submit`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_cmdbuf.h#L413) | `SOKOL_CMDBUF_API_DECL void scb_submit ( scb_cmdbuf cb )` |

#### `sokol/util/sokol_color.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\sg_color_lerp`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L157) | `SOKOL_COLOR_API_DECL sg_color sg_color_lerp ( const sg_color * color_a , const sg_color * color_b , float amount )` |
| [`image\gpu\sg_color_lerp_precise`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L158) | `SOKOL_COLOR_API_DECL sg_color sg_color_lerp_precise ( const sg_color * color_a , const sg_color * color_b , float amount )` |
| [`image\gpu\sg_color_multiply`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L159) | `SOKOL_COLOR_API_DECL sg_color sg_color_multiply ( const sg_color * color , float scale )` |
| [`image\gpu\sg_make_color`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L1043) | `inline sg_color sg_make_color ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |
| [`image\gpu\sg_make_color_1i`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L156) | `SOKOL_COLOR_API_DECL sg_color sg_make_color_1i ( uint32_t rgba )` |
| [`image\gpu\sg_make_color_4b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_color.h#L155) | `SOKOL_COLOR_API_DECL sg_color sg_make_color_4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |

#### `sokol/util/sokol_debugtext.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\sdtx_canvas`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L728) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_canvas ( float w , float h )` |
| [`image\gpu\sdtx_color1i`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L748) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_color1i ( uint32_t rgba )` |
| [`image\gpu\sdtx_color3b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L744) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_color3b ( uint8_t r , uint8_t g , uint8_t b )` |
| [`image\gpu\sdtx_color3f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L745) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_color3f ( float r , float g , float b )` |
| [`image\gpu\sdtx_color4b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L746) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_color4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |
| [`image\gpu\sdtx_color4f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L747) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_color4f ( float r , float g , float b , float a )` |
| [`image\gpu\sdtx_context_draw`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L717) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_context_draw ( sdtx_context ctx )` |
| [`image\gpu\sdtx_context_draw_layer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L719) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_context_draw_layer ( sdtx_context ctx , int layer_id )` |
| [`image\gpu\sdtx_crlf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L741) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_crlf ( void )` |
| [`image\gpu\sdtx_default_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L713) | `SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_default_context ( void )` |
| [`image\gpu\sdtx_destroy_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L710) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_destroy_context ( sdtx_context ctx )` |
| [`image\gpu\sdtx_draw`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L716) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_draw ( void )` |
| [`image\gpu\sdtx_draw_layer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L718) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_draw_layer ( int layer_id )` |
| [`image\gpu\sdtx_font`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L725) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_font ( int font_index )` |
| [`image\gpu\sdtx_font_c64`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L705) | `SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_c64 ( void )` |
| [`image\gpu\sdtx_font_cpc`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L704) | `SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_cpc ( void )` |
| [`image\gpu\sdtx_font_kc853`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L701) | `SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc853 ( void )` |
| [`image\gpu\sdtx_font_kc854`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L702) | `SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_kc854 ( void )` |
| [`image\gpu\sdtx_font_oric`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L706) | `SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_oric ( void )` |
| [`image\gpu\sdtx_font_z1013`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L703) | `SOKOL_DEBUGTEXT_API_DECL sdtx_font_desc_t sdtx_font_z1013 ( void )` |
| [`image\gpu\sdtx_get_cleared_fmt_buffer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L758) | `SOKOL_DEBUGTEXT_API_DECL sdtx_range sdtx_get_cleared_fmt_buffer ( void )` |
| [`image\gpu\sdtx_get_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L712) | `SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_get_context ( void )` |
| [`image\gpu\sdtx_home`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L734) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_home ( void )` |
| [`image\gpu\sdtx_layer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L722) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_layer ( int layer_id )` |
| [`image\gpu\sdtx_make_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L709) | `SOKOL_DEBUGTEXT_API_DECL sdtx_context sdtx_make_context ( const sdtx_context_desc_t * desc )` |
| [`image\gpu\sdtx_move`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L738) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_move ( float dx , float dy )` |
| [`image\gpu\sdtx_move_x`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L739) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_move_x ( float dx )` |
| [`image\gpu\sdtx_move_y`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L740) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_move_y ( float dy )` |
| [`image\gpu\sdtx_origin`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L731) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_origin ( float x , float y )` |
| [`image\gpu\sdtx_pos`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L735) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_pos ( float x , float y )` |
| [`image\gpu\sdtx_pos_x`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L736) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_pos_x ( float x )` |
| [`image\gpu\sdtx_pos_y`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L737) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_pos_y ( float y )` |
| [`image\gpu\sdtx_printf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L754) | `SOKOL_DEBUGTEXT_API_DECL int sdtx_printf ( const char * fmt , ... ) SOKOL_DEBUGTEXT_PRINTF_ATTR` |
| [`image\gpu\sdtx_putc`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L751) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_putc ( char c )` |
| [`image\gpu\sdtx_putr`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L753) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_putr ( const char * str , int len )` |
| [`image\gpu\sdtx_puts`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L752) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_puts ( const char * str )` |
| [`image\gpu\sdtx_set_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L711) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_set_context ( sdtx_context ctx )` |
| [`image\gpu\sdtx_setup`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L697) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_setup ( const sdtx_desc_t * desc )` |
| [`image\gpu\sdtx_shutdown`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L698) | `SOKOL_DEBUGTEXT_API_DECL void sdtx_shutdown ( void )` |
| [`image\gpu\sdtx_vprintf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_debugtext.h#L755) | `SOKOL_DEBUGTEXT_API_DECL int sdtx_vprintf ( const char * fmt , va_list args )` |

#### `sokol/util/sokol_framebuffer.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\sfb_destroy_framebuffer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L539) | `SOKOL_FRAMEBUFFER_API_DECL void sfb_destroy_framebuffer ( sfb_framebuffer fb )` |
| [`image\gpu\sfb_make_framebuffer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L537) | `SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer sfb_make_framebuffer ( const sfb_framebuffer_desc * desc )` |
| [`image\gpu\sfb_query_framebuffer_desc`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L554) | `SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_desc sfb_query_framebuffer_desc ( sfb_framebuffer fb )` |
| [`image\gpu\sfb_query_framebuffer_info`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L552) | `SOKOL_FRAMEBUFFER_API_DECL sfb_framebuffer_info sfb_query_framebuffer_info ( sfb_framebuffer fb )` |
| [`image\gpu\sfb_query_framebuffer_state`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L550) | `SOKOL_FRAMEBUFFER_API_DECL sfb_resource_state sfb_query_framebuffer_state ( sfb_framebuffer fb )` |
| [`image\gpu\sfb_render`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L545) | `SOKOL_FRAMEBUFFER_API_DECL void sfb_render ( sfb_framebuffer fb )` |
| [`image\gpu\sfb_render_ex`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L547) | `SOKOL_FRAMEBUFFER_API_DECL void sfb_render_ex ( sfb_framebuffer fb , const sfb_render_desc * desc )` |
| [`image\gpu\sfb_resize`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L541) | `SOKOL_FRAMEBUFFER_API_DECL bool sfb_resize ( sfb_framebuffer fb , const sfb_resize_desc * desc )` |
| [`image\gpu\sfb_setup`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L532) | `SOKOL_FRAMEBUFFER_API_DECL void sfb_setup ( const sfb_desc * desc )` |
| [`image\gpu\sfb_shutdown`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L534) | `SOKOL_FRAMEBUFFER_API_DECL void sfb_shutdown ( void )` |
| [`image\gpu\sfb_update`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_framebuffer.h#L543) | `SOKOL_FRAMEBUFFER_API_DECL void sfb_update ( sfb_framebuffer fb , const sfb_update_desc * desc )` |

#### `sokol/util/sokol_gl.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\sgl_begin_line_strip`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L909) | `SOKOL_GL_API_DECL void sgl_begin_line_strip ( void )` |
| [`image\gpu\sgl_begin_lines`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L908) | `SOKOL_GL_API_DECL void sgl_begin_lines ( void )` |
| [`image\gpu\sgl_begin_points`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L907) | `SOKOL_GL_API_DECL void sgl_begin_points ( void )` |
| [`image\gpu\sgl_begin_quads`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L912) | `SOKOL_GL_API_DECL void sgl_begin_quads ( void )` |
| [`image\gpu\sgl_begin_triangle_strip`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L911) | `SOKOL_GL_API_DECL void sgl_begin_triangle_strip ( void )` |
| [`image\gpu\sgl_begin_triangles`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L910) | `SOKOL_GL_API_DECL void sgl_begin_triangles ( void )` |
| [`image\gpu\sgl_c1i`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L903) | `SOKOL_GL_API_DECL void sgl_c1i ( uint32_t rgba )` |
| [`image\gpu\sgl_c3b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L901) | `SOKOL_GL_API_DECL void sgl_c3b ( uint8_t r , uint8_t g , uint8_t b )` |
| [`image\gpu\sgl_c3f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L899) | `SOKOL_GL_API_DECL void sgl_c3f ( float r , float g , float b )` |
| [`image\gpu\sgl_c4b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L902) | `SOKOL_GL_API_DECL void sgl_c4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |
| [`image\gpu\sgl_c4f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L900) | `SOKOL_GL_API_DECL void sgl_c4f ( float r , float g , float b , float a )` |
| [`image\gpu\sgl_context_draw`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L852) | `SOKOL_GL_API_DECL void sgl_context_draw ( sgl_context ctx )` |
| [`image\gpu\sgl_context_draw_layer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L854) | `SOKOL_GL_API_DECL void sgl_context_draw_layer ( sgl_context ctx , int layer_id )` |
| [`image\gpu\sgl_context_error`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L837) | `SOKOL_GL_API_DECL sgl_error_t sgl_context_error ( sgl_context ctx )` |
| [`image\gpu\sgl_context_make_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L858) | `SOKOL_GL_API_DECL sgl_pipeline sgl_context_make_pipeline ( sgl_context ctx , const sg_pipeline_desc * desc )` |
| [`image\gpu\sgl_default_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L844) | `SOKOL_GL_API_DECL sgl_context sgl_default_context ( void )` |
| [`image\gpu\sgl_defaults`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L862) | `SOKOL_GL_API_DECL void sgl_defaults ( void )` |
| [`image\gpu\sgl_deg`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L835) | `SOKOL_GL_API_DECL float sgl_deg ( float rad )` |
| [`image\gpu\sgl_destroy_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L841) | `SOKOL_GL_API_DECL void sgl_destroy_context ( sgl_context ctx )` |
| [`image\gpu\sgl_destroy_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L859) | `SOKOL_GL_API_DECL void sgl_destroy_pipeline ( sgl_pipeline pip )` |
| [`image\gpu\sgl_disable_texture`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L868) | `SOKOL_GL_API_DECL void sgl_disable_texture ( void )` |
| [`image\gpu\sgl_draw`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L851) | `SOKOL_GL_API_DECL void sgl_draw ( void )` |
| [`image\gpu\sgl_draw_layer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L853) | `SOKOL_GL_API_DECL void sgl_draw_layer ( int layer_id )` |
| [`image\gpu\sgl_enable_texture`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L867) | `SOKOL_GL_API_DECL void sgl_enable_texture ( void )` |
| [`image\gpu\sgl_end`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L937) | `SOKOL_GL_API_DECL void sgl_end ( void )` |
| [`image\gpu\sgl_error`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L836) | `SOKOL_GL_API_DECL sgl_error_t sgl_error ( void )` |
| [`image\gpu\sgl_frustum`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L890) | `SOKOL_GL_API_DECL void sgl_frustum ( float l , float r , float b , float t , float n , float f )` |
| [`image\gpu\sgl_get_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L843) | `SOKOL_GL_API_DECL sgl_context sgl_get_context ( void )` |
| [`image\gpu\sgl_layer`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L870) | `SOKOL_GL_API_DECL void sgl_layer ( int layer_id )` |
| [`image\gpu\sgl_load_default_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L873) | `SOKOL_GL_API_DECL void sgl_load_default_pipeline ( void )` |
| [`image\gpu\sgl_load_identity`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L882) | `SOKOL_GL_API_DECL void sgl_load_identity ( void )` |
| [`image\gpu\sgl_load_matrix`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L883) | `SOKOL_GL_API_DECL void sgl_load_matrix ( const float m [ 16 ] )` |
| [`image\gpu\sgl_load_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L874) | `SOKOL_GL_API_DECL void sgl_load_pipeline ( sgl_pipeline pip )` |
| [`image\gpu\sgl_load_transpose_matrix`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L884) | `SOKOL_GL_API_DECL void sgl_load_transpose_matrix ( const float m [ 16 ] )` |
| [`image\gpu\sgl_lookat`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L893) | `SOKOL_GL_API_DECL void sgl_lookat ( float eye_x , float eye_y , float eye_z , float center_x , float center_y , float center_z , float up_x , float up_y , float up_z )` |
| [`image\gpu\sgl_make_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L840) | `SOKOL_GL_API_DECL sgl_context sgl_make_context ( const sgl_context_desc_t * desc )` |
| [`image\gpu\sgl_make_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L857) | `SOKOL_GL_API_DECL sgl_pipeline sgl_make_pipeline ( const sg_pipeline_desc * desc )` |
| [`image\gpu\sgl_matrix_mode_modelview`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L879) | `SOKOL_GL_API_DECL void sgl_matrix_mode_modelview ( void )` |
| [`image\gpu\sgl_matrix_mode_projection`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L880) | `SOKOL_GL_API_DECL void sgl_matrix_mode_projection ( void )` |
| [`image\gpu\sgl_matrix_mode_texture`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L881) | `SOKOL_GL_API_DECL void sgl_matrix_mode_texture ( void )` |
| [`image\gpu\sgl_mult_matrix`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L885) | `SOKOL_GL_API_DECL void sgl_mult_matrix ( const float m [ 16 ] )` |
| [`image\gpu\sgl_mult_transpose_matrix`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L886) | `SOKOL_GL_API_DECL void sgl_mult_transpose_matrix ( const float m [ 16 ] )` |
| [`image\gpu\sgl_num_commands`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L848) | `SOKOL_GL_API_DECL int sgl_num_commands ( void )` |
| [`image\gpu\sgl_num_vertices`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L847) | `SOKOL_GL_API_DECL int sgl_num_vertices ( void )` |
| [`image\gpu\sgl_ortho`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L891) | `SOKOL_GL_API_DECL void sgl_ortho ( float l , float r , float b , float t , float n , float f )` |
| [`image\gpu\sgl_perspective`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L892) | `SOKOL_GL_API_DECL void sgl_perspective ( float fov_y , float aspect , float z_near , float z_far )` |
| [`image\gpu\sgl_point_size`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L904) | `SOKOL_GL_API_DECL void sgl_point_size ( float s )` |
| [`image\gpu\sgl_pop_matrix`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L895) | `SOKOL_GL_API_DECL void sgl_pop_matrix ( void )` |
| [`image\gpu\sgl_pop_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L876) | `SOKOL_GL_API_DECL void sgl_pop_pipeline ( void )` |
| [`image\gpu\sgl_push_matrix`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L894) | `SOKOL_GL_API_DECL void sgl_push_matrix ( void )` |
| [`image\gpu\sgl_push_pipeline`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L875) | `SOKOL_GL_API_DECL void sgl_push_pipeline ( void )` |
| [`image\gpu\sgl_rad`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L834) | `SOKOL_GL_API_DECL float sgl_rad ( float deg )` |
| [`image\gpu\sgl_rotate`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L887) | `SOKOL_GL_API_DECL void sgl_rotate ( float angle_rad , float x , float y , float z )` |
| [`image\gpu\sgl_scale`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L888) | `SOKOL_GL_API_DECL void sgl_scale ( float x , float y , float z )` |
| [`image\gpu\sgl_scissor_rect`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L865) | `SOKOL_GL_API_DECL void sgl_scissor_rect ( int x , int y , int w , int h , bool origin_top_left )` |
| [`image\gpu\sgl_scissor_rectf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L866) | `SOKOL_GL_API_DECL void sgl_scissor_rectf ( float x , float y , float w , float h , bool origin_top_left )` |
| [`image\gpu\sgl_set_context`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L842) | `SOKOL_GL_API_DECL void sgl_set_context ( sgl_context ctx )` |
| [`image\gpu\sgl_setup`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L832) | `SOKOL_GL_API_DECL void sgl_setup ( const sgl_desc_t * desc )` |
| [`image\gpu\sgl_shutdown`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L833) | `SOKOL_GL_API_DECL void sgl_shutdown ( void )` |
| [`image\gpu\sgl_t2f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L898) | `SOKOL_GL_API_DECL void sgl_t2f ( float u , float v )` |
| [`image\gpu\sgl_texture`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L869) | `SOKOL_GL_API_DECL void sgl_texture ( sg_view tex_view , sg_sampler smp )` |
| [`image\gpu\sgl_translate`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L889) | `SOKOL_GL_API_DECL void sgl_translate ( float x , float y , float z )` |
| [`image\gpu\sgl_v2f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L913) | `SOKOL_GL_API_DECL void sgl_v2f ( float x , float y )` |
| [`image\gpu\sgl_v2f_c1i`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L921) | `SOKOL_GL_API_DECL void sgl_v2f_c1i ( float x , float y , uint32_t rgba )` |
| [`image\gpu\sgl_v2f_c3b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L918) | `SOKOL_GL_API_DECL void sgl_v2f_c3b ( float x , float y , uint8_t r , uint8_t g , uint8_t b )` |
| [`image\gpu\sgl_v2f_c3f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L917) | `SOKOL_GL_API_DECL void sgl_v2f_c3f ( float x , float y , float r , float g , float b )` |
| [`image\gpu\sgl_v2f_c4b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L920) | `SOKOL_GL_API_DECL void sgl_v2f_c4b ( float x , float y , uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |
| [`image\gpu\sgl_v2f_c4f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L919) | `SOKOL_GL_API_DECL void sgl_v2f_c4f ( float x , float y , float r , float g , float b , float a )` |
| [`image\gpu\sgl_v2f_t2f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L915) | `SOKOL_GL_API_DECL void sgl_v2f_t2f ( float x , float y , float u , float v )` |
| [`image\gpu\sgl_v2f_t2f_c1i`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L931) | `SOKOL_GL_API_DECL void sgl_v2f_t2f_c1i ( float x , float y , float u , float v , uint32_t rgba )` |
| [`image\gpu\sgl_v2f_t2f_c3b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L928) | `SOKOL_GL_API_DECL void sgl_v2f_t2f_c3b ( float x , float y , float u , float v , uint8_t r , uint8_t g , uint8_t b )` |
| [`image\gpu\sgl_v2f_t2f_c3f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L927) | `SOKOL_GL_API_DECL void sgl_v2f_t2f_c3f ( float x , float y , float u , float v , float r , float g , float b )` |
| [`image\gpu\sgl_v2f_t2f_c4b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L930) | `SOKOL_GL_API_DECL void sgl_v2f_t2f_c4b ( float x , float y , float u , float v , uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |
| [`image\gpu\sgl_v2f_t2f_c4f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L929) | `SOKOL_GL_API_DECL void sgl_v2f_t2f_c4f ( float x , float y , float u , float v , float r , float g , float b , float a )` |
| [`image\gpu\sgl_v3f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L914) | `SOKOL_GL_API_DECL void sgl_v3f ( float x , float y , float z )` |
| [`image\gpu\sgl_v3f_c1i`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L926) | `SOKOL_GL_API_DECL void sgl_v3f_c1i ( float x , float y , float z , uint32_t rgba )` |
| [`image\gpu\sgl_v3f_c3b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L923) | `SOKOL_GL_API_DECL void sgl_v3f_c3b ( float x , float y , float z , uint8_t r , uint8_t g , uint8_t b )` |
| [`image\gpu\sgl_v3f_c3f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L922) | `SOKOL_GL_API_DECL void sgl_v3f_c3f ( float x , float y , float z , float r , float g , float b )` |
| [`image\gpu\sgl_v3f_c4b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L925) | `SOKOL_GL_API_DECL void sgl_v3f_c4b ( float x , float y , float z , uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |
| [`image\gpu\sgl_v3f_c4f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L924) | `SOKOL_GL_API_DECL void sgl_v3f_c4f ( float x , float y , float z , float r , float g , float b , float a )` |
| [`image\gpu\sgl_v3f_t2f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L916) | `SOKOL_GL_API_DECL void sgl_v3f_t2f ( float x , float y , float z , float u , float v )` |
| [`image\gpu\sgl_v3f_t2f_c1i`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L936) | `SOKOL_GL_API_DECL void sgl_v3f_t2f_c1i ( float x , float y , float z , float u , float v , uint32_t rgba )` |
| [`image\gpu\sgl_v3f_t2f_c3b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L933) | `SOKOL_GL_API_DECL void sgl_v3f_t2f_c3b ( float x , float y , float z , float u , float v , uint8_t r , uint8_t g , uint8_t b )` |
| [`image\gpu\sgl_v3f_t2f_c3f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L932) | `SOKOL_GL_API_DECL void sgl_v3f_t2f_c3f ( float x , float y , float z , float u , float v , float r , float g , float b )` |
| [`image\gpu\sgl_v3f_t2f_c4b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L935) | `SOKOL_GL_API_DECL void sgl_v3f_t2f_c4b ( float x , float y , float z , float u , float v , uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |
| [`image\gpu\sgl_v3f_t2f_c4f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L934) | `SOKOL_GL_API_DECL void sgl_v3f_t2f_c4f ( float x , float y , float z , float u , float v , float r , float g , float b , float a )` |
| [`image\gpu\sgl_viewport`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L863) | `SOKOL_GL_API_DECL void sgl_viewport ( int x , int y , int w , int h , bool origin_top_left )` |
| [`image\gpu\sgl_viewportf`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_gl.h#L864) | `SOKOL_GL_API_DECL void sgl_viewportf ( float x , float y , float w , float h , bool origin_top_left )` |

#### `sokol/util/sokol_letterbox.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\slbx_letterbox`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_letterbox.h#L174) | `SOKOL_LETTERBOX_API_DECL slbx_viewport slbx_letterbox ( int width , int height , const slbx_letterbox_desc * desc )` |

#### `sokol/util/sokol_memtrack.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\smemtrack_alloc`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L99) | `SOKOL_MEMTRACK_API_DECL void * smemtrack_alloc ( size_t size , void * user_data )` |
| [`image\gpu\smemtrack_free`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L100) | `SOKOL_MEMTRACK_API_DECL void smemtrack_free ( void * ptr , void * user_data )` |
| [`image\gpu\smemtrack_info`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_memtrack.h#L98) | `SOKOL_MEMTRACK_API_DECL smemtrack_info_t smemtrack_info ( void )` |

#### `sokol/util/sokol_shape.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\gpu\sshape_box_sizes`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L541) | `SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_box_sizes ( uint32_t tiles , size_t vertex_size )` |
| [`image\gpu\sshape_build_box`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L531) | `SOKOL_SHAPE_API_DECL void sshape_build_box ( sshape_state_t * state , const sshape_box_t * params )` |
| [`image\gpu\sshape_build_cylinder`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L533) | `SOKOL_SHAPE_API_DECL void sshape_build_cylinder ( sshape_state_t * state , const sshape_cylinder_t * params )` |
| [`image\gpu\sshape_build_plane`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L530) | `SOKOL_SHAPE_API_DECL void sshape_build_plane ( sshape_state_t * state , const sshape_plane_t * params )` |
| [`image\gpu\sshape_build_sphere`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L532) | `SOKOL_SHAPE_API_DECL void sshape_build_sphere ( sshape_state_t * state , const sshape_sphere_t * params )` |
| [`image\gpu\sshape_build_torus`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L534) | `SOKOL_SHAPE_API_DECL void sshape_build_torus ( sshape_state_t * state , const sshape_torus_t * params )` |
| [`image\gpu\sshape_color_3b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L560) | `SOKOL_SHAPE_API_DECL uint32_t sshape_color_3b ( uint8_t r , uint8_t g , uint8_t b )` |
| [`image\gpu\sshape_color_3f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L558) | `SOKOL_SHAPE_API_DECL uint32_t sshape_color_3f ( float r , float g , float b )` |
| [`image\gpu\sshape_color_4b`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L559) | `SOKOL_SHAPE_API_DECL uint32_t sshape_color_4b ( uint8_t r , uint8_t g , uint8_t b , uint8_t a )` |
| [`image\gpu\sshape_color_4f`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L557) | `SOKOL_SHAPE_API_DECL uint32_t sshape_color_4f ( float r , float g , float b , float a )` |
| [`image\gpu\sshape_color_vertex_attr_state`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L554) | `SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_color_vertex_attr_state ( const sshape_state_t * state )` |
| [`image\gpu\sshape_cylinder_sizes`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L543) | `SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_cylinder_sizes ( uint32_t slices , uint32_t stacks , size_t vertex_size )` |
| [`image\gpu\sshape_element_range`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L547) | `SOKOL_SHAPE_API_DECL sshape_element_range_t sshape_element_range ( const sshape_state_t * state )` |
| [`image\gpu\sshape_index_buffer_desc`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L549) | `SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_index_buffer_desc ( const sshape_state_t * state )` |
| [`image\gpu\sshape_mat4`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L563) | `SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4 ( const float m [ 16 ] )` |
| [`image\gpu\sshape_mat4_transpose`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L564) | `SOKOL_SHAPE_API_DECL sshape_mat4_t sshape_mat4_transpose ( const float m [ 16 ] )` |
| [`image\gpu\sshape_normal_vertex_attr_state`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L552) | `SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_normal_vertex_attr_state ( const sshape_state_t * state )` |
| [`image\gpu\sshape_plane_sizes`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L540) | `SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_plane_sizes ( uint32_t tiles , size_t vertex_size )` |
| [`image\gpu\sshape_position_vertex_attr_state`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L551) | `SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_position_vertex_attr_state ( const sshape_state_t * state )` |
| [`image\gpu\sshape_sphere_sizes`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L542) | `SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_sphere_sizes ( uint32_t slices , uint32_t stacks , size_t vertex_size )` |
| [`image\gpu\sshape_texcoord_vertex_attr_state`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L553) | `SOKOL_SHAPE_API_DECL sg_vertex_attr_state sshape_texcoord_vertex_attr_state ( const sshape_state_t * state )` |
| [`image\gpu\sshape_torus_sizes`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L544) | `SOKOL_SHAPE_API_DECL sshape_sizes_t sshape_torus_sizes ( uint32_t sides , uint32_t rings , size_t vertex_size )` |
| [`image\gpu\sshape_vertex_buffer_desc`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L548) | `SOKOL_SHAPE_API_DECL sg_buffer_desc sshape_vertex_buffer_desc ( const sshape_state_t * state )` |
| [`image\gpu\sshape_vertex_buffer_layout_state`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L550) | `SOKOL_SHAPE_API_DECL sg_vertex_buffer_layout_state sshape_vertex_buffer_layout_state ( const sshape_state_t * state )` |
| [`image\gpu\sshape_vertex_size`](../../third_party/lmx_c99_compact/vendor/sokol/util/sokol_shape.h#L537) | `SOKOL_SHAPE_API_DECL size_t sshape_vertex_size ( const sshape_optional_components_t * components )` |

[Все группы операторов](../operators.ru.md) · [Графика и GPU](image-gpu.ru.md)
