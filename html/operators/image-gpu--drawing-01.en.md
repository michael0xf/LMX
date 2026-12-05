# Drawing and dispatch — 1

Drawing and dispatch — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/graphics_sokol.lm3) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-drawing"></a>
## Drawing and dispatch

A draw command uses prepared vertices, programs, resources and state. Indexed forms read vertex order from a separate buffer; indirect forms read command parameters from memory. Dispatch launches compute workgroups.

This ordinary LMX method computes group count when groupSize > 0. For 1000 items and groups of 64, it gives 16 groups; the shader processes only indices below count.

```lmx
DispatchSize:
    size_t: count 1000
    size_t: groupSize 64
    return: size_t
    groups:
        size_t: full count / groupSize
        if: count % groupSize != 0
            return: full + 1
        return: full
```

<a id="family-drawing-pipeline"></a>
### Pipeline preparation

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer`, `window` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `pip`, `graphics_pipeline`, `compute_pipeline` | Graphics or compute pipeline. |
| `createinfo`, `state` | Pipeline creation description and state. |
| `cb`, `render_pass`, `compute_pass` | Context/command buffer or pass in which the pipeline becomes current. |
| `surface`, `blendMode`, `srcColorFactor`, `dstColorFactor`, `colorOperation`, `srcAlphaFactor`, `dstAlphaFactor`, `alphaOperation` | Surface/blend mode, source/destination factors and separate color/alpha operations. |

- [`image\gpu\SDL_BindGPUComputePipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43705) — Binds a compute pipeline on a command buffer for use in compute dispatch.
- [`image\gpu\SDL_BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43808) — Binds a graphics pipeline on a render pass to be used in rendering.
- [`image\gpu\SDL_ComposeCustomBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44327) — Compose a custom blend mode for renderers.
- [`image\gpu\SDL_CreateGPUComputePipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44637) — Creates a pipeline object to be used in a compute workflow.
- [`image\gpu\SDL_CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44676) — Creates a pipeline object to be used in a graphics workflow.
- [`image\gpu\SDL_CreateGPURenderState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44689) — Create custom GPU render state.
- [`image\gpu\SDL_CreateGPURenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44702) — Create a 2D GPU rendering context.
- [`image\gpu\SDL_CreateSoftwareRenderer`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44904) — Create a 2D software rendering context for a surface.
- [`image\gpu\SDL_DestroyGPURenderState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45294) — Destroy custom GPU render state.
- [`image\gpu\SDL_GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49332) — Get the blend mode used for drawing operations.
- [`image\gpu\SDL_ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52959) — Frees the given compute pipeline as soon as it is safe to do so.
- [`image\gpu\SDL_ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52985) — Frees the given graphics pipeline as soon as it is safe to do so.
- [`image\gpu\SDL_SetGPURenderState`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54371) — Set custom GPU render state.
- [`image\gpu\SDL_SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54930) — Set the blend mode used for drawing operations.
- [`image\gpu\scb_apply_pipeline`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4828)

<a id="family-drawing-compute"></a>
### Compute and copying

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `command_buffer`, `cb`, `compute_pass`, `copy_pass` | Command buffer or active compute/copy pass. |
| `num_groups_x`, `num_groups_y`, `num_groups_z`, `groupcount_x`, `groupcount_y`, `groupcount_z` | Workgroup count along each axis. |
| `group_size_x`, `group_size_y`, `group_size_z` | Invocations per workgroup along each axis. |
| `storage_buffer_bindings`, `storage_texture_bindings`, `num_storage_buffer_bindings`, `num_storage_texture_bindings` | Storage buffers/textures available to computation and binding count for each kind. |
| `buf`, `buffer`, `indirect`, `offset` | Indirect-command buffer and byte offset. Indirect dispatch reads launch dimensions from this buffer. |

- [`image\gpu\SDL_BeginGPUComputePass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43635) — Begins a compute pass on a command buffer.
- [`image\gpu\SDL_BeginGPUCopyPass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43651) — Begins a copy pass on a command buffer.
- [`image\gpu\SDL_DispatchGPUCompute`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45498)
- [`image\gpu\SDL_DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45513) — Dispatches compute work with parameters set from a buffer.
- [`image\gpu\SDL_EndGPUComputePass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45702) — Ends the current compute pass.
- [`image\gpu\SDL_EndGPUCopyPass`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45714) — Ends the current copy pass.
- [`image\gpu\glDispatchCompute`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68733)
- [`image\gpu\glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68747)
- [`image\gpu\glDispatchComputeIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68764)
- [`image\gpu\scb_dispatch`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4935)
- [`image\gpu\scb_dispatch_indirect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4950)

