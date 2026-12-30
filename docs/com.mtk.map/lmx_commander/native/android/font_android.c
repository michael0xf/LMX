/* Android font port: the embedded monospace face, then system fallbacks
   for symbols and emoji that DejaVu Sans Mono does not contain. */
#define NC_FONT_BUILD
#include "font.h"
#include <math.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <SDL3/SDL.h>
#include <jni.h>
#define STBTT_STATIC
#define STB_TRUETYPE_IMPLEMENTATION
#include <stb_truetype.h>

static const unsigned char ttf[] = {
#include <nc_font_ttf.inc>
};

enum { NC_FALLBACKS = 8 };

typedef struct {
    unsigned char *bytes;
    stbtt_fontinfo face;
    float scale;
    int baseline;
} Face;

typedef struct {
    Face primary;
    Face fallback[NC_FALLBACKS];
    int fallbacks;
    int pixels;
} Font;

static const char *const fallback_paths[] = {
    "/system/fonts/NotoSansSymbols-Regular-Subsetted.ttf",
    "/system/fonts/NotoSansSymbols-Regular-Subsetted2.ttf",
    "/system/fonts/NotoSansSymbols-Regular.ttf",
    "/system/fonts/NotoSansMath-Regular.ttf",
    "/system/fonts/NotoColorEmoji.ttf",
    "/system/fonts/NotoColorEmojiFlags.ttf",
    "/product/fonts/NotoSansSymbols-Regular-Subsetted.ttf",
    "/product/fonts/NotoColorEmoji.ttf",
    NULL
};

static unsigned char *read_file(const char *path) {
    FILE *file = fopen(path, "rb");
    unsigned char *bytes = NULL;
    long size;
    if (!file) return NULL;
    if (fseek(file, 0, SEEK_END) || (size = ftell(file)) < 12 || size > 32 * 1024 * 1024) {
        fclose(file);
        return NULL;
    }
    rewind(file);
    bytes = malloc((size_t)size);
    if (!bytes || fread(bytes, 1, (size_t)size, file) != (size_t)size) {
        free(bytes);
        bytes = NULL;
    }
    fclose(file);
    return bytes;
}

static int open_face(Face *face, const unsigned char *bytes, int pixels) {
    int offset = stbtt_GetFontOffsetForIndex(bytes, 0);
    int ascent, descent, gap;
    if (offset < 0 || !stbtt_InitFont(&face->face, bytes, offset)) return 0;
    stbtt_GetFontVMetrics(&face->face, &ascent, &descent, &gap);
    if (ascent <= descent) return 0;
    face->scale = stbtt_ScaleForPixelHeight(&face->face, (float)pixels);
    face->baseline = (int)((pixels + (ascent + descent) * face->scale) * 0.5f + 0.5f);
    return 1;
}

static void close_face(Face *face) {
    free(face->bytes);
    memset(face, 0, sizeof *face);
}

void nc_font_close(void *handle) {
    Font *font = handle;
    int i;
    if (!font) return;
    for (i = 0; i < font->fallbacks; ++i) close_face(&font->fallback[i]);
    free(font);
}

void *nc_font_open(const char *family, int requested_px, int *cell_width, int *cell_height) {
    Font *font;
    int advance = 0, ascent, descent, gap, width, i;
    if (!family || strcmp(family, "monospace") || !cell_width || !cell_height ||
        requested_px < 1 || requested_px > 512) return NULL;
    font = calloc(1, sizeof *font);
    if (!font) return NULL;
    if (!stbtt_InitFont(&font->primary.face, ttf, 0)) goto fail;
    for (const char *s = "AiW.0"; *s; ++s) {
        int glyph = stbtt_FindGlyphIndex(&font->primary.face, *s), glyph_width;
        if (!glyph) goto fail;
        stbtt_GetGlyphHMetrics(&font->primary.face, glyph, &glyph_width, NULL);
        if (glyph_width <= 0 || (advance && glyph_width != advance)) goto fail;
        advance = glyph_width;
    }
    stbtt_GetFontVMetrics(&font->primary.face, &ascent, &descent, &gap);
    if (ascent <= descent) goto fail;
    font->pixels = requested_px;
    font->primary.scale = stbtt_ScaleForPixelHeight(&font->primary.face, (float)requested_px);
    width = (int)ceil(advance * font->primary.scale);
    if (width < 1 || width > 512) goto fail;
    *cell_width = (width + 1) & ~1;
    *cell_height = (requested_px + 1) & ~1;
    font->primary.baseline = (int)((*cell_height + (ascent + descent) * font->primary.scale) * 0.5f + 0.5f);
    for (i = 0; fallback_paths[i] && font->fallbacks < NC_FALLBACKS; ++i) {
        unsigned char *bytes = read_file(fallback_paths[i]);
        Face *face;
        if (!bytes) continue;
        face = &font->fallback[font->fallbacks];
        face->bytes = bytes;
        if (open_face(face, bytes, *cell_height)) ++font->fallbacks;
        else close_face(face);
    }
    return font;
fail:
    nc_font_close(font);
    return NULL;
}

