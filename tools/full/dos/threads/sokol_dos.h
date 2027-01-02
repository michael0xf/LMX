/* Software Sokol backend for DJGPP. Sokol owns handles, descriptors,
   validation and command streams. SDL3 rasterizes into RGBA32 surfaces.
   Only the two-dimensional programs listed below are accepted. */
#include <SDL3/SDL.h>
#include <limits.h>

enum dos_program { DOS_COLOR, DOS_SGL, DOS_TEXT, DOS_RGB, DOS_PALETTE, DOS_BLIT };
static struct {
    SDL_Surface *screen, *target;
    SDL_Renderer *renderer;
    SDL_Rect viewport;
    _sg_bindings_ptrs_t bind;
    _sg_pipeline_t *pipeline;
    float uniforms[32];
    int rotate;
} sw;

SDL_Surface *lmx_sokol_dos_surface(void) { return sw.screen; }

static void _sg_dos_setup_backend(const sg_desc *desc)
{
    (void)desc;
    _sg.backend = SG_BACKEND_DOS;
    _sg.features.origin_top_left = true;
    _sg.features.draw_base_vertex = true;
    _sg.formats[SG_PIXELFORMAT_RGBA8].sample = true;
    _sg.formats[SG_PIXELFORMAT_RGBA8].filter = true;
    _sg.formats[SG_PIXELFORMAT_RGBA8].render = true;
    _sg.formats[SG_PIXELFORMAT_RGBA8].blend = true;
    _sg.formats[SG_PIXELFORMAT_R8].sample = true;
    _sg.limits.max_image_size_2d = 4096;
    _sg.limits.max_vertex_attrs = 4;
    _sg.limits.max_color_attachments = 1;
    _sg.limits.max_texture_bindings_per_stage = 2;
}

static void _sg_dos_reset_state_cache(void)
{
    memset(&sw.bind, 0, sizeof sw.bind);
    memset(sw.uniforms, 0, sizeof sw.uniforms);
    sw.pipeline = NULL;
    sw.rotate = 0;
}

static void _sg_dos_end_pass(const _sg_attachments_ptrs_t *atts)
{
    (void)atts;
    if (sw.renderer) {
        SDL_FlushRenderer(sw.renderer);
        SDL_DestroyRenderer(sw.renderer);
    }
    if (sw.target && sw.target != sw.screen) SDL_DestroySurface(sw.target);
    sw.target = NULL;
    sw.renderer = NULL;
    _sg_dos_reset_state_cache();
}

static void _sg_dos_discard_backend(void)
{
    _sg_dos_end_pass(NULL);
    SDL_DestroySurface(sw.screen);
    sw.screen = NULL;
}

static void _sg_dos_commit(void)
{
    if (sw.renderer) SDL_FlushRenderer(sw.renderer);
    _sg_dos_reset_state_cache();
}

static sg_resource_state _sg_dos_create_buffer(_sg_buffer_t *buf, const sg_buffer_desc *desc)
{
    if (buf->cmn.size <= 0 || desc->data.size > (size_t)buf->cmn.size) return SG_RESOURCESTATE_FAILED;
    buf->data = _sg_malloc_clear(buf->cmn.size);
    if (desc->data.ptr) memcpy(buf->data, desc->data.ptr, desc->data.size);
    return SG_RESOURCESTATE_VALID;
}

static sg_resource_state _sg_dos_create_image(_sg_image_t *img, const sg_image_desc *desc)
{
    if (desc->width <= 0 || desc->height <= 0 || desc->width > 4096 || desc->height > 4096 ||
        desc->num_mipmaps != 1 || desc->num_slices != 1 || desc->sample_count != 1 ||
        desc->type != SG_IMAGETYPE_2D) return SG_RESOURCESTATE_FAILED;
    if (desc->pixel_format == SG_PIXELFORMAT_RGBA8) img->bpp = 4;
    else if (desc->pixel_format == SG_PIXELFORMAT_R8) img->bpp = 1;
    else return SG_RESOURCESTATE_FAILED;
    size_t n = desc->width * desc->height * img->bpp;
    if (desc->data.size > n) return SG_RESOURCESTATE_FAILED;
    img->data = _sg_malloc_clear(n);
    if (desc->data.ptr) memcpy(img->data, desc->data.ptr, desc->data.size);
    return SG_RESOURCESTATE_VALID;
}

