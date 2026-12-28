# Intersections and collisions

Intersections and collisions — the cute_c2 and libccd libraries.

[All operator groups](../operators.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo.collision`.

Define each object's geometry and transform before testing a collision. Two-dimensional primitives can be tested directly; GJK and MPR use application methods that return a convex body's support point in a given direction.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_c2 | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L11) | Two-dimensional collision tests, manifolds and distance queries for primitive convex shapes. |
| libccd | [Help](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#example) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L1293) | Collision detection for convex shapes uses application-supplied support mappings and GJK or MPR algorithms. |

## Contents

- [Coordinates and map projections](#purpose-projection)
- [Intersections and collisions](#purpose-intersection)
- [Shapes and bounds](#purpose-shapes)
- [Distances, areas and orientation](#purpose-measures)
- [Contexts and calculation options](#purpose-support)

<a id="purpose-projection"></a>
## Coordinates and map projections

Supporting operations convert points and directions between object-local coordinate systems. Prepared transforms can be reused when testing several pairs.

| Arguments | Meaning and use |
| --- | --- |
| `shape`, `type`, `skin_factor` | 2D shape, shape type and boundary expansion amount. |
| `p`, `h`, `radians` | Position, transform or angle in radians for constructing a coordinate transform. |

- [`geo.collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1039)

  Inflating a shape.

  **Call shape [`c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1039):**

  ```lm2
  geo.collision\cute_c2\c2Inflate(input_shape input_type input_skin_factor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is useful to numerically grow or shrink a polytope. For example, when calling
  a time of impact function it can be good to use a slightly smaller shape. Then, once
  both shapes are moved to the time of impact a collision manifold can be made from the
  slightly larger (and now overlapping) shapes.

  IMPORTANT NOTE
  Inflating a shape with sharp corners can cause those corners to move dramatically.
  Deflating a shape can avoid this problem, but deflating a very small shape can invert
  the planes and result in something that is no longer convex. Make sure to pick an
  appropriately small skin factor, for example 1.0e-6f.

  </details>

  **Implementation in header:** [cute_c2.h:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1326) · [LMX adapter: geo.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1030)

  Source: [cute_c2.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-401) · [LMX adapter: geo.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1030) · [cute_c2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-413) · [LMX adapter: geo.lm2:1030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1030)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_eadfeede3e68a243).

  <a id="reading-method-capi_eadfeede3e68a243"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L739)

  **Call shape [`c2Project`](../../docs/core_catalog/bindings/geo.lm2#L739):**

  ```lm2
  geo.collision\cute_c2\c2Project(input_h input_p)
  ```

  <a id="worked-capi_6ae29fa33ad71b6d"></a>
  **LMX example · `c2Project`**

  Collect the inputs of `c2Project` in one method description.

  ```lm2
  ReadC2Project:
      h :geo.collision\cute_c2\c2h
      p :geo.collision\cute_c2\c2v
      return: geo.collision\cute_c2\c2v
      run:
          return: geo.collision\cute_c2\c2Project(h p)
  ```

  Calling `run` yields a `c2v` value that another method of the same input type can receive.

  **Implementation in header:** [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-516) · [LMX adapter: geo.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-732)

  Source: [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-516) · [LMX adapter: geo.lm2:732](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-732)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_6ae29fa33ad71b6d).

  <a id="reading-method-capi_6ae29fa33ad71b6d"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L856)

  **Call shape [`c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L856):**

  ```lm2
  geo.collision\cute_c2\c2Transform(input_p input_radians)
  ```

  **Implementation in header:** [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-511) · [LMX adapter: geo.lm2:849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-849)

  Source: [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-511) · [LMX adapter: geo.lm2:849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-849)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_a57e3a1f847aca53).

  <a id="reading-method-capi_a57e3a1f847aca53"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

<a id="purpose-intersection"></a>
## Intersections and collisions

An intersection test reports whether contact exists. A contact-manifold or penetration query additionally computes information for resolving the collision.

| Arguments | Meaning and use |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | cute_c2 2D shapes, their types and transforms into a common space. |
| `obj1`, `obj2`, `ccd` | libccd 3D objects and settings containing support-function callbacks. |
| `out`, `m`, `outA`, `outB` | Collision result, manifold or nearest points on the shapes. |
| `use_radius`, `iterations`, `cache` | Whether to include shape radii, iteration-count destination and reusable GJK cache. |

- [`geo.collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L709)

  **Call shape [`c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L709):**

  ```lm2
  geo.collision\cute_c2\c2CastRay(input_A input_B input_bx input_typeB input_out)
  ```

  **Implementation in header:** [cute_c2.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-637) · [LMX adapter: geo.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-695)

  Source: [cute_c2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-429) · [LMX adapter: geo.lm2:695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-695)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_055bc5d59d206cf4).

  <a id="reading-method-capi_055bc5d59d206cf4"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L986)

  **Call shape [`c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L986):**

  ```lm2
  geo.collision\cute_c2\c2Collide(input_A input_ax input_typeA input_B input_bx input_typeB input_m)
  ```

  **Implementation in header:** [cute_c2.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-589) · [LMX adapter: geo.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-967)

  Source: [cute_c2.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-428) · [LMX adapter: geo.lm2:967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-967)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_4d9fc477aaf8834d).

  <a id="reading-method-capi_4d9fc477aaf8834d"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L1013)

  Generic collision detection routines, useful for games that want to use some poly- morphism to write more generic-styled code. Internally calls various above functions. For AABBs/Circles/Capsules ax and bx are ignored. For polys ax and bx can define model to world transformations (for polys only), or be NULL for identity transforms.

  **Call shape [`c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L1013):**

  ```lm2
  geo.collision\cute_c2\c2Collided(input_A input_ax input_typeA input_B input_bx input_typeB)
  ```

  **Implementation in header:** [cute_c2.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-536) · [LMX adapter: geo.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-991)

  Source: [cute_c2.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-423) · [LMX adapter: geo.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-991) · [cute_c2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-427) · [LMX adapter: geo.lm2:991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-991)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_2a2e753ef9aa55f9).

  <a id="reading-method-capi_2a2e753ef9aa55f9"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L962)

  This is an advanced function, intended to be used by people who know what they're doing.

  **Call shape [`c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L962):**

  ```lm2
  geo.collision\cute_c2\c2GJK(input_A input_typeA input_ax_ptr input_B input_typeB input_bx_ptr input_outA input_outB input_use_radius input_iterations input_cache)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Runs the GJK algorithm to find closest points, returns distance between closest points.
  outA and outB can be NULL, in this case only distance is returned. ax_ptr and bx_ptr
  can be NULL, and represent local to world transformations for shapes A and B respectively.
  use_radius will apply radii for capsules and circles (if set to false, spheres are
  treated as points and capsules are treated as line segments i.e. rays). The cache parameter
  should be NULL, as it is only for advanced usage (unless you know what you're doing, then
  go ahead and use it). iterations is an optional parameter.

  IMPORTANT NOTE:
  The GJK function is sensitive to large shapes, since it internally will compute signed area
  values. `c2GJK` is called throughout cute c2 in many ways, so try to make sure all of your
  collision shapes are not gigantic. For example, try to keep the volume of all your shapes
  less than 100.0f. If you need large shapes, you should use tiny collision geometry for all
  cute c2 function, and simply render the geometry larger on-screen by scaling it up.

  </details>

  **Implementation in header:** [cute_c2.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-901) · [LMX adapter: geo.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-932)

  Source: [cute_c2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-342) · [LMX adapter: geo.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-932) · [cute_c2.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-358) · [LMX adapter: geo.lm2:932](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-932)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_7ceb1872dc84d7b0).

  <a id="reading-method-capi_7ceb1872dc84d7b0"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L827)

  **Call shape [`c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L827):**

  ```lm2
  geo.collision\cute_c2\c2Intersect(input_a input_b input_da input_db)
  ```

  **Implementation in header:** [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-519) · [LMX adapter: geo.lm2:818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-818)

  Source: [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-519) · [LMX adapter: geo.lm2:818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-818)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_b021649bf645ab0c).

  <a id="reading-method-capi_b021649bf645ab0c"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1350)

  Returns true if two given objects interest.

  **Call shape [`ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1350):**

  ```lm2
  geo.collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
  ```

  **C implementation:** [ccd.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-91)

  Source: [ccd.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-93) · [LMX adapter: geo.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1340) · [ccd.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-96) · [LMX adapter: geo.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1340)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_6bc0a889cada71cd).

  <a id="reading-method-capi_6bc0a889cada71cd"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1381)

  Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned. It means that if obj2 is translated by distance depth in direction dir objects will have touching contact, pos should be position in global coordinates where force should take a place.

  **Call shape [`ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1381):**

  ```lm2
  geo.collision\libccd\ccdGJKPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  CCD+EPA algorithm is used.

  Returns 0 if obj1 and obj2 intersect and depth, dir and pos are filled
  if given non-NULL pointers.
  If obj1 and obj2 don't intersect -1 is returned.
  If memory allocation fails -2 is returned.

  </details>

  **C implementation:** [ccd.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-175)

  Source: [ccd.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-110) · [LMX adapter: geo.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1364) · [ccd.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-124) · [LMX adapter: geo.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1364)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_644b2984617de276).

  <a id="reading-method-capi_644b2984617de276"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1414)

  This function computes separation vector of two objects. Separation vector is minimal translation of obj2 to get obj1 and obj2 speparated (without intersection). Returns 0 if obj1 and obj2 intersect and sep is filled with translation vector. If obj1 and obj2 don't intersect -1 is returned. If memory allocation fails -2 is returned.

  **Call shape [`ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1414):**

  ```lm2
  geo.collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
  ```

  <a id="worked-capi_0eed090aaae55860"></a>
  **LMX example · `ccdGJKSeparate`**

  Check whether the second body needs to move to separate it from the first.

  ```lm2
  int:
      status := geo.collision\libccd\ccdGJKSeparate(first second settings displacement)
      hasDisplacement := status = 0
  ```

  On success, `displacement` holds the separation vector. A result of −1 means the bodies do not intersect. A result of −2 means allocation failed.

  **C implementation:** [ccd.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-97)

  Source: [ccd.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-99) · [LMX adapter: geo.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1400) · [ccd.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-107) · [LMX adapter: geo.lm2:1400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1400)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_0eed090aaae55860).

  <a id="reading-method-capi_0eed090aaae55860"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1359)

  Returns true if two given objects intersect - MPR algorithm is used.

  **Call shape [`ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1359):**

  ```lm2
  geo.collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
  ```

  **C implementation:** [mpr.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=en#line-99)

  Source: [ccd.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-128) · [LMX adapter: geo.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1340) · [ccd.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-131) · [LMX adapter: geo.lm2:1340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1340)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_ebb31df8d0febb52).

  <a id="reading-method-capi_ebb31df8d0febb52"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

<a id="example-capi_6bc0a889cada71cd"></a>
### LMX example · `ccdGJKIntersect`

Two axis-aligned cubes of side 2 are centred at (0, 0, 0) and (3, 0, 0). Set up `geometry` with functions that return the extreme point of each cube in a given direction.

```lm2
IntersectingCubes:
    const: first :@
    const: second :@
    const: geometry :@geo.collision\libccd\ccd_t
    return: int
    run:
        return: geo.collision\libccd\ccdGJKIntersect(first second geometry)
```

A gap of 1 separates the cubes along the first axis. The intersection test returns 0.

[`ccdGJKIntersect`](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_6bc0a889cada71cd) · [Reference inputs](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L56) · [Call check](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L70)

**Practical examples**

- [Clearance from a point to a segment](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#scenario-more_science_point_segment_clearance)

<a id="purpose-shapes"></a>
## Shapes and bounds

| Arguments | Meaning and use |
| --- | --- |
| `A`, `B` | Pair of 2D shapes: circle, capsule, AABB or polygon as named by the method. |
| `ax`, `bx`, `bx_ptr` | Shape transforms into a common coordinate space. |
| `m`, `out` | Destinations for the manifold or intersection result. |
| `verts`, `count`, `p` | Array of 2D vertices, vertex count and polygon being constructed. |

- [`geo.collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L172)

  **Call shape [`c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L172):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoAABB(input_A input_B)
  ```

  **Implementation in header:** [cute_c2.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1376) · [LMX adapter: geo.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-165)

  Source: [cute_c2.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-289) · [LMX adapter: geo.lm2:165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-165)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1f7619bffab42ace).

  <a id="reading-method-capi_1f7619bffab42ace"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L429)

  **Call shape [`c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L429):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoAABBManifold(input_A input_B input_m)
  ```

  **Implementation in header:** [cute_c2.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1784) · [LMX adapter: geo.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-421)

  Source: [cute_c2.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-314) · [LMX adapter: geo.lm2:421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-421)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_f7c8f917aa244f58).

  <a id="reading-method-capi_f7c8f917aa244f58"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L442)

  **Call shape [`c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L442):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoCapsule(input_A input_B)
  ```

  **Implementation in header:** [cute_c2.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1429) · [LMX adapter: geo.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-434)

  Source: [cute_c2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-290) · [LMX adapter: geo.lm2:434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-434)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_caac0f126563c0df).

  <a id="reading-method-capi_caac0f126563c0df"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L456)

  **Call shape [`c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L456):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoCapsuleManifold(input_A input_B input_m)
  ```

  **Implementation in header:** [cute_c2.h:1841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1841) · [LMX adapter: geo.lm2:447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-447)

  Source: [cute_c2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-315) · [LMX adapter: geo.lm2:447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-447)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_2164ef3867deaa90).

  <a id="reading-method-capi_2164ef3867deaa90"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L473)

  **Call shape [`c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L473):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoPoly(input_A input_B input_bx)
  ```

  **Implementation in header:** [cute_c2.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1447) · [LMX adapter: geo.lm2:461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-461)

  Source: [cute_c2.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-293) · [LMX adapter: geo.lm2:461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-461)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_e19f2804269d45a0).

  <a id="reading-method-capi_e19f2804269d45a0"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L492)

  Forms a c2Poly and uses c2PolytoPolyManifold

  **Call shape [`c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L492):**

  ```lm2
  geo.collision\cute_c2\c2AABBtoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Implementation in header:** [cute_c2.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1932) · [LMX adapter: geo.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-478)

  Source: [cute_c2.h:1931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1931) · [LMX adapter: geo.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-478) · [cute_c2.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-318) · [LMX adapter: geo.lm2:478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-478)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_05fcbf54452de098).

  <a id="reading-method-capi_05fcbf54452de098"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L184)

  **Call shape [`c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L184):**

  ```lm2
  geo.collision\cute_c2\c2CapsuletoCapsule(input_A input_B)
  ```

  **Implementation in header:** [cute_c2.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1435) · [LMX adapter: geo.lm2:177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-177)

  Source: [cute_c2.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-291) · [LMX adapter: geo.lm2:177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-177)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_52b77997513b0e97).

  <a id="reading-method-capi_52b77997513b0e97"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L505)

  **Call shape [`c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L505):**

  ```lm2
  geo.collision\cute_c2\c2CapsuletoCapsuleManifold(input_A input_B input_m)
  ```

  **Implementation in header:** [cute_c2.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1852) · [LMX adapter: geo.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-497)

  Source: [cute_c2.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-316) · [LMX adapter: geo.lm2:497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-497)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_576e713c2fcbef54).

  <a id="reading-method-capi_576e713c2fcbef54"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L522)

  **Call shape [`c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L522):**

  ```lm2
  geo.collision\cute_c2\c2CapsuletoPoly(input_A input_B input_bx)
  ```

  **Implementation in header:** [cute_c2.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1453) · [LMX adapter: geo.lm2:510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-510)

  Source: [cute_c2.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-294) · [LMX adapter: geo.lm2:510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-510)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1b96a912e50f5a2c).

  <a id="reading-method-capi_1b96a912e50f5a2c"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L540)

  **Call shape [`c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L540):**

  ```lm2
  geo.collision\cute_c2\c2CapsuletoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Implementation in header:** [cute_c2.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-2052) · [LMX adapter: geo.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-527)

  Source: [cute_c2.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-319) · [LMX adapter: geo.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-527)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_e243a2dbb850e17d).

  <a id="reading-method-capi_e243a2dbb850e17d"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L553)

  **Call shape [`c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L553):**

  ```lm2
  geo.collision\cute_c2\c2CircletoAABB(input_A input_B)
  ```

  **Implementation in header:** [cute_c2.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1367) · [LMX adapter: geo.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-545)

  Source: [cute_c2.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-287) · [LMX adapter: geo.lm2:545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-545)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1894ad112fcaaf21).

  <a id="reading-method-capi_1894ad112fcaaf21"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L567)

  **Call shape [`c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L567):**

  ```lm2
  geo.collision\cute_c2\c2CircletoAABBManifold(input_A input_B input_m)
  ```

  **Implementation in header:** [cute_c2.h:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1708) · [LMX adapter: geo.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-558)

  Source: [cute_c2.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-312) · [LMX adapter: geo.lm2:558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-558)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_be428887cfa981cd).

  <a id="reading-method-capi_be428887cfa981cd"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L581)

  See: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html

  **Call shape [`c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L581):**

  ```lm2
  geo.collision\cute_c2\c2CircletoCapsule(input_A input_B)
  ```

  <a id="worked-capi_c819d89ca70b8a41"></a>
  **LMX example · `c2CircletoCapsule`**

  Compare the result of `c2CircletoCapsule` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := geo.collision\cute_c2\c2CircletoCapsule(A B)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [cute_c2.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1402) · [LMX adapter: geo.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-572)

  Source: [cute_c2.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1401) · [LMX adapter: geo.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-572) · [cute_c2.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-288) · [LMX adapter: geo.lm2:572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-572)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c819d89ca70b8a41).

  <a id="reading-method-capi_c819d89ca70b8a41"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L595)

  **Call shape [`c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L595):**

  ```lm2
  geo.collision\cute_c2\c2CircletoCapsuleManifold(input_A input_B input_m)
  ```

  **Implementation in header:** [cute_c2.h:1765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1765) · [LMX adapter: geo.lm2:586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-586)

  Source: [cute_c2.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-313) · [LMX adapter: geo.lm2:586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-586)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_9906dc148100cb9c).

  <a id="reading-method-capi_9906dc148100cb9c"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L197)

  boolean collision detection these versions are faster than the manifold versions, but only give a YES/NO result

  **Call shape [`c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L197):**

  ```lm2
  geo.collision\cute_c2\c2CircletoCircle(input_A input_B)
  ```

  **Implementation in header:** [cute_c2.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1358) · [LMX adapter: geo.lm2:189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-189)

  Source: [cute_c2.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-284) · [LMX adapter: geo.lm2:189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-189) · [cute_c2.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-286) · [LMX adapter: geo.lm2:189](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-189)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c7c06695b6a0cf60).

  <a id="reading-method-capi_c7c06695b6a0cf60"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

  <a id="scenario-more_systems_circle_contact"></a>
  **Find the penetration depth of two circles**

  Place two unit circles 1.5 units apart. Test overlap and obtain a contact: its normal gives the separation direction and its depth measures penetration.

  ```lm3
  include: "../bindings/geo.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsCircleContact:
      return: int
      run:
          geo.collision\cute_c2\c2Circle: a b
          contact :geo.collision\cute_c2\c2Manifold
          a\p\x := 0
          a\p\y := 0
          a\r := 1
          b\p\x := 1.5
          b\p\y := 0
          b\r := 1
          standard.assert(geo.collision\cute_c2\c2CircletoCircle(a b))
          geo.collision\cute_c2\c2CircletoCircleManifold(a b @contact)
          standard.assert(contact\count = 1 && contact\depths[0] > 0.49999 && contact\depths[0] < 0.50001)
          standard.assert(contact\n\x > 0.99999 && contact\n\x < 1.00001 && contact\n\y = 0)
          b\p\x := 3
          standard.assert(geo.collision\cute_c2\c2CircletoCircle(a b) = 0)
          standard.puts("circle penetration = 0.5; moved circles are disjoint")
          return: 0
  ```

  The penetration depth is 0.5. Moving the second centre to (3, 0) makes the circles disjoint.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_circle_contact.lm3&lang=en&ref=main#line-1)

