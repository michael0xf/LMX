#ifndef NC_FONT_H
#define NC_FONT_H
#ifdef __cplusplus
extern "C" {
#endif
#if defined(_WIN32) && defined(NC_FONT_BUILD)
#define NC_FONT_API __declspec(dllexport)
#else
#define NC_FONT_API
#endif

/* One face per drawing context. Missing or proportional families yield NULL.
   "monospace" chooses the platform default. All dimensions are physical px. */
NC_FONT_API void *nc_font_open(const char *family, int requested_px,
                               int *cell_width, int *cell_height);
NC_FONT_API void nc_font_close(void *font);

/* One UTF-8 cluster, no trailing NUL required. The destination already holds
   the background. pitch is the stride in pixels, all colours are 0xffRRGGBB.
   Return 1 on success, 0 on invalid input or a rendering failure. */
NC_FONT_API int nc_font_draw(void *font, const char *utf8, int bytes,
                             unsigned int *pixels, int pitch, int width, int height,
                             unsigned int foreground);
#undef NC_FONT_API
#ifdef __cplusplus
}
#endif
#endif