static void _sg_dos_discard_buffer(_sg_buffer_t *buf)
{
    if (buf->data) _sg_free(buf->data);
    buf->data = NULL;
}
static void _sg_dos_discard_image(_sg_image_t *img)
{
    if (img->data) _sg_free(img->data);
    img->data = NULL;
}

static sg_resource_state _sg_dos_create_shader(_sg_shader_t *shd, const sg_shader_desc *desc)
{
    static const char *names[] = {"color", "sgl_shd", "sdtx_shd", "sfb_rgba8", "sfb_palette8", "sfb_render"};
    for (unsigned i = 0; i < SDL_arraysize(names); ++i) {
        char vs[32], fs[32];
        SDL_snprintf(vs, sizeof vs, "dos:%s:vs", names[i]);
        SDL_snprintf(fs, sizeof fs, "dos:%s:fs", names[i]);
        if (desc->vertex_func.source && desc->fragment_func.source &&
            !strcmp(vs, desc->vertex_func.source) && !strcmp(fs, desc->fragment_func.source)) {
            shd->program = i;
            return SG_RESOURCESTATE_VALID;
        }
    }
    SDL_SetError("Unsupported DOS shader program");
    return SG_RESOURCESTATE_FAILED;
}

static sg_resource_state _sg_dos_create_pipeline(_sg_pipeline_t *pip, const sg_pipeline_desc *desc)
{
    if (desc->compute || desc->sample_count != 1 || desc->color_count != 1 ||
        desc->colors[0].pixel_format != SG_PIXELFORMAT_RGBA8 || desc->depth.write_enabled ||
        desc->stencil.enabled || desc->cull_mode != SG_CULLMODE_NONE ||
        !pip->cmn.shader.ptr) return SG_RESOURCESTATE_FAILED;
    for (unsigned i = 0; i < SG_MAX_VERTEX_ATTRIBUTES; ++i) {
        sg_vertex_format f = desc->layout.attrs[i].format;
        if (f != SG_VERTEXFORMAT_INVALID && (i >= 4 ||
            (!(f >= SG_VERTEXFORMAT_FLOAT && f <= SG_VERTEXFORMAT_FLOAT4) &&
             f != SG_VERTEXFORMAT_UBYTE4N && f != SG_VERTEXFORMAT_USHORT2N)))
            return SG_RESOURCESTATE_FAILED;
    }
    return SG_RESOURCESTATE_VALID;
}

static sg_resource_state _sg_dos_create_sampler(_sg_sampler_t *s, const sg_sampler_desc *desc)
{
    (void)desc;
    return s->cmn.max_anisotropy <= 1 ? SG_RESOURCESTATE_VALID : SG_RESOURCESTATE_FAILED;
}

static sg_resource_state _sg_dos_create_view(_sg_view_t *v, const sg_view_desc *desc)
{
    (void)desc;
    if (v->cmn.type != SG_VIEWTYPE_TEXTURE && v->cmn.type != SG_VIEWTYPE_COLORATTACHMENT)
        return SG_RESOURCESTATE_FAILED;
    return v->cmn.img.ref.ptr ? SG_RESOURCESTATE_VALID : SG_RESOURCESTATE_FAILED;
}

/* These descriptors live entirely in the Sokol resource slots. */
static void _sg_dos_discard_pipeline(_sg_pipeline_t *p) { if (sw.pipeline == p) sw.pipeline = NULL; }
static void _sg_dos_discard_shader(_sg_shader_t *s) { s->program = -1; }
static void _sg_dos_discard_view(_sg_view_t *v) { v->cmn.img.ref.ptr = NULL; }
static void _sg_dos_discard_sampler(_sg_sampler_t *s) { memset(&s->cmn, 0, sizeof s->cmn); }