<a id="family-drawing-indirect"></a>
### Indirect commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `indirect`, `offset` | Command/data buffer and indirect-command address/byte offset. |
| `mode`, `type` | Primitive mode and index type. |
| `drawcount`, `drawCount`, `maxdrawcount`, `maxDrawCount`, `primcount`, `stride` | Command count or count-buffer offset, maximum count and record stride in bytes. In *IndirectCount, drawcount is the count’s parameter-buffer offset. |
| `vertexBufferCount` | Vertex-buffer description count included in each bindless command. |

- [`image\gpu\glDrawArraysIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68804)
- [`image\gpu\glDrawElementsIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69169)
- [`image\gpu\glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69399)
- [`image\gpu\glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83229)
- [`image\gpu\glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83244)
- [`image\gpu\glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83259)
- [`image\gpu\glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83276)
- [`image\gpu\glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83292)
- [`image\gpu\glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83308)
- [`image\gpu\glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83324)
- [`image\gpu\glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83420)
- [`image\gpu\glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83436)
- [`image\gpu\glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83452)
- [`image\gpu\glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83470)
- [`image\gpu\glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83487)
- [`image\gpu\glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83504)
- [`image\gpu\glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83521)
- [`image\gpu\glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83537)
- [`image\gpu\glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83552)
- [`image\gpu\scb_draw_indirect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4996)

<a id="family-drawing-geometry"></a>
### Geometry and drawing

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `device`, `renderer` | Device, renderer, window or display that owns the resource. Use a resource with the device that created it. |
| `render_pass`, `cb` | Render pass/context or command buffer and drawing layer. |
| `mode`, `primitiveMode`, `first`, `base_element`, `num_elements`, `count`, `num_vertices`, `num_indices` | Primitive mode, first element and vertex/index count. |
| `base_vertex`, `base_instance`, `baseinstance`, `num_instances`, `instancecount` | Vertex-index offset, first instance and instance count. |
| `indices`, `type`, `size_indices`, `start`, `end` | Index array, index width/type and used-index range. |
| `vertices`, `points`, `rect`, `rects`, `xy`, `uv`, `color`, `xy_stride`, `uv_stride`, `color_stride`, `texture` | Geometry, color and texture coordinates. SDL_RenderGeometryRaw array strides are bytes; texture selects an image. |
| `x`, `y`, `x1`, `x2`, `y1`, `y2`, `w`, `h`, `width`, `height`, `scale`, `scaleX`, `scaleY` | Draw-region coordinates, dimensions and scale. |
| `r`, `g`, `b`, `a`, `red`, `green`, `blue`, `alpha`, `blend_constants`, `sfactor`, `dfactor`, `sfactorAlpha`, `sfactorRGB`, `dfactorAlpha`, `dfactorRGB`, `srcAlpha`, `srcRGB`, `dstAlpha`, `dstRGB`, `modeAlpha`, `modeRGB` | Color/blend constants, source/destination factors and separate RGB/alpha operations. |
| `buf`, `buffer`, `indirects`, `drawcount`, `primcount`, `modestride`, `sizes`, `size`, `list`, `segment`, `states`, `fbos`, `event` | Buffer/batch-command array, count/stride and framebuffer states; event receives an extension completion marker. |
| `src`, `dst`, `pixels`, `format`, `pname`, `value`, `mask`, `preserveMask` | Pixel source/destination, format, selected state and clear/preserve masks; s specifies uniform Sokol scaling. |

