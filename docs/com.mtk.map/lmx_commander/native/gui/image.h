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
NC_IMAGE_API void nc_image_free(unsigned int *pixels);
#ifdef __cplusplus
}
#endif
#endif