static int scalar(const unsigned char **cursor, const unsigned char *end) {
    int c = *(*cursor)++;
    if (c < 0x80) return c;
    if (c < 0xc2 || c > 0xf4) return -1;
    int n = c < 0xe0 ? 1 : c < 0xf0 ? 2 : 3;
    if (end - *cursor < n) return -1;
    c &= 0x3f >> n;
    for (int i = 0; i < n; ++i) {
        int b = *(*cursor)++;
        if ((b & 0xc0) != 0x80) return -1;
        c = (c << 6) | (b & 0x3f);
    }
    if ((n == 2 && c < 0x800) || (n == 3 && c < 0x10000) ||
        (c >= 0xd800 && c <= 0xdfff) || c > 0x10ffff) return -1;
    return c;
}

static Face *choose_face(Font *font, int codepoint, int *glyph) {
    int i, found = stbtt_FindGlyphIndex(&font->primary.face, codepoint);
    if (found) {
        *glyph = found;
        return &font->primary;
    }
    for (i = 0; i < font->fallbacks; ++i) {
        found = stbtt_FindGlyphIndex(&font->fallback[i].face, codepoint);
        if (found) {
            *glyph = found;
            return &font->fallback[i];
        }
    }
    *glyph = 0;
    return &font->primary;
}

static jclass android_raster_class(JNIEnv *env) {
    jobject activity = (jobject)SDL_GetAndroidActivity();
    jclass activity_class, loader_class, cls;
    jmethodID get_loader, load_class;
    jobject loader;
    jstring name;
    if (!activity) return NULL;
    activity_class = (*env)->GetObjectClass(env, activity);
    get_loader = activity_class ? (*env)->GetMethodID(env, activity_class, "getClassLoader",
                                                      "()Ljava/lang/ClassLoader;") : NULL;
    loader = get_loader ? (*env)->CallObjectMethod(env, activity, get_loader) : NULL;
    loader_class = loader ? (*env)->FindClass(env, "java/lang/ClassLoader") : NULL;
    load_class = loader_class ? (*env)->GetMethodID(env, loader_class, "loadClass",
                                                    "(Ljava/lang/String;)Ljava/lang/Class;") : NULL;
    name = load_class ? (*env)->NewStringUTF(env, "com.mtk.lmx.commander.GlyphRaster") : NULL;
    cls = name ? (*env)->CallObjectMethod(env, loader, load_class, name) : NULL;
    if ((*env)->ExceptionCheck(env)) {
        (*env)->ExceptionClear(env);
        cls = NULL;
    }
    if (name) (*env)->DeleteLocalRef(env, name);
    if (loader_class) (*env)->DeleteLocalRef(env, loader_class);
    if (loader) (*env)->DeleteLocalRef(env, loader);
    if (activity_class) (*env)->DeleteLocalRef(env, activity_class);
    (*env)->DeleteLocalRef(env, activity);
    return cls;
}

static int android_draw(const char *utf8, int bytes, unsigned *pixels, int pitch,
                        int width, int height, unsigned foreground) {
    JNIEnv *env = (JNIEnv *)SDL_GetAndroidJNIEnv();
    jclass cls;
    jmethodID method;
    jbyteArray text;
    jintArray array;
    jint *src;
    if (!env || bytes < 1 || bytes > 15) return 0;
    cls = android_raster_class(env);
    if (!cls) return 0;
    method = (*env)->GetStaticMethodID(env, cls, "draw", "([BIII)[I");
    if (!method) {
        (*env)->ExceptionClear(env);
        (*env)->DeleteLocalRef(env, cls);
        return 0;
    }
    text = (*env)->NewByteArray(env, bytes);
    if (text) (*env)->SetByteArrayRegion(env, text, 0, bytes, (const jbyte *)utf8);
    array = text ? (*env)->CallStaticObjectMethod(env, cls, method, text, width, height, (jint)foreground) : NULL;
    if ((*env)->ExceptionCheck(env)) {
        (*env)->ExceptionClear(env);
        array = NULL;
    }
    if (array && (*env)->GetArrayLength(env, array) >= width * height) {
        src = (*env)->GetIntArrayElements(env, array, NULL);
        if (src) {
            for (int y = 0; y < height; ++y) {
                unsigned *dst = pixels + (size_t)y * pitch;
                for (int x = 0; x < width; ++x) {
                    unsigned pixel = (unsigned)src[y * width + x];
                    if (pixel & 0xff000000u) dst[x] = pixel | 0xff000000u;
                }
            }
            (*env)->ReleaseIntArrayElements(env, array, src, JNI_ABORT);
        }
    }
    if (array) (*env)->DeleteLocalRef(env, array);
    if (text) (*env)->DeleteLocalRef(env, text);
    (*env)->DeleteLocalRef(env, cls);
    return array != NULL;
}

