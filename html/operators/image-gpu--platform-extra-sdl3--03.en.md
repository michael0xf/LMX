# SDL3 — SDL3/SDL_opengl.h: glAccum … glMultiTexCoord2i

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)

Group: `image\gpu`.

<a id="library-platform-extra-sdl3"></a>
## SDL3

SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities.

[Library help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`image\gpu\glAccum`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L898) | `GLAPI void GLAPIENTRY glAccum ( GLenum op , GLfloat value )` |
| [`image\gpu\glActiveTexture`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2709) | `GLAPI void GLAPIENTRY glActiveTexture ( GLenum texture )` |
| [`image\gpu\glActiveTextureARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2957) | `GLAPI void GLAPIENTRY glActiveTextureARB ( GLenum texture )` |
| [`image\gpu\glAlphaFunc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L797) | `GLAPI void GLAPIENTRY glAlphaFunc ( GLenum func , GLclampf ref )` |
| [`image\gpu\glAreTexturesResident`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1356) | `GLAPI GLboolean GLAPIENTRY glAreTexturesResident ( GLsizei n , const GLuint * textures , GLboolean * residences )` |
| [`image\gpu\glArrayElement`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1182) | `GLAPI void GLAPIENTRY glArrayElement ( GLint i )` |
| [`image\gpu\glBegin`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L968) | `GLAPI void GLAPIENTRY glBegin ( GLenum mode )` |
| [`image\gpu\glBindTexture`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1350) | `GLAPI void GLAPIENTRY glBindTexture ( GLenum target , GLuint texture )` |
| [`image\gpu\glBitmap`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1249) | `GLAPI void GLAPIENTRY glBitmap ( GLsizei width , GLsizei height , GLfloat xorig , GLfloat yorig , GLfloat xmove , GLfloat ymove , const GLubyte * bitmap )` |
| [`image\gpu\glBlendColor`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2406) | `GLAPI void GLAPIENTRY glBlendColor ( GLclampf red , GLclampf green , GLclampf blue , GLclampf alpha )` |
| [`image\gpu\glBlendEquation`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2404) | `GLAPI void GLAPIENTRY glBlendEquation ( GLenum mode )` |
| [`image\gpu\glBlendFunc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L799) | `GLAPI void GLAPIENTRY glBlendFunc ( GLenum sfactor , GLenum dfactor )` |
| [`image\gpu\glCallList`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L956) | `GLAPI void GLAPIENTRY glCallList ( GLuint list )` |
| [`image\gpu\glCallLists`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L958) | `GLAPI void GLAPIENTRY glCallLists ( GLsizei n , GLenum type , const GLvoid * lists )` |
| [`image\gpu\glClear`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L791) | `GLAPI void GLAPIENTRY glClear ( GLbitfield mask )` |
| [`image\gpu\glClearAccum`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L896) | `GLAPI void GLAPIENTRY glClearAccum ( GLfloat red , GLfloat green , GLfloat blue , GLfloat alpha )` |
| [`image\gpu\glClearColor`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L789) | `GLAPI void GLAPIENTRY glClearColor ( GLclampf red , GLclampf green , GLclampf blue , GLclampf alpha )` |
| [`image\gpu\glClearDepth`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L883) | `GLAPI void GLAPIENTRY glClearDepth ( GLclampd depth )` |
| [`image\gpu\glClearIndex`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L787) | `GLAPI void GLAPIENTRY glClearIndex ( GLfloat c )` |
| [`image\gpu\glClearStencil`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1277) | `GLAPI void GLAPIENTRY glClearStencil ( GLint s )` |
| [`image\gpu\glClientActiveTexture`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2711) | `GLAPI void GLAPIENTRY glClientActiveTexture ( GLenum texture )` |
| [`image\gpu\glClientActiveTextureARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2958) | `GLAPI void GLAPIENTRY glClientActiveTextureARB ( GLenum texture )` |
| [`image\gpu\glClipPlane`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L827) | `GLAPI void GLAPIENTRY glClipPlane ( GLenum plane , const GLdouble * equation )` |
| [`image\gpu\glColor3b`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1029) | `GLAPI void GLAPIENTRY glColor3b ( GLbyte red , GLbyte green , GLbyte blue )` |
| [`image\gpu\glColor3bv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1056) | `GLAPI void GLAPIENTRY glColor3bv ( const GLbyte * v )` |
| [`image\gpu\glColor3d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1030) | `GLAPI void GLAPIENTRY glColor3d ( GLdouble red , GLdouble green , GLdouble blue )` |
| [`image\gpu\glColor3dv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1057) | `GLAPI void GLAPIENTRY glColor3dv ( const GLdouble * v )` |
| [`image\gpu\glColor3f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1031) | `GLAPI void GLAPIENTRY glColor3f ( GLfloat red , GLfloat green , GLfloat blue )` |
| [`image\gpu\glColor3fv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1058) | `GLAPI void GLAPIENTRY glColor3fv ( const GLfloat * v )` |
| [`image\gpu\glColor3i`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1032) | `GLAPI void GLAPIENTRY glColor3i ( GLint red , GLint green , GLint blue )` |
| [`image\gpu\glColor3iv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1059) | `GLAPI void GLAPIENTRY glColor3iv ( const GLint * v )` |
| [`image\gpu\glColor3s`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1033) | `GLAPI void GLAPIENTRY glColor3s ( GLshort red , GLshort green , GLshort blue )` |
| [`image\gpu\glColor3sv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1060) | `GLAPI void GLAPIENTRY glColor3sv ( const GLshort * v )` |
| [`image\gpu\glColor3ub`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1034) | `GLAPI void GLAPIENTRY glColor3ub ( GLubyte red , GLubyte green , GLubyte blue )` |
| [`image\gpu\glColor3ubv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1061) | `GLAPI void GLAPIENTRY glColor3ubv ( const GLubyte * v )` |
| [`image\gpu\glColor3ui`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1035) | `GLAPI void GLAPIENTRY glColor3ui ( GLuint red , GLuint green , GLuint blue )` |
| [`image\gpu\glColor3uiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1062) | `GLAPI void GLAPIENTRY glColor3uiv ( const GLuint * v )` |
| [`image\gpu\glColor3us`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1036) | `GLAPI void GLAPIENTRY glColor3us ( GLushort red , GLushort green , GLushort blue )` |
| [`image\gpu\glColor3usv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1063) | `GLAPI void GLAPIENTRY glColor3usv ( const GLushort * v )` |
| [`image\gpu\glColor4b`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1038) | `GLAPI void GLAPIENTRY glColor4b ( GLbyte red , GLbyte green , GLbyte blue , GLbyte alpha )` |
| [`image\gpu\glColor4bv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1065) | `GLAPI void GLAPIENTRY glColor4bv ( const GLbyte * v )` |
| [`image\gpu\glColor4d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1040) | `GLAPI void GLAPIENTRY glColor4d ( GLdouble red , GLdouble green , GLdouble blue , GLdouble alpha )` |
| [`image\gpu\glColor4dv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1066) | `GLAPI void GLAPIENTRY glColor4dv ( const GLdouble * v )` |
| [`image\gpu\glColor4f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1042) | `GLAPI void GLAPIENTRY glColor4f ( GLfloat red , GLfloat green , GLfloat blue , GLfloat alpha )` |
| [`image\gpu\glColor4fv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1067) | `GLAPI void GLAPIENTRY glColor4fv ( const GLfloat * v )` |
| [`image\gpu\glColor4i`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1044) | `GLAPI void GLAPIENTRY glColor4i ( GLint red , GLint green , GLint blue , GLint alpha )` |
| [`image\gpu\glColor4iv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1068) | `GLAPI void GLAPIENTRY glColor4iv ( const GLint * v )` |
| [`image\gpu\glColor4s`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1046) | `GLAPI void GLAPIENTRY glColor4s ( GLshort red , GLshort green , GLshort blue , GLshort alpha )` |
| [`image\gpu\glColor4sv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1069) | `GLAPI void GLAPIENTRY glColor4sv ( const GLshort * v )` |
| [`image\gpu\glColor4ub`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1048) | `GLAPI void GLAPIENTRY glColor4ub ( GLubyte red , GLubyte green , GLubyte blue , GLubyte alpha )` |
| [`image\gpu\glColor4ubv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1070) | `GLAPI void GLAPIENTRY glColor4ubv ( const GLubyte * v )` |
| [`image\gpu\glColor4ui`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1050) | `GLAPI void GLAPIENTRY glColor4ui ( GLuint red , GLuint green , GLuint blue , GLuint alpha )` |
| [`image\gpu\glColor4uiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1071) | `GLAPI void GLAPIENTRY glColor4uiv ( const GLuint * v )` |
| [`image\gpu\glColor4us`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1052) | `GLAPI void GLAPIENTRY glColor4us ( GLushort red , GLushort green , GLushort blue , GLushort alpha )` |
| [`image\gpu\glColor4usv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1072) | `GLAPI void GLAPIENTRY glColor4usv ( const GLushort * v )` |
| [`image\gpu\glColorMask`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L795) | `GLAPI void GLAPIENTRY glColorMask ( GLboolean red , GLboolean green , GLboolean blue , GLboolean alpha )` |
| [`image\gpu\glColorMaterial`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1223) | `GLAPI void GLAPIENTRY glColorMaterial ( GLenum face , GLenum mode )` |
| [`image\gpu\glColorPointer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1169) | `GLAPI void GLAPIENTRY glColorPointer ( GLint size , GLenum type , GLsizei stride , const GLvoid * ptr )` |
| [`image\gpu\glColorSubTable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2378) | `GLAPI void GLAPIENTRY glColorSubTable ( GLenum target , GLsizei start , GLsizei count , GLenum format , GLenum type , const GLvoid * data )` |
| [`image\gpu\glColorTable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2374) | `GLAPI void GLAPIENTRY glColorTable ( GLenum target , GLenum internalformat , GLsizei width , GLenum format , GLenum type , const GLvoid * table )` |
| [`image\gpu\glColorTableParameterfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2386) | `GLAPI void GLAPIENTRY glColorTableParameterfv ( GLenum target , GLenum pname , const GLfloat * params )` |
| [`image\gpu\glColorTableParameteriv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2383) | `GLAPI void GLAPIENTRY glColorTableParameteriv ( GLenum target , GLenum pname , const GLint * params )` |
| [`image\gpu\glCompressedTexImage1D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2713) | `GLAPI void GLAPIENTRY glCompressedTexImage1D ( GLenum target , GLint level , GLenum internalformat , GLsizei width , GLint border , GLsizei imageSize , const GLvoid * data )` |
| [`image\gpu\glCompressedTexImage2D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2715) | `GLAPI void GLAPIENTRY glCompressedTexImage2D ( GLenum target , GLint level , GLenum internalformat , GLsizei width , GLsizei height , GLint border , GLsizei imageSize , const GLvoid * data )` |
| [`image\gpu\glCompressedTexImage3D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2717) | `GLAPI void GLAPIENTRY glCompressedTexImage3D ( GLenum target , GLint level , GLenum internalformat , GLsizei width , GLsizei height , GLsizei depth , GLint border , GLsizei imageSize , const GLvoid * data )` |
| [`image\gpu\glCompressedTexSubImage1D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2719) | `GLAPI void GLAPIENTRY glCompressedTexSubImage1D ( GLenum target , GLint level , GLint xoffset , GLsizei width , GLenum format , GLsizei imageSize , const GLvoid * data )` |
| [`image\gpu\glCompressedTexSubImage2D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2721) | `GLAPI void GLAPIENTRY glCompressedTexSubImage2D ( GLenum target , GLint level , GLint xoffset , GLint yoffset , GLsizei width , GLsizei height , GLenum format , GLsizei imageSize , const GLvoid * data )` |
| [`image\gpu\glCompressedTexSubImage3D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2723) | `GLAPI void GLAPIENTRY glCompressedTexSubImage3D ( GLenum target , GLint level , GLint xoffset , GLint yoffset , GLint zoffset , GLsizei width , GLsizei height , GLsizei depth , GLenum format , GLsizei imageSize , const GLvoid * data )` |
| [`image\gpu\glConvolutionFilter1D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2439) | `GLAPI void GLAPIENTRY glConvolutionFilter1D ( GLenum target , GLenum internalformat , GLsizei width , GLenum format , GLenum type , const GLvoid * image )` |
| [`image\gpu\glConvolutionFilter2D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2443) | `GLAPI void GLAPIENTRY glConvolutionFilter2D ( GLenum target , GLenum internalformat , GLsizei width , GLsizei height , GLenum format , GLenum type , const GLvoid * image )` |
| [`image\gpu\glConvolutionParameterf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2447) | `GLAPI void GLAPIENTRY glConvolutionParameterf ( GLenum target , GLenum pname , GLfloat params )` |
| [`image\gpu\glConvolutionParameterfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2450) | `GLAPI void GLAPIENTRY glConvolutionParameterfv ( GLenum target , GLenum pname , const GLfloat * params )` |
| [`image\gpu\glConvolutionParameteri`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2453) | `GLAPI void GLAPIENTRY glConvolutionParameteri ( GLenum target , GLenum pname , GLint params )` |
| [`image\gpu\glConvolutionParameteriv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2456) | `GLAPI void GLAPIENTRY glConvolutionParameteriv ( GLenum target , GLenum pname , const GLint * params )` |
| [`image\gpu\glCopyColorSubTable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2389) | `GLAPI void GLAPIENTRY glCopyColorSubTable ( GLenum target , GLsizei start , GLint x , GLint y , GLsizei width )` |
| [`image\gpu\glCopyColorTable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2392) | `GLAPI void GLAPIENTRY glCopyColorTable ( GLenum target , GLenum internalformat , GLint x , GLint y , GLsizei width )` |
| [`image\gpu\glCopyConvolutionFilter1D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2459) | `GLAPI void GLAPIENTRY glCopyConvolutionFilter1D ( GLenum target , GLenum internalformat , GLint x , GLint y , GLsizei width )` |
| [`image\gpu\glCopyConvolutionFilter2D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2462) | `GLAPI void GLAPIENTRY glCopyConvolutionFilter2D ( GLenum target , GLenum internalformat , GLint x , GLint y , GLsizei width , GLsizei height )` |
| [`image\gpu\glCopyPixels`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1263) | `GLAPI void GLAPIENTRY glCopyPixels ( GLint x , GLint y , GLsizei width , GLsizei height , GLenum type )` |
| [`image\gpu\glCopyTexImage1D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1376) | `GLAPI void GLAPIENTRY glCopyTexImage1D ( GLenum target , GLint level , GLenum internalformat , GLint x , GLint y , GLsizei width , GLint border )` |
| [`image\gpu\glCopyTexImage2D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1382) | `GLAPI void GLAPIENTRY glCopyTexImage2D ( GLenum target , GLint level , GLenum internalformat , GLint x , GLint y , GLsizei width , GLsizei height , GLint border )` |
| [`image\gpu\glCopyTexSubImage1D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1389) | `GLAPI void GLAPIENTRY glCopyTexSubImage1D ( GLenum target , GLint level , GLint xoffset , GLint x , GLint y , GLsizei width )` |
| [`image\gpu\glCopyTexSubImage2D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1394) | `GLAPI void GLAPIENTRY glCopyTexSubImage2D ( GLenum target , GLint level , GLint xoffset , GLint yoffset , GLint x , GLint y , GLsizei width , GLsizei height )` |
| [`image\gpu\glCopyTexSubImage3D`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2251) | `GLAPI void GLAPIENTRY glCopyTexSubImage3D ( GLenum target , GLint level , GLint xoffset , GLint yoffset , GLint zoffset , GLint x , GLint y , GLsizei width , GLsizei height )` |
| [`image\gpu\glCullFace`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L803) | `GLAPI void GLAPIENTRY glCullFace ( GLenum mode )` |
| [`image\gpu\glDeleteLists`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L948) | `GLAPI void GLAPIENTRY glDeleteLists ( GLuint list , GLsizei range )` |
| [`image\gpu\glDeleteTextures`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1348) | `GLAPI void GLAPIENTRY glDeleteTextures ( GLsizei n , const GLuint * textures )` |
| [`image\gpu\glDepthFunc`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L885) | `GLAPI void GLAPIENTRY glDepthFunc ( GLenum func )` |
| [`image\gpu\glDepthMask`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L887) | `GLAPI void GLAPIENTRY glDepthMask ( GLboolean flag )` |
| [`image\gpu\glDepthRange`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L889) | `GLAPI void GLAPIENTRY glDepthRange ( GLclampd near_val , GLclampd far_val )` |
| [`image\gpu\glDisable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L837) | `GLAPI void GLAPIENTRY glDisable ( GLenum cap )` |
| [`image\gpu\glDisableClientState`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L844) | `GLAPI void GLAPIENTRY glDisableClientState ( GLenum cap )` |
| [`image\gpu\glDrawArrays`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1184) | `GLAPI void GLAPIENTRY glDrawArrays ( GLenum mode , GLint first , GLsizei count )` |
| [`image\gpu\glDrawBuffer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L831) | `GLAPI void GLAPIENTRY glDrawBuffer ( GLenum mode )` |
| [`image\gpu\glDrawElements`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1186) | `GLAPI void GLAPIENTRY glDrawElements ( GLenum mode , GLsizei count , GLenum type , const GLvoid * indices )` |
| [`image\gpu\glDrawPixels`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1259) | `GLAPI void GLAPIENTRY glDrawPixels ( GLsizei width , GLsizei height , GLenum format , GLenum type , const GLvoid * pixels )` |
| [`image\gpu\glDrawRangeElements`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2234) | `GLAPI void GLAPIENTRY glDrawRangeElements ( GLenum mode , GLuint start , GLuint end , GLsizei count , GLenum type , const GLvoid * indices )` |
| [`image\gpu\glEdgeFlag`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L821) | `GLAPI void GLAPIENTRY glEdgeFlag ( GLboolean flag )` |
| [`image\gpu\glEdgeFlagPointer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1178) | `GLAPI void GLAPIENTRY glEdgeFlagPointer ( GLsizei stride , const GLvoid * ptr )` |
| [`image\gpu\glEdgeFlagv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L823) | `GLAPI void GLAPIENTRY glEdgeFlagv ( const GLboolean * flag )` |
| [`image\gpu\glEnable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L835) | `GLAPI void GLAPIENTRY glEnable ( GLenum cap )` |
| [`image\gpu\glEnableClientState`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L842) | `GLAPI void GLAPIENTRY glEnableClientState ( GLenum cap )` |
| [`image\gpu\glEnd`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L970) | `GLAPI void GLAPIENTRY glEnd ( void )` |
| [`image\gpu\glEndList`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L954) | `GLAPI void GLAPIENTRY glEndList ( void )` |
| [`image\gpu\glEvalCoord1d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1424) | `GLAPI void GLAPIENTRY glEvalCoord1d ( GLdouble u )` |
| [`image\gpu\glEvalCoord1dv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1427) | `GLAPI void GLAPIENTRY glEvalCoord1dv ( const GLdouble * u )` |
| [`image\gpu\glEvalCoord1f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1425) | `GLAPI void GLAPIENTRY glEvalCoord1f ( GLfloat u )` |
| [`image\gpu\glEvalCoord1fv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1428) | `GLAPI void GLAPIENTRY glEvalCoord1fv ( const GLfloat * u )` |
| [`image\gpu\glEvalCoord2d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1430) | `GLAPI void GLAPIENTRY glEvalCoord2d ( GLdouble u , GLdouble v )` |
| [`image\gpu\glEvalCoord2dv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1433) | `GLAPI void GLAPIENTRY glEvalCoord2dv ( const GLdouble * u )` |
| [`image\gpu\glEvalCoord2f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1431) | `GLAPI void GLAPIENTRY glEvalCoord2f ( GLfloat u , GLfloat v )` |
| [`image\gpu\glEvalCoord2fv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1434) | `GLAPI void GLAPIENTRY glEvalCoord2fv ( const GLfloat * u )` |
| [`image\gpu\glEvalMesh1`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1448) | `GLAPI void GLAPIENTRY glEvalMesh1 ( GLenum mode , GLint i1 , GLint i2 )` |
| [`image\gpu\glEvalMesh2`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1450) | `GLAPI void GLAPIENTRY glEvalMesh2 ( GLenum mode , GLint i1 , GLint i2 , GLint j1 , GLint j2 )` |
| [`image\gpu\glEvalPoint1`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1444) | `GLAPI void GLAPIENTRY glEvalPoint1 ( GLint i )` |
| [`image\gpu\glEvalPoint2`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1446) | `GLAPI void GLAPIENTRY glEvalPoint2 ( GLint i , GLint j )` |
| [`image\gpu\glFeedbackBuffer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1470) | `GLAPI void GLAPIENTRY glFeedbackBuffer ( GLsizei size , GLenum type , GLfloat * buffer )` |
| [`image\gpu\glFinish`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L872) | `GLAPI void GLAPIENTRY glFinish ( void )` |
| [`image\gpu\glFlush`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L874) | `GLAPI void GLAPIENTRY glFlush ( void )` |
| [`image\gpu\glFogf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1457) | `GLAPI void GLAPIENTRY glFogf ( GLenum pname , GLfloat param )` |
| [`image\gpu\glFogfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1461) | `GLAPI void GLAPIENTRY glFogfv ( GLenum pname , const GLfloat * params )` |
| [`image\gpu\glFogi`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1459) | `GLAPI void GLAPIENTRY glFogi ( GLenum pname , GLint param )` |
| [`image\gpu\glFogiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1463) | `GLAPI void GLAPIENTRY glFogiv ( GLenum pname , const GLint * params )` |
| [`image\gpu\glFrontFace`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L805) | `GLAPI void GLAPIENTRY glFrontFace ( GLenum mode )` |
| [`image\gpu\glFrustum`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L911) | `GLAPI void GLAPIENTRY glFrustum ( GLdouble left , GLdouble right , GLdouble bottom , GLdouble top , GLdouble near_val , GLdouble far_val )` |
| [`image\gpu\glGenLists`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L950) | `GLAPI GLuint GLAPIENTRY glGenLists ( GLsizei range )` |
| [`image\gpu\glGenTextures`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1346) | `GLAPI void GLAPIENTRY glGenTextures ( GLsizei n , GLuint * textures )` |
| [`image\gpu\glGetBooleanv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L847) | `GLAPI void GLAPIENTRY glGetBooleanv ( GLenum pname , GLboolean * params )` |
| [`image\gpu\glGetClipPlane`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L829) | `GLAPI void GLAPIENTRY glGetClipPlane ( GLenum plane , GLdouble * equation )` |
| [`image\gpu\glGetColorTable`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2395) | `GLAPI void GLAPIENTRY glGetColorTable ( GLenum target , GLenum format , GLenum type , GLvoid * table )` |
| [`image\gpu\glGetColorTableParameterfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2398) | `GLAPI void GLAPIENTRY glGetColorTableParameterfv ( GLenum target , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetColorTableParameteriv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2401) | `GLAPI void GLAPIENTRY glGetColorTableParameteriv ( GLenum target , GLenum pname , GLint * params )` |
| [`image\gpu\glGetCompressedTexImage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2725) | `GLAPI void GLAPIENTRY glGetCompressedTexImage ( GLenum target , GLint lod , GLvoid * img )` |
| [`image\gpu\glGetConvolutionFilter`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2466) | `GLAPI void GLAPIENTRY glGetConvolutionFilter ( GLenum target , GLenum format , GLenum type , GLvoid * image )` |
| [`image\gpu\glGetConvolutionParameterfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2469) | `GLAPI void GLAPIENTRY glGetConvolutionParameterfv ( GLenum target , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetConvolutionParameteriv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2472) | `GLAPI void GLAPIENTRY glGetConvolutionParameteriv ( GLenum target , GLenum pname , GLint * params )` |
| [`image\gpu\glGetDoublev`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L849) | `GLAPI void GLAPIENTRY glGetDoublev ( GLenum pname , GLdouble * params )` |
| [`image\gpu\glGetError`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L868) | `GLAPI GLenum GLAPIENTRY glGetError ( void )` |
| [`image\gpu\glGetFloatv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L851) | `GLAPI void GLAPIENTRY glGetFloatv ( GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetHistogram`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2414) | `GLAPI void GLAPIENTRY glGetHistogram ( GLenum target , GLboolean reset , GLenum format , GLenum type , GLvoid * values )` |
| [`image\gpu\glGetHistogramParameterfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2418) | `GLAPI void GLAPIENTRY glGetHistogramParameterfv ( GLenum target , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetHistogramParameteriv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2421) | `GLAPI void GLAPIENTRY glGetHistogramParameteriv ( GLenum target , GLenum pname , GLint * params )` |
| [`image\gpu\glGetIntegerv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L853) | `GLAPI void GLAPIENTRY glGetIntegerv ( GLenum pname , GLint * params )` |
| [`image\gpu\glGetLightfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1205) | `GLAPI void GLAPIENTRY glGetLightfv ( GLenum light , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetLightiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1207) | `GLAPI void GLAPIENTRY glGetLightiv ( GLenum light , GLenum pname , GLint * params )` |
| [`image\gpu\glGetMapdv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1420) | `GLAPI void GLAPIENTRY glGetMapdv ( GLenum target , GLenum query , GLdouble * v )` |
| [`image\gpu\glGetMapfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1421) | `GLAPI void GLAPIENTRY glGetMapfv ( GLenum target , GLenum query , GLfloat * v )` |
| [`image\gpu\glGetMapiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1422) | `GLAPI void GLAPIENTRY glGetMapiv ( GLenum target , GLenum query , GLint * v )` |
| [`image\gpu\glGetMaterialfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1220) | `GLAPI void GLAPIENTRY glGetMaterialfv ( GLenum face , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetMaterialiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1221) | `GLAPI void GLAPIENTRY glGetMaterialiv ( GLenum face , GLenum pname , GLint * params )` |
| [`image\gpu\glGetMinmax`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2429) | `GLAPI void GLAPIENTRY glGetMinmax ( GLenum target , GLboolean reset , GLenum format , GLenum types , GLvoid * values )` |
| [`image\gpu\glGetMinmaxParameterfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2433) | `GLAPI void GLAPIENTRY glGetMinmaxParameterfv ( GLenum target , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetMinmaxParameteriv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2436) | `GLAPI void GLAPIENTRY glGetMinmaxParameteriv ( GLenum target , GLenum pname , GLint * params )` |
| [`image\gpu\glGetPixelMapfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1245) | `GLAPI void GLAPIENTRY glGetPixelMapfv ( GLenum map , GLfloat * values )` |
| [`image\gpu\glGetPixelMapuiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1246) | `GLAPI void GLAPIENTRY glGetPixelMapuiv ( GLenum map , GLuint * values )` |
| [`image\gpu\glGetPixelMapusv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1247) | `GLAPI void GLAPIENTRY glGetPixelMapusv ( GLenum map , GLushort * values )` |
| [`image\gpu\glGetPointerv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1180) | `GLAPI void GLAPIENTRY glGetPointerv ( GLenum pname , GLvoid * * params )` |
| [`image\gpu\glGetPolygonStipple`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L819) | `GLAPI void GLAPIENTRY glGetPolygonStipple ( GLubyte * mask )` |
| [`image\gpu\glGetSeparableFilter`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2479) | `GLAPI void GLAPIENTRY glGetSeparableFilter ( GLenum target , GLenum format , GLenum type , GLvoid * row , GLvoid * column , GLvoid * span )` |
| [`image\gpu\glGetString`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L870) | `GLAPI const GLubyte * GLAPIENTRY glGetString ( GLenum name )` |
| [`image\gpu\glGetTexEnvfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1304) | `GLAPI void GLAPIENTRY glGetTexEnvfv ( GLenum target , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetTexEnviv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1305) | `GLAPI void GLAPIENTRY glGetTexEnviv ( GLenum target , GLenum pname , GLint * params )` |
| [`image\gpu\glGetTexGendv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1293) | `GLAPI void GLAPIENTRY glGetTexGendv ( GLenum coord , GLenum pname , GLdouble * params )` |
| [`image\gpu\glGetTexGenfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1294) | `GLAPI void GLAPIENTRY glGetTexGenfv ( GLenum coord , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetTexGeniv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1295) | `GLAPI void GLAPIENTRY glGetTexGeniv ( GLenum coord , GLenum pname , GLint * params )` |
| [`image\gpu\glGetTexImage`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1339) | `GLAPI void GLAPIENTRY glGetTexImage ( GLenum target , GLint level , GLenum format , GLenum type , GLvoid * pixels )` |
| [`image\gpu\glGetTexLevelParameterfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1321) | `GLAPI void GLAPIENTRY glGetTexLevelParameterfv ( GLenum target , GLint level , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetTexLevelParameteriv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1323) | `GLAPI void GLAPIENTRY glGetTexLevelParameteriv ( GLenum target , GLint level , GLenum pname , GLint * params )` |
| [`image\gpu\glGetTexParameterfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1316) | `GLAPI void GLAPIENTRY glGetTexParameterfv ( GLenum target , GLenum pname , GLfloat * params )` |
| [`image\gpu\glGetTexParameteriv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1318) | `GLAPI void GLAPIENTRY glGetTexParameteriv ( GLenum target , GLenum pname , GLint * params )` |
| [`image\gpu\glHint`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L876) | `GLAPI void GLAPIENTRY glHint ( GLenum target , GLenum mode )` |
| [`image\gpu\glHistogram`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2409) | `GLAPI void GLAPIENTRY glHistogram ( GLenum target , GLsizei width , GLenum internalformat , GLboolean sink )` |
| [`image\gpu\glIndexMask`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L793) | `GLAPI void GLAPIENTRY glIndexMask ( GLuint mask )` |
| [`image\gpu\glIndexPointer`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1172) | `GLAPI void GLAPIENTRY glIndexPointer ( GLenum type , GLsizei stride , const GLvoid * ptr )` |
| [`image\gpu\glIndexd`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1017) | `GLAPI void GLAPIENTRY glIndexd ( GLdouble c )` |
| [`image\gpu\glIndexdv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1023) | `GLAPI void GLAPIENTRY glIndexdv ( const GLdouble * c )` |
| [`image\gpu\glIndexf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1018) | `GLAPI void GLAPIENTRY glIndexf ( GLfloat c )` |
| [`image\gpu\glIndexfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1024) | `GLAPI void GLAPIENTRY glIndexfv ( const GLfloat * c )` |
| [`image\gpu\glIndexi`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1019) | `GLAPI void GLAPIENTRY glIndexi ( GLint c )` |
| [`image\gpu\glIndexiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1025) | `GLAPI void GLAPIENTRY glIndexiv ( const GLint * c )` |
| [`image\gpu\glIndexs`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1020) | `GLAPI void GLAPIENTRY glIndexs ( GLshort c )` |
| [`image\gpu\glIndexsv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1026) | `GLAPI void GLAPIENTRY glIndexsv ( const GLshort * c )` |
| [`image\gpu\glIndexub`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1021) | `GLAPI void GLAPIENTRY glIndexub ( GLubyte c )` |
| [`image\gpu\glIndexubv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1027) | `GLAPI void GLAPIENTRY glIndexubv ( const GLubyte * c )` |
| [`image\gpu\glInitNames`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1476) | `GLAPI void GLAPIENTRY glInitNames ( void )` |
| [`image\gpu\glInterleavedArrays`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1189) | `GLAPI void GLAPIENTRY glInterleavedArrays ( GLenum format , GLsizei stride , const GLvoid * pointer )` |
| [`image\gpu\glIsEnabled`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L839) | `GLAPI GLboolean GLAPIENTRY glIsEnabled ( GLenum cap )` |
| [`image\gpu\glIsList`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L946) | `GLAPI GLboolean GLAPIENTRY glIsList ( GLuint list )` |
| [`image\gpu\glIsTexture`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1360) | `GLAPI GLboolean GLAPIENTRY glIsTexture ( GLuint texture )` |
| [`image\gpu\glLightModelf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1210) | `GLAPI void GLAPIENTRY glLightModelf ( GLenum pname , GLfloat param )` |
| [`image\gpu\glLightModelfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1212) | `GLAPI void GLAPIENTRY glLightModelfv ( GLenum pname , const GLfloat * params )` |
| [`image\gpu\glLightModeli`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1211) | `GLAPI void GLAPIENTRY glLightModeli ( GLenum pname , GLint param )` |
| [`image\gpu\glLightModeliv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1213) | `GLAPI void GLAPIENTRY glLightModeliv ( GLenum pname , const GLint * params )` |
| [`image\gpu\glLightf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1198) | `GLAPI void GLAPIENTRY glLightf ( GLenum light , GLenum pname , GLfloat param )` |
| [`image\gpu\glLightfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1200) | `GLAPI void GLAPIENTRY glLightfv ( GLenum light , GLenum pname , const GLfloat * params )` |
| [`image\gpu\glLighti`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1199) | `GLAPI void GLAPIENTRY glLighti ( GLenum light , GLenum pname , GLint param )` |
| [`image\gpu\glLightiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1202) | `GLAPI void GLAPIENTRY glLightiv ( GLenum light , GLenum pname , const GLint * params )` |
| [`image\gpu\glLineStipple`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L811) | `GLAPI void GLAPIENTRY glLineStipple ( GLint factor , GLushort pattern )` |
| [`image\gpu\glLineWidth`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L809) | `GLAPI void GLAPIENTRY glLineWidth ( GLfloat width )` |
| [`image\gpu\glListBase`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L961) | `GLAPI void GLAPIENTRY glListBase ( GLuint base )` |
| [`image\gpu\glLoadIdentity`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L922) | `GLAPI void GLAPIENTRY glLoadIdentity ( void )` |
| [`image\gpu\glLoadMatrixd`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L924) | `GLAPI void GLAPIENTRY glLoadMatrixd ( const GLdouble * m )` |
| [`image\gpu\glLoadMatrixf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L925) | `GLAPI void GLAPIENTRY glLoadMatrixf ( const GLfloat * m )` |
| [`image\gpu\glLoadName`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1478) | `GLAPI void GLAPIENTRY glLoadName ( GLuint name )` |
| [`image\gpu\glLoadTransposeMatrixd`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2792) | `GLAPI void GLAPIENTRY glLoadTransposeMatrixd ( const GLdouble m [ 16 ] )` |
| [`image\gpu\glLoadTransposeMatrixf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2794) | `GLAPI void GLAPIENTRY glLoadTransposeMatrixf ( const GLfloat m [ 16 ] )` |
| [`image\gpu\glLogicOp`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L801) | `GLAPI void GLAPIENTRY glLogicOp ( GLenum opcode )` |
| [`image\gpu\glMap1d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1404) | `GLAPI void GLAPIENTRY glMap1d ( GLenum target , GLdouble u1 , GLdouble u2 , GLint stride , GLint order , const GLdouble * points )` |
| [`image\gpu\glMap1f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1407) | `GLAPI void GLAPIENTRY glMap1f ( GLenum target , GLfloat u1 , GLfloat u2 , GLint stride , GLint order , const GLfloat * points )` |
| [`image\gpu\glMap2d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1411) | `GLAPI void GLAPIENTRY glMap2d ( GLenum target , GLdouble u1 , GLdouble u2 , GLint ustride , GLint uorder , GLdouble v1 , GLdouble v2 , GLint vstride , GLint vorder , const GLdouble * points )` |
| [`image\gpu\glMap2f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1415) | `GLAPI void GLAPIENTRY glMap2f ( GLenum target , GLfloat u1 , GLfloat u2 , GLint ustride , GLint uorder , GLfloat v1 , GLfloat v2 , GLint vstride , GLint vorder , const GLfloat * points )` |
| [`image\gpu\glMapGrid1d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1436) | `GLAPI void GLAPIENTRY glMapGrid1d ( GLint un , GLdouble u1 , GLdouble u2 )` |
| [`image\gpu\glMapGrid1f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1437) | `GLAPI void GLAPIENTRY glMapGrid1f ( GLint un , GLfloat u1 , GLfloat u2 )` |
| [`image\gpu\glMapGrid2d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1439) | `GLAPI void GLAPIENTRY glMapGrid2d ( GLint un , GLdouble u1 , GLdouble u2 , GLint vn , GLdouble v1 , GLdouble v2 )` |
| [`image\gpu\glMapGrid2f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1441) | `GLAPI void GLAPIENTRY glMapGrid2f ( GLint un , GLfloat u1 , GLfloat u2 , GLint vn , GLfloat v1 , GLfloat v2 )` |
| [`image\gpu\glMaterialf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1215) | `GLAPI void GLAPIENTRY glMaterialf ( GLenum face , GLenum pname , GLfloat param )` |
| [`image\gpu\glMaterialfv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1217) | `GLAPI void GLAPIENTRY glMaterialfv ( GLenum face , GLenum pname , const GLfloat * params )` |
| [`image\gpu\glMateriali`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1216) | `GLAPI void GLAPIENTRY glMateriali ( GLenum face , GLenum pname , GLint param )` |
| [`image\gpu\glMaterialiv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L1218) | `GLAPI void GLAPIENTRY glMaterialiv ( GLenum face , GLenum pname , const GLint * params )` |
| [`image\gpu\glMatrixMode`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L905) | `GLAPI void GLAPIENTRY glMatrixMode ( GLenum mode )` |
| [`image\gpu\glMinmax`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2424) | `GLAPI void GLAPIENTRY glMinmax ( GLenum target , GLenum internalformat , GLboolean sink )` |
| [`image\gpu\glMultMatrixd`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L927) | `GLAPI void GLAPIENTRY glMultMatrixd ( const GLdouble * m )` |
| [`image\gpu\glMultMatrixf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L928) | `GLAPI void GLAPIENTRY glMultMatrixf ( const GLfloat * m )` |
| [`image\gpu\glMultTransposeMatrixd`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2796) | `GLAPI void GLAPIENTRY glMultTransposeMatrixd ( const GLdouble m [ 16 ] )` |
| [`image\gpu\glMultTransposeMatrixf`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2798) | `GLAPI void GLAPIENTRY glMultTransposeMatrixf ( const GLfloat m [ 16 ] )` |
| [`image\gpu\glMultiTexCoord1d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2727) | `GLAPI void GLAPIENTRY glMultiTexCoord1d ( GLenum target , GLdouble s )` |
| [`image\gpu\glMultiTexCoord1dARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2959) | `GLAPI void GLAPIENTRY glMultiTexCoord1dARB ( GLenum target , GLdouble s )` |
| [`image\gpu\glMultiTexCoord1dv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2729) | `GLAPI void GLAPIENTRY glMultiTexCoord1dv ( GLenum target , const GLdouble * v )` |
| [`image\gpu\glMultiTexCoord1dvARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2960) | `GLAPI void GLAPIENTRY glMultiTexCoord1dvARB ( GLenum target , const GLdouble * v )` |
| [`image\gpu\glMultiTexCoord1f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2731) | `GLAPI void GLAPIENTRY glMultiTexCoord1f ( GLenum target , GLfloat s )` |
| [`image\gpu\glMultiTexCoord1fARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2961) | `GLAPI void GLAPIENTRY glMultiTexCoord1fARB ( GLenum target , GLfloat s )` |
| [`image\gpu\glMultiTexCoord1fv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2733) | `GLAPI void GLAPIENTRY glMultiTexCoord1fv ( GLenum target , const GLfloat * v )` |
| [`image\gpu\glMultiTexCoord1fvARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2962) | `GLAPI void GLAPIENTRY glMultiTexCoord1fvARB ( GLenum target , const GLfloat * v )` |
| [`image\gpu\glMultiTexCoord1i`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2735) | `GLAPI void GLAPIENTRY glMultiTexCoord1i ( GLenum target , GLint s )` |
| [`image\gpu\glMultiTexCoord1iARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2963) | `GLAPI void GLAPIENTRY glMultiTexCoord1iARB ( GLenum target , GLint s )` |
| [`image\gpu\glMultiTexCoord1iv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2737) | `GLAPI void GLAPIENTRY glMultiTexCoord1iv ( GLenum target , const GLint * v )` |
| [`image\gpu\glMultiTexCoord1ivARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2964) | `GLAPI void GLAPIENTRY glMultiTexCoord1ivARB ( GLenum target , const GLint * v )` |
| [`image\gpu\glMultiTexCoord1s`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2739) | `GLAPI void GLAPIENTRY glMultiTexCoord1s ( GLenum target , GLshort s )` |
| [`image\gpu\glMultiTexCoord1sARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2965) | `GLAPI void GLAPIENTRY glMultiTexCoord1sARB ( GLenum target , GLshort s )` |
| [`image\gpu\glMultiTexCoord1sv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2741) | `GLAPI void GLAPIENTRY glMultiTexCoord1sv ( GLenum target , const GLshort * v )` |
| [`image\gpu\glMultiTexCoord1svARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2966) | `GLAPI void GLAPIENTRY glMultiTexCoord1svARB ( GLenum target , const GLshort * v )` |
| [`image\gpu\glMultiTexCoord2d`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2743) | `GLAPI void GLAPIENTRY glMultiTexCoord2d ( GLenum target , GLdouble s , GLdouble t )` |
| [`image\gpu\glMultiTexCoord2dARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2967) | `GLAPI void GLAPIENTRY glMultiTexCoord2dARB ( GLenum target , GLdouble s , GLdouble t )` |
| [`image\gpu\glMultiTexCoord2dv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2745) | `GLAPI void GLAPIENTRY glMultiTexCoord2dv ( GLenum target , const GLdouble * v )` |
| [`image\gpu\glMultiTexCoord2dvARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2968) | `GLAPI void GLAPIENTRY glMultiTexCoord2dvARB ( GLenum target , const GLdouble * v )` |
| [`image\gpu\glMultiTexCoord2f`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2747) | `GLAPI void GLAPIENTRY glMultiTexCoord2f ( GLenum target , GLfloat s , GLfloat t )` |
| [`image\gpu\glMultiTexCoord2fARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2969) | `GLAPI void GLAPIENTRY glMultiTexCoord2fARB ( GLenum target , GLfloat s , GLfloat t )` |
| [`image\gpu\glMultiTexCoord2fv`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2749) | `GLAPI void GLAPIENTRY glMultiTexCoord2fv ( GLenum target , const GLfloat * v )` |
| [`image\gpu\glMultiTexCoord2fvARB`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2970) | `GLAPI void GLAPIENTRY glMultiTexCoord2fvARB ( GLenum target , const GLfloat * v )` |
| [`image\gpu\glMultiTexCoord2i`](../../third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_opengl.h#L2751) | `GLAPI void GLAPIENTRY glMultiTexCoord2i ( GLenum target , GLint s , GLint t )` |

[All operator groups](../operators.en.md) · [Graphics and GPU](image-gpu.en.md)
