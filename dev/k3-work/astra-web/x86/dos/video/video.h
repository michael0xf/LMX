#ifndef LMX_DOS_VIDEO_H
#define LMX_DOS_VIDEO_H

/* Call from the UI thread. (0,0) prefers 800x600. Read back the actual size
   after opening. Open and present return zero on failure. Close is idempotent. */
int lmx_video_open(unsigned preferred_width, unsigned preferred_height);
void lmx_video_close(void);
unsigned lmx_video_width(void);
unsigned lmx_video_height(void);
unsigned lmx_video_cols(void);
unsigned lmx_video_rows(void);
/* BIOS 8x16 glyph index, VGA attribute (high nibble is the background). */
void lmx_video_cell(unsigned col, unsigned row, unsigned char cp, unsigned char attr);
void lmx_video_clear(unsigned char color);
/* One byte per pixel, tightly packed, palette indices 0..15. Valid until close. */
unsigned char *lmx_video_pixels(void);
int lmx_video_present(void);

#endif