static int mask_ink(const unsigned char *mask, int w, int h) {
    int ink = 0;
    if (!mask) return 0;
    for (int i = 0; i < w * h; ++i) if (mask[i] >= 128) ++ink;
    return ink;
}

static void blit(unsigned *pixels, int pitch, int width, int height,
                 unsigned char *mask, int w, int h, int x0, int y0, unsigned foreground) {
    for (int y = y0 < 0 ? -y0 : 0; y < h && y0 + y < height; ++y) {
        unsigned *dst = pixels + (size_t)(y0 + y) * pitch;
        for (int x = x0 < 0 ? -x0 : 0; x < w && x0 + x < width; ++x)
            if (mask[(size_t)y * w + x] >= 128) dst[x0 + x] = foreground;
    }
}

int nc_font_draw(void *handle, const char *utf8, int bytes, unsigned *pixels,
                 int pitch, int width, int height, unsigned foreground) {
    Font *font = handle;
    const unsigned char *s, *end;
    int base, mark = 0, glyph, w = 0, h = 0, x0, y0, advance;
    float scale;
    Face *face;
    unsigned char *mask;
    if (!font || !utf8 || bytes < 1 || bytes > 65535 || !pixels || pitch < width ||
        width < 1 || width > 1024 || height < 1 || height > 512) return 0;
    s = (const unsigned char *)utf8;
    end = s + bytes;
    base = scalar(&s, end);
    if (base < 0) return 0;
    while (s < end) {
        int c = scalar(&s, end);
        if (c < 0) return 0;
        if (!mark && c >= 0x300 && c <= 0x36f) mark = c;
    }
    face = choose_face(font, base, &glyph);
    if (!glyph) return android_draw(utf8, bytes, pixels, pitch, width, height, foreground);
    scale = face->scale;
    mask = stbtt_GetGlyphBitmap(&face->face, scale, scale, glyph, &w, &h, &x0, &y0);
    if (!mask_ink(mask, w, h)) {
        if (mask) stbtt_FreeBitmap(mask, NULL);
        return android_draw(utf8, bytes, pixels, pitch, width, height, foreground);
    }
    if (mask && (w > width || h > height)) {
        float fit = 1.0f;
        if (w > width) fit = (float)width / (float)w;
        if (h > height && (float)height / (float)h < fit) fit = (float)height / (float)h;
        stbtt_FreeBitmap(mask, NULL);
        scale *= fit;
        mask = stbtt_GetGlyphBitmap(&face->face, scale, scale, glyph, &w, &h, &x0, &y0);
    }
    if (!mask) {
        if (w && h) return 0;
    } else {
        stbtt_GetGlyphHMetrics(&face->face, glyph, &advance, NULL);
        x0 += (int)floor((width - advance * scale) * 0.5f + 0.5f);
        y0 += face->baseline;
        blit(pixels, pitch, width, height, mask, w, h, x0, y0, foreground);
        stbtt_FreeBitmap(mask, NULL);
    }
    if (mark) {
        int mark_glyph = stbtt_FindGlyphIndex(&face->face, mark);
        if (!mark_glyph) mark_glyph = stbtt_FindGlyphIndex(&font->primary.face, mark);
        if (mark_glyph) {
            Face *mark_face = stbtt_FindGlyphIndex(&face->face, mark) ? face : &font->primary;
            mask = stbtt_GetGlyphBitmap(&mark_face->face, mark_face->scale, mark_face->scale,
                                        mark_glyph, &w, &h, &x0, &y0);
            if (mask) {
                x0 = (width - w) / 2;
                y0 += mark_face->baseline;
                blit(pixels, pitch, width, height, mask, w, h, x0, y0, foreground);
                stbtt_FreeBitmap(mask, NULL);
            }
        }
    }
    return 1;
}