- [`geo.collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L611)

  manifold generation These functions are (generally) slower than the boolean versions, but will compute one or two points that represent the plane of contact. This information is usually needed to resolve and prevent shapes from colliding. If no collision occured the count member of the manifold struct is set to 0.

  **Call shape [`c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L611):**

  ```lm2
  geo.collision\cute_c2\c2CircletoCircleManifold(input_A input_B input_m)
  ```

  **Implementation in header:** [cute_c2.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1691) · [LMX adapter: geo.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-600)

  Source: [cute_c2.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-306) · [LMX adapter: geo.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-600) · [cute_c2.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-311) · [LMX adapter: geo.lm2:600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-600)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_61ba49f01970b4b9).

  <a id="reading-method-capi_61ba49f01970b4b9"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L628)

  **Call shape [`c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L628):**

  ```lm2
  geo.collision\cute_c2\c2CircletoPoly(input_A input_B input_bx)
  ```

  **Implementation in header:** [cute_c2.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1441) · [LMX adapter: geo.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-616)

  Source: [cute_c2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-292) · [LMX adapter: geo.lm2:616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-616)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_7919335e68a0564b).

  <a id="reading-method-capi_7919335e68a0564b"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L646)

  **Call shape [`c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L646):**

  ```lm2
  geo.collision\cute_c2\c2CircletoPolyManifold(input_A input_B input_bx input_m)
  ```

  **Implementation in header:** [cute_c2.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1879) · [LMX adapter: geo.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-633)

  Source: [cute_c2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-317) · [LMX adapter: geo.lm2:633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-633)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_4448a7849196aca6).

  <a id="reading-method-capi_4448a7849196aca6"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1053)

  Computes 2D convex hull. Will not do anything if less than two verts supplied. If more than C2_MAX_POLYGON_VERTS are supplied extras are ignored.

  **Call shape [`c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1053):**

  ```lm2
  geo.collision\cute_c2\c2Hull(input_verts input_count)
  ```

  **Implementation in header:** [cute_c2.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1195) · [LMX adapter: geo.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1044)

  Source: [cute_c2.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-415) · [LMX adapter: geo.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1044) · [cute_c2.h:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-417) · [LMX adapter: geo.lm2:1044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1044)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_3e522ed6e3d77237).

  <a id="reading-method-capi_3e522ed6e3d77237"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1149)

  runs c2Hull and c2Norms, assumes p->verts and p->count are both set to valid values

  **Call shape [`c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1149):**

  ```lm2
  geo.collision\cute_c2\c2MakePoly(input_p)
  ```

  **Implementation in header:** [cute_c2.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1261) · [LMX adapter: geo.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1144)

  Source: [cute_c2.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-420) · [LMX adapter: geo.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1144) · [cute_c2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-421) · [LMX adapter: geo.lm2:1144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1144)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_0905d734027bce8c).

  <a id="reading-method-capi_0905d734027bce8c"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1096)

  **Call shape [`c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1096):**

  ```lm2
  geo.collision\cute_c2\c2PolytoPoly(input_A input_ax input_B input_bx)
  ```

  **Implementation in header:** [cute_c2.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1459) · [LMX adapter: geo.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1081)

  Source: [cute_c2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-295) · [LMX adapter: geo.lm2:1081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1081)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_a3a0c33938ca43e7).

  <a id="reading-method-capi_a3a0c33938ca43e7"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1121)

  Please see Dirk Gregorius's 2013 GDC lecture on the Separating Axis Theorem for a full-algorithm overview. The short description is: Test A against faces of B, test B against faces of A Define the reference and incident shapes (denoted by r and i respectively) Define the reference face as the axis of minimum penetration Find the incident face, which is most anti-normal face Clip incident face to reference face side planes Keep all points behind the reference face

  **Call shape [`c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1121):**

  ```lm2
  geo.collision\cute_c2\c2PolytoPolyManifold(input_A input_ax input_B input_bx input_m)
  ```

  **Implementation in header:** [cute_c2.h:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-2195) · [LMX adapter: geo.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1101)

  Source: [cute_c2.h:2187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-2187) · [LMX adapter: geo.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1101) · [cute_c2.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-320) · [LMX adapter: geo.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1101)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_a31968e15b3df06d).

  <a id="reading-method-capi_a31968e15b3df06d"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L660)

  **Call shape [`c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L660):**

  ```lm2
  geo.collision\cute_c2\c2RaytoAABB(input_A input_B input_out)
  ```

  **Implementation in header:** [cute_c2.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1502) · [LMX adapter: geo.lm2:651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-651)

  Source: [cute_c2.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-302) · [LMX adapter: geo.lm2:651](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-651)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_47d8caef8e09a0e3).

  <a id="reading-method-capi_47d8caef8e09a0e3"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L674)

  **Call shape [`c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L674):**

  ```lm2
  geo.collision\cute_c2\c2RaytoCapsule(input_A input_B input_out)
  ```

  **Implementation in header:** [cute_c2.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1581) · [LMX adapter: geo.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-665)

  Source: [cute_c2.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-303) · [LMX adapter: geo.lm2:665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-665)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_22e87aaee1258a76).

  <a id="reading-method-capi_22e87aaee1258a76"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L690)

  ray operations output is placed into the c2Raycast struct, which represents the hit location of the ray. the out param contains no meaningful information if these funcs return 0

  **Call shape [`c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L690):**

  ```lm2
  geo.collision\cute_c2\c2RaytoCircle(input_A input_B input_out)
  ```

  **Implementation in header:** [cute_c2.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1465) · [LMX adapter: geo.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-679)

  Source: [cute_c2.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-297) · [LMX adapter: geo.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-679) · [cute_c2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-301) · [LMX adapter: geo.lm2:679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-679)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_6e06e5206151a291).

  <a id="reading-method-capi_6e06e5206151a291"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L727)

  **Call shape [`c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L727):**

  ```lm2
  geo.collision\cute_c2\c2RaytoPoly(input_A input_B input_bx_ptr input_out)
  ```

  **Implementation in header:** [cute_c2.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1654) · [LMX adapter: geo.lm2:714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-714)

  Source: [cute_c2.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-304) · [LMX adapter: geo.lm2:714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-714)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_734348796b887bfd).

  <a id="reading-method-capi_734348796b887bfd"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

