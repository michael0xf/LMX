# Drawing and dispatch — 1

Drawing and dispatch — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `image\gpu`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Sokol | [Help](../../docs/core_catalog/bindings/graphics_sokol.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L70158) | Application windows, input, graphics and resource loading. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/image.lm2#L3117) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`image\gpu\BindGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L77920) — Binds a compute pipeline on a command buffer for use in compute dispatch.
- [`image\gpu\BindGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L77927) — Binds a graphics pipeline on a render pass to be used in rendering.
- [`image\gpu\ComposeCustomBlendMode`](../../docs/core_catalog/bindings/image.lm2#L77937) — Compose a custom blend mode for renderers.
- [`image\gpu\CreateGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L77942) — Creates a pipeline object to be used in a compute workflow.
- [`image\gpu\CreateGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L77945) — Creates a pipeline object to be used in a graphics workflow.
- [`image\gpu\CreateGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L77946) — Create custom GPU render state.
- [`image\gpu\CreateGPURenderer`](../../docs/core_catalog/bindings/image.lm2#L77947) — Create a 2D GPU rendering context.
- [`image\gpu\CreateSoftwareRenderer`](../../docs/core_catalog/bindings/image.lm2#L77954) — Create a 2D software rendering context for a surface.
- [`image\gpu\DestroyGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L77960) — Destroy custom GPU render state.
- [`image\gpu\GetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L77997) — Get the blend mode used for drawing operations.
- [`image\gpu\ReleaseGPUComputePipeline`](../../docs/core_catalog/bindings/image.lm2#L78040) — Frees the given compute pipeline as soon as it is safe to do so.
- [`image\gpu\ReleaseGPUGraphicsPipeline`](../../docs/core_catalog/bindings/image.lm2#L78042) — Frees the given graphics pipeline as soon as it is safe to do so.
- [`image\gpu\SetGPURenderState`](../../docs/core_catalog/bindings/image.lm2#L78077) — Set custom GPU render state.
- [`image\gpu\SetRenderDrawBlendMode`](../../docs/core_catalog/bindings/image.lm2#L78086) — Set the blend mode used for drawing operations.
- [`image\gpu\scb_apply_pipeline`](../../docs/core_catalog/bindings/image.lm2#L81554)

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

- [`image\gpu\BeginGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L77917) — Begins a compute pass on a command buffer.
- [`image\gpu\BeginGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L77918) — Begins a copy pass on a command buffer.
- [`image\gpu\DispatchGPUCompute`](../../docs/core_catalog/bindings/image.lm2#L77963)
- [`image\gpu\DispatchGPUComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L77964) — Dispatches compute work with parameters set from a buffer.
- [`image\gpu\EndGPUComputePass`](../../docs/core_catalog/bindings/image.lm2#L77971) — Ends the current compute pass.
- [`image\gpu\EndGPUCopyPass`](../../docs/core_catalog/bindings/image.lm2#L77972) — Ends the current copy pass.
- [`image\gpu\glDispatchCompute`](../../docs/core_catalog/bindings/image.lm2#L78805)
- [`image\gpu\glDispatchComputeGroupSizeARB`](../../docs/core_catalog/bindings/image.lm2#L78806)
- [`image\gpu\glDispatchComputeIndirect`](../../docs/core_catalog/bindings/image.lm2#L78807)
- [`image\gpu\scb_dispatch`](../../docs/core_catalog/bindings/image.lm2#L81561)
- [`image\gpu\scb_dispatch_indirect`](../../docs/core_catalog/bindings/image.lm2#L81562)

<a id="family-drawing-indirect"></a>
### Indirect commands

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `buf`, `cb`, `indirect`, `offset` | Command/data buffer and indirect-command address/byte offset. |
| `mode`, `type` | Primitive mode and index type. |
| `drawcount`, `drawCount`, `maxdrawcount`, `maxDrawCount`, `primcount`, `stride` | Command count or count-buffer offset, maximum count and record stride in bytes. In *IndirectCount, drawcount is the count’s parameter-buffer offset. |
| `vertexBufferCount` | Vertex-buffer description count included in each bindless command. |

- [`image\gpu\glDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L78810)
- [`image\gpu\glDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L78835)
- [`image\gpu\glDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L78849)
- [`image\gpu\glMultiDrawArraysIndirect`](../../docs/core_catalog/bindings/image.lm2#L79837)
- [`image\gpu\glMultiDrawArraysIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L79838)
- [`image\gpu\glMultiDrawArraysIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L79839)
- [`image\gpu\glMultiDrawArraysIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L79840)
- [`image\gpu\glMultiDrawArraysIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L79841)
- [`image\gpu\glMultiDrawArraysIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L79842)
- [`image\gpu\glMultiDrawArraysIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L79843)
- [`image\gpu\glMultiDrawElementsIndirect`](../../docs/core_catalog/bindings/image.lm2#L79849)
- [`image\gpu\glMultiDrawElementsIndirectAMD`](../../docs/core_catalog/bindings/image.lm2#L79850)
- [`image\gpu\glMultiDrawElementsIndirectBindlessCountNV`](../../docs/core_catalog/bindings/image.lm2#L79851)
- [`image\gpu\glMultiDrawElementsIndirectBindlessNV`](../../docs/core_catalog/bindings/image.lm2#L79852)
- [`image\gpu\glMultiDrawElementsIndirectCount`](../../docs/core_catalog/bindings/image.lm2#L79853)
- [`image\gpu\glMultiDrawElementsIndirectCountARB`](../../docs/core_catalog/bindings/image.lm2#L79854)
- [`image\gpu\glMultiDrawElementsIndirectEXT`](../../docs/core_catalog/bindings/image.lm2#L79855)
- [`image\gpu\glMultiDrawMeshTasksIndirectCountNV`](../../docs/core_catalog/bindings/image.lm2#L79856)
- [`image\gpu\glMultiDrawMeshTasksIndirectNV`](../../docs/core_catalog/bindings/image.lm2#L79857)
- [`image\gpu\scb_draw_indirect`](../../docs/core_catalog/bindings/image.lm2#L81565)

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

- [`image\gpu\ConvertEventToRenderCoordinates`](../../docs/core_catalog/bindings/image.lm2#L77938) — Convert the coordinates in an event to render coordinates.
- [`image\gpu\GDKSuspendGPU`](../../docs/core_catalog/bindings/image.lm2#L77976)
- [`image\gpu\GetCurrentRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L77983) — Get the current output size in pixels of a rendering context.
- [`image\gpu\GetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L77995) — Get the clip rectangle for the current target.
- [`image\gpu\GetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L77996) — Get the color scale used for render operations.
- [`image\gpu\GetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L77998) — Get the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\GetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L77999) — Get the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\GetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L78001) — Get device independent resolution and presentation mode for rendering.
- [`image\gpu\GetRenderLogicalPresentationRect`](../../docs/core_catalog/bindings/image.lm2#L78002) — Get the final presentation rectangle for rendering.
- [`image\gpu\GetRenderOutputSize`](../../docs/core_catalog/bindings/image.lm2#L78005) — Get the output size in pixels of a rendering context.
- [`image\gpu\GetRenderSafeArea`](../../docs/core_catalog/bindings/image.lm2#L78006) — Get the safe area for rendering within the current viewport.
- [`image\gpu\GetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L78007) — Get the drawing scale for the current target.
- [`image\gpu\GetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L78011) — Get the drawing area for the current target.
- [`image\gpu\RenderClear`](../../docs/core_catalog/bindings/image.lm2#L78048) — Clear the current rendering target with the drawing color.
- [`image\gpu\RenderClipEnabled`](../../docs/core_catalog/bindings/image.lm2#L78049) — Get whether clipping is enabled on the given render target.
- [`image\gpu\RenderFillRect`](../../docs/core_catalog/bindings/image.lm2#L78054) — Fill a rectangle on the current rendering target with the drawing color at subpixel precision.
- [`image\gpu\RenderFillRects`](../../docs/core_catalog/bindings/image.lm2#L78055) — Fill some number of rectangles on the current rendering target with the drawing color at subpixel precision.
- [`image\gpu\RenderGeometry`](../../docs/core_catalog/bindings/image.lm2#L78056) — Render a list of triangles, optionally using a texture and indices into the vertex array Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).
- [`image\gpu\RenderGeometryRaw`](../../docs/core_catalog/bindings/image.lm2#L78057) — Render a list of triangles, optionally using a texture and indices into the vertex arrays Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).
- [`image\gpu\RenderLine`](../../docs/core_catalog/bindings/image.lm2#L78058) — Draw a line on the current rendering target at subpixel precision.
- [`image\gpu\RenderLines`](../../docs/core_catalog/bindings/image.lm2#L78059) — Draw a series of connected lines on the current rendering target at subpixel precision.
- [`image\gpu\RenderPoint`](../../docs/core_catalog/bindings/image.lm2#L78060) — Draw a point on the current rendering target at subpixel precision.
- [`image\gpu\RenderPoints`](../../docs/core_catalog/bindings/image.lm2#L78061) — Draw multiple points on the current rendering target at subpixel precision.
- [`image\gpu\RenderPresent`](../../docs/core_catalog/bindings/image.lm2#L78062) — Update the screen with any rendering performed since the previous call.
- [`image\gpu\RenderReadPixels`](../../docs/core_catalog/bindings/image.lm2#L78063) — Read pixels from the current rendering target.
- [`image\gpu\RenderRect`](../../docs/core_catalog/bindings/image.lm2#L78064) — Draw a rectangle on the current rendering target at subpixel precision.
- [`image\gpu\RenderRects`](../../docs/core_catalog/bindings/image.lm2#L78065) — Draw some number of rectangles on the current rendering target at subpixel precision.
- [`image\gpu\RenderViewportSet`](../../docs/core_catalog/bindings/image.lm2#L78072)
- [`image\gpu\SetGPUBlendConstants`](../../docs/core_catalog/bindings/image.lm2#L78075) — Sets the current blend constants on a command buffer.
- [`image\gpu\SetRenderClipRect`](../../docs/core_catalog/bindings/image.lm2#L78084) — Set the clip rectangle for rendering on the specified target.
- [`image\gpu\SetRenderColorScale`](../../docs/core_catalog/bindings/image.lm2#L78085) — Set the color scale used for render operations.
- [`image\gpu\SetRenderDrawColor`](../../docs/core_catalog/bindings/image.lm2#L78087) — Set the color used for drawing operations.
- [`image\gpu\SetRenderDrawColorFloat`](../../docs/core_catalog/bindings/image.lm2#L78088) — Set the color used for drawing operations (Rect, Line and Clear).
- [`image\gpu\SetRenderLogicalPresentation`](../../docs/core_catalog/bindings/image.lm2#L78089) — Set a device-independent resolution and presentation mode for rendering.
- [`image\gpu\SetRenderScale`](../../docs/core_catalog/bindings/image.lm2#L78090) — Set the drawing scale for rendering on the current target.
- [`image\gpu\SetRenderViewport`](../../docs/core_catalog/bindings/image.lm2#L78094) — Set the drawing area for rendering on the current target.
- [`image\gpu\glBlendColor`](../../docs/core_catalog/bindings/image.lm2#L78396)
- [`image\gpu\glBlendColorEXT`](../../docs/core_catalog/bindings/image.lm2#L78397)
- [`image\gpu\glBlendColorxOES`](../../docs/core_catalog/bindings/image.lm2#L78398)
- [`image\gpu\glBlendEquation`](../../docs/core_catalog/bindings/image.lm2#L78399)
- [`image\gpu\glBlendEquationEXT`](../../docs/core_catalog/bindings/image.lm2#L78400)
- [`image\gpu\glBlendEquationIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L78401)
- [`image\gpu\glBlendEquationSeparate`](../../docs/core_catalog/bindings/image.lm2#L78402)
- [`image\gpu\glBlendEquationSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L78403)
- [`image\gpu\glBlendEquationSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L78404)
- [`image\gpu\glBlendEquationSeparatei`](../../docs/core_catalog/bindings/image.lm2#L78405)
- [`image\gpu\glBlendEquationSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L78406)
- [`image\gpu\glBlendEquationSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L78407)
- [`image\gpu\glBlendEquationSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L78408)
- [`image\gpu\glBlendEquationi`](../../docs/core_catalog/bindings/image.lm2#L78409)
- [`image\gpu\glBlendEquationiARB`](../../docs/core_catalog/bindings/image.lm2#L78410)
- [`image\gpu\glBlendEquationiEXT`](../../docs/core_catalog/bindings/image.lm2#L78411)
- [`image\gpu\glBlendEquationiOES`](../../docs/core_catalog/bindings/image.lm2#L78412)
- [`image\gpu\glBlendFunc`](../../docs/core_catalog/bindings/image.lm2#L78413)
- [`image\gpu\glBlendFuncIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L78414)
- [`image\gpu\glBlendFuncSeparate`](../../docs/core_catalog/bindings/image.lm2#L78415)
- [`image\gpu\glBlendFuncSeparateEXT`](../../docs/core_catalog/bindings/image.lm2#L78416)
- [`image\gpu\glBlendFuncSeparateINGR`](../../docs/core_catalog/bindings/image.lm2#L78417)
- [`image\gpu\glBlendFuncSeparateIndexedAMD`](../../docs/core_catalog/bindings/image.lm2#L78418)
- [`image\gpu\glBlendFuncSeparatei`](../../docs/core_catalog/bindings/image.lm2#L78419)
- [`image\gpu\glBlendFuncSeparateiARB`](../../docs/core_catalog/bindings/image.lm2#L78420)
- [`image\gpu\glBlendFuncSeparateiEXT`](../../docs/core_catalog/bindings/image.lm2#L78421)
- [`image\gpu\glBlendFuncSeparateiOES`](../../docs/core_catalog/bindings/image.lm2#L78422)
- [`image\gpu\glBlendFunci`](../../docs/core_catalog/bindings/image.lm2#L78423)
- [`image\gpu\glBlendFunciARB`](../../docs/core_catalog/bindings/image.lm2#L78424)
- [`image\gpu\glBlendFunciEXT`](../../docs/core_catalog/bindings/image.lm2#L78425)
- [`image\gpu\glBlendFunciOES`](../../docs/core_catalog/bindings/image.lm2#L78426)
- [`image\gpu\glBlendParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L78427)
- [`image\gpu\glDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L78808)
- [`image\gpu\glDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L78809)
- [`image\gpu\glDrawArraysInstanced`](../../docs/core_catalog/bindings/image.lm2#L78811)
- [`image\gpu\glDrawArraysInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L78812)
- [`image\gpu\glDrawArraysInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L78813)
- [`image\gpu\glDrawArraysInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L78814)
- [`image\gpu\glDrawArraysInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L78815)
- [`image\gpu\glDrawArraysInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L78816)
- [`image\gpu\glDrawArraysInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L78817)
- [`image\gpu\glDrawCommandsAddressNV`](../../docs/core_catalog/bindings/image.lm2#L78825)
- [`image\gpu\glDrawCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L78826)
- [`image\gpu\glDrawCommandsStatesAddressNV`](../../docs/core_catalog/bindings/image.lm2#L78827)
- [`image\gpu\glDrawCommandsStatesNV`](../../docs/core_catalog/bindings/image.lm2#L78828)
- [`image\gpu\glDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78829)
- [`image\gpu\glDrawElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L78830)
- [`image\gpu\glDrawElements`](../../docs/core_catalog/bindings/image.lm2#L78831)
- [`image\gpu\glDrawElementsInstanced`](../../docs/core_catalog/bindings/image.lm2#L78836)
- [`image\gpu\glDrawElementsInstancedANGLE`](../../docs/core_catalog/bindings/image.lm2#L78837)
- [`image\gpu\glDrawElementsInstancedARB`](../../docs/core_catalog/bindings/image.lm2#L78838)
- [`image\gpu\glDrawElementsInstancedBaseInstance`](../../docs/core_catalog/bindings/image.lm2#L78839)
- [`image\gpu\glDrawElementsInstancedBaseInstanceEXT`](../../docs/core_catalog/bindings/image.lm2#L78840)
- [`image\gpu\glDrawElementsInstancedEXT`](../../docs/core_catalog/bindings/image.lm2#L78846)
- [`image\gpu\glDrawElementsInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L78847)
- [`image\gpu\glDrawMeshArraysSUN`](../../docs/core_catalog/bindings/image.lm2#L78848)
- [`image\gpu\glDrawMeshTasksNV`](../../docs/core_catalog/bindings/image.lm2#L78850)
- [`image\gpu\glDrawPixels`](../../docs/core_catalog/bindings/image.lm2#L78851)
- [`image\gpu\glDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L78852)
- [`image\gpu\glDrawRangeElementArrayATI`](../../docs/core_catalog/bindings/image.lm2#L78853)
- [`image\gpu\glDrawRangeElements`](../../docs/core_catalog/bindings/image.lm2#L78854)
- [`image\gpu\glDrawRangeElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L78858)
- [`image\gpu\glEndList`](../../docs/core_catalog/bindings/image.lm2#L78902)
- [`image\gpu\glEndTilingQCOM`](../../docs/core_catalog/bindings/image.lm2#L78910)
- [`image\gpu\glListDrawCommandsStatesClientNV`](../../docs/core_catalog/bindings/image.lm2#L79719)
- [`image\gpu\glMultiDrawArrays`](../../docs/core_catalog/bindings/image.lm2#L79835)
- [`image\gpu\glMultiDrawArraysEXT`](../../docs/core_catalog/bindings/image.lm2#L79836)
- [`image\gpu\glMultiDrawElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79844)
- [`image\gpu\glMultiDrawElements`](../../docs/core_catalog/bindings/image.lm2#L79845)
- [`image\gpu\glMultiDrawElementsEXT`](../../docs/core_catalog/bindings/image.lm2#L79848)
- [`image\gpu\glMultiDrawRangeElementArrayAPPLE`](../../docs/core_catalog/bindings/image.lm2#L79858)
- [`image\gpu\glMultiModeDrawArraysIBM`](../../docs/core_catalog/bindings/image.lm2#L79859)
- [`image\gpu\glMultiModeDrawElementsIBM`](../../docs/core_catalog/bindings/image.lm2#L79860)
- [`image\gpu\glPointSize`](../../docs/core_catalog/bindings/image.lm2#L80158)
- [`image\gpu\glPointSizexOES`](../../docs/core_catalog/bindings/image.lm2#L80159)
- [`image\gpu\glRenderGpuMaskNV`](../../docs/core_catalog/bindings/image.lm2#L80441)
- [`image\gpu\scb_draw`](../../docs/core_catalog/bindings/image.lm2#L81563)
- [`image\gpu\scb_draw_ex`](../../docs/core_catalog/bindings/image.lm2#L81564)
- [`image\gpu\glEnd`](../../docs/core_catalog/bindings/image.lm2#L78897)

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

- [`image\gpu\glCallCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L78446)
- [`image\gpu\glCallList`](../../docs/core_catalog/bindings/image.lm2#L78447)
- [`image\gpu\glCallLists`](../../docs/core_catalog/bindings/image.lm2#L78448)
- [`image\gpu\glCommandListSegmentsNV`](../../docs/core_catalog/bindings/image.lm2#L78582)
- [`image\gpu\glCompileCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L78583)
- [`image\gpu\glCreateCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L78683)
- [`image\gpu\glDeleteCommandListsNV`](../../docs/core_catalog/bindings/image.lm2#L78727)
- [`image\gpu\glDeleteLists`](../../docs/core_catalog/bindings/image.lm2#L78733)
- [`image\gpu\glGenLists`](../../docs/core_catalog/bindings/image.lm2#L79059)
- [`image\gpu\glGetListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L79230)
- [`image\gpu\glGetListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L79231)
- [`image\gpu\glGetMapControlPointsNV`](../../docs/core_catalog/bindings/image.lm2#L79237)
- [`image\gpu\glGetPathColorGenfvNV`](../../docs/core_catalog/bindings/image.lm2#L79305)
- [`image\gpu\glGetPathColorGenivNV`](../../docs/core_catalog/bindings/image.lm2#L79306)
- [`image\gpu\glGetPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L79307)
- [`image\gpu\glGetPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L79308)
- [`image\gpu\glGetPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L79309)
- [`image\gpu\glGetPathLengthNV`](../../docs/core_catalog/bindings/image.lm2#L79310)
- [`image\gpu\glGetPathMetricRangeNV`](../../docs/core_catalog/bindings/image.lm2#L79311)
- [`image\gpu\glGetPathMetricsNV`](../../docs/core_catalog/bindings/image.lm2#L79312)
- [`image\gpu\glGetPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L79313)
- [`image\gpu\glGetPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L79314)
- [`image\gpu\glGetPathSpacingNV`](../../docs/core_catalog/bindings/image.lm2#L79315)
- [`image\gpu\glIsCommandListNV`](../../docs/core_catalog/bindings/image.lm2#L79646)
- [`image\gpu\glIsList`](../../docs/core_catalog/bindings/image.lm2#L79659)
- [`image\gpu\glIsPathNV`](../../docs/core_catalog/bindings/image.lm2#L79666)
- [`image\gpu\glIsPointInFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L79667)
- [`image\gpu\glIsPointInStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L79668)
- [`image\gpu\glListBase`](../../docs/core_catalog/bindings/image.lm2#L79718)
- [`image\gpu\glListParameterfSGIX`](../../docs/core_catalog/bindings/image.lm2#L79720)
- [`image\gpu\glListParameterfvSGIX`](../../docs/core_catalog/bindings/image.lm2#L79721)
- [`image\gpu\glListParameteriSGIX`](../../docs/core_catalog/bindings/image.lm2#L79722)
- [`image\gpu\glListParameterivSGIX`](../../docs/core_catalog/bindings/image.lm2#L79723)
- [`image\gpu\glNewList`](../../docs/core_catalog/bindings/image.lm2#L80046)
- [`image\gpu\glPathStencilDepthOffsetNV`](../../docs/core_catalog/bindings/image.lm2#L80114)
- [`image\gpu\glRectd`](../../docs/core_catalog/bindings/image.lm2#L80428)
- [`image\gpu\glRectdv`](../../docs/core_catalog/bindings/image.lm2#L80429)
- [`image\gpu\glRectf`](../../docs/core_catalog/bindings/image.lm2#L80430)
- [`image\gpu\glRectfv`](../../docs/core_catalog/bindings/image.lm2#L80431)
- [`image\gpu\glRecti`](../../docs/core_catalog/bindings/image.lm2#L80432)
- [`image\gpu\glRectiv`](../../docs/core_catalog/bindings/image.lm2#L80433)
- [`image\gpu\glRects`](../../docs/core_catalog/bindings/image.lm2#L80434)
- [`image\gpu\glRectsv`](../../docs/core_catalog/bindings/image.lm2#L80435)
- [`image\gpu\glRectxOES`](../../docs/core_catalog/bindings/image.lm2#L80436)
- [`image\gpu\glRectxvOES`](../../docs/core_catalog/bindings/image.lm2#L80437)
- [`image\gpu\scb_apply_scissor_rect`](../../docs/core_catalog/bindings/image.lm2#L81555)
- [`image\gpu\scb_apply_scissor_rectf`](../../docs/core_catalog/bindings/image.lm2#L81556)
- [`image\gpu\sg_add_commit_listener`](../../docs/core_catalog/bindings/image.lm2#L81638)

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

- [`image\gpu\glCopyPathNV`](../../docs/core_catalog/bindings/image.lm2#L78652)
- [`image\gpu\glCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L78674)
- [`image\gpu\glCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L78675)
- [`image\gpu\glCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L78676)
- [`image\gpu\glCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L78677)
- [`image\gpu\glDeletePathsNV`](../../docs/core_catalog/bindings/image.lm2#L78739)
- [`image\gpu\glGenPathsNV`](../../docs/core_catalog/bindings/image.lm2#L79062)
- [`image\gpu\glInterpolatePathsNV`](../../docs/core_catalog/bindings/image.lm2#L79633)
- [`image\gpu\glPathColorGenNV`](../../docs/core_catalog/bindings/image.lm2#L80099)
- [`image\gpu\glPathCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L80100)
- [`image\gpu\glPathCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L80101)
- [`image\gpu\glPathCoverDepthFuncNV`](../../docs/core_catalog/bindings/image.lm2#L80102)
- [`image\gpu\glPathDashArrayNV`](../../docs/core_catalog/bindings/image.lm2#L80103)
- [`image\gpu\glPathFogGenNV`](../../docs/core_catalog/bindings/image.lm2#L80104)
- [`image\gpu\glPathGlyphIndexArrayNV`](../../docs/core_catalog/bindings/image.lm2#L80105)
- [`image\gpu\glPathGlyphIndexRangeNV`](../../docs/core_catalog/bindings/image.lm2#L80106)
- [`image\gpu\glPathGlyphRangeNV`](../../docs/core_catalog/bindings/image.lm2#L80107)
- [`image\gpu\glPathGlyphsNV`](../../docs/core_catalog/bindings/image.lm2#L80108)
- [`image\gpu\glPathParameterfNV`](../../docs/core_catalog/bindings/image.lm2#L80110)
- [`image\gpu\glPathParameterfvNV`](../../docs/core_catalog/bindings/image.lm2#L80111)
- [`image\gpu\glPathParameteriNV`](../../docs/core_catalog/bindings/image.lm2#L80112)
- [`image\gpu\glPathParameterivNV`](../../docs/core_catalog/bindings/image.lm2#L80113)
- [`image\gpu\glPathStencilFuncNV`](../../docs/core_catalog/bindings/image.lm2#L80115)
- [`image\gpu\glPathStringNV`](../../docs/core_catalog/bindings/image.lm2#L80116)
- [`image\gpu\glPathSubCommandsNV`](../../docs/core_catalog/bindings/image.lm2#L80117)
- [`image\gpu\glPathSubCoordsNV`](../../docs/core_catalog/bindings/image.lm2#L80118)
- [`image\gpu\glPointAlongPathNV`](../../docs/core_catalog/bindings/image.lm2#L80144)
- [`image\gpu\glStencilFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L80606)
- [`image\gpu\glStencilFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L80607)
- [`image\gpu\glStencilStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L80617)
- [`image\gpu\glStencilStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L80618)
- [`image\gpu\glStencilThenCoverFillPathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L80619)
- [`image\gpu\glStencilThenCoverFillPathNV`](../../docs/core_catalog/bindings/image.lm2#L80620)
- [`image\gpu\glStencilThenCoverStrokePathInstancedNV`](../../docs/core_catalog/bindings/image.lm2#L80621)
- [`image\gpu\glStencilThenCoverStrokePathNV`](../../docs/core_catalog/bindings/image.lm2#L80622)
- [`image\gpu\glTransformPathNV`](../../docs/core_catalog/bindings/image.lm2#L80875)
- [`image\gpu\glWeightPathsNV`](../../docs/core_catalog/bindings/image.lm2#L81416)

<a id="family-drawing-bitmap"></a>
### Monochrome bitmaps

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `bitmap`, `width`, `height` | Bitmap image mask and dimensions in pixels. |
| `xorig`, `yorig`, `xmove`, `ymove` | Bitmap origin relative to the raster position and raster-position advance after drawing. |

- [`image\gpu\glBitmap`](../../docs/core_catalog/bindings/image.lm2#L78392)
- [`image\gpu\glBitmapxOES`](../../docs/core_catalog/bindings/image.lm2#L78393)

<a id="family-drawing-begin"></a>
### Beginning primitive recording

**Arguments**

| Parameters | Meaning and use |
| --- | --- |
| `mode` | Primitive mode for vertices submitted between Begin and End. |

- [`image\gpu\glBegin`](../../docs/core_catalog/bindings/image.lm2#L78311)

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
