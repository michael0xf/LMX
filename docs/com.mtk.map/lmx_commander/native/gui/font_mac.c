/* Core Text draws one UTF-8 cluster, including any automatic fallback runs.
   Keep its bitmap private; a subrectangle of the SDL buffer may end on the
   last row of the window and has no writable padding after the last pixel. */
#include "font.h"
#include "fallback_glyphs.h"
#include <CoreFoundation/CoreFoundation.h>
#include <CoreGraphics/CoreGraphics.h>
#include <CoreText/CoreText.h>
#include <math.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    CTFontRef face;
    CFDictionaryRef attributes;
    CGContextRef canvas;
    CGFloat baseline;
    int w, h;
} MacFont;

static CTFontRef lookup(CFStringRef family, CGFloat size) {
    if (CFStringCompare(family, CFSTR("monospace"), kCFCompareCaseInsensitive) == kCFCompareEqualTo)
        return CTFontCreateUIFontForLanguage(kCTFontUIFontUserFixedPitch, size, NULL);
    const void *keys[] = { kCTFontFamilyNameAttribute };
    const void *values[] = { family };
    CFDictionaryRef attrs = CFDictionaryCreate(NULL, keys, values, 1,
        &kCFTypeDictionaryKeyCallBacks, &kCFTypeDictionaryValueCallBacks);
    if (!attrs) return NULL;
    CTFontDescriptorRef desc = CTFontDescriptorCreateWithAttributes(attrs);
    CFRelease(attrs);
    if (!desc) return NULL;
    CTFontRef font = CTFontCreateWithFontDescriptor(desc, size, NULL);
    CFRelease(desc);
    if (!font) return NULL;
    /* An unknown family otherwise silently selects the system font and
       suppresses the remaining choices in the LMX document. */
    CFStringRef actual = CTFontCopyFamilyName(font);
    int found = actual && CFStringCompare(actual, family, kCFCompareCaseInsensitive) == kCFCompareEqualTo;
    if (actual) CFRelease(actual);
    if (!found) {
        CFRelease(font);
        return NULL;
    }
    return font;
}

void nc_font_close(void *handle) {
    MacFont *f = handle;
    if (!f) return;
    if (f->canvas) CGContextRelease(f->canvas);
    if (f->attributes) CFRelease(f->attributes);
    if (f->face) CFRelease(f->face);
    free(f);
}

static int even_extent(CGFloat value) {
    if (!isfinite(value) || value <= 0 || value > 512) return 0;
    return ((int)ceil(value) + 1) & ~1;
}

void *nc_font_open(const char *family, int requested_px, int *width, int *height) {
    if (!family || !*family || !width || !height || requested_px < 1 || requested_px > 512) return NULL;
    CFStringRef name = CFStringCreateWithCString(NULL, family, kCFStringEncodingUTF8);
    if (!name) return NULL;
    CTFontRef original = lookup(name, requested_px);
    CFRelease(name);
    if (!original) return NULL;
    CGFloat line = CTFontGetAscent(original) + CTFontGetDescent(original) + fmax(0, CTFontGetLeading(original));
    CTFontRef face = NULL;
    if (line > 0 && isfinite(line))
        face = CTFontCreateCopyWithAttributes(original, requested_px * CTFontGetSize(original) / line,
                                               NULL, NULL);
    CFRelease(original);
    if (!face) return NULL;
    MacFont *f = calloc(1, sizeof *f);
    if (!f) {
        CFRelease(face);
        return NULL;
    }
    f->face = face;
    const UniChar sample[] = {'A','i','W','.','0'};
    CGGlyph glyphs[5];
    CGSize advances[5];
    if (!CTFontGetGlyphsForCharacters(face, sample, glyphs, 5)) goto fail;
    CTFontGetAdvancesForGlyphs(face, kCTFontOrientationHorizontal, glyphs, advances, 5);
    for (int i = 0; i < 5; ++i)
        if (!glyphs[i] || fabs(advances[i].width - advances[0].width) > 1.0 / 64) goto fail;
    f->w = even_extent(advances[0].width);
    f->h = even_extent(requested_px);
    if (!f->w || !f->h) goto fail;

    /* A Quartz bitmap's drawing coordinates start at the bottom left. */
    f->baseline = round((f->h - CTFontGetAscent(face) + CTFontGetDescent(face)) / 2);
    const void *keys[] = { kCTFontAttributeName, kCTForegroundColorFromContextAttributeName };
    const void *values[] = { face, kCFBooleanTrue };
    f->attributes = CFDictionaryCreate(NULL, keys, values, 2, &kCFTypeDictionaryKeyCallBacks,
                                        &kCFTypeDictionaryValueCallBacks);
    if (!f->attributes) goto fail;
    CGColorSpaceRef rgb = CGColorSpaceCreateDeviceRGB();
    if (!rgb) goto fail;
    f->canvas = CGBitmapContextCreate(NULL, 2 * f->w, f->h, 8, 0, rgb,
        kCGBitmapByteOrder32Host | kCGImageAlphaPremultipliedFirst);
    CGColorSpaceRelease(rgb);
    if (!f->canvas) goto fail;
    CGContextSetShouldAntialias(f->canvas, false);
    CGContextSetShouldSmoothFonts(f->canvas, false);
    *width = f->w;
    *height = f->h;
    return f;
fail:
    nc_font_close(f);
    return NULL;
}