static void _sg_dos_begin_pass(const sg_pass *pass, const _sg_attachments_ptrs_t *atts)
{
    if (atts && atts->num_color_views == 1) {
        _sg_image_t *img = atts->color_views[0]->cmn.img.ref.ptr;
        if (!img || img->bpp != 4) { SDL_SetError("Invalid DOS color attachment"); return; }
        sw.target = SDL_CreateSurfaceFrom(img->cmn.width, img->cmn.height, SDL_PIXELFORMAT_RGBA32,
                                          img->data, img->cmn.width * 4);
    } else {
        int w = pass->swapchain.width, h = pass->swapchain.height;
        if (sw.screen && (sw.screen->w != w || sw.screen->h != h)) {
            SDL_DestroySurface(sw.screen);
            sw.screen = NULL;
        }
        if (!sw.screen) sw.screen = SDL_CreateSurface(w, h, SDL_PIXELFORMAT_RGBA32);
        sw.target = sw.screen;
    }
    if (!sw.target) return;
    sw.renderer = SDL_CreateSoftwareRenderer(sw.target);
    if (!sw.renderer) return;
    sw.viewport = (SDL_Rect){0, 0, sw.target->w, sw.target->h};
    if (pass->action.colors[0].load_action == SG_LOADACTION_CLEAR) {
        sg_color c = pass->action.colors[0].clear_value;
        SDL_SetRenderDrawColorFloat(sw.renderer, c.r, c.g, c.b, c.a);
        SDL_RenderClear(sw.renderer);
    }
}

static void _sg_dos_apply_viewport(int x, int y, int w, int h, bool top)
{
    if (!sw.target) return;
    sw.viewport = (SDL_Rect){x, top ? y : sw.target->h - y - h, w, h};
}

static void _sg_dos_apply_scissor_rect(int x, int y, int w, int h, bool top)
{
    if (!sw.renderer) return;
    SDL_Rect r = {x, top ? y : sw.target->h - y - h, w, h};
    SDL_SetRenderClipRect(sw.renderer, &r);
}

static void _sg_dos_apply_pipeline(_sg_pipeline_t *p)
{
    sw.pipeline = p;
    if (sw.renderer) SDL_SetRenderDrawBlendMode(sw.renderer,
        p->cmn.colors[0].blend.enabled ? SDL_BLENDMODE_BLEND : SDL_BLENDMODE_NONE);
}

static bool _sg_dos_apply_bindings(_sg_bindings_ptrs_t *bnd)
{
    sw.bind = *bnd;
    return sw.renderer && sw.pipeline && sw.pipeline == bnd->pip;
}

static void _sg_dos_apply_uniforms(int slot, const sg_range *data)
{
    if (slot || data->size > sizeof sw.uniforms) { SDL_Unsupported(); return; }
    memcpy(sw.uniforms, data->ptr, data->size);
    if (data->size >= sizeof sw.rotate) memcpy(&sw.rotate, data->ptr, sizeof sw.rotate);
}

static bool sw_span(size_t offset, size_t length, size_t capacity)
{
    return offset <= capacity && length <= capacity - offset;
}

static void _sg_dos_write_buffer_unsealed(_sg_buffer_t *b, const sg_write_buffer_desc *d)
{
    if (sw_span(d->src.offset, d->size, d->src.data.size) && sw_span(d->dst.offset, d->size, b->cmn.size))
        memcpy(b->data + d->dst.offset, (const uint8_t *)d->src.data.ptr + d->src.offset, d->size);
    else SDL_SetError("Invalid Sokol buffer write");
}

static void _sg_dos_write_buffer_transient(_sg_buffer_t *b, const sg_write_buffer_desc *d, bool first)
{
    (void)first;
    _sg_dos_write_buffer_unsealed(b, d);
}

static void _sg_dos_copy_buffer_to_buffer(_sg_buffer_t *src, _sg_buffer_t *dst, const sg_copy_buffer_to_buffer_desc *d)
{
    sg_write_buffer_desc write = { .src = {{ src->data, src->cmn.size }, d->src.offset},
                                   .dst = d->dst, .size = d->size };
    _sg_dos_write_buffer_unsealed(dst, &write);
}