<a id="example-capi_c7c06695b6a0cf60"></a>
### LMX example · `c2CircletoCircle`

Two discs of radius 1 have centres at (0, 0) and (1, 0). Test for overlap.

```lm2
OverlappingDiscs:
    first :geo.collision\cute_c2\c2Circle
    second :geo.collision\cute_c2\c2Circle
    return: int
    run:
        return: geo.collision\cute_c2\c2CircletoCircle(first second)
```

The centres are one unit apart and the radii sum to two. The result 1 confirms overlap.

[`c2CircletoCircle`](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c7c06695b6a0cf60) · [Reference inputs](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L49) · [Call check](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L62)

**Practical examples**

- [Find the penetration depth of two circles](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#scenario-more_systems_circle_contact)

<a id="purpose-measures"></a>
## Distances, areas and orientation

A distance query finds closest points; a raycast finds a ray–shape intersection. Direction, ray length and shape transforms are supplied explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `P`, `a`, `b`, `c`, `d` | Point and segment endpoints/triangle vertices for distance computation. |
| `witness` | Destination for the closest point on the shape. |
| `q`, `angle`, `axis` | Quaternion, angle in radians and rotation axis for setting/querying orientation. |

- [`geo.collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L373)

  **Call shape [`c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L373):**

  ```lm2
  geo.collision\cute_c2\c2Dot(input_a input_b)
  ```

  <a id="worked-capi_88ea02d6ebf2df28"></a>
  **LMX example · `c2Dot`**

  Measure how far the result of `c2Dot` lies from `reference`.

  ```lm2
  float:
      observed := geo.collision\cute_c2\c2Dot(a b), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-464) · [LMX adapter: geo.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-361)

  Source: [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-464) · [LMX adapter: geo.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-361)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_88ea02d6ebf2df28).

  <a id="reading-method-capi_88ea02d6ebf2df28"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1458)

  **Call shape [`ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1458):**

  ```lm2
  geo.collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
  ```

  **Implementation in header:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-116) · [LMX adapter: geo.lm2:1448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1448)

  Source: [quat.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-44) · [LMX adapter: geo.lm2:1448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1448)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_93240ac296a61c3b).

  <a id="reading-method-capi_93240ac296a61c3b"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1592)

  Cross product: d = a x b.

  **Call shape [`ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1592):**

  ```lm2
  geo.collision\libccd\ccdVec3Cross(input_d input_a input_b)
  ```

  **Implementation in header:** [vec3.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-329) · [LMX adapter: geo.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1581)

  Source: [vec3.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-177) · [LMX adapter: geo.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1581) · [vec3.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-180) · [LMX adapter: geo.lm2:1581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1581)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_c4ca968e6236c1df).

  <a id="reading-method-capi_c4ca968e6236c1df"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1706)

  Dot product of two vectors.

  **Call shape [`ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1706):**

  ```lm2
  geo.collision\libccd\ccdVec3Dot(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-319) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1688)

  Source: [vec3.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-172) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1688) · [vec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-175) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1688)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_9ba547e077fffd17).

  <a id="reading-method-capi_9ba547e077fffd17"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1638)

  Returns distance^2 of point P to segment ab. If witness is non-NULL it is filled with coordinates of point from which was computed distance to point P.

  **Call shape [`ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1638):**

  ```lm2
  geo.collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
  ```

  **C implementation:** [vec3.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=en#line-130)

  Source: [vec3.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-183) · [LMX adapter: geo.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1627) · [vec3.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-188) · [LMX adapter: geo.lm2:1627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1627)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_3a8687f038a297c4).

  <a id="reading-method-capi_3a8687f038a297c4"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

  <a id="scenario-more_science_point_segment_clearance"></a>
  **Clearance from a point to a segment**

  Find the closest point on the segment from (0,0,0) to (4,0,0) for point (2,3,0). The function returns both squared distance and the closest point.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/geo.lm2"
  include: "../bindings/math.lm2"

  PointSegmentClearance:
      return: int
      run:
          geo.collision\libccd\ccd_vec3_t: a b point nearest
          geo.collision\ccdVec3Set(@a 0 0 0)
          geo.collision\ccdVec3Set(@b 4 0 0)
          geo.collision\ccdVec3Set(@point 2 3 0)
          squared :double geo.collision\ccdVec3PointSegmentDist2(@point @a @b @nearest)
          standard.assert(math.fabs(squared - 9) < 1e-12)
          standard.assert(math.fabs(geo.collision\ccdVec3X(@nearest) - 2) < 1e-12)
          standard.assert(geo.collision\ccdVec3Y(@nearest) = 0 && geo.collision\ccdVec3Z(@nearest) = 0)
          standard.puts("nearest point = (2, 0, 0); squared clearance = 9")
          return: 0
  ```

  The closest point is (2,0,0), and squared distance is 9, corresponding to clearance 3. Check the geometric result without an unnecessary square root.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_point_segment_clearance.lm3&lang=en&ref=main#line-1)

- [`geo.collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1622)

  Returns distance^2 of point P from triangle formed by triplet a, b, c. If witness vector is provided it is filled with coordinates of point from which was computed distance to point P.

  **Call shape [`ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1622):**

  ```lm2
  geo.collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
  ```

  **C implementation:** [vec3.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=en#line-137)

  Source: [vec3.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-193) · [LMX adapter: geo.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1610) · [vec3.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-198) · [LMX adapter: geo.lm2:1610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1610)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_ebb5b32ca7e38679).

  <a id="reading-method-capi_ebb5b32ca7e38679"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

<a id="purpose-support"></a>
## Contexts and calculation options

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Vectors, transforms or quaternions for auxiliary arithmetic. In `ccdVec3*`, a mutable first argument receives the result. |
| `dest`, `src`, `out` | Explicit copy destination/source and result location. |
| `x`, `y`, `z`, `radians` | Component coordinates and rotation angle in radians. |
| `s`, `k`, `val`, `lo`, `hi` | Scalar multiplier, fill value or clamping bounds. |

- [`geo.collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L268)

  **Call shape [`c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L268):**

  ```lm2
  geo.collision\cute_c2\c2Absv(input_a)
  ```

  **Implementation in header:** [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-474) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  Source: [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-474) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_b9a7de0b6dac141a).

  <a id="reading-method-capi_b9a7de0b6dac141a"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L333)

  **Call shape [`c2Add`](../../docs/core_catalog/bindings/geo.lm2#L333):**

  ```lm2
  geo.collision\cute_c2\c2Add(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-462) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  Source: [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-462) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_ca799efe0a30c69f).

  <a id="reading-method-capi_ca799efe0a30c69f"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1064)

  **Call shape [`c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1064):**

  ```lm2
  geo.collision\cute_c2\c2BBVerts(input_out input_bb)
  ```

  **Implementation in header:** [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-521) · [LMX adapter: geo.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1058)

  Source: [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-521) · [LMX adapter: geo.lm2:1058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1058)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1b7869f7eba89ded).

  <a id="reading-method-capi_1b7869f7eba89ded"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L273)

  **Call shape [`c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L273):**

  ```lm2
  geo.collision\cute_c2\c2CCW90(input_a)
  ```

  **Implementation in header:** [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-469) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  Source: [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-469) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_be2125befcecddff).

  <a id="reading-method-capi_be2125befcecddff"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L304)

  **Call shape [`c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L304):**

  ```lm2
  geo.collision\cute_c2\c2Clampv(input_a input_lo input_hi)
  ```

  **Implementation in header:** [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-473) · [LMX adapter: geo.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-297)

  Source: [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-473) · [LMX adapter: geo.lm2:297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-297)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_bbeb0aef16e7b22b).

  <a id="reading-method-capi_bbeb0aef16e7b22b"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L367)

  **Call shape [`c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L367):**

  ```lm2
  geo.collision\cute_c2\c2Det2(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-470) · [LMX adapter: geo.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-361)

  Source: [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-470) · [LMX adapter: geo.lm2:361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-361)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_7ac7997858a16472).

  <a id="reading-method-capi_7ac7997858a16472"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L750)

  **Call shape [`c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L750):**

  ```lm2
  geo.collision\cute_c2\c2Dist(input_h input_p)
  ```

  **Implementation in header:** [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-515) · [LMX adapter: geo.lm2:743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-743)

  Source: [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-515) · [LMX adapter: geo.lm2:743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-743)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_12ddcb4e56d43fc9).

  <a id="reading-method-capi_12ddcb4e56d43fc9"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L839)

  **Call shape [`c2Div`](../../docs/core_catalog/bindings/geo.lm2#L839):**

  ```lm2
  geo.collision\cute_c2\c2Div(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-467) · [LMX adapter: geo.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-832)

  Source: [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-467) · [LMX adapter: geo.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-832)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c81faf46273d02a5).

  <a id="reading-method-capi_c81faf46273d02a5"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L313)

  **Call shape [`c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L313):**

  ```lm2
  geo.collision\cute_c2\c2Hmax(input_a)
  ```

  **Implementation in header:** [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-476) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-308)

  Source: [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-476) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-308)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_b2f7e81014b74b83).

  <a id="reading-method-capi_b2f7e81014b74b83"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L318)

  **Call shape [`c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L318):**

  ```lm2
  geo.collision\cute_c2\c2Hmin(input_a)
  ```

  **Implementation in header:** [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-475) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-308)

  Source: [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-475) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-308)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c6cde31c783ab631).

  <a id="reading-method-capi_c6cde31c783ab631"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L323)

  **Call shape [`c2Len`](../../docs/core_catalog/bindings/geo.lm2#L323):**

  ```lm2
  geo.collision\cute_c2\c2Len(input_a)
  ```

  **Implementation in header:** [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-477) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-308)

  Source: [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-477) · [LMX adapter: geo.lm2:308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-308)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_5ba1c9535dcd7c18).

  <a id="reading-method-capi_5ba1c9535dcd7c18"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L813)

  **Call shape [`c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L813):**

  ```lm2
  geo.collision\cute_c2\c2Lerp(input_a input_b input_t)
  ```

  **Implementation in header:** [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-481) · [LMX adapter: geo.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-805)

  Source: [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-481) · [LMX adapter: geo.lm2:805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-805)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_49359d19b3e9c8d1).

  <a id="reading-method-capi_49359d19b3e9c8d1"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L339)

  **Call shape [`c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L339):**

  ```lm2
  geo.collision\cute_c2\c2Maxv(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-472) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  Source: [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-472) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_870fb96f32e3cd08).

  <a id="reading-method-capi_870fb96f32e3cd08"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L345)

  **Call shape [`c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L345):**

  ```lm2
  geo.collision\cute_c2\c2Minv(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-471) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  Source: [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-471) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_cdc81af6b117d57a).

  <a id="reading-method-capi_cdc81af6b117d57a"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L219)

  **Call shape [`c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L219):**

  ```lm2
  geo.collision\cute_c2\c2Mulmm(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-502) · [LMX adapter: geo.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-213)

  Source: [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-502) · [LMX adapter: geo.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-213)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_b0e6e39224bd9ad0).

  <a id="reading-method-capi_b0e6e39224bd9ad0"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L225)

  **Call shape [`c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L225):**

  ```lm2
  geo.collision\cute_c2\c2MulmmT(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-503) · [LMX adapter: geo.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-213)

  Source: [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-503) · [LMX adapter: geo.lm2:213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-213)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_17a42b77ed2e75aa).

  <a id="reading-method-capi_17a42b77ed2e75aa"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L762)

  **Call shape [`c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L762):**

  ```lm2
  geo.collision\cute_c2\c2Mulmv(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-500) · [LMX adapter: geo.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-755)

  Source: [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-500) · [LMX adapter: geo.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-755)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_306c0ae98c8c896a).

  <a id="reading-method-capi_306c0ae98c8c896a"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L768)

  **Call shape [`c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L768):**

  ```lm2
  geo.collision\cute_c2\c2MulmvT(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-501) · [LMX adapter: geo.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-755)

  Source: [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-501) · [LMX adapter: geo.lm2:755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-755)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_cc3917f65799ab84).

  <a id="reading-method-capi_cc3917f65799ab84"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L237)

  **Call shape [`c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L237):**

  ```lm2
  geo.collision\cute_c2\c2Mulrr(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-497) · [LMX adapter: geo.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-230)

  Source: [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-497) · [LMX adapter: geo.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_3bea752901c588eb).

  <a id="reading-method-capi_3bea752901c588eb"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L244)

  **Call shape [`c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L244):**

  ```lm2
  geo.collision\cute_c2\c2MulrrT(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-498) · [LMX adapter: geo.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-230)

  Source: [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-498) · [LMX adapter: geo.lm2:230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-230)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_641d7d6099c28a85).

  <a id="reading-method-capi_641d7d6099c28a85"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L781)

  **Call shape [`c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L781):**

  ```lm2
  geo.collision\cute_c2\c2Mulrv(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-495) · [LMX adapter: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-773)

  Source: [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-495) · [LMX adapter: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-773)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_316a29dcf84e3ee7).

  <a id="reading-method-capi_316a29dcf84e3ee7"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L788)

  **Call shape [`c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L788):**

  ```lm2
  geo.collision\cute_c2\c2MulrvT(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-496) · [LMX adapter: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-773)

  Source: [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-496) · [LMX adapter: geo.lm2:773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-773)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_3eaeb4232e4f10c3).

  <a id="reading-method-capi_3eaeb4232e4f10c3"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L845)

  **Call shape [`c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L845):**

  ```lm2
  geo.collision\cute_c2\c2Mulvs(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-465) · [LMX adapter: geo.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-832)

  Source: [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-465) · [LMX adapter: geo.lm2:832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-832)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_131a5aea0bf81ac8).

  <a id="reading-method-capi_131a5aea0bf81ac8"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L351)

  **Call shape [`c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L351):**

  ```lm2
  geo.collision\cute_c2\c2Mulvv(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-466) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  Source: [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-466) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_0ea98f9859ae4f14).

  <a id="reading-method-capi_0ea98f9859ae4f14"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L869)

  **Call shape [`c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L869):**

  ```lm2
  geo.collision\cute_c2\c2Mulxh(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-517) · [LMX adapter: geo.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-861)

  Source: [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-517) · [LMX adapter: geo.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-861)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_f865084132de49d5).

  <a id="reading-method-capi_f865084132de49d5"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L876)

  **Call shape [`c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L876):**

  ```lm2
  geo.collision\cute_c2\c2MulxhT(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-518) · [LMX adapter: geo.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-861)

  Source: [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-518) · [LMX adapter: geo.lm2:861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-861)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_26270bc9116224df).

  <a id="reading-method-capi_26270bc9116224df"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L889)

  **Call shape [`c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L889):**

  ```lm2
  geo.collision\cute_c2\c2Mulxv(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-507) · [LMX adapter: geo.lm2:881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-881)

  Source: [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-507) · [LMX adapter: geo.lm2:881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-881)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_be6ea5534d175035).

  <a id="reading-method-capi_be6ea5534d175035"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L896)

  **Call shape [`c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L896):**

  ```lm2
  geo.collision\cute_c2\c2MulxvT(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-508) · [LMX adapter: geo.lm2:881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-881)

  Source: [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-508) · [LMX adapter: geo.lm2:881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-881)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_cd7217af35070468).

  <a id="reading-method-capi_cd7217af35070468"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L385)

  **Call shape [`c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L385):**

  ```lm2
  geo.collision\cute_c2\c2Mulxx(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-509) · [LMX adapter: geo.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-378)

  Source: [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-509) · [LMX adapter: geo.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-378)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_f3fdfcd919f841f5).

  <a id="reading-method-capi_f3fdfcd919f841f5"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L392)

  **Call shape [`c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L392):**

  ```lm2
  geo.collision\cute_c2\c2MulxxT(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-510) · [LMX adapter: geo.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-378)

  Source: [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-510) · [LMX adapter: geo.lm2:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-378)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_5b04858576c94dd6).

  <a id="reading-method-capi_5b04858576c94dd6"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L278)

  **Call shape [`c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L278):**

  ```lm2
  geo.collision\cute_c2\c2Neg(input_a)
  ```

  **Implementation in header:** [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-480) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  Source: [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-480) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_d3e4b43f5bf1ba24).

  <a id="reading-method-capi_d3e4b43f5bf1ba24"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L283)

  **Call shape [`c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L283):**

  ```lm2
  geo.collision\cute_c2\c2Norm(input_a)
  ```

  **Implementation in header:** [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-478) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  Source: [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-478) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1179e64d6de84967).

  <a id="reading-method-capi_1179e64d6de84967"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1076)

  **Call shape [`c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1076):**

  ```lm2
  geo.collision\cute_c2\c2Norms(input_verts input_norms input_count)
  ```

  **Implementation in header:** [cute_c2.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1250) · [LMX adapter: geo.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1069)

  Source: [cute_c2.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-418) · [LMX adapter: geo.lm2:1069](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1069)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_3cca7066ae2f56b0).

  <a id="reading-method-capi_3cca7066ae2f56b0"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L208)

  halfspace ops

  **Call shape [`c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L208):**

  ```lm2
  geo.collision\cute_c2\c2Origin(input_h)
  ```

  **Implementation in header:** [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-514) · [LMX adapter: geo.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-202)

  Source: [cute_c2.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-513) · [LMX adapter: geo.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-202) · [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-514) · [LMX adapter: geo.lm2:202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-202)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1d00b18f9f17d0a9).

  <a id="reading-method-capi_1d00b18f9f17d0a9"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L801)

  **Call shape [`c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L801):**

  ```lm2
  geo.collision\cute_c2\c2Parallel(input_a input_b input_kTol)
  ```

  **Implementation in header:** [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-482) · [LMX adapter: geo.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-793)

  Source: [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-482) · [LMX adapter: geo.lm2:793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-793)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_a050842712e1f701).

  <a id="reading-method-capi_a050842712e1f701"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L403)

  rotation ops

  **Call shape [`c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L403):**

  ```lm2
  geo.collision\cute_c2\c2Rot(input_radians)
  ```

  **Implementation in header:** [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-491) · [LMX adapter: geo.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-397)

  Source: [cute_c2.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-490) · [LMX adapter: geo.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-397) · [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-491) · [LMX adapter: geo.lm2:397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-397)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c8d948d0d4b2b826).

  <a id="reading-method-capi_c8d948d0d4b2b826"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1130)

  **Call shape [`c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1130):**

  ```lm2
  geo.collision\cute_c2\c2RotIdentity()
  ```

  **Implementation in header:** [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-492) · [LMX adapter: geo.lm2:1125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1125)

  Source: [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-492) · [LMX adapter: geo.lm2:1125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1125)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_63e02f002374c80d).

  <a id="reading-method-capi_63e02f002374c80d"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L253)

  **Call shape [`c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L253):**

  ```lm2
  geo.collision\cute_c2\c2RotX(input_r)
  ```

  **Implementation in header:** [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-493) · [LMX adapter: geo.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-248)

  Source: [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-493) · [LMX adapter: geo.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_d7e47d1318d6199b).

  <a id="reading-method-capi_d7e47d1318d6199b"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L258)

  **Call shape [`c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L258):**

  ```lm2
  geo.collision\cute_c2\c2RotY(input_r)
  ```

  **Implementation in header:** [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-494) · [LMX adapter: geo.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-248)

  Source: [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-494) · [LMX adapter: geo.lm2:248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-248)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_ffd0c710f631085c).

  <a id="reading-method-capi_ffd0c710f631085c"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L288)

  **Call shape [`c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L288):**

  ```lm2
  geo.collision\cute_c2\c2SafeNorm(input_a)
  ```

  **Implementation in header:** [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-479) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  Source: [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-479) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_521b2a5c55901219).

  <a id="reading-method-capi_521b2a5c55901219"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1025)

  **Call shape [`c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1025):**

  ```lm2
  geo.collision\cute_c2\c2SinCos(input_radians input_s input_c)
  ```

  **Implementation in header:** [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-447) · [LMX adapter: geo.lm2:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1018)

  Source: [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-447) · [LMX adapter: geo.lm2:1018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1018)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_208a01a5937e2dae).

  <a id="reading-method-capi_208a01a5937e2dae"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L293)

  **Call shape [`c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L293):**

  ```lm2
  geo.collision\cute_c2\c2Skew(input_a)
  ```

  **Implementation in header:** [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-468) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  Source: [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-468) · [LMX adapter: geo.lm2:263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-263)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_ca6aa26a754ed7ef).

  <a id="reading-method-capi_ca6aa26a754ed7ef"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L357)

  **Call shape [`c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L357):**

  ```lm2
  geo.collision\cute_c2\c2Sub(input_a input_b)
  ```

  **Implementation in header:** [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-463) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  Source: [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-463) · [LMX adapter: geo.lm2:327](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-327)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_2b4562bc06015fea).

  <a id="reading-method-capi_2b4562bc06015fea"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L927)

  This is an advanced function, intended to be used by people who know what they're doing.

  **Call shape [`c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L927):**

  ```lm2
  geo.collision\cute_c2\c2TOI(input_A input_typeA input_ax_ptr input_vA input_B input_typeB input_bx_ptr input_vB input_use_radius)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Computes the time of impact from shape A and shape B. The velocity of each shape is provided
  by vA and vB respectively. The shapes are *not* allowed to rotate over time.

  The velocity is
  assumed to represent the change in motion from time 0 to time 1, and so the return value will
  be a number from 0 to 1. To move each shape to the colliding configuration, multiply vA and vB
  each by the return value. ax_ptr and bx_ptr are optional parameters to transforms for each shape,
  and are typically used for polygon shapes to transform from model to world space.

  Set these to
  NULL to represent identity transforms. iterations is an optional parameter. use_radius
  will apply radii for capsules and circles (if set to false, spheres are treated as points and
  capsules are treated as line segments i.e. rays).

  IMPORTANT NOTE:
  The c2TOI function can be used to implement a "swept character controller", but it can be
  difficult to do so. Say we compute a time of impact with `c2TOI` and move the shapes to the
  time of impact, and adjust the velocity by zeroing out the velocity along the surface normal.
  If we then call `c2TOI` again, it will fail since the shapes will be considered to start in
  a colliding configuration. There are many styles of tricks to get around this problem, and
  all of them involve giving the next call to `c2TOI` some breathing room. It is recommended
  to use some variation of the following algorithm:

  1. Call c2TOI.
  2. Move the shapes to the TOI.
  3. Slightly inflate the size of one, or both, of the shapes so they will be intersecting.
  The purpose is to make the shapes numerically intersecting, but not visually intersecting.
  Another option is to call c2TOI with slightly deflated shapes.
  See the function `c2Inflate` for some more details.
  4. Compute the collision manifold between the inflated shapes (for example, use c2PolytoPolyManifold).
  5. Gently push the shapes apart. This will give the next call to c2TOI some breathing room.

  </details>

  **Implementation in header:** [cute_c2.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1088) · [LMX adapter: geo.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-901)

  Source: [cute_c2.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-370) · [LMX adapter: geo.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-901) · [cute_c2.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-399) · [LMX adapter: geo.lm2:901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-901)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_4702357cd5335eb2).

  <a id="reading-method-capi_4702357cd5335eb2"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L416)

  The rest of the functions in the header-only portion are all for internal use and use the author's personal naming conventions. It is recommended to use one's own math library instead of the one embedded here in cute_c2, but for those curious or interested in trying it out here's the details:

  **Call shape [`c2V`](../../docs/core_catalog/bindings/geo.lm2#L416):**

  ```lm2
  geo.collision\cute_c2\c2V(input_x input_y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The Mul functions are used to perform multiplication. x stands for transform,
  v stands for vector, s stands for scalar, r stands for rotation, h stands for
  halfspace and T stands for transpose.For example c2MulxvT stands for "multiply
  a transform with a vector, and transpose the transform".

  vector ops

  </details>

  **Implementation in header:** [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-461) · [LMX adapter: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-407)

  Source: [cute_c2.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-450) · [LMX adapter: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-407) · [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-461) · [LMX adapter: geo.lm2:407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-407)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c53f564f8928f7a7).

  <a id="reading-method-capi_c53f564f8928f7a7"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1139)

  transform ops

  **Call shape [`c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1139):**

  ```lm2
  geo.collision\cute_c2\c2xIdentity()
  ```

  **Implementation in header:** [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-506) · [LMX adapter: geo.lm2:1133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1133)

  Source: [cute_c2.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-505) · [LMX adapter: geo.lm2:1133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1133) · [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-506) · [LMX adapter: geo.lm2:1133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1133)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_114e3c20083ecd0c).

  <a id="reading-method-capi_114e3c20083ecd0c"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1304)

  Returns true if a and b equal. *

  **Call shape [`ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1304):**

  ```lm2
  geo.collision\libccd\ccdEq(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-221) · [LMX adapter: geo.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1297)

  Source: [vec3.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-109) · [LMX adapter: geo.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1297) · [vec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-110) · [LMX adapter: geo.lm2:1297](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1297)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_18caf5ebfbf9e9b5).

  <a id="reading-method-capi_18caf5ebfbf9e9b5"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1335)

  Default first direction.

  **Call shape [`ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1335):**

  ```lm2
  geo.collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
  ```

  **C implementation:** [ccd.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-86)

  Source: [ccd.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-72) · [LMX adapter: geo.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1325) · [ccd.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-75) · [LMX adapter: geo.lm2:1325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1325)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_918d28002d0c9ea3).

  <a id="reading-method-capi_918d28002d0c9ea3"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1314)

  Returns true if val is zero. *

  **Call shape [`ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1314):**

  ```lm2
  geo.collision\libccd\ccdIsZero(input_val)
  ```

  **Implementation in header:** [vec3.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-216) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1308)

  Source: [vec3.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-107) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1308) · [vec3.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-108) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1308)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_ffea12cdf4f1104c).

  <a id="reading-method-capi_ffea12cdf4f1104c"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1395)

  Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned, i.e. if obj2 is translated by computed depth in resulting direction obj1 and obj2 would have touching contact. Position is point in global coordinates where force should take a place.

  **Call shape [`ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1395):**

  ```lm2
  geo.collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Minkowski Portal Refinement algorithm is used (MPR, a.k.a. XenoCollide,
  see Game Programming Gem 7).

  Returns 0 if obj1 and obj2 intersect, otherwise -1 is returned.

  </details>

  **C implementation:** [mpr.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=en#line-117)

  Source: [ccd.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-134) · [LMX adapter: geo.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1364) · [ccd.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fccd.h&lang=en#line-146) · [LMX adapter: geo.lm2:1364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1364)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_4c3090e68d08eb34).

  <a id="reading-method-capi_4c3090e68d08eb34"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1481)

  **Call shape [`ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1481):**

  ```lm2
  geo.collision\libccd\ccdQuatCopy(input_dest input_src)
  ```

  **Implementation in header:** [quat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-100) · [LMX adapter: geo.lm2:1474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1474)

  Source: [quat.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-40) · [LMX adapter: geo.lm2:1474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1474)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_2c9f763769c345de).

  <a id="reading-method-capi_2c9f763769c345de"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1650)

  Inverts quaternion. Returns 0 on success.

  **Call shape [`ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1650):**

  ```lm2
  geo.collision\libccd\ccdQuatInvert(input_q)
  ```

  **Implementation in header:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-179) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643)

  Source: [quat.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-60) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643) · [quat.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-64) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_7b9683dbd9ca0f47).

  <a id="reading-method-capi_7b9683dbd9ca0f47"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1470)

  **Call shape [`ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1470):**

  ```lm2
  geo.collision\libccd\ccdQuatInvert2(input_dest input_src)
  ```

  **Implementation in header:** [quat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-194) · [LMX adapter: geo.lm2:1463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1463)

  Source: [quat.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-65) · [LMX adapter: geo.lm2:1463](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1463)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_054c48d1ee8a64c6).

  <a id="reading-method-capi_054c48d1ee8a64c6"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1677)

  **Call shape [`ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1677):**

  ```lm2
  geo.collision\libccd\ccdQuatLen(input_q)
  ```

  **Implementation in header:** [quat.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-87) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1672)

  Source: [quat.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-37) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1672)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_c79d0e55fd6915da).

  <a id="reading-method-capi_c79d0e55fd6915da"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1683)

  * INLINES ***

  **Call shape [`ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1683):**

  ```lm2
  geo.collision\libccd\ccdQuatLen2(input_q)
  ```

  <a id="worked-capi_e203008ee5d99d0c"></a>
  **LMX example · `ccdQuatLen2`**

  Collect the inputs of `ccdQuatLen2` in one method description.

  ```lm2
  ReadCcdQuatLen2:
      const: q :@geo.collision\libccd\ccd_quat_t
      return: geo.collision\libccd\ccd_inline_ccd_real_t
      run:
          return: geo.collision\libccd\ccdQuatLen2(q)
  ```

  Calling `run` yields a `ccd_inline_ccd_real_t` value that another method of the same input type can receive.

  **Implementation in header:** [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-75) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1672)

  Source: [quat.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-74) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1672) · [quat.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-36) · [LMX adapter: geo.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1672)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_e203008ee5d99d0c).

  <a id="reading-method-capi_e203008ee5d99d0c"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1494)

  q = q * q2

  **Call shape [`ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1494):**

  ```lm2
  geo.collision\libccd\ccdQuatMul(input_q input_q2)
  ```

  **Implementation in header:** [quat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-151) · [LMX adapter: geo.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1485)

  Source: [quat.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-49) · [LMX adapter: geo.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1485) · [quat.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-52) · [LMX adapter: geo.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1485)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_f253d37051c5c50e).

  <a id="reading-method-capi_f253d37051c5c50e"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1509)

  q = a * b

  **Call shape [`ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1509):**

  ```lm2
  geo.collision\libccd\ccdQuatMul2(input_q input_a input_b)
  ```

  **Implementation in header:** [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-158) · [LMX adapter: geo.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1499)

  Source: [quat.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-54) · [LMX adapter: geo.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1499) · [quat.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-57) · [LMX adapter: geo.lm2:1499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1499)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_42616380d128f77b).

  <a id="reading-method-capi_42616380d128f77b"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1656)

  **Call shape [`ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1656):**

  ```lm2
  geo.collision\libccd\ccdQuatNormalize(input_q)
  ```

  **Implementation in header:** [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-106) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643)

  Source: [quat.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-42) · [LMX adapter: geo.lm2:1643](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1643)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_042eaebb961b52b5).

  <a id="reading-method-capi_042eaebb961b52b5"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1549)

  Rotate vector v by quaternion q.

  **Call shape [`ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1549):**

  ```lm2
  geo.collision\libccd\ccdQuatRotVec(input_v input_q)
  ```

  **Implementation in header:** [quat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-200) · [LMX adapter: geo.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1541)

  Source: [quat.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-68) · [LMX adapter: geo.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1541) · [quat.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-71) · [LMX adapter: geo.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1541)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_8bc38776e0e76ce2).

  <a id="reading-method-capi_8bc38776e0e76ce2"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1427)

  **Call shape [`ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1427):**

  ```lm2
  geo.collision\libccd\ccdQuatScale(input_q input_k)
  ```

  **Implementation in header:** [quat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-144) · [LMX adapter: geo.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1419)

  Source: [quat.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-47) · [LMX adapter: geo.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1419)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_ff68009124284565).

  <a id="reading-method-capi_ff68009124284565"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1443)

  **Call shape [`ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1443):**

  ```lm2
  geo.collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
  ```

  **Implementation in header:** [quat.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-92) · [LMX adapter: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1432)

  Source: [quat.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-39) · [LMX adapter: geo.lm2:1432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1432)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_41007660bc3a0e29).

  <a id="reading-method-capi_41007660bc3a0e29"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1320)

  Returns sign of value.

  **Call shape [`ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1320):**

  ```lm2
  geo.collision\libccd\ccdSign(input_val)
  ```

  **Implementation in header:** [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-206) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1308)

  Source: [vec3.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-105) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1308) · [vec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-106) · [LMX adapter: geo.lm2:1308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1308)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_2c82d3cdedfa1202).

  <a id="reading-method-capi_2c82d3cdedfa1202"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1562)

  Adds coordinates of vector w to vector v. v = v + w

  **Call shape [`ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1562):**

  ```lm2
  geo.collision\libccd\ccdVec3Add(input_v input_w)
  ```

  **Implementation in header:** [vec3.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-299) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554)

  Source: [vec3.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-151) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554) · [vec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-154) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_65a3968744a01d79).

  <a id="reading-method-capi_65a3968744a01d79"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1569)

  v = w

  **Call shape [`ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1569):**

  ```lm2
  geo.collision\libccd\ccdVec3Copy(input_v input_w)
  ```

  **Implementation in header:** [vec3.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-281) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554)

  Source: [vec3.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-141) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554) · [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-144) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_61e04c44a0b49cee).

  <a id="reading-method-capi_61e04c44a0b49cee"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1697)

  Returns distance between a and b.

  **Call shape [`ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1697):**

  ```lm2
  geo.collision\libccd\ccdVec3Dist2(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-267) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1688)

  Source: [vec3.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-133) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1688) · [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-136) · [LMX adapter: geo.lm2:1688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1688)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_327f50326bad13d0).

  <a id="reading-method-capi_327f50326bad13d0"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1719)

  Returns true if a and b equal.

  **Call shape [`ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1719):**

  ```lm2
  geo.collision\libccd\ccdVec3Eq(input_a input_b)
  ```

  **Implementation in header:** [vec3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-255) · [LMX adapter: geo.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1710)

  Source: [vec3.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-123) · [LMX adapter: geo.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1710) · [vec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-126) · [LMX adapter: geo.lm2:1710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1710)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_9fc95c637d97b8f2).

  <a id="reading-method-capi_9fc95c637d97b8f2"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1729)

  Returns squared length of vector.

  **Call shape [`ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1729):**

  ```lm2
  geo.collision\libccd\ccdVec3Len2(input_v)
  ```

  **Implementation in header:** [vec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-262) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723)

  Source: [vec3.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-128) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723) · [vec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-131) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_5109b193bd6148bd).

  <a id="reading-method-capi_5109b193bd6148bd"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1667)

  Normalizes given vector to unit length.

  **Call shape [`ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1667):**

  ```lm2
  geo.collision\libccd\ccdVec3Normalize(input_d)
  ```

  **Implementation in header:** [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-313) · [LMX adapter: geo.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1661)

  Source: [vec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-166) · [LMX adapter: geo.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1661) · [vec3.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-169) · [LMX adapter: geo.lm2:1661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1661)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_37658ec0b8f4e19a).

  <a id="reading-method-capi_37658ec0b8f4e19a"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1522)

  d = d * k;

  **Call shape [`ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1522):**

  ```lm2
  geo.collision\libccd\ccdVec3Scale(input_d input_k)
  ```

  **Implementation in header:** [vec3.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-306) · [LMX adapter: geo.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1514)

  Source: [vec3.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-161) · [LMX adapter: geo.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1514) · [vec3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-164) · [LMX adapter: geo.lm2:1514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1514)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_01c6a315019a2b31).

  <a id="reading-method-capi_01c6a315019a2b31"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1536)

  **Call shape [`ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1536):**

  ```lm2
  geo.collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
  ```

  **Implementation in header:** [vec3.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-274) · [LMX adapter: geo.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1527)

  Source: [vec3.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-139) · [LMX adapter: geo.lm2:1527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1527)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_114136701cd97310).

  <a id="reading-method-capi_114136701cd97310"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1576)

  Substracts coordinates of vector w from vector v. v = v - w

  **Call shape [`ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1576):**

  ```lm2
  geo.collision\libccd\ccdVec3Sub(input_v input_w)
  ```

  **Implementation in header:** [vec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-286) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554)

  Source: [vec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-146) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554) · [vec3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-149) · [LMX adapter: geo.lm2:1554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1554)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_4bbf79f8cdcee0c5).

  <a id="reading-method-capi_4bbf79f8cdcee0c5"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1605)

  d = v - w

  **Call shape [`ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1605):**

  ```lm2
  geo.collision\libccd\ccdVec3Sub2(input_d input_v input_w)
  ```

  **Implementation in header:** [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-292) · [LMX adapter: geo.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1596)

  Source: [vec3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-156) · [LMX adapter: geo.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1596) · [vec3.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-159) · [LMX adapter: geo.lm2:1596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1596)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_f885b45c72994398).

  <a id="reading-method-capi_f885b45c72994398"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1734)

  **Call shape [`ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1734):**

  ```lm2
  geo.collision\libccd\ccdVec3X(input_v)
  ```

  **Implementation in header:** [vec3.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-240) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723)

  Source: [vec3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-119) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_d58b5c578838b73b).

  <a id="reading-method-capi_d58b5c578838b73b"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1739)

  **Call shape [`ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1739):**

  ```lm2
  geo.collision\libccd\ccdVec3Y(input_v)
  ```

  **Implementation in header:** [vec3.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-245) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723)

  Source: [vec3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-120) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_a95d6466c4e2de16).

  <a id="reading-method-capi_a95d6466c4e2de16"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

- [`geo.collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1744)

  **Call shape [`ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1744):**

  ```lm2
  geo.collision\libccd\ccdVec3Z(input_v)
  ```

  **Implementation in header:** [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-250) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723)

  Source: [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-121) · [LMX adapter: geo.lm2:1723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fgeo.lm2&lang=en#line-1723)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_c6ff774bbae17ca2).

  <a id="reading-method-capi_c6ff774bbae17ca2"></a>

  [Explore: How programs detect shape intersections and triangulate contours](../read.html?doc=html/reading/collisions.en.md&lang=en)

[All operator groups](../operators.en.md)
