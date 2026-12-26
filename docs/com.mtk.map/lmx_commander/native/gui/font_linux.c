// System fonts for the SDL window. No font or display dependency in the TTY.
#include "font.h"
#include <fontconfig/fontconfig.h>
#include <ft2build.h>
#include FT_FREETYPE_H
#include <hb-ft.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>

typedef struct {
    FT_Face face;
    hb_font_t *shaper;
} Face;

typedef struct {
    FT_Library library;
    hb_buffer_t *buffer;
    Face primary, fallback[8];
    unsigned next;
    int pixels, baseline;
} Font;

static void release_face(Face *item) {
    if (item->shaper) hb_font_destroy(item->shaper);
    if (item->face) FT_Done_Face(item->face);
    item->face = NULL;
    item->shaper = NULL;
}

void nc_font_close(void *handle) {
    Font *font = handle;
    if (!font) return;
    release_face(&font->primary);
    for (unsigned i=0; i<8; i++) release_face(&font->fallback[i]);
    if (font->buffer) hb_buffer_destroy(font->buffer);
    if (font->library) FT_Done_FreeType(font->library);
    free(font);
}

// Fontconfig substitutes a default for unknown names. Let the document try
// its next family instead. Only the generic "monospace" permits substitution.
static int family_matches(FcPattern *match, const char *name) {
    if (!name || !strcmp(name,"monospace")) return 1;
    FcChar8 *family;
    for (int i=0; FcPatternGetString(match, FC_FAMILY, i, &family)==FcResultMatch; i++)
        if (!FcStrCmpIgnoreCase(family,(const FcChar8 *)name)) return 1;
    return 0;
}

static FT_Face match_face(Font *font, const char *name, FcCharSet *needed) {
    FcPattern *request = FcPatternCreate();
    FcPattern *match = NULL;
    FT_Face face = NULL;
    FcResult result;
    if (!request) return NULL;
    if (name) FcPatternAddString(request, FC_FAMILY, (const FcChar8 *)name);
    if (needed) FcPatternAddCharSet(request, FC_CHARSET, needed);
    FcPatternAddDouble(request, FC_PIXEL_SIZE, font->pixels);
    if (FcConfigSubstitute(NULL, request, FcMatchPattern)) {
        FcDefaultSubstitute(request);
        match = FcFontMatch(NULL, request, &result);
    }
    FcPatternDestroy(request);
    if (match) {
        FcChar8 *file;
        int index = 0;
        FcPatternGetInteger(match, FC_INDEX, 0, &index);
        if (family_matches(match,name) &&
            FcPatternGetString(match, FC_FILE, 0, &file)==FcResultMatch &&
            FT_New_Face(font->library, (const char *)file, index, &face)) face = NULL;
        FcPatternDestroy(match);
    }
    return face;
}

static int fixed_advance(FT_Face face) {
    FT_Pos advance = 0;
    for (const char *s="AiW.0"; *s; ++s) {
        FT_UInt id = FT_Get_Char_Index(face, *s);
        if (!id || FT_Load_Glyph(face,id,FT_LOAD_NO_HINTING)) return 0;
        FT_Pos width = face->glyph->advance.x;
        if (width<=0 || (advance && advance!=width)) return 0;
        advance = width;
    }
    return (int)((advance+63)/64);
}

void *nc_font_open(const char *family, int requested_px, int *cell_width, int *cell_height) {
    if (!family || !*family || !cell_width || !cell_height ||
        requested_px<1 || requested_px>512) return NULL;
    Font *font = calloc(1,sizeof *font);
    if (!font || FT_Init_FreeType(&font->library)) goto fail;
    font->pixels = requested_px;
    FT_Face face = font->primary.face = match_face(font,family,NULL);
    if (!face) goto fail;
    // requested_px measures a whole line, whereas FT measures the em square.
    int px = requested_px;
    if (face->height>0 && face->units_per_EM)
        px = (requested_px*face->units_per_EM + face->height/2)/face->height;
    if (px<1) px = 1;
    if (px>1024 || FT_Set_Pixel_Sizes(face,0,px)) goto fail;
    int advance = fixed_advance(face);
    if (advance<1 || advance>512) goto fail;
    font->pixels = px;
    font->primary.shaper = hb_ft_font_create_referenced(face);
    font->buffer = hb_buffer_create();
    if (!font->primary.shaper || !font->buffer) goto fail;
    *cell_width = (advance+1)&~1;
    *cell_height = (requested_px+1)&~1;
    FT_Size_Metrics m = face->size->metrics;
    font->baseline = (*cell_height + (m.ascender+m.descender)/64)/2;
    return font;
fail:
    nc_font_close(font);
    return NULL;
}