static void _sg_dos_write_image_unsealed(_sg_image_t *img, const sg_write_image_desc *d)
{
    int w = d->size.width, h = d->size.height;
    if (w <= 0 || h <= 0 || d->dst.x < 0 || d->dst.y < 0 || d->dst.mip_level || d->dst.slice ||
        d->dst.x > img->cmn.width - w || d->dst.y > img->cmn.height - h) {
        SDL_SetError("Invalid Sokol image write");
        return;
    }
    size_t bytes = w * img->bpp;
    size_t pitch = d->src.bytes_per_row ? (size_t)d->src.bytes_per_row : bytes;
    size_t pos = d->src.offset;
    for (int row = 0; row < h; ++row) {
        if (!sw_span(pos, bytes, d->src.data.size)) { SDL_SetError("Short Sokol image source"); return; }
        uint8_t *line = img->data + ((row + d->dst.y) * img->cmn.width + d->dst.x) * img->bpp;
        memcpy(line, (const uint8_t *)d->src.data.ptr + pos, bytes);
        if (pitch > SIZE_MAX - pos) return;
        pos += pitch;
    }
}

static void _sg_dos_write_image_transient(_sg_image_t *img, const sg_write_image_desc *d, bool first)
{
    (void)first;
    _sg_dos_write_image_unsealed(img, d);
}

static void _sg_dos_copy_buffer_to_image(_sg_buffer_t *src, _sg_image_t *dst, const sg_copy_buffer_to_image_desc *d)
{
    sg_write_image_desc write = { .src = {{src->data, src->cmn.size}, d->src.offset, d->src.bytes_per_row, 0},
                                  .dst = d->dst, .size = d->size };
    _sg_dos_write_image_unsealed(dst, &write);
}

static void _sg_dos_copy_image_to_image(_sg_image_t *src, _sg_image_t *dst, const sg_copy_image_to_image_desc *d)
{
    if (src->bpp != dst->bpp || d->src.x < 0 || d->src.y < 0 || d->size.width <= 0 || d->size.height <= 0 ||
        d->src.x > src->cmn.width - d->size.width || d->src.y > src->cmn.height - d->size.height) {
        SDL_SetError("Invalid Sokol image copy");
        return;
    }
    int pitch = src->cmn.width * src->bpp;
    sg_write_image_desc write = { .src = {{src->data, pitch * src->cmn.height},
                                    d->src.y * pitch + d->src.x * src->bpp, pitch, 0},
                                  .dst = d->dst, .size = d->size };
    _sg_dos_write_image_unsealed(dst, &write);
}

/* All writes complete synchronously in CPU memory. The Sokol front end
   performs the transition from UNSEALED to VALID after these calls. */
static void _sg_dos_seal_buffer(_sg_buffer_t *b) { SOKOL_ASSERT(b->data); (void)b; }
static void _sg_dos_seal_image(_sg_image_t *i) { SOKOL_ASSERT(i->data); (void)i; }

static SDL_Texture *sw_texture(int program)
{
    _sg_image_t *img = sw.bind.views[0]->cmn.img.ref.ptr;
    if (!img || !img->data) return NULL;
    int w = img->cmn.width, h = img->cmn.height;
    SDL_Texture *tex = SDL_CreateTexture(sw.renderer, SDL_PIXELFORMAT_RGBA32, SDL_TEXTUREACCESS_STATIC, w, h);
    if (!tex) return NULL;
    bool ok;
    if (img->bpp == 4) ok = SDL_UpdateTexture(tex, NULL, img->data, w * 4);
    else {
        _sg_image_t *palette = sw.bind.views[1] ? sw.bind.views[1]->cmn.img.ref.ptr : NULL;
        if (program == DOS_PALETTE && (!palette || palette->bpp != 4 ||
            palette->cmn.width * palette->cmn.height < 256)) {
            SDL_DestroyTexture(tex);
            return NULL;
        }
        Uint32 *expanded = _sg_malloc(w * h * sizeof *expanded);
        for (int i = 0; i < w * h; ++i) {
            unsigned pixel = img->data[i];
            if (program == DOS_PALETTE) memcpy(&expanded[i], palette->data + pixel * 4, 4);
            else expanded[i] = 0xffffffu | (pixel << 24);
        }
        ok = SDL_UpdateTexture(tex, NULL, expanded, w * 4);
        _sg_free(expanded);
    }
    if (!ok) { SDL_DestroyTexture(tex); return NULL; }
    bool linear = sw.bind.smps[0] && sw.bind.smps[0]->cmn.mag_filter == SG_FILTER_LINEAR;
    SDL_SetTextureScaleMode(tex, linear ? SDL_SCALEMODE_LINEAR : SDL_SCALEMODE_NEAREST);
    SDL_SetTextureBlendMode(tex, sw.pipeline->cmn.colors[0].blend.enabled ? SDL_BLENDMODE_BLEND : SDL_BLENDMODE_NONE);
    return tex;
}