/* Core Text can return a visible LastResort box instead of glyph zero.
   Inspect the resolved runs, not the primary face, to keep its cascade. */
static int missing_symbol(CTLineRef line) {
    CFArrayRef runs = CTLineGetGlyphRuns(line);
    for (CFIndex i = 0; i < CFArrayGetCount(runs); ++i) {
        CTRunRef run = CFArrayGetValueAtIndex(runs, i);
        if (!CTRunGetGlyphCount(run)) continue;
        CGGlyph glyph;
        CTRunGetGlyphs(run, CFRangeMake(0, 1), &glyph);
        if (!glyph) return 1;
        CTFontRef font = CFDictionaryGetValue(CTRunGetAttributes(run), kCTFontAttributeName);
        CFStringRef name = font ? CTFontCopyPostScriptName(font) : NULL;
        if (name) {
            int missing = CFStringHasSuffix(name, CFSTR("LastResort"));
            CFRelease(name);
            if (missing) return 1;
        }
    }
    return !CTLineGetGlyphCount(line);
}

int nc_font_draw(void *handle, const char *utf8, int bytes, unsigned *pixels,
                 int pitch, int width, int height, unsigned foreground) {
    MacFont *f = handle;
    if (!f || !utf8 || bytes < 1 || bytes > 65535 || !pixels || width < 1 ||
        width > 1024 || height != f->h || pitch < width) return 0;
    /* A single page symbol can occupy a wide navigation button. The
       private bitmap only holds a two-cell cluster; centre it in the slot. */
    if (width > 2 * f->w) {
        pixels += (width - 2 * f->w) / 2;
        width = 2 * f->w;
    }
    CFStringRef text = CFStringCreateWithBytes(NULL, (const UInt8 *)utf8, bytes, kCFStringEncodingUTF8, false);
    if (!text) return 0;
    CFAttributedStringRef attributed = CFAttributedStringCreate(NULL, text, f->attributes);
    CFRelease(text);
    if (!attributed) return 0;
    CTLineRef line = CTLineCreateWithAttributedString(attributed);
    CFRelease(attributed);
    if (!line) return 0;
    if (nc_fallback_find(utf8, bytes) && missing_symbol(line)) {
        CFRelease(line);
        return nc_fallback_draw(utf8, bytes, pixels, pitch, width, height, foreground);
    }

    CGContextRef ctx = f->canvas;
    unsigned *dst = CGBitmapContextGetData(ctx);
    size_t stride = CGBitmapContextGetBytesPerRow(ctx) / sizeof *dst;
    for (int y = 0; y < height; ++y)
        memcpy(dst + y * stride, pixels + (size_t)y * pitch, (size_t)width * sizeof *dst);
    CGContextSaveGState(ctx);
    CGContextClipToRect(ctx, CGRectMake(0, 0, width, height));
    CGContextSetRGBFillColor(ctx, ((foreground >> 16) & 255) / 255.0,
                              ((foreground >> 8) & 255) / 255.0, (foreground & 255) / 255.0, 1);
    /* Menlo metrics fit the cell. Apple Color Emoji and other cascade
       faces can be several cells wide; a centred clip of that outline
       looks like a broken UTF-8 fragment. Scale the run to the cell,
       matching the Linux HarfBuzz path. */
    CGFloat ascent = 0, descent = 0;
    CGFloat advance = CTLineGetTypographicBounds(line, &ascent, &descent, NULL);
    CGFloat scale = 1;
    if (isfinite(advance) && advance > width && advance > 0)
        scale = (CGFloat)width / advance;
    if (isfinite(ascent) && isfinite(descent)) {
        CGFloat text_h = ascent + descent;
        if (text_h > 0 && text_h * scale > height)
            scale = (CGFloat)height / text_h;
    }
    if (!isfinite(scale) || scale <= 0 || scale > 1) scale = 1;
    CGContextSetTextMatrix(ctx, CGAffineTransformIdentity);
    CGContextTranslateCTM(ctx, (width - advance * scale) / 2, f->baseline);
    CGContextScaleCTM(ctx, scale, scale);
    CGContextSetTextPosition(ctx, 0, 0);
    CTLineDraw(line, ctx);
    CFRelease(line);
    CGContextRestoreGState(ctx);
    CGContextFlush(ctx);
    for (int y = 0; y < height; ++y)
        memcpy(pixels + (size_t)y * pitch, dst + y * stride, (size_t)width * sizeof *dst);
    return 1;
}
