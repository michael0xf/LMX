# Drawing and dispatch — 1

Drawing and dispatch — the SDL 3 and Sokol libraries.

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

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

- `image\gpu\SDL_BindGPUComputePipeline` — Binds a compute pipeline on a command buffer for use in compute dispatch.
- `image\gpu\SDL_BindGPUGraphicsPipeline` — Binds a graphics pipeline on a render pass to be used in rendering.
- `image\gpu\SDL_ComposeCustomBlendMode` — Compose a custom blend mode for renderers.
- `image\gpu\SDL_CreateGPUComputePipeline` — Creates a pipeline object to be used in a compute workflow.
- `image\gpu\SDL_CreateGPUGraphicsPipeline` — Creates a pipeline object to be used in a graphics workflow.
- `image\gpu\SDL_CreateGPURenderState` — Create custom GPU render state.
- `image\gpu\SDL_CreateGPURenderer` — Create a 2D GPU rendering context.
- `image\gpu\SDL_CreateSoftwareRenderer` — Create a 2D software rendering context for a surface.
- `image\gpu\SDL_DestroyGPURenderState` — Destroy custom GPU render state.
- `image\gpu\SDL_GetRenderDrawBlendMode` — Get the blend mode used for drawing operations.
- `image\gpu\SDL_ReleaseGPUComputePipeline` — Frees the given compute pipeline as soon as it is safe to do so.
- `image\gpu\SDL_ReleaseGPUGraphicsPipeline` — Frees the given graphics pipeline as soon as it is safe to do so.
- `image\gpu\SDL_SetGPURenderState` — Set custom GPU render state.
- `image\gpu\SDL_SetRenderDrawBlendMode` — Set the blend mode used for drawing operations.
- `image\gpu\scb_apply_pipeline`

<a id="family-drawing-compute"></a>
### Compute and copying

- `image\gpu\SDL_BeginGPUComputePass` — Begins a compute pass on a command buffer.
- `image\gpu\SDL_BeginGPUCopyPass` — Begins a copy pass on a command buffer.
- `image\gpu\SDL_DispatchGPUCompute`
- `image\gpu\SDL_DispatchGPUComputeIndirect` — Dispatches compute work with parameters set from a buffer.
- `image\gpu\SDL_EndGPUComputePass` — Ends the current compute pass.
- `image\gpu\SDL_EndGPUCopyPass` — Ends the current copy pass.
- `image\gpu\glDispatchCompute`
- `image\gpu\glDispatchComputeGroupSizeARB`
- `image\gpu\glDispatchComputeIndirect`
- `image\gpu\scb_dispatch`
- `image\gpu\scb_dispatch_indirect`

<a id="family-drawing-indirect"></a>
### Indirect commands

- `image\gpu\glDrawArraysIndirect`
- `image\gpu\glDrawElementsIndirect`
- `image\gpu\glDrawMeshTasksIndirectNV`
- `image\gpu\glMultiDrawArraysIndirect`
- `image\gpu\glMultiDrawArraysIndirectAMD`
- `image\gpu\glMultiDrawArraysIndirectBindlessCountNV`
- `image\gpu\glMultiDrawArraysIndirectBindlessNV`
- `image\gpu\glMultiDrawArraysIndirectCount`
- `image\gpu\glMultiDrawArraysIndirectCountARB`
- `image\gpu\glMultiDrawArraysIndirectEXT`
- `image\gpu\glMultiDrawElementsIndirect`
- `image\gpu\glMultiDrawElementsIndirectAMD`
- `image\gpu\glMultiDrawElementsIndirectBindlessCountNV`
- `image\gpu\glMultiDrawElementsIndirectBindlessNV`
- `image\gpu\glMultiDrawElementsIndirectCount`
- `image\gpu\glMultiDrawElementsIndirectCountARB`
- `image\gpu\glMultiDrawElementsIndirectEXT`
- `image\gpu\glMultiDrawMeshTasksIndirectCountNV`
- `image\gpu\glMultiDrawMeshTasksIndirectNV`
- `image\gpu\scb_draw_indirect`

<a id="family-drawing-geometry"></a>
### Geometry and drawing

