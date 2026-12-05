# Drawing and dispatch — 1

Drawing and dispatch — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L62738) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L2834) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\BindGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L27037) — Binds a compute pipeline on a command buffer for use in compute dispatch.
- [`image\gpu\BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L27774) — Binds a graphics pipeline on a render pass to be used in rendering.
- [`image\gpu\ComposeCustomBlendMode`](../../docs/core_catalog/bindings/image.lm2#L26319) — Compose a custom blend mode for renderers.
- [`image\gpu\CreateGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L27299) — Creates a pipeline object to be used in a compute workflow.
- [`image\gpu\CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L27304) — Creates a pipeline object to be used in a graphics workflow.
- [`image\gpu\CreateGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L27888) — Create custom GPU render state.
- [`image\gpu\CreateGPURenderer`](../../docs/core_catalog/bindings/image.lm2#L27428) — Create a 2D GPU rendering context.
- [`image\gpu\CreateSoftwareRenderer`](../../docs/core_catalog/bindings/image.lm2#L28137) — Create a 2D software rendering context for a surface.
- [`image\gpu\DestroyGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L28127) — Destroy custom GPU render state.
- [`image\gpu\GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L27877) — Get the blend mode used for drawing operations.
- [`image\gpu\ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L27283) — Frees the given compute pipeline as soon as it is safe to do so.
- [`image\gpu\ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L27351) — Frees the given graphics pipeline as soon as it is safe to do so.
- [`image\gpu\SetGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L28014) — Set custom GPU render state.
- [`image\gpu\SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L7541) — Set the blend mode used for drawing operations.
- [`image\gpu\scb_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L64825)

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

- [`image\gpu\BeginGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L8201) — Begins a compute pass on a command buffer.
- [`image\gpu\BeginGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L26908) — Begins a copy pass on a command buffer.
- [`image\gpu\DispatchGPUCompute`](../../docs/core_catalog/bindings/image.lm2#L7811)
- [`image\gpu\DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L7952) — Dispatches compute work with parameters set from a buffer.
- [`image\gpu\EndGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L27026) — Ends the current compute pass.
- [`image\gpu\EndGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L27177) — Ends the current copy pass.
- [`image\gpu\glDispatchCompute`](../../docs/core_catalog/bindings/image.lm2#L30636)
- [`image\gpu\glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/image.lm2#L30651)
- [`image\gpu\glDispatchComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L25663)
- [`image\gpu\scb_dispatch`](../../docs/core_catalog/bindings/image.lm2#L63693)
- [`image\gpu\scb_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L63769)

<a id="family-drawing-indirect"></a>
### Indirect commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `indirect`, `offset` | Command/data buffer and indirect-command address/byte offset. |
| `mode`, `type` | Primitive mode and index type. |
| `drawcount`, `drawCount`, `maxdrawcount`, `maxDrawCount`, `primcount`, `stride` | Command count or count-buffer offset, maximum count and record stride in bytes. In *IndirectCount, drawcount is the count’s parameter-buffer offset. |
| `vertexBufferCount` | Vertex-buffer description count included in each bindless command. |

- [`image\gpu\glDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L15857)
- [`image\gpu\glDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L20649)
- [`image\gpu\glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L25668)
- [`image\gpu\glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L16806)
- [`image\gpu\glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L16824)
- [`image\gpu\glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L16855)
- [`image\gpu\glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L16839)
- [`image\gpu\glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L16870)
- [`image\gpu\glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L16875)
- [`image\gpu\glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L16811)
- [`image\gpu\glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L21980)
- [`image\gpu\glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L21999)
- [`image\gpu\glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L22032)
- [`image\gpu\glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L22015)
- [`image\gpu\glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L22082)
- [`image\gpu\glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L22087)
- [`image\gpu\glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L21985)
- [`image\gpu\glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/image.lm2#L6015)
- [`image\gpu\glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L5988)
- [`image\gpu\scb_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L63774)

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

- [`image\gpu\ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/image.lm2#L27899) — Convert the coordinates in an event to render coordinates.
- [`image\gpu\GDKSuspendGPU`](../../docs/core_catalog/bindings/image.lm2#L27229)
- [`image\gpu\GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L28099) — Get the current output size in pixels of a rendering context.
- [`image\gpu\GetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L27929) — Get the clip rectangle for the current target.
- [`image\gpu\GetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L27980) — Get the color scale used for render operations.
- [`image\gpu\GetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L27913) — Get the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L27918) — Get the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L28117) — Get device independent resolution and presentation mode for rendering.
- [`image\gpu\GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/image.lm2#L27934) — Get the final presentation rectangle for rendering.
- [`image\gpu\GetRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L28104) — Get the output size in pixels of a rendering context.
- [`image\gpu\GetRenderSafeArea`](../../docs/core_catalog/bindings/image.lm2#L27939) — Get the safe area for rendering within the current viewport.
- [`image\gpu\GetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L27992) — Get the drawing scale for the current target.
- [`image\gpu\GetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L27944) — Get the drawing area for the current target.
- [`image\gpu\RenderClear`](../../docs/core_catalog/bindings/image.lm2#L27851) — Clear the current rendering target with the drawing color.
- [`image\gpu\RenderClipEnabled`](../../docs/core_catalog/bindings/image.lm2#L27856) — Get whether clipping is enabled on the given render target.
- [`image\gpu\RenderFillRect`](../../docs/core_catalog/bindings/image.lm2#L27949) — Fill a rectangle on the current rendering target with the drawing color at subpixel precision.
- [`image\gpu\RenderFillRects`](../../docs/core_catalog/bindings/image.lm2#L7934) — Fill some number of rectangles on the current rendering target with the drawing color at subpixel precision.
- [`image\gpu\RenderGeometry`](../../docs/core_catalog/bindings/image.lm2#L8052) — Render a list of triangles, optionally using a texture and indices into the vertex array Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).
- [`image\gpu\RenderGeometryRaw`](../../docs/core_catalog/bindings/image.lm2#L8238) — Render a list of triangles, optionally using a texture and indices into the vertex arrays Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).
- [`image\gpu\RenderLine`](../../docs/core_catalog/bindings/image.lm2#L7252) — Draw a line on the current rendering target at subpixel precision.
- [`image\gpu\RenderLines`](../../docs/core_catalog/bindings/image.lm2#L7917) — Draw a series of connected lines on the current rendering target at subpixel precision.
- [`image\gpu\RenderPoint`](../../docs/core_catalog/bindings/image.lm2#L7209) — Draw a point on the current rendering target at subpixel precision.
- [`image\gpu\RenderPoints`](../../docs/core_catalog/bindings/image.lm2#L7922) — Draw multiple points on the current rendering target at subpixel precision.
- [`image\gpu\RenderPresent`](../../docs/core_catalog/bindings/image.lm2#L27861) — Update the screen with any rendering performed since the previous call.
- [`image\gpu\RenderReadPixels`](../../docs/core_catalog/bindings/image.lm2#L27954) — Read pixels from the current rendering target.
- [`image\gpu\RenderRect`](../../docs/core_catalog/bindings/image.lm2#L27959) — Draw a rectangle on the current rendering target at subpixel precision.
- [`image\gpu\RenderRects`](../../docs/core_catalog/bindings/image.lm2#L7939) — Draw some number of rectangles on the current rendering target at subpixel precision.
- [`image\gpu\RenderViewportSet`](../../docs/core_catalog/bindings/image.lm2#L27866)
- [`image\gpu\SetGPUBlendConstants`](../../docs/core_catalog/bindings/image.lm2#L7519) — Sets the current blend constants on a command buffer.
- [`image\gpu\SetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L27964) — Set the clip rectangle for rendering on the specified target.
- [`image\gpu\SetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L7173) — Set the color scale used for render operations.
- [`image\gpu\SetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L7797) — Set the color used for drawing operations.
- [`image\gpu\SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L7238) — Set the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L7352) — Set a device-independent resolution and presentation mode for rendering.
- [`image\gpu\SetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L7197) — Set the drawing scale for rendering on the current target.
- [`image\gpu\SetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L27969) — Set the drawing area for rendering on the current target.
- [`image\gpu\glBlendColor`](../../docs/core_catalog/bindings/image.lm2#L25995)
- [`image\gpu\glBlendColorEXT`](../../docs/core_catalog/bindings/image.lm2#L26000)
- [`image\gpu\glBlendColorxOES`](../../docs/core_catalog/bindings/image.lm2#L26005)
- [`image\gpu\glBlendEquation`](../../docs/core_catalog/bindings/image.lm2#L30444)
- [`image\gpu\glBlendEquationEXT`](../../docs/core_catalog/bindings/image.lm2#L30449)
- [`image\gpu\glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L29266)
- [`image\gpu\glBlendEquationSeparate`](../../docs/core_catalog/bindings/image.lm2#L30540)
- [`image\gpu\glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L30545)
- [`image\gpu\glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L29298)
- [`image\gpu\glBlendEquationSeparatei`](../../docs/core_catalog/bindings/image.lm2#L29303)
- [`image\gpu\glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L29308)
- [`image\gpu\glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L29313)
- [`image\gpu\glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L29318)
- [`image\gpu\glBlendEquationi`](../../docs/core_catalog/bindings/image.lm2#L29271)
- [`image\gpu\glBlendEquationiARB`](../../docs/core_catalog/bindings/image.lm2#L29276)
- [`image\gpu\glBlendEquationiEXT`](../../docs/core_catalog/bindings/image.lm2#L29281)
- [`image\gpu\glBlendEquationiOES`](../../docs/core_catalog/bindings/image.lm2#L29286)
- [`image\gpu\glBlendFunc`](../../docs/core_catalog/bindings/image.lm2#L31417)
- [`image\gpu\glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L29364)
- [`image\gpu\glBlendFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L31396)
- [`image\gpu\glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L31401)
- [`image\gpu\glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/image.lm2#L31406)
- [`image\gpu\glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L29332)
- [`image\gpu\glBlendFuncSeparatei`](../../docs/core_catalog/bindings/image.lm2#L29337)
- [`image\gpu\glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L29342)
- [`image\gpu\glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L29347)
- [`image\gpu\glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L29352)
- [`image\gpu\glBlendFunci`](../../docs/core_catalog/bindings/image.lm2#L29369)
- [`image\gpu\glBlendFunciARB`](../../docs/core_catalog/bindings/image.lm2#L29374)
- [`image\gpu\glBlendFunciEXT`](../../docs/core_catalog/bindings/image.lm2#L29379)
- [`image\gpu\glBlendFunciOES`](../../docs/core_catalog/bindings/image.lm2#L29384)
- [`image\gpu\glBlendParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L8911)
- [`image\gpu\glDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L9192)
- [`image\gpu\glDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L9197)
- [`image\gpu\glDrawArraysInstanced`](../../docs/core_catalog/bindings/image.lm2#L9304)
- [`image\gpu\glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L9317)
- [`image\gpu\glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L9322)
- [`image\gpu\glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L10209)
- [`image\gpu\glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L10214)
- [`image\gpu\glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L9353)
- [`image\gpu\glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L9327)
- [`image\gpu\glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/image.lm2#L16982)
- [`image\gpu\glDrawCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L22129)
- [`image\gpu\glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/image.lm2#L8186)
- [`image\gpu\glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/image.lm2#L16968)
- [`image\gpu\glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L9202)
- [`image\gpu\glDrawElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L8797)
- [`image\gpu\glDrawElements`](../../docs/core_catalog/bindings/image.lm2#L13191)
- [`image\gpu\glDrawElementsInstanced`](../../docs/core_catalog/bindings/image.lm2#L13297)
- [`image\gpu\glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L13311)
- [`image\gpu\glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L13316)
- [`image\gpu\glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L13390)
- [`image\gpu\glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L13395)
- [`image\gpu\glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L13321)
- [`image\gpu\glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L13326)
- [`image\gpu\glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/image.lm2#L9340)
- [`image\gpu\glDrawMeshTasksNV`](../../docs/core_catalog/bindings/image.lm2#L29816)
- [`image\gpu\glDrawPixels`](../../docs/core_catalog/bindings/image.lm2#L4309)
- [`image\gpu\glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L22475)
- [`image\gpu\glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L22369)
- [`image\gpu\glDrawRangeElements`](../../docs/core_catalog/bindings/image.lm2#L23002)
- [`image\gpu\glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L23007)
- [`image\gpu\glEndList`](../../docs/core_catalog/bindings/image.lm2#L24652)
- [`image\gpu\glEndTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L31044)
- [`image\gpu\glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/image.lm2#L22066)
- [`image\gpu\glMultiDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L16934)
- [`image\gpu\glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L16947)
- [`image\gpu\glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L16952)
- [`image\gpu\glMultiDrawElements`](../../docs/core_catalog/bindings/image.lm2#L17038)
- [`image\gpu\glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L17052)
- [`image\gpu\glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L24032)
- [`image\gpu\glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/image.lm2#L8036)
- [`image\gpu\glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/image.lm2#L8315)
- [`image\gpu\glPointSize`](../../docs/core_catalog/bindings/image.lm2#L26299)
- [`image\gpu\glPointSizexOES`](../../docs/core_catalog/bindings/image.lm2#L26304)
- [`image\gpu\glRenderGpuMaskNV`](../../docs/core_catalog/bindings/image.lm2#L30372)
- [`image\gpu\scb_draw`](../../docs/core_catalog/bindings/image.lm2#L63680)
- [`image\gpu\scb_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L63743)
- [`image\gpu\glEnd`](../../docs/core_catalog/bindings/image.lm2#L24627)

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

- [`image\gpu\glCallCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L30265)
- [`image\gpu\glCallList`](../../docs/core_catalog/bindings/image.lm2#L30270)
- [`image\gpu\glCallLists`](../../docs/core_catalog/bindings/image.lm2#L5725)
- [`image\gpu\glCommandListSegmentsNV`](../../docs/core_catalog/bindings/image.lm2#L30307)
- [`image\gpu\glCompileCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L30275)
- [`image\gpu\glCreateCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L4918)
- [`image\gpu\glDeleteCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L4923)
- [`image\gpu\glDeleteLists`](../../docs/core_catalog/bindings/image.lm2#L8775)
- [`image\gpu\glGenLists`](../../docs/core_catalog/bindings/image.lm2#L3420)
- [`image\gpu\glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L20605)
- [`image\gpu\glGetListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L20610)
- [`image\gpu\glGetMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L22634)
- [`image\gpu\glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L20070)
- [`image\gpu\glGetPathColorGenivNV`](../../docs/core_catalog/bindings/image.lm2#L20075)
- [`image\gpu\glGetPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L15914)
- [`image\gpu\glGetPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L15925)
- [`image\gpu\glGetPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L15936)
- [`image\gpu\glGetPathLengthNV`](../../docs/core_catalog/bindings/image.lm2#L9226)
- [`image\gpu\glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/image.lm2#L18310)
- [`image\gpu\glGetPathMetricsNV`](../../docs/core_catalog/bindings/image.lm2#L13427)
- [`image\gpu\glGetPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L20678)
- [`image\gpu\glGetPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L20683)
- [`image\gpu\glGetPathSpacingNV`](../../docs/core_catalog/bindings/image.lm2#L13446)
- [`image\gpu\glIsCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L30280)
- [`image\gpu\glIsList`](../../docs/core_catalog/bindings/image.lm2#L30285)
- [`image\gpu\glIsPathNV`](../../docs/core_catalog/bindings/image.lm2#L30895)
- [`image\gpu\glIsPointInFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L19779)
- [`image\gpu\glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L14781)
- [`image\gpu\glListBase`](../../docs/core_catalog/bindings/image.lm2#L29244)
- [`image\gpu\glListParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L19614)
- [`image\gpu\glListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L20615)
- [`image\gpu\glListParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L17360)
- [`image\gpu\glListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L20620)
- [`image\gpu\glNewList`](../../docs/core_catalog/bindings/image.lm2#L30296)
- [`image\gpu\glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L25538)
- [`image\gpu\glRectd`](../../docs/core_catalog/bindings/image.lm2#L3075)
- [`image\gpu\glRectdv`](../../docs/core_catalog/bindings/image.lm2#L29005)
- [`image\gpu\glRectf`](../../docs/core_catalog/bindings/image.lm2#L26557)
- [`image\gpu\glRectfv`](../../docs/core_catalog/bindings/image.lm2#L29010)
- [`image\gpu\glRecti`](../../docs/core_catalog/bindings/image.lm2#L3551)
- [`image\gpu\glRectiv`](../../docs/core_catalog/bindings/image.lm2#L29015)
- [`image\gpu\glRects`](../../docs/core_catalog/bindings/image.lm2#L26562)
- [`image\gpu\glRectsv`](../../docs/core_catalog/bindings/image.lm2#L29020)
- [`image\gpu\glRectxOES`](../../docs/core_catalog/bindings/image.lm2#L26567)
- [`image\gpu\glRectxvOES`](../../docs/core_catalog/bindings/image.lm2#L29025)
- [`image\gpu\scb_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L63722)
- [`image\gpu\scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L63615)
- [`image\gpu\sg_add_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L65076)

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

- [`image\gpu\glCopyPathNV`](../../docs/core_catalog/bindings/image.lm2#L31363)
- [`image\gpu\glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5831)
- [`image\gpu\glCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L30906)
- [`image\gpu\glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5836)
- [`image\gpu\glCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L30911)
- [`image\gpu\glDeletePathsNV`](../../docs/core_catalog/bindings/image.lm2#L8819)
- [`image\gpu\glGenPathsNV`](../../docs/core_catalog/bindings/image.lm2#L3425)
- [`image\gpu\glInterpolatePathsNV`](../../docs/core_catalog/bindings/image.lm2#L23094)
- [`image\gpu\glPathColorGenNV`](../../docs/core_catalog/bindings/image.lm2#L23345)
- [`image\gpu\glPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L11974)
- [`image\gpu\glPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L13204)
- [`image\gpu\glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/image.lm2#L29918)
- [`image\gpu\glPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L11599)
- [`image\gpu\glPathFogGenNV`](../../docs/core_catalog/bindings/image.lm2#L29928)
- [`image\gpu\glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L22198)
- [`image\gpu\glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/image.lm2#L17068)
- [`image\gpu\glPathGlyphRangeNV`](../../docs/core_catalog/bindings/image.lm2#L22217)
- [`image\gpu\glPathGlyphsNV`](../../docs/core_catalog/bindings/image.lm2#L22149)
- [`image\gpu\glPathParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L19626)
- [`image\gpu\glPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L20688)
- [`image\gpu\glPathParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L17389)
- [`image\gpu\glPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L20693)
- [`image\gpu\glPathStencilFuncNV`](../../docs/core_catalog/bindings/image.lm2#L12418)
- [`image\gpu\glPathStringNV`](../../docs/core_catalog/bindings/image.lm2#L18475)
- [`image\gpu\glPathSubCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L10194)
- [`image\gpu\glPathSubCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L10991)
- [`image\gpu\glPointAlongPathNV`](../../docs/core_catalog/bindings/image.lm2#L10308)
- [`image\gpu\glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5814)
- [`image\gpu\glStencilFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L30923)
- [`image\gpu\glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5777)
- [`image\gpu\glStencilStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L12435)
- [`image\gpu\glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5855)
- [`image\gpu\glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L30936)
- [`image\gpu\glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L5796)
- [`image\gpu\glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L13565)
- [`image\gpu\glTransformPathNV`](../../docs/core_catalog/bindings/image.lm2#L23613)
- [`image\gpu\glWeightPathsNV`](../../docs/core_catalog/bindings/image.lm2#L12242)

<a id="family-drawing-bitmap"></a>
### Monochrome bitmaps

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `bitmap`, `width`, `height` | Bitmap image mask and dimensions in pixels. |
| `xorig`, `yorig`, `xmove`, `ymove` | Bitmap origin relative to the raster position and raster-position advance after drawing. |

- [`image\gpu\glBitmap`](../../docs/core_catalog/bindings/image.lm2#L3859)
- [`image\gpu\glBitmapxOES`](../../docs/core_catalog/bindings/image.lm2#L3864)

<a id="family-drawing-begin"></a>
### Beginning primitive recording

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Primitive mode for vertices submitted between Begin and End. |

- [`image\gpu\glBegin`](../../docs/core_catalog/bindings/image.lm2#L30439)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
