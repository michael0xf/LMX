// DirectWrite is built with the Windows SDK once. Commander calls only the
// three exported C procedures, on its drawing thread, in physical pixels.
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#define NC_FONT_BUILD
/* MinGW-w64 of Ubuntu 22.04 declares the locale names of Vista and later only when asked. */
#ifndef _WIN32_WINNT
#define _WIN32_WINNT 0x0A00
#endif
#include "font.h"
#include "fallback_glyphs.h"
#include <windows.h>
#include <dwrite.h>
#include <math.h>
#include <new>
#include <initializer_list>
#include <stdlib.h>
#include <wchar.h>

namespace {
template<class T> struct Local {
    T *p;
    Local() : p(nullptr) {}
    Local(const Local &) = delete;
    Local &operator=(const Local &) = delete;
    ~Local() { if (p) p->Release(); }
};

struct Cell {
    unsigned *bits;
    int pitch, width, height;
    unsigned color;
    const char *text;
    int bytes;
};

// DirectWrite shapes the whole cluster and dispatches each fallback run
// with the appropriate font face. No HDC, device DPI or pixel order leaks
// into the font ABI. Use one binary sample per pixel.
struct Font final : IDWriteTextRenderer {
    LONG refs = 1;
    Local<IDWriteFactory> factory;
    Local<IDWriteTextFormat> format;
    float baseline = 0;
    BYTE *mask = nullptr;
    UINT32 capacity = 0;
    ~Font() { free(mask); }

    HRESULT STDMETHODCALLTYPE QueryInterface(REFIID id, void **out) override {
        if (!out) return E_POINTER;
        *out = nullptr;
        if (IsEqualIID(id, __uuidof(IUnknown)) ||
            IsEqualIID(id, __uuidof(IDWritePixelSnapping)) ||
            IsEqualIID(id, __uuidof(IDWriteTextRenderer))) {
            *out = static_cast<IDWriteTextRenderer *>(this);
            AddRef();
            return S_OK;
        }
        return E_NOINTERFACE;
    }
    ULONG STDMETHODCALLTYPE AddRef() override { return InterlockedIncrement(&refs); }
    ULONG STDMETHODCALLTYPE Release() override {
        ULONG n = InterlockedDecrement(&refs);
        if (!n) delete this;
        return n;
    }
    HRESULT STDMETHODCALLTYPE GetCurrentTransform(void *, DWRITE_MATRIX *m) override {
        *m = DWRITE_MATRIX{1, 0, 0, 1, 0, 0};
        return S_OK;
    }
    HRESULT STDMETHODCALLTYPE GetPixelsPerDip(void *, FLOAT *n) override {
        *n = 1;
        return S_OK;
    }
    HRESULT STDMETHODCALLTYPE IsPixelSnappingDisabled(void *, BOOL *off) override {
        *off = FALSE;
        return S_OK;
    }
    HRESULT STDMETHODCALLTYPE DrawInlineObject(void *, FLOAT, FLOAT, IDWriteInlineObject *,
                                               BOOL, BOOL, IUnknown *) override { return E_NOTIMPL; }
    HRESULT STDMETHODCALLTYPE DrawUnderline(void *, FLOAT, FLOAT, const DWRITE_UNDERLINE *,
                                            IUnknown *) override { return E_NOTIMPL; }
    HRESULT STDMETHODCALLTYPE DrawStrikethrough(void *, FLOAT, FLOAT,
                                                const DWRITE_STRIKETHROUGH *,
                                                IUnknown *) override { return E_NOTIMPL; }

    HRESULT STDMETHODCALLTYPE DrawGlyphRun(void *ctx, FLOAT x, FLOAT y, DWRITE_MEASURING_MODE mode,
            const DWRITE_GLYPH_RUN *run, const DWRITE_GLYPH_RUN_DESCRIPTION *, IUnknown *) override {
        Cell &cell = *static_cast<Cell *>(ctx);
        /* DirectWrite has already tried the system cascade. Index zero
           is .notdef; preserve ordinary missing text outside the UI set. */
        for (UINT32 i = 0; i < run->glyphCount; ++i)
            if (!run->glyphIndices[i] &&
                nc_fallback_draw(cell.text, cell.bytes, cell.bits, cell.pitch, cell.width,
                                 cell.height, cell.color)) return S_OK;
        Local<IDWriteGlyphRunAnalysis> analysis;
        HRESULT hr = factory.p->CreateGlyphRunAnalysis(run, 1, nullptr,
            DWRITE_RENDERING_MODE_ALIASED, mode, floorf(x + 0.5f), floorf(y + 0.5f), &analysis.p);
        if (FAILED(hr)) return hr;
        const DWRITE_TEXTURE_TYPE aa = DWRITE_TEXTURE_ALIASED_1x1;
        RECT r = {};
        hr = analysis.p->GetAlphaTextureBounds(aa, &r);
        if (FAILED(hr)) return hr;
        if (r.left < 0) r.left = 0;
        if (r.top < 0) r.top = 0;
        if (r.right > cell.width) r.right = cell.width;
        if (r.bottom > cell.height) r.bottom = cell.height;
        if (r.left >= r.right || r.top >= r.bottom) return S_OK;
        UINT32 count = (r.right - r.left) * (r.bottom - r.top);
        if (count > capacity) {
            BYTE *room = static_cast<BYTE *>(realloc(mask, count));
            if (!room) return E_OUTOFMEMORY;
            mask = room;
            capacity = count;
        }
        hr = analysis.p->CreateAlphaTexture(aa, &r, mask, count);
        if (FAILED(hr)) return hr;
        const BYTE *coverage = mask;
        for (LONG row = r.top; row < r.bottom; ++row) {
            unsigned *out = cell.bits + size_t(row) * cell.pitch;
            for (LONG col = r.left; col < r.right; ++col)
                if (*coverage++) out[col] = cell.color;
        }
        return S_OK;
    }

