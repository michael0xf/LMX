# olive

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)

Группа: `image`.

<a id="library-graphics-olive"></a>
## olive

Рисование в пиксельной памяти вызывающего с явными шириной, высотой и шагом строки.

[Справка библиотеки](../../docs/core_catalog/bindings/graphics_olive.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/graphics_olive.lm3) · [Каталог операций](../../docs/core_catalog/catalog/graphics_olive.lmx)

### Пример

Проверка, что последняя допустимая координата (1,2) находится внутри холста 2 × 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_graphics_olive\capi_72a92ba9e6bc5650(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `oc` | By-value Olivec\_Canvas for a live 2x3 pixel buffer with a valid stride; admit its native struct layout. |
| `x` | `1` — Horizontal pixel coordinate. |
| `y` | `2` — Vertical pixel coordinate. |

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/graphics_olive.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`image\olivec_barycentric`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L427) | `static inline bool olivec_barycentric ( int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int xp , int yp , int * u1 , int * u2 , int * det )` |
| [`image\olivec_blend_color`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L418) | `static inline void olivec_blend_color ( uint32_t * c1 , uint32_t c2 )` |
| [`image\olivec_canvas`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L415) | `static inline Olivec_Canvas olivec_canvas ( uint32_t * pixels , size_t width , size_t height , size_t stride )` |
| [`image\olivec_circle`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L422) | `static inline void olivec_circle ( Olivec_Canvas oc , int cx , int cy , int r , uint32_t color )` |
| [`image\olivec_ellipse`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L423) | `static inline void olivec_ellipse ( Olivec_Canvas oc , int cx , int cy , int rx , int ry , uint32_t color )` |
| [`image\olivec_fill`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L419) | `static inline void olivec_fill ( Olivec_Canvas oc , uint32_t color )` |
| [`image\olivec_frame`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L421) | `static inline void olivec_frame ( Olivec_Canvas oc , int x , int y , int w , int h , size_t thiccness , uint32_t color )` |
| [`image\olivec_in_bounds`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L417) | `static inline bool olivec_in_bounds ( Olivec_Canvas oc , int x , int y )` |
| [`image\olivec_line`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L425) | `static inline void olivec_line ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , uint32_t color )` |
| [`image\olivec_normalize_rect`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L461) | `static inline bool olivec_normalize_rect ( int x , int y , int w , int h , size_t canvas_width , size_t canvas_height , Olivec_Normalized_Rect * nr )` |
| [`image\olivec_normalize_triangle`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L426) | `static inline bool olivec_normalize_triangle ( size_t width , size_t height , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , int * lx , int * hx , int * ly , int * hy )` |
| [`image\olivec_pixel_bilinear`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L437) | `static inline uint32_t olivec_pixel_bilinear ( Olivec_Canvas sprite , int nx , int ny , int w , int h )` |
| [`image\olivec_rect`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L420) | `static inline void olivec_rect ( Olivec_Canvas oc , int x , int y , int w , int h , uint32_t color )` |
| [`image\olivec_sprite_blend`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L434) | `static inline void olivec_sprite_blend ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )` |
| [`image\olivec_sprite_copy`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L435) | `static inline void olivec_sprite_copy ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )` |
| [`image\olivec_sprite_copy_bilinear`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L436) | `static inline void olivec_sprite_copy_bilinear ( Olivec_Canvas oc , int x , int y , int w , int h , Olivec_Canvas sprite )` |
| [`image\olivec_subcanvas`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L416) | `static inline Olivec_Canvas olivec_subcanvas ( Olivec_Canvas oc , int x , int y , int w , int h )` |
| [`image\olivec_text`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L433) | `static inline void olivec_text ( Olivec_Canvas oc , const char * text , int x , int y , Olivec_Font font , size_t size , uint32_t color )` |
| [`image\olivec_triangle`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L428) | `static inline void olivec_triangle ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t color )` |
| [`image\olivec_triangle3c`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L429) | `static inline void olivec_triangle3c ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , uint32_t c1 , uint32_t c2 , uint32_t c3 )` |
| [`image\olivec_triangle3uv`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L431) | `static inline void olivec_triangle3uv ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )` |
| [`image\olivec_triangle3uv_bilinear`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L432) | `static inline void olivec_triangle3uv_bilinear ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float tx1 , float ty1 , float tx2 , float ty2 , float tx3 , float ty3 , float z1 , float z2 , float z3 , Olivec_Canvas texture )` |
| [`image\olivec_triangle3z`](../../third_party/lmx_c99_compact/vendor/olive/olive.c#L430) | `static inline void olivec_triangle3z ( Olivec_Canvas oc , int x1 , int y1 , int x2 , int y2 , int x3 , int y3 , float z1 , float z2 , float z3 )` |

[Все группы операторов](../operators.ru.md) · [Изображения](image.ru.md)
