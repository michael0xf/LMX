#ifndef NC_IMAGE_H
#define NC_IMAGE_H

/* Single decoder worker. Input belongs to the caller for the duration of
   the call. A successful result is a packed row-major array of straight
   0xAARRGGBB values. Release it on any thread before unloading the library. */
#define NC_IMAGE_BYTES (64 * 1024 * 1024)
#define NC_IMAGE_RASTER (128 * 1024 * 1024)

#if defined(_WIN32) && defined(NC_IMAGE_BUILD)
#define NC_IMAGE_API __declspec(dllexport)
#elif defined(__GNUC__) && defined(NC_IMAGE_BUILD)
#define NC_IMAGE_API __attribute__((visibility("default")))
#else
#define NC_IMAGE_API
#endif

#ifdef __cplusplus
extern "C" {
#endif
NC_IMAGE_API int nc_image_decode(const unsigned char *input, int bytes,
                                 unsigned int **pixels, int *width, int *height);
/* Pages are zero-based. Return 1 on success, 0 on invalid input or page,
   -1 for PDF or -2 for SVG requiring an unavailable page renderer.
   A skipped PDF page may still supply the page count for navigation. */
NC_IMAGE_API int nc_image_decode_page(const unsigned char *input, int bytes,
        int page, int *pages, unsigned **pixels, int *width, int *height);
/* Optional JPEG sidecar for an immutable source raster. Release its data
   with nc_image_release, independently of the decoded pixels. Never pass it
   to nc_image_encode_source after changing pixels or dimensions. */
typedef struct {
    unsigned char *data;
    int size;
} NcImageJpeg;
NC_IMAGE_API int nc_image_decode_source(const unsigned char *input,int bytes,
        int page,int *pages,unsigned **pixels,int *width,int *height,NcImageJpeg *jpeg);
NC_IMAGE_API int nc_image_encode_source(const char *suffix,const unsigned *pixels,
        int w,int h,const NcImageJpeg *jpeg,unsigned char **out);
/* Lowercase suffix including dot. The result is a byte count, 0 on failure.
   Encoded data and decoded pixels have separate release functions. */
NC_IMAGE_API int nc_image_encode(const char *suffix, const unsigned *pixels,
                                  int width, int height, unsigned char **out);
NC_IMAGE_API void nc_image_release(unsigned char *out);
NC_IMAGE_API void nc_image_free(unsigned int *pixels);
#ifndef NC_IMAGE_TERMINAL
/* Paint animations. Delays are centiseconds (0..65535), pixels straight
   0xAARRGGBB. Read returns a frame count. Free each frame, the pointer
   array and delays with free(). Write borrows them and returns a byte
   count. Release the encoded GIF with nc_image_release. Zero on error. */
NC_IMAGE_API int nc_gif_read(const unsigned char *data, int bytes, int *w, int *h,
                            unsigned ***frames, int **delays);
NC_IMAGE_API int nc_gif_write(unsigned **frames, const int *delays, int count,
                             int w, int h, unsigned char **out);
#endif
#ifdef __cplusplus
}
#endif
#endif