    bool choose(IDWriteFontCollection *fonts, const WCHAR *family, int target, int *w, int *h) {
        UINT32 index = 0;
        BOOL found = FALSE;
        Local<IDWriteFontFamily> group;
        Local<IDWriteFont> regular;
        Local<IDWriteFontFace> face;
        if (FAILED(fonts->FindFamilyName(family, &index, &found)) || !found ||
            FAILED(fonts->GetFontFamily(index, &group.p)) ||
            FAILED(group.p->GetFirstMatchingFont(DWRITE_FONT_WEIGHT_NORMAL,
                DWRITE_FONT_STRETCH_NORMAL, DWRITE_FONT_STYLE_NORMAL, &regular.p)) ||
            FAILED(regular.p->CreateFontFace(&face.p))) return false;

        const UINT32 sample[] = {'A', 'i', 'W', '.', '0'};
        UINT16 glyphs[5];
        DWRITE_GLYPH_METRICS advances[5];
        if (FAILED(face.p->GetGlyphIndices(sample, 5, glyphs)) ||
            FAILED(face.p->GetDesignGlyphMetrics(glyphs, 5, advances, FALSE))) return false;
        UINT32 advance = advances[0].advanceWidth;
        for (int i = 0; i < 5; ++i)
            if (!glyphs[i] || !advance || advances[i].advanceWidth != advance) return false;
        DWRITE_FONT_METRICS m;
        face.p->GetMetrics(&m);
        int line = m.ascent + m.descent + (m.lineGap > 0 ? m.lineGap : 0);
        if (line <= 0 || !m.designUnitsPerEm) return false;
        float scale = float(target) / line;
        float em = scale * m.designUnitsPerEm;
        if (scale * advance > 512) return false;
        WCHAR locale[LOCALE_NAME_MAX_LENGTH];
        const WCHAR *language = GetUserDefaultLocaleName(locale, LOCALE_NAME_MAX_LENGTH) ? locale : L"en-US";
        if (FAILED(factory.p->CreateTextFormat(family, fonts, DWRITE_FONT_WEIGHT_NORMAL,
                DWRITE_FONT_STYLE_NORMAL, DWRITE_FONT_STRETCH_NORMAL, em, language, &format.p))) return false;
        *w = (int((target * advance + line - 1) / line) + 1) & ~1;
        *h = target;
        baseline = (*h + scale * (m.ascent - m.descent)) * 0.5f;
        return true;
    }
};
}

void *nc_font_open(const char *family, int requested_px, int *width, int *height) {
    if (!family || !*family || !width || !height || requested_px < 1 || requested_px > 512) return nullptr;
    requested_px = (requested_px + 1) & ~1;
    WCHAR name[256];
    if (!MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, family, -1, name, 256)) return nullptr;
    Font *font = new (std::nothrow) Font;
    if (!font) return nullptr;
    Local<IDWriteFontCollection> fonts;
    if (SUCCEEDED(DWriteCreateFactory(DWRITE_FACTORY_TYPE_SHARED, __uuidof(IDWriteFactory),
            reinterpret_cast<IUnknown **>(&font->factory.p))) &&
        SUCCEEDED(font->factory.p->GetSystemFontCollection(&fonts.p, FALSE))) {
        if (!_wcsicmp(name, L"monospace")) {
            for (const WCHAR *f : {L"Consolas", L"Cascadia Mono", L"Lucida Console", L"Courier New"})
                if (font->choose(fonts.p, f, requested_px, width, height)) return font;
        } else if (font->choose(fonts.p, name, requested_px, width, height)) return font;
    }
    font->Release();
    return nullptr;
}

void nc_font_close(void *handle) {
    if (handle) static_cast<Font *>(handle)->Release();
}

int nc_font_draw(void *handle, const char *utf8, int bytes, unsigned *pixels,
                 int pitch, int width, int height, unsigned foreground) {
    if (!handle || !utf8 || bytes < 1 || bytes > 65535 || !pixels || width < 1 ||
        width > 1024 || height < 1 || height > 512 || pitch < width) return 0;
    Font &font = *static_cast<Font *>(handle);
    WCHAR small[32];
    WCHAR *text = bytes <= 32 ? small : new (std::nothrow) WCHAR[bytes];
    if (!text) return 0;
    int length = MultiByteToWideChar(CP_UTF8, MB_ERR_INVALID_CHARS, utf8, bytes, text, bytes);
    Local<IDWriteTextLayout> layout;
    bool ok = length > 0 && SUCCEEDED(font.factory.p->CreateTextLayout(text, length,
        font.format.p, float(width), float(height), &layout.p));
    if (text != small) delete[] text;
    if (!ok || FAILED(layout.p->SetWordWrapping(DWRITE_WORD_WRAPPING_NO_WRAP))) return 0;
    DWRITE_TEXT_METRICS m;
    DWRITE_LINE_METRICS line;
    UINT32 count;
    if (FAILED(layout.p->GetMetrics(&m)) ||
        FAILED(layout.p->GetLineMetrics(&line, 1, &count)) || count != 1) return 0;
    Cell cell = {pixels, pitch, width, height, foreground, utf8, bytes};
    float x = (width - m.widthIncludingTrailingWhitespace) * 0.5f;
    return SUCCEEDED(layout.p->Draw(&cell, &font, x, font.baseline - line.baseline));
}
