// System fonts for the SDL window. No font or display dependency in the TTY.
#include "font.h"
#include "fallback_glyphs.h"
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

// Verify monospacing in design metrics, then use the same grid-fitted
// advance for the cell, the shaper and the bitmap.
#define NC_HINT FT_LOAD_TARGET_MONO
static int fixed_advance(FT_Face face) {
    FT_Pos advance = 0;
    for (const char *s="AiW.0"; *s; ++s) {
        FT_UInt id = FT_Get_Char_Index(face, *s);
        if (!id || FT_Load_Glyph(face,id,FT_LOAD_NO_HINTING)) return 0;
        FT_Pos width = face->glyph->advance.x;
        if (width<=0 || (advance && advance!=width)) return 0;
        advance = width;
    }
    if (FT_Load_Char(face, '0', NC_HINT)) return 0;
    return (int)((face->glyph->advance.x+63)/64);
}

void *nc_font_open(const char *family, int requested_px, int *cell_width, int *cell_height) {
    if (!family || !*family || !cell_width || !cell_height ||
        requested_px<1 || requested_px>512) return NULL;
    Font *font = calloc(1,sizeof *font);
    if (!font || FT_Init_FreeType(&font->library)) goto fail;
    // The picker tries odd heights too. Fit the outline to the actual cell.
    requested_px = (requested_px+1)&~1;
    font->pixels = requested_px;
    FT_Face face = match_face(font,family,NULL);
#ifdef NC_FONT_FALLBACK_TTF
    // Preserve the document's family order. Only the last, generic
    // request may use the embedded font when Fontconfig has no match.
    if (!face && !strcmp(family,"monospace")) {
        static const unsigned char mono[] = {
#include <nc_font_ttf.inc>
        };
        if (FT_New_Memory_Face(font->library,mono,sizeof mono,0,&face)) goto fail;
    }
#endif
    if (!face) goto fail;
    font->primary.face = face;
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
    hb_ft_font_set_load_flags(font->primary.shaper,NC_HINT);
    *cell_width = (advance+1)&~1;
    *cell_height = requested_px;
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
    hb_ft_font_set_load_flags(item->shaper,NC_HINT);
    return item;
}

// Text uses only the two palette colours. Some bitmap fonts supply a
// grayscale strike even when we request a monochrome outline.
static unsigned glyph_pixel(unsigned bg, unsigned fg, const unsigned char *p,
                            unsigned x, unsigned mode) {
    if (mode==FT_PIXEL_MODE_MONO) return (p[x/8] & (128u>>(x%8))) ? fg : bg;
    if (mode==FT_PIXEL_MODE_GRAY) return p[x]>=128 ? fg : bg;
    if (mode!=FT_PIXEL_MODE_BGRA) return bg;
    // Preserve the actual colour of an emoji, with a binary outline.
    // BGRA strikes are premultiplied. Never interpolate with the cell.
    p += x*4;
    if (p[3]<128) return bg;
    if (p[3]==255) return 0xff000000u | (p[2]<<16) | (p[1]<<8) | p[0];
    unsigned result = 0xff000000u;
    for (unsigned k=0; k<3; ++k)
        result |= ((255u*p[k]+p[3]/2)/p[3])<<(8*k);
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
        if (nc_fallback_draw(utf8,bytes,pixels,pitch,width,height,foreground)) return 1;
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
    FT_Int32 flags = FT_LOAD_RENDER | FT_LOAD_COLOR | NC_HINT;
    for (unsigned i=0; i<count; ++i) {
        if (FT_Load_Glyph(face,info[i].codepoint,flags)) return 0;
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
                dst[x] = glyph_pixel(dst[x],foreground,src,sx,bm.pixel_mode);
            }
        }
    }
    return 1;
}
