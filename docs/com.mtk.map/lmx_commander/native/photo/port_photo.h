#ifndef NC_PORT_PHOTO_H
#define NC_PORT_PHOTO_H

typedef struct {
    int w, h;              /* decoded source before JPEG/PNG EXIF orientation */
    int width, height;     /* upright encoded result */
    unsigned char *data;
    int size;
} NcPhoto;

/* Borrow input for this call. Edge 0 preserves size, 1..16384 caps the
   longer side. Formats: 1 PNG, 2 JPEG on white, 3 WebP (window codec).
   On failure return NULL. Free a successful result including its bytes
   with nc_photo_free. */
NcPhoto *nc_photo_convert(unsigned char *input, int bytes, int edge, int format);
void nc_photo_free(NcPhoto *photo);
/* Return a square, upright AARRGGBB preview. The caller frees it with free. */
unsigned *nc_photo_thumbnail(const unsigned char *input, int bytes, int side);

#endif