- `image\gpu\SDL_ConvertEventToRenderCoordinates` — Convert the coordinates in an event to render coordinates.
- `image\gpu\SDL_GDKSuspendGPU`
- `image\gpu\SDL_GetCurrentRenderOutputSize` — Get the current output size in pixels of a rendering context.
- `image\gpu\SDL_GetRenderClipRect` — Get the clip rectangle for the current target.
- `image\gpu\SDL_GetRenderColorScale` — Get the color scale used for render operations.
- `image\gpu\SDL_GetRenderDrawColor` — Get the color used for drawing operations (Rect, Line and Clear).
- `image\gpu\SDL_GetRenderDrawColorFloat` — Get the color used for drawing operations (Rect, Line and Clear).
- `image\gpu\SDL_GetRenderLogicalPresentation` — Get device independent resolution and presentation mode for rendering.
- `image\gpu\SDL_GetRenderLogicalPresentationRect` — Get the final presentation rectangle for rendering.
- `image\gpu\SDL_GetRenderOutputSize` — Get the output size in pixels of a rendering context.
- `image\gpu\SDL_GetRenderSafeArea` — Get the safe area for rendering within the current viewport.
- `image\gpu\SDL_GetRenderScale` — Get the drawing scale for the current target.
- `image\gpu\SDL_GetRenderViewport` — Get the drawing area for the current target.
- `image\gpu\SDL_RenderClear` — Clear the current rendering target with the drawing color.
- `image\gpu\SDL_RenderClipEnabled` — Get whether clipping is enabled on the given render target.
- `image\gpu\SDL_RenderFillRect` — Fill a rectangle on the current rendering target with the drawing color at subpixel precision.
- `image\gpu\SDL_RenderFillRects` — Fill some number of rectangles on the current rendering target with the drawing color at subpixel precision.
- `image\gpu\SDL_RenderGeometry` — Render a list of triangles, optionally using a texture and indices into the vertex array Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).
- `image\gpu\SDL_RenderGeometryRaw` — Render a list of triangles, optionally using a texture and indices into the vertex arrays Color and alpha modulation is done per vertex (SDL_SetTextureColorMod and SDL_SetTextureAlphaMod are ignored).
- `image\gpu\SDL_RenderLine` — Draw a line on the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderLines` — Draw a series of connected lines on the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderPoint` — Draw a point on the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderPoints` — Draw multiple points on the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderPresent` — Update the screen with any rendering performed since the previous call.
- `image\gpu\SDL_RenderReadPixels` — Read pixels from the current rendering target.
- `image\gpu\SDL_RenderRect` — Draw a rectangle on the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderRects` — Draw some number of rectangles on the current rendering target at subpixel precision.
- `image\gpu\SDL_RenderViewportSet`
- `image\gpu\SDL_SetGPUBlendConstants` — Sets the current blend constants on a command buffer.
- `image\gpu\SDL_SetRenderClipRect` — Set the clip rectangle for rendering on the specified target.
- `image\gpu\SDL_SetRenderColorScale` — Set the color scale used for render operations.
- `image\gpu\SDL_SetRenderDrawColor` — Set the color used for drawing operations.
- `image\gpu\SDL_SetRenderDrawColorFloat` — Set the color used for drawing operations (Rect, Line and Clear).
- `image\gpu\SDL_SetRenderLogicalPresentation` — Set a device-independent resolution and presentation mode for rendering.
- `image\gpu\SDL_SetRenderScale` — Set the drawing scale for rendering on the current target.
- `image\gpu\SDL_SetRenderViewport` — Set the drawing area for rendering on the current target.
- `image\gpu\glBlendColor`
- `image\gpu\glBlendColorEXT`
- `image\gpu\glBlendColorxOES`
- `image\gpu\glBlendEquation`
- `image\gpu\glBlendEquationEXT`
- `image\gpu\glBlendEquationIndexedAMD`
- `image\gpu\glBlendEquationSeparate`
- `image\gpu\glBlendEquationSeparateEXT`
- `image\gpu\glBlendEquationSeparateIndexedAMD`
- `image\gpu\glBlendEquationSeparatei`
- `image\gpu\glBlendEquationSeparateiARB`
- `image\gpu\glBlendEquationSeparateiEXT`
- `image\gpu\glBlendEquationSeparateiOES`
- `image\gpu\glBlendEquationi`
- `image\gpu\glBlendEquationiARB`
- `image\gpu\glBlendEquationiEXT`
- `image\gpu\glBlendEquationiOES`
- `image\gpu\glBlendFunc`
- `image\gpu\glBlendFuncIndexedAMD`
- `image\gpu\glBlendFuncSeparate`
- `image\gpu\glBlendFuncSeparateEXT`
- `image\gpu\glBlendFuncSeparateINGR`
- `image\gpu\glBlendFuncSeparateIndexedAMD`
- `image\gpu\glBlendFuncSeparatei`
- `image\gpu\glBlendFuncSeparateiARB`
- `image\gpu\glBlendFuncSeparateiEXT`
- `image\gpu\glBlendFuncSeparateiOES`
- `image\gpu\glBlendFunci`
- `image\gpu\glBlendFunciARB`
- `image\gpu\glBlendFunciEXT`
- `image\gpu\glBlendFunciOES`
- `image\gpu\glBlendParameteriNV`
- `image\gpu\glDrawArrays`
- `image\gpu\glDrawArraysEXT`
- `image\gpu\glDrawArraysInstanced`
- `image\gpu\glDrawArraysInstancedANGLE`
- `image\gpu\glDrawArraysInstancedARB`
- `image\gpu\glDrawArraysInstancedBaseInstance`
- `image\gpu\glDrawArraysInstancedBaseInstanceEXT`
- `image\gpu\glDrawArraysInstancedEXT`
- `image\gpu\glDrawArraysInstancedNV`
- `image\gpu\glDrawCommandsAddressNV`
- `image\gpu\glDrawCommandsNV`
- `image\gpu\glDrawCommandsStatesAddressNV`
- `image\gpu\glDrawCommandsStatesNV`
- `image\gpu\glDrawElementArrayAPPLE`
- `image\gpu\glDrawElementArrayATI`
- `image\gpu\glDrawElements`
- `image\gpu\glDrawElementsInstanced`
- `image\gpu\glDrawElementsInstancedANGLE`
- `image\gpu\glDrawElementsInstancedARB`
- `image\gpu\glDrawElementsInstancedBaseInstance`
- `image\gpu\glDrawElementsInstancedBaseInstanceEXT`
- `image\gpu\glDrawElementsInstancedEXT`
- `image\gpu\glDrawElementsInstancedNV`
- `image\gpu\glDrawMeshArraysSUN`
- `image\gpu\glDrawMeshTasksNV`
- `image\gpu\glDrawPixels`
- `image\gpu\glDrawRangeElementArrayAPPLE`
- `image\gpu\glDrawRangeElementArrayATI`
- `image\gpu\glDrawRangeElements`
- `image\gpu\glDrawRangeElementsEXT`
- `image\gpu\glEndList`
- `image\gpu\glEndTilingQCOM`
- `image\gpu\glListDrawCommandsStatesClientNV`
- `image\gpu\glMultiDrawArrays`
- `image\gpu\glMultiDrawArraysEXT`
- `image\gpu\glMultiDrawElementArrayAPPLE`
- `image\gpu\glMultiDrawElements`
- `image\gpu\glMultiDrawElementsEXT`
- `image\gpu\glMultiDrawRangeElementArrayAPPLE`
- `image\gpu\glMultiModeDrawArraysIBM`
- `image\gpu\glMultiModeDrawElementsIBM`
- `image\gpu\glPointSize`
- `image\gpu\glPointSizexOES`
- `image\gpu\glRenderGpuMaskNV`
- `image\gpu\scb_draw`
- `image\gpu\scb_draw_ex`
- `image\gpu\glEnd`

<a id="family-drawing-state"></a>
### Command settings

- `image\gpu\glCallCommandListNV`
- `image\gpu\glCallList`
- `image\gpu\glCallLists`
- `image\gpu\glCommandListSegmentsNV`
- `image\gpu\glCompileCommandListNV`
- `image\gpu\glCreateCommandListsNV`
- `image\gpu\glDeleteCommandListsNV`
- `image\gpu\glDeleteLists`
- `image\gpu\glGenLists`
- `image\gpu\glGetListParameterfvSGIX`
- `image\gpu\glGetListParameterivSGIX`
- `image\gpu\glGetMapControlPointsNV`
- `image\gpu\glGetPathColorGenfvNV`
- `image\gpu\glGetPathColorGenivNV`
- `image\gpu\glGetPathCommandsNV`
- `image\gpu\glGetPathCoordsNV`
- `image\gpu\glGetPathDashArrayNV`
- `image\gpu\glGetPathLengthNV`
- `image\gpu\glGetPathMetricRangeNV`
- `image\gpu\glGetPathMetricsNV`
- `image\gpu\glGetPathParameterfvNV`
- `image\gpu\glGetPathParameterivNV`
- `image\gpu\glGetPathSpacingNV`
- `image\gpu\glIsCommandListNV`
- `image\gpu\glIsList`
- `image\gpu\glIsPathNV`
- `image\gpu\glIsPointInFillPathNV`
- `image\gpu\glIsPointInStrokePathNV`
- `image\gpu\glListBase`
- `image\gpu\glListParameterfSGIX`
- `image\gpu\glListParameterfvSGIX`
- `image\gpu\glListParameteriSGIX`
- `image\gpu\glListParameterivSGIX`
- `image\gpu\glNewList`
- `image\gpu\glPathStencilDepthOffsetNV`
- `image\gpu\glRectd`
- `image\gpu\glRectdv`
- `image\gpu\glRectf`
- `image\gpu\glRectfv`
- `image\gpu\glRecti`
- `image\gpu\glRectiv`
- `image\gpu\glRects`
- `image\gpu\glRectsv`
- `image\gpu\glRectxOES`
- `image\gpu\glRectxvOES`
- `image\gpu\scb_apply_scissor_rect`
- `image\gpu\scb_apply_scissor_rectf`
- `image\gpu\sg_add_commit_listener`

<a id="family-drawing-paths"></a>
### Vector paths, filling and stroking

- `image\gpu\glCopyPathNV`
- `image\gpu\glCoverFillPathInstancedNV`
- `image\gpu\glCoverFillPathNV`
- `image\gpu\glCoverStrokePathInstancedNV`
- `image\gpu\glCoverStrokePathNV`
- `image\gpu\glDeletePathsNV`
- `image\gpu\glGenPathsNV`
- `image\gpu\glInterpolatePathsNV`
- `image\gpu\glPathColorGenNV`
- `image\gpu\glPathCommandsNV`
- `image\gpu\glPathCoordsNV`
- `image\gpu\glPathCoverDepthFuncNV`
- `image\gpu\glPathDashArrayNV`
- `image\gpu\glPathFogGenNV`
- `image\gpu\glPathGlyphIndexArrayNV`
- `image\gpu\glPathGlyphIndexRangeNV`
- `image\gpu\glPathGlyphRangeNV`
- `image\gpu\glPathGlyphsNV`
- `image\gpu\glPathParameterfNV`
- `image\gpu\glPathParameterfvNV`
- `image\gpu\glPathParameteriNV`
- `image\gpu\glPathParameterivNV`
- `image\gpu\glPathStencilFuncNV`
- `image\gpu\glPathStringNV`
- `image\gpu\glPathSubCommandsNV`
- `image\gpu\glPathSubCoordsNV`
- `image\gpu\glPointAlongPathNV`
- `image\gpu\glStencilFillPathInstancedNV`
- `image\gpu\glStencilFillPathNV`
- `image\gpu\glStencilStrokePathInstancedNV`
- `image\gpu\glStencilStrokePathNV`
- `image\gpu\glStencilThenCoverFillPathInstancedNV`
- `image\gpu\glStencilThenCoverFillPathNV`
- `image\gpu\glStencilThenCoverStrokePathInstancedNV`
- `image\gpu\glStencilThenCoverStrokePathNV`
- `image\gpu\glTransformPathNV`
- `image\gpu\glWeightPathsNV`

<a id="family-drawing-bitmap"></a>
### Monochrome bitmaps

- `image\gpu\glBitmap`
- `image\gpu\glBitmapxOES`

<a id="family-drawing-begin"></a>
### Beginning primitive recording

- `image\gpu\glBegin`

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
