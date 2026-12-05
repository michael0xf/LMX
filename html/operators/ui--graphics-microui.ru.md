# microui

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)

Группа: `ui`.

<a id="library-graphics-microui"></a>
## microui

Построение списков UI-команд с явным контекстом и состоянием прямоугольников.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_microui.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_microui.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_microui.lmx)

### Пример

Прямоугольник [20,20,2,2] полностью отсекается областью [0,0,10,10].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_microui\capi_05763b940ffc14fe(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `ctx` | Live mu\_Context with a nonempty clip stack whose top is x=0,y=0,w=10,h=10. |
| `r` | By-value mu\_Rect with x=20,y=20,w=2,h=2, admitted using the selected ABI layout. |

В проверке примера ожидается: `2`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_microui.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`ui\mu_begin`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L221) | `void mu_begin ( mu_Context * ctx )` |
| [`ui\mu_begin_panel_ex`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L293) | `void mu_begin_panel_ex ( mu_Context * ctx , const char * name , int opt )` |
| [`ui\mu_begin_popup`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L291) | `int mu_begin_popup ( mu_Context * ctx , const char * name )` |
| [`ui\mu_begin_treenode_ex`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L286) | `int mu_begin_treenode_ex ( mu_Context * ctx , const char * label , int opt )` |
| [`ui\mu_begin_window_ex`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L288) | `int mu_begin_window_ex ( mu_Context * ctx , const char * title , mu_Rect rect , int opt )` |
| [`ui\mu_bring_to_front`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L233) | `void mu_bring_to_front ( mu_Context * ctx , mu_Container * cnt )` |
| [`ui\mu_button_ex`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L279) | `int mu_button_ex ( mu_Context * ctx , const char * label , int icon , int opt )` |
| [`ui\mu_check_clip`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L230) | `int mu_check_clip ( mu_Context * ctx , mu_Rect r )` |
| [`ui\mu_checkbox`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L280) | `int mu_checkbox ( mu_Context * ctx , const char * label , int * state )` |
| [`ui\mu_color`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L218) | `mu_Color mu_color ( int r , int g , int b , int a )` |
| [`ui\mu_draw_box`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L251) | `void mu_draw_box ( mu_Context * ctx , mu_Rect rect , mu_Color color )` |
| [`ui\mu_draw_control_frame`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L263) | `void mu_draw_control_frame ( mu_Context * ctx , mu_Id id , mu_Rect rect , int colorid , int opt )` |
| [`ui\mu_draw_control_text`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L264) | `void mu_draw_control_text ( mu_Context * ctx , const char * str , mu_Rect rect , int colorid , int opt )` |
| [`ui\mu_draw_icon`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L253) | `void mu_draw_icon ( mu_Context * ctx , int id , mu_Rect rect , mu_Color color )` |
| [`ui\mu_draw_rect`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L250) | `void mu_draw_rect ( mu_Context * ctx , mu_Rect rect , mu_Color color )` |
| [`ui\mu_draw_text`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L252) | `void mu_draw_text ( mu_Context * ctx , mu_Font font , const char * str , int len , mu_Vec2 pos , mu_Color color )` |
| [`ui\mu_end`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L222) | `void mu_end ( mu_Context * ctx )` |
| [`ui\mu_end_panel`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L294) | `void mu_end_panel ( mu_Context * ctx )` |
| [`ui\mu_end_popup`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L292) | `void mu_end_popup ( mu_Context * ctx )` |
| [`ui\mu_end_treenode`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L287) | `void mu_end_treenode ( mu_Context * ctx )` |
| [`ui\mu_end_window`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L289) | `void mu_end_window ( mu_Context * ctx )` |
| [`ui\mu_get_clip_rect`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L229) | `mu_Rect mu_get_clip_rect ( mu_Context * ctx )` |
| [`ui\mu_get_container`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L232) | `mu_Container * mu_get_container ( mu_Context * ctx , const char * name )` |
| [`ui\mu_get_current_container`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L231) | `mu_Container * mu_get_current_container ( mu_Context * ctx )` |
| [`ui\mu_get_id`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L224) | `mu_Id mu_get_id ( mu_Context * ctx , const void * data , int size )` |
| [`ui\mu_header_ex`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L285) | `int mu_header_ex ( mu_Context * ctx , const char * label , int opt )` |
| [`ui\mu_init`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L220) | `void mu_init ( mu_Context * ctx )` |
| [`ui\mu_input_keydown`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L243) | `void mu_input_keydown ( mu_Context * ctx , int key )` |
| [`ui\mu_input_keyup`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L244) | `void mu_input_keyup ( mu_Context * ctx , int key )` |
| [`ui\mu_input_mousedown`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L240) | `void mu_input_mousedown ( mu_Context * ctx , int x , int y , int btn )` |
| [`ui\mu_input_mousemove`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L239) | `void mu_input_mousemove ( mu_Context * ctx , int x , int y )` |
| [`ui\mu_input_mouseup`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L241) | `void mu_input_mouseup ( mu_Context * ctx , int x , int y , int btn )` |
| [`ui\mu_input_scroll`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L242) | `void mu_input_scroll ( mu_Context * ctx , int x , int y )` |
| [`ui\mu_input_text`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L245) | `void mu_input_text ( mu_Context * ctx , const char * text )` |
| [`ui\mu_label`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L278) | `void mu_label ( mu_Context * ctx , const char * text )` |
| [`ui\mu_layout_begin_column`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L258) | `void mu_layout_begin_column ( mu_Context * ctx )` |
| [`ui\mu_layout_end_column`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L259) | `void mu_layout_end_column ( mu_Context * ctx )` |
| [`ui\mu_layout_height`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L257) | `void mu_layout_height ( mu_Context * ctx , int height )` |
| [`ui\mu_layout_next`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L261) | `mu_Rect mu_layout_next ( mu_Context * ctx )` |
| [`ui\mu_layout_row`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L255) | `void mu_layout_row ( mu_Context * ctx , int items , const int * widths , int height )` |
| [`ui\mu_layout_set_next`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L260) | `void mu_layout_set_next ( mu_Context * ctx , mu_Rect r , int relative )` |
| [`ui\mu_layout_width`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L256) | `void mu_layout_width ( mu_Context * ctx , int width )` |
| [`ui\mu_mouse_over`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L265) | `int mu_mouse_over ( mu_Context * ctx , mu_Rect rect )` |
| [`ui\mu_next_command`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L248) | `int mu_next_command ( mu_Context * ctx , mu_Command * * cmd )` |
| [`ui\mu_number_ex`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L284) | `int mu_number_ex ( mu_Context * ctx , mu_Real * value , mu_Real step , const char * fmt , int opt )` |
| [`ui\mu_open_popup`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L290) | `void mu_open_popup ( mu_Context * ctx , const char * name )` |
| [`ui\mu_pool_get`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L236) | `int mu_pool_get ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )` |
| [`ui\mu_pool_init`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L235) | `int mu_pool_init ( mu_Context * ctx , mu_PoolItem * items , int len , mu_Id id )` |
| [`ui\mu_pool_update`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L237) | `void mu_pool_update ( mu_Context * ctx , mu_PoolItem * items , int idx )` |
| [`ui\mu_pop_clip_rect`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L228) | `void mu_pop_clip_rect ( mu_Context * ctx )` |
| [`ui\mu_pop_id`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L226) | `void mu_pop_id ( mu_Context * ctx )` |
| [`ui\mu_push_clip_rect`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L227) | `void mu_push_clip_rect ( mu_Context * ctx , mu_Rect rect )` |
| [`ui\mu_push_command`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L247) | `mu_Command * mu_push_command ( mu_Context * ctx , int type , int size )` |
| [`ui\mu_push_id`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L225) | `void mu_push_id ( mu_Context * ctx , const void * data , int size )` |
| [`ui\mu_rect`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L217) | `mu_Rect mu_rect ( int x , int y , int w , int h )` |
| [`ui\mu_set_clip`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L249) | `void mu_set_clip ( mu_Context * ctx , mu_Rect rect )` |
| [`ui\mu_set_focus`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L223) | `void mu_set_focus ( mu_Context * ctx , mu_Id id )` |
| [`ui\mu_slider_ex`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L283) | `int mu_slider_ex ( mu_Context * ctx , mu_Real * value , mu_Real low , mu_Real high , mu_Real step , const char * fmt , int opt )` |
| [`ui\mu_text`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L277) | `void mu_text ( mu_Context * ctx , const char * text )` |
| [`ui\mu_textbox_ex`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L282) | `int mu_textbox_ex ( mu_Context * ctx , char * buf , int bufsz , int opt )` |
| [`ui\mu_textbox_raw`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L281) | `int mu_textbox_raw ( mu_Context * ctx , char * buf , int bufsz , mu_Id id , mu_Rect r , int opt )` |
| [`ui\mu_update_control`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L266) | `void mu_update_control ( mu_Context * ctx , mu_Id id , mu_Rect rect , int opt )` |
| [`ui\mu_vec2`](../../third_party/lmx_c99_compact/vendor/microui/src/microui.h#L216) | `mu_Vec2 mu_vec2 ( int x , int y )` |

[Все группы операторов](../operators.ru.md) · [Пользовательский интерфейс](ui.ru.md)