- [`image\gpu\SDL_ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44361) — Convert the coordinates in an event to render coordinates.
- [`image\gpu\SDL_GDKSuspendGPU`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45951)
- [`image\gpu\SDL_GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46920) — Get the current output size in pixels of a rendering context.
- [`image\gpu\SDL_GetRenderClipRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49306) — Get the clip rectangle for the current target.
- [`image\gpu\SDL_GetRenderColorScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49319) — Get the color scale used for render operations.
- [`image\gpu\SDL_GetRenderDrawColor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49345) — Get the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\SDL_GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49361) — Get the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\SDL_GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49389) — Get device independent resolution and presentation mode for rendering.
- [`image\gpu\SDL_GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49404) — Get the final presentation rectangle for rendering.
- [`image\gpu\SDL_GetRenderOutputSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49441) — Get the output size in pixels of a rendering context.
- [`image\gpu\SDL_GetRenderSafeArea`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49455) — Get the safe area for rendering within the current viewport.
- [`image\gpu\SDL_GetRenderScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49468) — Get the drawing scale for the current target.
- [`image\gpu\SDL_GetRenderViewport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49521) — Get the drawing area for the current target.
- [`image\gpu\SDL_RenderClear`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53189) — Clear the current rendering target with the drawing color.
- [`image\gpu\SDL_RenderClipEnabled`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53201) — Get whether clipping is enabled on the given render target.
- [`image\gpu\SDL_RenderFillRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53276) — Fill a rectangle on the current rendering target with the drawing color at subpixel precision.
- [`image\gpu\SDL_RenderFillRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53289) — Fill some number of rectangles on the current rendering target with the drawing color at subpixel precision.
- [`image\gpu\SDL_RenderGeometry`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53303) — Render a list of triangles, optionally using a texture and indices into the vertex array Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).
- [`image\gpu\SDL_RenderGeometryRaw`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53320) — Render a list of triangles, optionally using a texture and indices into the vertex arrays Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).
- [`image\gpu\SDL_RenderLine`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53343) — Draw a line on the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderLines`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53359) — Draw a series of connected lines on the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderPoint`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53373) — Draw a point on the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderPoints`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53387) — Draw multiple points on the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderPresent`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53401) — Update the screen with any rendering performed since the previous call.
- [`image\gpu\SDL_RenderReadPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53413) — Read pixels from the current rendering target.
- [`image\gpu\SDL_RenderRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53426) — Draw a rectangle on the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53439) — Draw some number of rectangles on the current rendering target at subpixel precision.
- [`image\gpu\SDL_RenderViewportSet`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53560)
- [`image\gpu\SDL_SetGPUBlendConstants`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54344) — Sets the current blend constants on a command buffer.
- [`image\gpu\SDL_SetRenderClipRect`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54904) — Set the clip rectangle for rendering on the specified target.
- [`image\gpu\SDL_SetRenderColorScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54917) — Set the color scale used for render operations.
- [`image\gpu\SDL_SetRenderDrawColor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54943) — Set the color used for drawing operations.
- [`image\gpu\SDL_SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54959) — Set the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\SDL_SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54975) — Set a device-independent resolution and presentation mode for rendering.
- [`image\gpu\SDL_SetRenderScale`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54990) — Set the drawing scale for rendering on the current target.
- [`image\gpu\SDL_SetRenderViewport`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L55044) — Set the drawing area for rendering on the current target.
- [`image\gpu\glBlendColor`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62612)
- [`image\gpu\glBlendColorEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62627)
- [`image\gpu\glBlendColorxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62642)
- [`image\gpu\glBlendEquation`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62657)
- [`image\gpu\glBlendEquationEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62669)
- [`image\gpu\glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62681)
- [`image\gpu\glBlendEquationSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62694)
- [`image\gpu\glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62707)
- [`image\gpu\glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62720)
- [`image\gpu\glBlendEquationSeparatei`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62734)
- [`image\gpu\glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62748)
- [`image\gpu\glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62762)
- [`image\gpu\glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62776)
- [`image\gpu\glBlendEquationi`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62790)
- [`image\gpu\glBlendEquationiARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62803)
- [`image\gpu\glBlendEquationiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62816)
- [`image\gpu\glBlendEquationiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62829)
- [`image\gpu\glBlendFunc`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62842)
- [`image\gpu\glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62855)
- [`image\gpu\glBlendFuncSeparate`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62869)
- [`image\gpu\glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62884)
- [`image\gpu\glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62899)
- [`image\gpu\glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62914)
- [`image\gpu\glBlendFuncSeparatei`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62930)
- [`image\gpu\glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62946)
- [`image\gpu\glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62962)
- [`image\gpu\glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62978)
- [`image\gpu\glBlendFunci`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62994)
- [`image\gpu\glBlendFunciARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63008)
- [`image\gpu\glBlendFunciEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63022)
- [`image\gpu\glBlendFunciOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63036)
- [`image\gpu\glBlendParameteriNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63050)
- [`image\gpu\glDrawArrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68776)
- [`image\gpu\glDrawArraysEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68790)
- [`image\gpu\glDrawArraysInstanced`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68817)
- [`image\gpu\glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68832)
- [`image\gpu\glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68847)
- [`image\gpu\glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68862)
- [`image\gpu\glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68878)
- [`image\gpu\glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68894)
- [`image\gpu\glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L68909)
- [`image\gpu\glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69015)
- [`image\gpu\glDrawCommandsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69030)
- [`image\gpu\glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69046)
- [`image\gpu\glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69062)
- [`image\gpu\glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69079)
- [`image\gpu\glDrawElementArrayATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69093)
- [`image\gpu\glDrawElements`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69106)
- [`image\gpu\glDrawElementsInstanced`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69183)
- [`image\gpu\glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69199)
- [`image\gpu\glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69215)
- [`image\gpu\glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69231)
- [`image\gpu\glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69248)
- [`image\gpu\glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69352)
- [`image\gpu\glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69368)
- [`image\gpu\glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69384)
- [`image\gpu\glDrawMeshTasksNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69411)
- [`image\gpu\glDrawPixels`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69424)
- [`image\gpu\glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69440)
- [`image\gpu\glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69456)
- [`image\gpu\glDrawRangeElements`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69471)
- [`image\gpu\glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L69542)
- [`image\gpu\glEndList`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70126)
- [`image\gpu\glEndTilingQCOM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70221)
- [`image\gpu\glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81589)
- [`image\gpu\glMultiDrawArrays`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83199)
- [`image\gpu\glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83214)
- [`image\gpu\glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83339)
- [`image\gpu\glMultiDrawElements`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83354)
- [`image\gpu\glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83404)
- [`image\gpu\glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83566)
- [`image\gpu\glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83583)
- [`image\gpu\glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L83599)
- [`image\gpu\glPointSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87917)
- [`image\gpu\glPointSizexOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87929)
- [`image\gpu\glRenderGpuMaskNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92087)
- [`image\gpu\scb_draw`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4964)
- [`image\gpu\scb_draw_ex`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4979)
- [`image\gpu\glEnd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L70071)

<a id="family-drawing-state"></a>
### Command settings

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `ustride`, `vstride`, `packed` | For GetMapControlPointsNV, output control-point strides in bytes and dense ordering selected by packed. |
| `cb`, `listener` | Command buffer and commit-completion listener. |
| `x`, `y`, `x1`, `x2`, `y1`, `y2`, `width`, `height`, `origin_top_left` | Rectangle coordinates/dimensions and coordinate-origin placement. |
| `path`, `firstPathName`, `paths`, `pathBase`, `pathNameType`, `pathListMode`, `numPaths` | Path or path list, name representation, base offset and path count. |
| `commands`, `coords`, `points`, `type` | Path commands/coordinates, component representation or packed value. |
| `numSegments`, `startSegment`, `segments`, `dashArray`, `n`, `range`, `list`, `lists`, `base` | Path-segment range, dash array, or display-list array and count/base. |
| `metricQueryMask`, `metrics`, `stride`, `returnedSpacing`, `advanceScale`, `kerningScale`, `transformType` | Glyph-metric mask, strided output metrics and output spacing; factors scale advance and kerning. |
| `target`, `pname`, `param`, `params`, `value`, `mask`, `index`, `color`, `mode`, `factor`, `units`, `v1`, `v2` | Selected command/path property and value; masks/color control drawing, while u/v parameters describe an evaluator grid. |

- [`image\gpu\glCallCommandListNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63366)
- [`image\gpu\glCallList`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63378)
- [`image\gpu\glCallLists`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L63390)
- [`image\gpu\glCommandListSegmentsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65314)
- [`image\gpu\glCompileCommandListNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L65327)
- [`image\gpu\glCreateCommandListsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67104)
- [`image\gpu\glDeleteCommandListsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67724)
- [`image\gpu\glDeleteLists`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67801)
- [`image\gpu\glGenLists`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72261)
- [`image\gpu\glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74677)
- [`image\gpu\glGetListParameterivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74691)
- [`image\gpu\glGetMapControlPointsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L74777)
- [`image\gpu\glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75779)
- [`image\gpu\glGetPathColorGenivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75793)
- [`image\gpu\glGetPathCommandsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75807)
- [`image\gpu\glGetPathCoordsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75820)
- [`image\gpu\glGetPathDashArrayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75833)
- [`image\gpu\glGetPathLengthNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75846)
- [`image\gpu\glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75860)
- [`image\gpu\glGetPathMetricsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75876)
- [`image\gpu\glGetPathParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75894)
- [`image\gpu\glGetPathParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75908)
- [`image\gpu\glGetPathSpacingNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L75922)
- [`image\gpu\glIsCommandListNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80657)
- [`image\gpu\glIsList`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80818)
- [`image\gpu\glIsPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80904)
- [`image\gpu\glIsPointInFillPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80916)
- [`image\gpu\glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80931)
- [`image\gpu\glListBase`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81577)
- [`image\gpu\glListParameterfSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81607)
- [`image\gpu\glListParameterfvSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81621)
- [`image\gpu\glListParameteriSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81635)
- [`image\gpu\glListParameterivSGIX`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L81649)
- [`image\gpu\glNewList`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L86355)
- [`image\gpu\glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87321)
- [`image\gpu\glRectd`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91911)
- [`image\gpu\glRectdv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91926)
- [`image\gpu\glRectf`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91939)
- [`image\gpu\glRectfv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91954)
- [`image\gpu\glRecti`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91967)
- [`image\gpu\glRectiv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91982)
- [`image\gpu\glRects`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L91995)
- [`image\gpu\glRectsv`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92010)
- [`image\gpu\glRectxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92023)
- [`image\gpu\glRectxvOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L92038)
- [`image\gpu\scb_apply_scissor_rect`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4841)
- [`image\gpu\scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L4858)
- [`image\gpu\sg_add_commit_listener`](../../docs/core_catalog/bindings/graphics_sokol.lm3#L5831)

<a id="family-drawing-paths"></a>
### Vector paths, filling and stroking

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `path`, `paths`, `pathA`, `pathB`, `srcPath`, `resultPath`, `firstPathName`, `pathBase`, `pathNameType`, `numPaths` | Input path IDs, output path and path list with count/base. |
| `commands`, `numCommands`, `coords`, `numCoords`, `coordType`, `pathString`, `length`, `format` | Path command/coordinate arrays with counts, or textual path description with length/format. |
| `commandStart`, `commandsToDelete`, `coordStart` | Command/coordinate edit offsets and number of commands to remove. |
| `fontTarget`, `fontName`, `fontStyle`, `emScale`, `firstGlyph`, `firstGlyphIndex`, `numGlyphs`, `charcodes`, `type`, `handleMissingGlyphs`, `pathParameterTemplate`, `baseAndCount` | Font source/style/scale, glyph codes/indices and count; a template supplies path parameters, and baseAndCount receives the generated range. |
| `fillMode`, `coverMode`, `mask`, `func`, `ref`, `reference` | Fill/cover rules and stencil test: function, reference value and bit mask. |
| `transformType`, `transformValues`, `weight`, `weights`, `coeffs`, `genMode`, `color`, `colorFormat` | Transform type/coefficients, path interpolation weights and color generation. |
| `dashArray`, `dashCount`, `pname`, `value`, `range` | Dash/gap-length array and count, and selected path property. |
| `startSegment`, `numSegments`, `distance`, `x`, `y`, `tangentX`, `tangentY` | Segment range and distance along the path; output point and tangent coordinates. |

- [`image\gpu\glCopyPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66576)
- [`image\gpu\glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66980)
- [`image\gpu\glCoverFillPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L66998)
- [`image\gpu\glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67011)
- [`image\gpu\glCoverStrokePathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67029)
- [`image\gpu\glDeletePathsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L67879)
- [`image\gpu\glGenPathsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L72300)
- [`image\gpu\glInterpolatePathsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L80472)
- [`image\gpu\glPathColorGenNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87083)
- [`image\gpu\glPathCommandsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87098)
- [`image\gpu\glPathCoordsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87115)
- [`image\gpu\glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87130)
- [`image\gpu\glPathDashArrayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87142)
- [`image\gpu\glPathFogGenNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87156)
- [`image\gpu\glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87168)
- [`image\gpu\glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87187)
- [`image\gpu\glPathGlyphRangeNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87204)
- [`image\gpu\glPathGlyphsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87224)
- [`image\gpu\glPathParameterfNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87265)
- [`image\gpu\glPathParameterfvNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87279)
- [`image\gpu\glPathParameteriNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87293)
- [`image\gpu\glPathParameterivNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87307)
- [`image\gpu\glPathStencilFuncNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87334)
- [`image\gpu\glPathStringNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87348)
- [`image\gpu\glPathSubCommandsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87363)
- [`image\gpu\glPathSubCoordsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87382)
- [`image\gpu\glPointAlongPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L87729)
- [`image\gpu\glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94387)
- [`image\gpu\glStencilFillPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94406)
- [`image\gpu\glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94546)
- [`image\gpu\glStencilStrokePathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94565)
- [`image\gpu\glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94579)
- [`image\gpu\glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94599)
- [`image\gpu\glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94614)
- [`image\gpu\glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L94634)
- [`image\gpu\glTransformPathNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L98498)
- [`image\gpu\glWeightPathsNV`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L106044)

<a id="family-drawing-bitmap"></a>
### Monochrome bitmaps

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `bitmap`, `width`, `height` | Bitmap image mask and dimensions in pixels. |
| `xorig`, `yorig`, `xmove`, `ymove` | Bitmap origin relative to the raster position and raster-position advance after drawing. |

- [`image\gpu\glBitmap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62554)
- [`image\gpu\glBitmapxOES`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L62572)

<a id="family-drawing-begin"></a>
### Beginning primitive recording

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Primitive mode for vertices submitted between Begin and End. |

- [`image\gpu\glBegin`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L61466)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
