/* The Paint timeline owns individually editable, full-canvas frames. */
enum { NC_GIF_FRAMES = 512 };

static int nc_gif_u16(const unsigned char *p) {
    return p[0] | (p[1] << 8);
}

static int nc_gif_palette(int flags) {
    return (flags & 128) ? 3 * (2 << (flags & 7)) : 0;
}

/* Count image descriptors before stb allocates any canvases. Skipping
   length-prefixed sub-blocks also distinguishes a trailer from a 0x3b
   byte inside compressed data. Read the original centiseconds here so
   a frame with no graphic control block never inherits a prior delay. */
static int nc_gif_scan(const unsigned char *p, int n, int w, int h, int *ticks, int *restore) {
    int pos = 13 + nc_gif_palette(p[10]), count = 0, delay = -1;
    int limit = NC_IMAGE_RASTER / (4 * w * h);
    while (pos < n) {
        int tag = p[pos++];
        if (tag == 0x3b) return pos == n ? count : 0;
        if (tag == 0x21) {
            if (pos == n) return 0;
            int label = p[pos++];
            if (label == 0xf9) {
                if (n - pos < 6 || p[pos] != 4 || p[pos+5]) return 0;
                delay = nc_gif_u16(p + pos + 2);
                if ((p[pos+1] & 28) == 12) *restore = 1;
            }
        } else if (tag == 0x2c) {
            if (count >= NC_GIF_FRAMES || count >= limit || n - pos < 9) return 0;
            int x = nc_gif_u16(p + pos), y = nc_gif_u16(p + pos + 2);
            int dx = nc_gif_u16(p + pos + 4), dy = nc_gif_u16(p + pos + 6);
            if (!dx || !dy || dx > w - x || dy > h - y) return 0;
            pos += 9 + nc_gif_palette(p[pos+8]);
            if (n - pos < 2 || p[pos] < 2 || p[pos] > 8 || !p[pos+1]) return 0;
            ++pos; /* LZW minimum code size */
            /* A missing control block differs from an explicit zero delay.
               stb retains the last transparency index and disposal method
               in that case. The frame reader below resets both. */
            if (count && delay < 0) *restore = 1;
            ticks[count++] = delay < 0 ? 0 : delay;
            delay = -1;
        } else return 0;
        for (;;) {
            if (pos >= n) return 0;
            int len = p[pos++];
            if (!len) break;
            if (len > n - pos) return 0;
            pos += len;
        }
    }
    return 0;
}

/* For disposal 3, restore the canvas as it was just before rendering.
   stb's bulk loader saves the last displayed frame instead, which may
   have been cleared in the meantime. Use the same stb frame reader here
   and save the canvas after disposal. Like common editors, keep the
   first image as the base if it itself asks to restore a prior image. */
static unsigned char *nc_gif_restore(const unsigned char *data, int bytes,
                                     int stride, int count) {
    stbi__context stream;
    stbi__start_mem(&stream,data,bytes);
    stbi__gif *g = zero_block(1,sizeof *g);
    unsigned char *rgba = new_block(count * stride);
    unsigned char *saved = new_block(stride);
    int made = 0;
    if (g && rgba && saved) {
        int comp;
        for (; made < count; ++made) {
            if (made) memcpy(saved,g->out,stride);
            unsigned char *p = stbi__gif_load_next(&stream,g,&comp,4,NULL);
            if (!p || p != g->out || g->w * g->h * 4 != stride) break;
            memcpy(rgba + made * stride,p,stride);
            int mode = (g->eflags >> 2) & 7;
            if (mode == 3 && made) memcpy(p,saved,stride);
            if (mode == 2) {
                unsigned char bg[4] = {0};
                if (g->bgindex >= 0 && g->transparent < 0) {
                    memcpy(bg,g->pal[g->bgindex],3);
                    bg[3] = 255;
                }
                for (int y = g->start_y; y < g->max_y; y += g->line_size)
                    for (int x = g->start_x; x < g->max_x; x += 4)
                        memcpy(p + y + x,bg,4);
            }
            g->eflags = 0;
            g->transparent = -1;
        }
    }
    if (g) release_block(g->out);
    release_block(g);
    release_block(saved);
    if (made == count) return rgba;
    release_block(rgba);
    return NULL;
}