static bool sw_attribute(unsigned vertex, int slot, float *dst)
{
    sg_vertex_layout_state *layout = &sw.pipeline->cmn.layout;
    sg_vertex_attr_state attr = layout->attrs[slot];
    if (attr.format == SG_VERTEXFORMAT_INVALID) return true;
    int index = attr.buffer_index;
    if (index < 0 || index >= SG_MAX_VERTEXBUFFER_BINDSLOTS || attr.offset < 0 || !sw.bind.vbs[index]) return false;
    _sg_buffer_t *vb = sw.bind.vbs[index];
    int stride = layout->buffers[index].stride;
    size_t offset = sw.bind.vb_offsets[index];
    if (!sw_span(offset, attr.offset, vb->cmn.size) || stride <= 0 ||
        vertex > (size_t)vb->cmn.size / stride) return false;
    offset += attr.offset + vertex * stride;
    size_t n = 4;
    if (attr.format >= SG_VERTEXFORMAT_FLOAT && attr.format <= SG_VERTEXFORMAT_FLOAT4)
        n = (attr.format - SG_VERTEXFORMAT_FLOAT + 1) * sizeof(float);
    if (!sw_span(offset, n, vb->cmn.size)) return false;
    const uint8_t *src = vb->data + offset;
    if (attr.format == SG_VERTEXFORMAT_UBYTE4N) {
        for (int i = 0; i < 4; ++i) dst[i] = src[i] / 255.0f;
    } else if (attr.format == SG_VERTEXFORMAT_USHORT2N) {
        uint16_t uv[2];
        memcpy(uv, src, sizeof uv);
        for (int i = 0; i < 2; ++i) dst[i] = uv[i] / 65535.0f;
    } else memcpy(dst, src, n);
    return true;
}

static bool sw_vertex(SDL_Vertex *v, int program, unsigned index, int base)
{
    if (sw.bind.ib) {
        const _sg_buffer_t *ib = sw.bind.ib;
        unsigned n = sw.pipeline->cmn.index_type == SG_INDEXTYPE_UINT16 ? 2 : 4;
        if (index > (unsigned)ib->cmn.size / n ||
            !sw_span(sw.bind.ib_offset, (index + 1) * n, ib->cmn.size)) return false;
        const uint8_t *p = ib->data + sw.bind.ib_offset + index * n;
        index = 0;
        memcpy(&index, p, n);
    }
    int64_t vertex = (int64_t)index + base;
    if (vertex < 0 || vertex > INT_MAX) return false;
    float pos[4] = {0,0,0,1}, color[4] = {1,1,1,1}, uv[4] = {0,0,0,1};
    if (!sw_attribute(vertex, 0, pos) || !sw_attribute(vertex, program == DOS_COLOR ? 1 : 2, color))
        return false;
    if (program != DOS_COLOR && !sw_attribute(vertex, 1, uv)) return false;
    if (program == DOS_SGL) {
        float p[4] = {0};
        for (int row = 0; row < 4; ++row)
            for (int col = 0; col < 4; ++col) p[row] += sw.uniforms[col * 4 + row] * pos[col];
        memcpy(pos, p, sizeof p);
        const float *tm = sw.uniforms + 16;
        float u = uv[0], t = uv[1];
        uv[0] = tm[0] * u + tm[4] * t + tm[12];
        uv[1] = tm[1] * u + tm[5] * t + tm[13];
    }
    if (!pos[3]) return false;
    float x = program == DOS_TEXT ? pos[0] : .5f * (1 + pos[0] / pos[3]);
    float y = program == DOS_TEXT ? pos[1] : .5f * (1 - pos[1] / pos[3]);
    v->position = (SDL_FPoint){sw.viewport.x + x * sw.viewport.w, sw.viewport.y + y * sw.viewport.h};
    v->color = (SDL_FColor){color[0], color[1], color[2], color[3]};
    v->tex_coord = (SDL_FPoint){uv[0], uv[1]};
    return true;
}