// Use one face for the cluster so combining marks retain their offsets.
static int visible(unsigned ch) {
    return ch!=0x200c && ch!=0x200d && !(ch>=0xfe00 && ch<=0xfe0f) &&
           !(ch>=0xe0100 && ch<=0xe01ef);
}
static int covers(FT_Face face, hb_glyph_info_t *chars, unsigned count) {
    if (!face) return 0;
    for (unsigned i=0; i<count; ++i) {
        unsigned ch = chars[i].codepoint;
        if (visible(ch) && !FT_Get_Char_Index(face,ch)) return 0;
    }
    return 1;
}
static Face *choose(Font *font) {
    unsigned count;
    hb_glyph_info_t *chars = hb_buffer_get_glyph_infos(font->buffer,&count);
    if (covers(font->primary.face,chars,count)) return &font->primary;
    for (unsigned i=0; i<8; i++)
        if (covers(font->fallback[i].face,chars,count)) return &font->fallback[i];
    FcCharSet *set = FcCharSetCreate();
    if (!set) return NULL;
    for (unsigned i=0; i<count; ++i)
        if (visible(chars[i].codepoint)) FcCharSetAddChar(set,chars[i].codepoint);
    FT_Face face = match_face(font,NULL,set);
    FcCharSetDestroy(set);
    if (!face) return NULL;
    if (!covers(face,chars,count) ||
        (FT_Set_Pixel_Sizes(face,0,font->pixels) &&
         (!face->num_fixed_sizes || FT_Select_Size(face,0)))) {
        FT_Done_Face(face);
        return NULL;
    }
    Face *item = &font->fallback[font->next++%8];
    release_face(item);
    item->face = face;
    item->shaper = hb_ft_font_create_referenced(face);
    if (!item->shaper) { release_face(item); return NULL; }
    return item;
}

// FreeType's BGRA strikes already contain premultiplied colors. Gray and
// monochrome bitmaps are coverage masks for the cell's foreground color.
static unsigned composite(unsigned bg, unsigned fg, const unsigned char *p,
                          unsigned x, unsigned mode) {
    unsigned alpha, result = 0xff000000u;
    if (mode==FT_PIXEL_MODE_BGRA) {
        p += x*4;
        alpha = p[3];
    } else if (mode==FT_PIXEL_MODE_GRAY) alpha = p[x];
    else if (mode==FT_PIXEL_MODE_MONO) alpha = (p[x/8] & (128u>>(x%8))) ? 255 : 0;
    else return bg;
    for (unsigned k=0; k<3; ++k) {
        unsigned src = mode==FT_PIXEL_MODE_BGRA ? p[k]*255u : ((fg>>(8*k))&255)*alpha;
        unsigned dst = ((bg>>(8*k))&255)*(255-alpha);
        result |= ((src+dst+127)/255)<<(8*k);
    }
    return result;
}

int nc_font_draw(void *handle, const char *utf8, int bytes, unsigned *pixels,
                 int pitch, int width, int height, unsigned foreground) {
    Font *font = handle;
    if (!font || !utf8 || bytes<1 || bytes>65535 || !pixels || pitch<width ||
        width<1 || width>1024 || height<1 || height>512) return 0;
    hb_buffer_t *buffer = font->buffer;
    hb_buffer_reset(buffer);
    // Keep an actual U+FFFD distinct from an ill-formed input sequence.
    hb_buffer_set_replacement_codepoint(buffer,0x110000);
    hb_buffer_add_utf8(buffer,utf8,bytes,0,bytes);
    unsigned length;
    hb_glyph_info_t *text = hb_buffer_get_glyph_infos(buffer,&length);
    if (!text || !length) return 0;
    for (unsigned i=0; i<length; ++i)
        if (text[i].codepoint>0x10ffff) return 0;
    Face *item = choose(font);
    if (!item) {
        item = &font->primary;
        hb_buffer_reset(buffer);
        hb_buffer_add_utf8(buffer,"\xef\xbf\xbd",3,0,3);
    }
    hb_buffer_guess_segment_properties(buffer);
    hb_shape(item->shaper,buffer,NULL,0);
    unsigned count;
    hb_glyph_info_t *info = hb_buffer_get_glyph_infos(buffer,&count);
    hb_glyph_position_t *pos = hb_buffer_get_glyph_positions(buffer,NULL);
    if (!count || !info || !pos) return 0;
    long long advance = 0, pen = 0;
    for (unsigned i=0; i<count; ++i) advance += pos[i].x_advance;
    FT_Face face = item->face;
    // A color emoji font may only offer a large fixed-size bitmap.
    double scale = advance>64*width ? (64.0*width)/advance : 1.0;
    if (face->size->metrics.y_ppem*scale>height)
        scale = (double)height/face->size->metrics.y_ppem;
    double origin = (width-advance*scale/64)/2;
    for (unsigned i=0; i<count; ++i) {
        if (FT_Load_Glyph(face,info[i].codepoint,FT_LOAD_RENDER|FT_LOAD_COLOR)) return 0;
        FT_GlyphSlot glyph = face->glyph;
        FT_Bitmap bm = glyph->bitmap;
        int x0 = (int)(origin + ((pen+pos[i].x_offset)/64.0+glyph->bitmap_left)*scale+0.5);
        int y0 = font->baseline - (int)((glyph->bitmap_top+pos[i].y_offset/64.0)*scale+0.5);
        pen += pos[i].x_advance;
        for (int y=y0<0 ? 0:y0; y<height; ++y) {
            unsigned sy = (unsigned)((y-y0)/scale);
            if (sy>=bm.rows) break;
            const unsigned char *src = bm.buffer+(ptrdiff_t)sy*bm.pitch;
            unsigned *dst = pixels+(size_t)y*pitch;
            for (int x=x0<0 ? 0:x0; x<width; ++x) {
                unsigned sx = (unsigned)((x-x0)/scale);
                if (sx>=bm.width) break;
                dst[x] = composite(dst[x],foreground,src,sx,bm.pixel_mode);
            }
        }
    }
    return 1;
}