int nc_gif_read(const unsigned char *data, int bytes, int *w, int *h,
                unsigned ***frames, int **delays) {
    if (w) *w = 0;
    if (h) *h = 0;
    if (frames) *frames = NULL;
    if (delays) *delays = NULL;
    if (!w || !h || !frames || !delays || !data || bytes < 14 || bytes > NC_IMAGE_BYTES ||
        (memcmp(data,"GIF87a",6) && memcmp(data,"GIF89a",6))) return 0;
    int width = nc_gif_u16(data + 6), height = nc_gif_u16(data + 8);
    if (!within_limits(width,height)) return 0;
    int ticks[NC_GIF_FRAMES], restore = 0;
    int count = nc_gif_scan(data,bytes,width,height,ticks,&restore);
    if (!count) return 0;
    int x = width, y = height, z = count, comp;
    unsigned char *rgba = restore && count > 1
        ? nc_gif_restore(data,bytes,4*width*height,count)
        : stbi_load_gif_from_memory(data,bytes,NULL,&x,&y,&z,&comp,4);
    if (!rgba || x != width || y != height || z != count) {
        stbi_image_free(rgba);
        return 0;
    }
    unsigned **list = malloc(count * sizeof *list);
    int *times = malloc(count * sizeof *times);
    int made = 0, pixels = width * height;
    if (list && times) {
        for (; made < count; ++made) {
            unsigned *dst = malloc(pixels * sizeof *dst);
            if (!dst) break;
            const unsigned char *p = rgba + 4 * pixels * made;
            for (int i = 0; i < pixels; ++i, p += 4)
                dst[i] = p[2] | p[1] << 8 | p[0] << 16 | (unsigned)p[3] << 24;
            list[made] = dst;
            times[made] = ticks[made];
        }
    }
    stbi_image_free(rgba);
    if (made != count) {
        while (made) free(list[--made]);
        free(list);
        free(times);
        return 0;
    }
    *w = width;
    *h = height;
    *frames = list;
    *delays = times;
    return count;
}

/* msf's streaming API accepts a memory sink. It keeps just one compressed
   frame pending, until the next frame determines its disposal method. */
static size_t nc_gif_append(const void *data, size_t size, size_t count, void *ctx) {
    NcRasterBytes *sink = ctx;
    if (!data || !size || !count || count > NC_IMAGE_BYTES / size) return 0;
    nc_raster_write(sink, (void *)data, (int)(size * count));
    return sink->failed ? 0 : count;
}

int nc_gif_write(unsigned **frames, const int *delays, int count,
                 int w, int h, unsigned char **out) {
    if (!out) return 0;
    *out = NULL;
    if (!frames || !delays || !within_limits(w,h) || count < 1 ||
        count > NC_GIF_FRAMES || count > NC_IMAGE_RASTER / (4 * w * h)) return 0;
    for (int i = 0; i < count; ++i)
        if (!frames[i] || delays[i] < 0 || delays[i] > 65535) return 0;

    /* build_image.sh fixes the alpha threshold at 128. Never change msf's
       shared threshold or BGRA flag while other codec jobs are running. */
    MsfGifState state = {0};
    NcRasterBytes sink = {0};
    if (!msf_gif_begin_to_file(&state,w,h,nc_gif_append,&sink)) return 0;
    int ok = 1;
    for (int i = 0; ok && i < count; ++i) {
        unsigned char *rgba = nc_raster_rgba(frames[i],w*h,0);
        ok = rgba && msf_gif_frame_to_file(&state,rgba,delays[i],16,4*w);
        free(rgba);
    }
    if (!msf_gif_end_to_file(&state)) ok = 0;
    return nc_raster_finish(&sink,ok,out);
}