static void sw_blit(int program, SDL_Texture *texture)
{
    if (!texture) return;
    SDL_FRect dst = {sw.viewport.x, sw.viewport.y, sw.viewport.w, sw.viewport.h};
    if (program == DOS_BLIT) {
        if (sw.rotate) {
            dst.x += (dst.w - dst.h) * 0.5f;
            dst.y += (dst.h - dst.w) * 0.5f;
            float w = dst.w; dst.w = dst.h; dst.h = w;
            SDL_RenderTextureRotated(sw.renderer, texture, NULL, &dst, 90, NULL, SDL_FLIP_NONE);
        } else SDL_RenderTexture(sw.renderer, texture, NULL, &dst);
    } else {
        SDL_FRect src = {texture->w * sw.uniforms[0], texture->h * sw.uniforms[1],
                         texture->w * sw.uniforms[2], texture->h * sw.uniforms[3]};
        SDL_RenderTexture(sw.renderer, texture, &src, &dst);
    }
}

static void _sg_dos_draw(int start, int n, int instances, int base, int first)
{
    if (!sw.renderer || !sw.pipeline || n < 1 || start < 0 || n > INT_MAX - start) return;
    if (instances != 1 || first != 0) { SDL_Unsupported(); return; }
    int program = sw.pipeline->cmn.shader.ptr->program;
    SDL_Texture *tex = sw.bind.views[0] ? sw_texture(program) : NULL;
    if (sw.bind.views[0] && !tex) return;
    if (program >= DOS_RGB) sw_blit(program, tex);
    else {
        sg_primitive_type kind = sw.pipeline->cmn.primitive_type;
        int size = kind == SG_PRIMITIVETYPE_POINTS ? 1 :
                   kind == SG_PRIMITIVETYPE_LINES || kind == SG_PRIMITIVETYPE_LINE_STRIP ? 2 : 3;
        int step = kind == SG_PRIMITIVETYPE_TRIANGLE_STRIP || kind == SG_PRIMITIVETYPE_LINE_STRIP ? 1 : size;
        for (int i = 0; i <= n - size; i += step) {
            SDL_Vertex v[3];
            for (int k = 0; k < size; ++k)
                if (!sw_vertex(&v[k], program, start + i + k, base)) {
                    SDL_SetError("Invalid DOS vertex or index range");
                    goto done;
                }
            if (size == 3) {
                if (!SDL_RenderGeometry(sw.renderer, tex, v, 3, NULL, 0)) break;
            } else {
                SDL_SetRenderDrawColorFloat(sw.renderer, v[0].color.r, v[0].color.g, v[0].color.b, v[0].color.a);
                if (size == 1) SDL_RenderPoint(sw.renderer, v[0].position.x, v[0].position.y);
                else SDL_RenderLine(sw.renderer, v[0].position.x, v[0].position.y, v[1].position.x, v[1].position.y);
            }
        }
    }
done:
    if (tex) SDL_DestroyTexture(tex);
}

static void _sg_dos_draw_indirect(_sg_buffer_t *buf, int offset)
{
    sg_draw_indirect_indexed_args args = {0};
    bool indexed = sw.pipeline && sw.pipeline->cmn.index_type != SG_INDEXTYPE_NONE;
    size_t n = indexed ? sizeof args : sizeof(sg_draw_indirect_args);
    if (!sw_span(offset, n, buf->cmn.size)) { SDL_SetError("Invalid DOS indirect draw"); return; }
    memcpy(&args, buf->data + offset, n);
    _sg_dos_draw(args.base_element, args.num_elements, args.num_instances,
                 indexed ? args.base_vertex : 0, indexed ? args.base_instance : args.base_vertex);
}

/* sg_query_features().compute is false. */
static void _sg_dos_dispatch(int x, int y, int z)
{
    (void)x; (void)y; (void)z;
    SDL_Unsupported();
}
static void _sg_dos_dispatch_indirect(_sg_buffer_t *b, int offset)
{
    (void)b; (void)offset;
    SDL_Unsupported();
}
