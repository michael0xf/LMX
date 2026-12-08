# Intersections and collisions

Intersections and collisions — the cute_c2 and libccd libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo\collision`.

Define each object's geometry and transform before testing a collision. Two-dimensional primitives can be tested directly; GJK and MPR use application methods that return a convex body's support point in a given direction.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_c2 | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L12) | Two-dimensional collision tests, manifolds and distance queries for primitive convex shapes. |
| libccd | [Help](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L1268) | Collision detection for convex shapes uses application-supplied support mappings and GJK or MPR algorithms. |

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

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1021)

  Inflating a shape.

  **Call shape [`c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L1021):**

  ```lm2
  geo\collision\cute_c2\c2Inflate(input_shape input_type input_skin_factor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1326)

  Source: [cute_c2.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L401) · [cute_c2.h:413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L413)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_eadfeede3e68a243).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L736)

  **Call shape [`c2Project`](../../docs/core_catalog/bindings/geo.lm2#L736):**

  ```lm2
  geo\collision\cute_c2\c2Project(input_h input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-516)

  Source: [cute_c2.h:516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L516)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_6ae29fa33ad71b6d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L855)

  **Call shape [`c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L855):**

  ```lm2
  geo\collision\cute_c2\c2Transform(input_p input_radians)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-511)

  Source: [cute_c2.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_a57e3a1f847aca53).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

<a id="purpose-intersection"></a>
## Intersections and collisions

An intersection test reports whether contact exists. A contact-manifold or penetration query additionally computes information for resolving the collision.

| Arguments | Meaning and use |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | cute_c2 2D shapes, their types and transforms into a common space. |
| `obj1`, `obj2`, `ccd` | libccd 3D objects and settings containing support-function callbacks. |
| `out`, `m`, `outA`, `outB` | Collision result, manifold or nearest points on the shapes. |
| `use_radius`, `iterations`, `cache` | Whether to include shape radii, iteration-count destination and reusable GJK cache. |

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L708)

  **Call shape [`c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L708):**

  ```lm2
  geo\collision\cute_c2\c2CastRay(input_A input_B input_bx input_typeB input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-637)

  Source: [cute_c2.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L429)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_055bc5d59d206cf4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L970)

  **Call shape [`c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L970):**

  ```lm2
  geo\collision\cute_c2\c2Collide(input_A input_ax input_typeA input_B input_bx input_typeB input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-589)

  Source: [cute_c2.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L428)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_4d9fc477aaf8834d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L994)

  Generic collision detection routines, useful for games that want to use some poly- morphism to write more generic-styled code. Internally calls various above functions. For AABBs/Circles/Capsules ax and bx are ignored. For polys ax and bx can define model to world transformations (for polys only), or be NULL for identity transforms.

  **Call shape [`c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L994):**

  ```lm2
  geo\collision\cute_c2\c2Collided(input_A input_ax input_typeA input_B input_bx input_typeB)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-536)

  Source: [cute_c2.h:423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L423) · [cute_c2.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L427)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_2a2e753ef9aa55f9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L949)

  This is an advanced function, intended to be used by people who know what they're doing.

  **Call shape [`c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L949):**

  ```lm2
  geo\collision\cute_c2\c2GJK(input_A input_typeA input_ax_ptr input_B input_typeB input_bx_ptr input_outA input_outB input_use_radius input_iterations input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-901)

  Source: [cute_c2.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L342) · [cute_c2.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_7ceb1872dc84d7b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L826)

  **Call shape [`c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L826):**

  ```lm2
  geo\collision\cute_c2\c2Intersect(input_a input_b input_da input_db)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-519)

  Source: [cute_c2.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L519)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_b021649bf645ab0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1414)

  Returns true if two given objects interest.

  **Call shape [`ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1414):**

  ```lm2
  geo\collision\libccd\ccdGJKIntersect(input_obj1 input_obj2 input_ccd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ccd.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-91)

  Source: [ccd.h:93](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L93) · [ccd.h:96](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_6bc0a889cada71cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdGJKIntersect](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L96)

- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1445)

  Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned. It means that if obj2 is translated by distance depth in direction dir objects will have touching contact, pos should be position in global coordinates where force should take a place.

  **Call shape [`ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1445):**

  ```lm2
  geo\collision\libccd\ccdGJKPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ccd.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-175)

  Source: [ccd.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L110) · [ccd.h:124](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_644b2984617de276).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdGJKPenetration](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L124)

- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1477)

  This function computes separation vector of two objects. Separation vector is minimal translation of obj2 to get obj1 and obj2 speparated (without intersection). Returns 0 if obj1 and obj2 intersect and sep is filled with translation vector. If obj1 and obj2 don't intersect -1 is returned. If memory allocation fails -2 is returned.

  **Call shape [`ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L1477):**

  ```lm2
  geo\collision\libccd\ccdGJKSeparate(input_obj1 input_obj2 input_ccd input_sep)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ccd.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-97)

  Source: [ccd.h:99](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L99) · [ccd.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_0eed090aaae55860).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdGJKSeparate](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L107)

- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1422)

  Returns true if two given objects intersect - MPR algorithm is used.

  **Call shape [`ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L1422):**

  ```lm2
  geo\collision\libccd\ccdMPRIntersect(input_obj1 input_obj2 input_ccd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpr.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=en#line-99)

  Source: [ccd.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L128) · [ccd.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_ebb31df8d0febb52).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdMPRIntersect](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L131)

<a id="example-capi_6bc0a889cada71cd"></a>
### Call template: `geo\collision\ccdGJKIntersect`

Test two axis-aligned boxes with half-extent 1 and centers (0,0,0) and (3,0,0); they do not intersect.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_void_ptr: obj1
        const_void_ptr: obj2
        @geo\collision\libccd\const_ccd_t: ccd
        return: int
        run:
            return: geo\collision\ccdGJKIntersect(obj1 obj2 ccd)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `obj1` | A live native box fixture with center [0,0,0] and half extent 1. |
| `obj2` | A live native box fixture with center [3,0,0] and half extent 1. |
| `ccd` | A ccd_t initialized with CCD_INIT, support1/support2 mappings for these boxes, center callbacks, and max_iterations=128. |

Conditions of this example:

- Use the pinned double-precision ccd_real_t profile from the retained geometry fixture.
- Support callbacks choose the signed extreme corner immediately; they neither retain the temporary direction pointer nor depend on Message replies.
- The collision query borrows both shapes and the ccd configuration. The fixture owns callback code and all native objects.

The check expects the native result: `0`.

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lm2#L72)

Test execution status: `NOT_RUN`.

<a id="purpose-shapes"></a>
## Shapes and bounds

| Arguments | Meaning and use |
| --- | --- |
| `A`, `B` | Pair of 2D shapes: circle, capsule, AABB or polygon as named by the method. |
| `ax`, `bx`, `bx_ptr` | Shape transforms into a common coordinate space. |
| `m`, `out` | Destinations for the manifold or intersection result. |
| `verts`, `count`, `p` | Array of 2D vertices, vertex count and polygon being constructed. |

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L42)

  **Call shape [`c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L42):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoAABB(input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1376)

  Source: [cute_c2.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1f7619bffab42ace).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L453)

  **Call shape [`c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L453):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoAABBManifold(input_A input_B input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1784)

  Source: [cute_c2.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L314)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_f7c8f917aa244f58).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L465)

  **Call shape [`c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L465):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoCapsule(input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1429)

  Source: [cute_c2.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_caac0f126563c0df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L478)

  **Call shape [`c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L478):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoCapsuleManifold(input_A input_B input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1841)

  Source: [cute_c2.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_2164ef3867deaa90).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L492)

  **Call shape [`c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L492):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoPoly(input_A input_B input_bx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1447)

  Source: [cute_c2.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_e19f2804269d45a0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L508)

  Forms a c2Poly and uses c2PolytoPolyManifold

  **Call shape [`c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L508):**

  ```lm2
  geo\collision\cute_c2\c2AABBtoPolyManifold(input_A input_B input_bx input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1932)

  Source: [cute_c2.h:1931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L1931) · [cute_c2.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L318)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_05fcbf54452de098).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L64)

  **Call shape [`c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L64):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoCapsule(input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1435)

  Source: [cute_c2.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_52b77997513b0e97).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L521)

  **Call shape [`c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L521):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoCapsuleManifold(input_A input_B input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1852)

  Source: [cute_c2.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_576e713c2fcbef54).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L535)

  **Call shape [`c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L535):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoPoly(input_A input_B input_bx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1453)

  Source: [cute_c2.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1b96a912e50f5a2c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L550)

  **Call shape [`c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L550):**

  ```lm2
  geo\collision\cute_c2\c2CapsuletoPolyManifold(input_A input_B input_bx input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-2052)

  Source: [cute_c2.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_e243a2dbb850e17d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L562)

  **Call shape [`c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L562):**

  ```lm2
  geo\collision\cute_c2\c2CircletoAABB(input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1367)

  Source: [cute_c2.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1894ad112fcaaf21).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L575)

  **Call shape [`c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L575):**

  ```lm2
  geo\collision\cute_c2\c2CircletoAABBManifold(input_A input_B input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1708)

  Source: [cute_c2.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_be428887cfa981cd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L588)

  See: https://randygaul.github.io/math/collision-detection/2014/07/01/Distance-Point-to-Line-Segment.html

  **Call shape [`c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L588):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCapsule(input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1402)

  Source: [cute_c2.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L1401) · [cute_c2.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c819d89ca70b8a41).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L601)

  **Call shape [`c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L601):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCapsuleManifold(input_A input_B input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1765)

  Source: [cute_c2.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_9906dc148100cb9c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L87)

  boolean collision detection these versions are faster than the manifold versions, but only give a YES/NO result

  **Call shape [`c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L87):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCircle(input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1358)

  Source: [cute_c2.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L284) · [cute_c2.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c7c06695b6a0cf60).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L617)

  manifold generation These functions are (generally) slower than the boolean versions, but will compute one or two points that represent the plane of contact. This information is usually needed to resolve and prevent shapes from colliding. If no collision occured the count member of the manifold struct is set to 0.

  **Call shape [`c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L617):**

  ```lm2
  geo\collision\cute_c2\c2CircletoCircleManifold(input_A input_B input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1691)

  Source: [cute_c2.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L306) · [cute_c2.h:311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L311)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_61ba49f01970b4b9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L631)

  **Call shape [`c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L631):**

  ```lm2
  geo\collision\cute_c2\c2CircletoPoly(input_A input_B input_bx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1441)

  Source: [cute_c2.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_7919335e68a0564b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L646)

  **Call shape [`c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L646):**

  ```lm2
  geo\collision\cute_c2\c2CircletoPolyManifold(input_A input_B input_bx input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1879)

  Source: [cute_c2.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_4448a7849196aca6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1035)

  Computes 2D convex hull. Will not do anything if less than two verts supplied. If more than C2_MAX_POLYGON_VERTS are supplied extras are ignored.

  **Call shape [`c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L1035):**

  ```lm2
  geo\collision\cute_c2\c2Hull(input_verts input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1195)

  Source: [cute_c2.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L415) · [cute_c2.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L417)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_3e522ed6e3d77237).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1124)

  runs c2Hull and c2Norms, assumes p->verts and p->count are both set to valid values

  **Call shape [`c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L1124):**

  ```lm2
  geo\collision\cute_c2\c2MakePoly(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1261)

  Source: [cute_c2.h:420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L420) · [cute_c2.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L421)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_0905d734027bce8c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1075)

  **Call shape [`c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L1075):**

  ```lm2
  geo\collision\cute_c2\c2PolytoPoly(input_A input_ax input_B input_bx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1459)

  Source: [cute_c2.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L295)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_a3a0c33938ca43e7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1096)

  Please see Dirk Gregorius's 2013 GDC lecture on the Separating Axis Theorem for a full-algorithm overview. The short description is: Test A against faces of B, test B against faces of A Define the reference and incident shapes (denoted by r and i respectively) Define the reference face as the axis of minimum penetration Find the incident face, which is most anti-normal face Clip incident face to reference face side planes Keep all points behind the reference face

  **Call shape [`c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L1096):**

  ```lm2
  geo\collision\cute_c2\c2PolytoPolyManifold(input_A input_ax input_B input_bx input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:2195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-2195)

  Source: [cute_c2.h:2187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L2187) · [cute_c2.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_a31968e15b3df06d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L660)

  **Call shape [`c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L660):**

  ```lm2
  geo\collision\cute_c2\c2RaytoAABB(input_A input_B input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1502)

  Source: [cute_c2.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L302)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_47d8caef8e09a0e3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L674)

  **Call shape [`c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L674):**

  ```lm2
  geo\collision\cute_c2\c2RaytoCapsule(input_A input_B input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1581)

  Source: [cute_c2.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_22e87aaee1258a76).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L690)

  ray operations output is placed into the c2Raycast struct, which represents the hit location of the ray. the out param contains no meaningful information if these funcs return 0

  **Call shape [`c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L690):**

  ```lm2
  geo\collision\cute_c2\c2RaytoCircle(input_A input_B input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1465)

  Source: [cute_c2.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L297) · [cute_c2.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_6e06e5206151a291).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L724)

  **Call shape [`c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L724):**

  ```lm2
  geo\collision\cute_c2\c2RaytoPoly(input_A input_B input_bx_ptr input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1654)

  Source: [cute_c2.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_734348796b887bfd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

<a id="example-capi_c7c06695b6a0cf60"></a>
### Call template: `geo\collision\c2CircletoCircle`

Test overlap of two unit circles whose centers are one unit apart.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        geo\collision\cute_c2\c2Circle: A
        geo\collision\cute_c2\c2Circle: B
        return: int
        run:
            return: geo\collision\c2CircletoCircle(A B)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `A` | A c2Circle value with p = (0, 0) and r = 1. |
| `B` | A c2Circle value with p = (1, 0) and r = 1. |

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L50) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lm2#L64)

Test execution status: `NOT_RUN`.

<a id="purpose-measures"></a>
## Distances, areas and orientation

A distance query finds closest points; a raycast finds a ray–shape intersection. Direction, ray length and shape transforms are supplied explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `P`, `a`, `b`, `c`, `d` | Point and segment endpoints/triangle vertices for distance computation. |
| `witness` | Destination for the closest point on the shape. |
| `q`, `angle`, `axis` | Quaternion, angle in radians and rotation axis for setting/querying orientation. |

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L367)

  **Call shape [`c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L367):**

  ```lm2
  geo\collision\cute_c2\c2Dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-464)

  Source: [cute_c2.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_88ea02d6ebf2df28).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1521)

  **Call shape [`ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L1521):**

  ```lm2
  geo\collision\libccd\ccdQuatSetAngleAxis(input_q input_angle input_axis)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-116)

  Source: [quat.h:44](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_93240ac296a61c3b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatSetAngleAxis](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L44)

- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1655)

  Cross product: d = a x b.

  **Call shape [`ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L1655):**

  ```lm2
  geo\collision\libccd\ccdVec3Cross(input_d input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-329)

  Source: [vec3.h:177](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L177) · [vec3.h:180](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_c4ca968e6236c1df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Cross](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L180)

- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1770)

  Dot product of two vectors.

  **Call shape [`ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L1770):**

  ```lm2
  geo\collision\libccd\ccdVec3Dot(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-319)

  Source: [vec3.h:172](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L172) · [vec3.h:175](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_9ba547e077fffd17).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Dot](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L175)

- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1707)

  Returns distance^2 of point P to segment ab. If witness is non-NULL it is filled with coordinates of point from which was computed distance to point P.

  **Call shape [`ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L1707):**

  ```lm2
  geo\collision\libccd\ccdVec3PointSegmentDist2(input_P input_a input_b input_witness)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=en#line-130)

  Source: [vec3.h:183](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L183) · [vec3.h:188](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_3a8687f038a297c4).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3PointSegmentDist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L188)

- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1689)

  Returns distance^2 of point P from triangle formed by triplet a, b, c. If witness vector is provided it is filled with coordinates of point from which was computed distance to point P.

  **Call shape [`ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L1689):**

  ```lm2
  geo\collision\libccd\ccdVec3PointTriDist2(input_P input_a input_b input_c input_witness)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [vec3.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fvec3.c&lang=en#line-137)

  Source: [vec3.h:193](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L193) · [vec3.h:198](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_ebb5b32ca7e38679).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3PointTriDist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L198)

<a id="purpose-support"></a>
## Contexts and calculation options

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Vectors, transforms or quaternions for auxiliary arithmetic. In `ccdVec3*`, a mutable first argument receives the result. |
| `dest`, `src`, `out` | Explicit copy destination/source and result location. |
| `x`, `y`, `z`, `radians` | Component coordinates and rotation angle in radians. |
| `s`, `k`, `val`, `lo`, `hi` | Scalar multiplier, fill value or clamping bounds. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L258)

  **Call shape [`c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L258):**

  ```lm2
  geo\collision\cute_c2\c2Absv(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-474)

  Source: [cute_c2.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L474)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_b9a7de0b6dac141a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L326)

  **Call shape [`c2Add`](../../docs/core_catalog/bindings/geo.lm2#L326):**

  ```lm2
  geo\collision\cute_c2\c2Add(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-462)

  Source: [cute_c2.h:462](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L462)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_ca799efe0a30c69f).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1046)

  **Call shape [`c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L1046):**

  ```lm2
  geo\collision\cute_c2\c2BBVerts(input_out input_bb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-521)

  Source: [cute_c2.h:521](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L521)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1b7869f7eba89ded).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L263)

  **Call shape [`c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L263):**

  ```lm2
  geo\collision\cute_c2\c2CCW90(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-469)

  Source: [cute_c2.h:469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_be2125befcecddff).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L296)

  **Call shape [`c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L296):**

  ```lm2
  geo\collision\cute_c2\c2Clampv(input_a input_lo input_hi)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-473)

  Source: [cute_c2.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_bbeb0aef16e7b22b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L361)

  **Call shape [`c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L361):**

  ```lm2
  geo\collision\cute_c2\c2Det2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-470)

  Source: [cute_c2.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L470)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_7ac7997858a16472).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L747)

  **Call shape [`c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L747):**

  ```lm2
  geo\collision\cute_c2\c2Dist(input_h input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-515)

  Source: [cute_c2.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L515)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_12ddcb4e56d43fc9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L838)

  **Call shape [`c2Div`](../../docs/core_catalog/bindings/geo.lm2#L838):**

  ```lm2
  geo\collision\cute_c2\c2Div(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-467)

  Source: [cute_c2.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L467)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c81faf46273d02a5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L305)

  **Call shape [`c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L305):**

  ```lm2
  geo\collision\cute_c2\c2Hmax(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-476)

  Source: [cute_c2.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_b2f7e81014b74b83).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L310)

  **Call shape [`c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L310):**

  ```lm2
  geo\collision\cute_c2\c2Hmin(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-475)

  Source: [cute_c2.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L475)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c6cde31c783ab631).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L315)

  **Call shape [`c2Len`](../../docs/core_catalog/bindings/geo.lm2#L315):**

  ```lm2
  geo\collision\cute_c2\c2Len(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-477)

  Source: [cute_c2.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_5ba1c9535dcd7c18).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L810)

  **Call shape [`c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L810):**

  ```lm2
  geo\collision\cute_c2\c2Lerp(input_a input_b input_t)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-481)

  Source: [cute_c2.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_49359d19b3e9c8d1).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L332)

  **Call shape [`c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L332):**

  ```lm2
  geo\collision\cute_c2\c2Maxv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-472)

  Source: [cute_c2.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L472)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_870fb96f32e3cd08).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L338)

  **Call shape [`c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L338):**

  ```lm2
  geo\collision\cute_c2\c2Minv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-471)

  Source: [cute_c2.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_cdc81af6b117d57a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L190)

  **Call shape [`c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L190):**

  ```lm2
  geo\collision\cute_c2\c2Mulmm(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-502)

  Source: [cute_c2.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L502)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_b0e6e39224bd9ad0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L196)

  **Call shape [`c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L196):**

  ```lm2
  geo\collision\cute_c2\c2MulmmT(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-503)

  Source: [cute_c2.h:503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L503)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_17a42b77ed2e75aa).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L759)

  **Call shape [`c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L759):**

  ```lm2
  geo\collision\cute_c2\c2Mulmv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-500)

  Source: [cute_c2.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_306c0ae98c8c896a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L765)

  **Call shape [`c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L765):**

  ```lm2
  geo\collision\cute_c2\c2MulmvT(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-501)

  Source: [cute_c2.h:501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_cc3917f65799ab84).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L218)

  **Call shape [`c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L218):**

  ```lm2
  geo\collision\cute_c2\c2Mulrr(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-497)

  Source: [cute_c2.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_3bea752901c588eb).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L224)

  **Call shape [`c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L224):**

  ```lm2
  geo\collision\cute_c2\c2MulrrT(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-498)

  Source: [cute_c2.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_641d7d6099c28a85).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L777)

  **Call shape [`c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L777):**

  ```lm2
  geo\collision\cute_c2\c2Mulrv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-495)

  Source: [cute_c2.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_316a29dcf84e3ee7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L783)

  **Call shape [`c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L783):**

  ```lm2
  geo\collision\cute_c2\c2MulrvT(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-496)

  Source: [cute_c2.h:496](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L496)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_3eaeb4232e4f10c3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L844)

  **Call shape [`c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L844):**

  ```lm2
  geo\collision\cute_c2\c2Mulvs(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-465)

  Source: [cute_c2.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_131a5aea0bf81ac8).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L344)

  **Call shape [`c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L344):**

  ```lm2
  geo\collision\cute_c2\c2Mulvv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-466)

  Source: [cute_c2.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_0ea98f9859ae4f14).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L867)

  **Call shape [`c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L867):**

  ```lm2
  geo\collision\cute_c2\c2Mulxh(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-517)

  Source: [cute_c2.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L517)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_f865084132de49d5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L873)

  **Call shape [`c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L873):**

  ```lm2
  geo\collision\cute_c2\c2MulxhT(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-518)

  Source: [cute_c2.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L518)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_26270bc9116224df).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L885)

  **Call shape [`c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L885):**

  ```lm2
  geo\collision\cute_c2\c2Mulxv(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-507)

  Source: [cute_c2.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L507)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_be6ea5534d175035).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L891)

  **Call shape [`c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L891):**

  ```lm2
  geo\collision\cute_c2\c2MulxvT(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-508)

  Source: [cute_c2.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L508)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_cd7217af35070468).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L389)

  **Call shape [`c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L389):**

  ```lm2
  geo\collision\cute_c2\c2Mulxx(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-509)

  Source: [cute_c2.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L509)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_f3fdfcd919f841f5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L395)

  **Call shape [`c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L395):**

  ```lm2
  geo\collision\cute_c2\c2MulxxT(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-510)

  Source: [cute_c2.h:510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_5b04858576c94dd6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L268)

  **Call shape [`c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L268):**

  ```lm2
  geo\collision\cute_c2\c2Neg(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-480)

  Source: [cute_c2.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L480)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_d3e4b43f5bf1ba24).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L273)

  **Call shape [`c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L273):**

  ```lm2
  geo\collision\cute_c2\c2Norm(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-478)

  Source: [cute_c2.h:478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L478)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1179e64d6de84967).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1059)

  **Call shape [`c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L1059):**

  ```lm2
  geo\collision\cute_c2\c2Norms(input_verts input_norms input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1250)

  Source: [cute_c2.h:418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L418)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_3cca7066ae2f56b0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L168)

  halfspace ops

  **Call shape [`c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L168):**

  ```lm2
  geo\collision\cute_c2\c2Origin(input_h)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-514)

  Source: [cute_c2.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L513) · [cute_c2.h:514](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_1d00b18f9f17d0a9).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L797)

  **Call shape [`c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L797):**

  ```lm2
  geo\collision\cute_c2\c2Parallel(input_a input_b input_kTol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-482)

  Source: [cute_c2.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_a050842712e1f701).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L426)

  rotation ops

  **Call shape [`c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L426):**

  ```lm2
  geo\collision\cute_c2\c2Rot(input_radians)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-491)

  Source: [cute_c2.h:490](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L490) · [cute_c2.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L491)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c8d948d0d4b2b826).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1105)

  **Call shape [`c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1105):**

  ```lm2
  geo\collision\cute_c2\c2RotIdentity()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [cute_c2.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-492)

  Source: [cute_c2.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_63e02f002374c80d).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L233)

  **Call shape [`c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L233):**

  ```lm2
  geo\collision\cute_c2\c2RotX(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-493)

  Source: [cute_c2.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L493)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_d7e47d1318d6199b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L238)

  **Call shape [`c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L238):**

  ```lm2
  geo\collision\cute_c2\c2RotY(input_r)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-494)

  Source: [cute_c2.h:494](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L494)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_ffd0c710f631085c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L278)

  **Call shape [`c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L278):**

  ```lm2
  geo\collision\cute_c2\c2SafeNorm(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-479)

  Source: [cute_c2.h:479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L479)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_521b2a5c55901219).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1007)

  **Call shape [`c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L1007):**

  ```lm2
  geo\collision\cute_c2\c2SinCos(input_radians input_s input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-447)

  Source: [cute_c2.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L447)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_208a01a5937e2dae).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L283)

  **Call shape [`c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L283):**

  ```lm2
  geo\collision\cute_c2\c2Skew(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-468)

  Source: [cute_c2.h:468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L468)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_ca6aa26a754ed7ef).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L350)

  **Call shape [`c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L350):**

  ```lm2
  geo\collision\cute_c2\c2Sub(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-463)

  Source: [cute_c2.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_2b4562bc06015fea).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L918)

  This is an advanced function, intended to be used by people who know what they're doing.

  **Call shape [`c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L918):**

  ```lm2
  geo\collision\cute_c2\c2TOI(input_A input_typeA input_ax_ptr input_vA input_B input_typeB input_bx_ptr input_vB input_use_radius)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:1088](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-1088)

  Source: [cute_c2.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L370) · [cute_c2.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_4702357cd5335eb2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L440)

  The rest of the functions in the header-only portion are all for internal use and use the author's personal naming conventions. It is recommended to use one's own math library instead of the one embedded here in cute_c2, but for those curious or interested in trying it out here's the details:

  **Call shape [`c2V`](../../docs/core_catalog/bindings/geo.lm2#L440):**

  ```lm2
  geo\collision\cute_c2\c2V(input_x input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [cute_c2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-461)

  Source: [cute_c2.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L450) · [cute_c2.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_c53f564f8928f7a7).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1114)

  transform ops

  **Call shape [`c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L1114):**

  ```lm2
  geo\collision\cute_c2\c2xIdentity()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [cute_c2.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcute_headers%2Fcute_c2.h&lang=en#line-506)

  Source: [cute_c2.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L505) · [cute_c2.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cute_headers/cute_c2.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_cute_c2.md#method-capi_114e3c20083ecd0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: cute_c2](https://github.com/RandyGaul/cute_headers)

- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1329)

  Returns true if a and b equal. *

  **Call shape [`ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L1329):**

  ```lm2
  geo\collision\libccd\ccdEq(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-221)

  Source: [vec3.h:109](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L109) · [vec3.h:110](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_18caf5ebfbf9e9b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdEq](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L110)

- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1399)

  Default first direction.

  **Call shape [`ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L1399):**

  ```lm2
  geo\collision\libccd\ccdFirstDirDefault(input_o1 input_o2 input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ccd.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd.c&lang=en#line-86)

  Source: [ccd.h:72](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L72) · [ccd.h:75](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_918d28002d0c9ea3).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdFirstDirDefault](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L75)

- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1339)

  Returns true if val is zero. *

  **Call shape [`ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L1339):**

  ```lm2
  geo\collision\libccd\ccdIsZero(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-216)

  Source: [vec3.h:107](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L107) · [vec3.h:108](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_ffea12cdf4f1104c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdIsZero](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L108)

- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1458)

  Computes penetration of obj2 into obj1. Depth of penetration, direction and position is returned, i.e. if obj2 is translated by computed depth in resulting direction obj1 and obj2 would have touching contact. Position is point in global coordinates where force should take a place.

  **Call shape [`ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L1458):**

  ```lm2
  geo\collision\libccd\ccdMPRPenetration(input_obj1 input_obj2 input_ccd input_depth input_dir input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mpr.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fmpr.c&lang=en#line-117)

  Source: [ccd.h:134](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L134) · [ccd.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_4c3090e68d08eb34).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdMPRPenetration](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/ccd.h#L146)

- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1544)

  **Call shape [`ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L1544):**

  ```lm2
  geo\collision\libccd\ccdQuatCopy(input_dest input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-100)

  Source: [quat.h:40](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_2c9f763769c345de).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatCopy](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L40)

- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1718)

  Inverts quaternion. Returns 0 on success.

  **Call shape [`ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L1718):**

  ```lm2
  geo\collision\libccd\ccdQuatInvert(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-179)

  Source: [quat.h:60](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L60) · [quat.h:64](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_7b9683dbd9ca0f47).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatInvert](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L64)

- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1533)

  **Call shape [`ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L1533):**

  ```lm2
  geo\collision\libccd\ccdQuatInvert2(input_dest input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-194)

  Source: [quat.h:65](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_054c48d1ee8a64c6).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatInvert2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L65)

- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1744)

  **Call shape [`ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L1744):**

  ```lm2
  geo\collision\libccd\ccdQuatLen(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-87)

  Source: [quat.h:37](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_c79d0e55fd6915da).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatLen](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L37)

- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1750)

  * INLINES ***

  **Call shape [`ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L1750):**

  ```lm2
  geo\collision\libccd\ccdQuatLen2(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-75)

  Source: [quat.h:74](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L74) · [quat.h:36](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_e203008ee5d99d0c).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatLen2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L36)

- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1556)

  q = q * q2

  **Call shape [`ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L1556):**

  ```lm2
  geo\collision\libccd\ccdQuatMul(input_q input_q2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-151)

  Source: [quat.h:49](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L49) · [quat.h:52](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_f253d37051c5c50e).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatMul](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L52)

- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1571)

  q = a * b

  **Call shape [`ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L1571):**

  ```lm2
  geo\collision\libccd\ccdQuatMul2(input_q input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-158)

  Source: [quat.h:54](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L54) · [quat.h:57](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_42616380d128f77b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatMul2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L57)

- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1723)

  **Call shape [`ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L1723):**

  ```lm2
  geo\collision\libccd\ccdQuatNormalize(input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-106)

  Source: [quat.h:42](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_042eaebb961b52b5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatNormalize](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L42)

- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1613)

  Rotate vector v by quaternion q.

  **Call shape [`ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L1613):**

  ```lm2
  geo\collision\libccd\ccdQuatRotVec(input_v input_q)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-200)

  Source: [quat.h:68](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L68) · [quat.h:71](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_8bc38776e0e76ce2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatRotVec](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L71)

- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1489)

  **Call shape [`ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L1489):**

  ```lm2
  geo\collision\libccd\ccdQuatScale(input_q input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-144)

  Source: [quat.h:47](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_ff68009124284565).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatScale](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L47)

- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1507)

  **Call shape [`ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L1507):**

  ```lm2
  geo\collision\libccd\ccdQuatSet(input_q input_x input_y input_z input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [quat.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fquat.h&lang=en#line-92)

  Source: [quat.h:39](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_41007660bc3a0e29).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdQuatSet](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/quat.h#L39)

- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1345)

  Returns sign of value.

  **Call shape [`ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L1345):**

  ```lm2
  geo\collision\libccd\ccdSign(input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-206)

  Source: [vec3.h:105](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L105) · [vec3.h:106](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_2c82d3cdedfa1202).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdSign](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L106)

- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1626)

  Adds coordinates of vector w to vector v. v = v + w

  **Call shape [`ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L1626):**

  ```lm2
  geo\collision\libccd\ccdVec3Add(input_v input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-299)

  Source: [vec3.h:151](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L151) · [vec3.h:154](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_65a3968744a01d79).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Add](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L154)

- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1633)

  v = w

  **Call shape [`ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L1633):**

  ```lm2
  geo\collision\libccd\ccdVec3Copy(input_v input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-281)

  Source: [vec3.h:141](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L141) · [vec3.h:144](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_61e04c44a0b49cee).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Copy](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L144)

- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1763)

  Returns distance between a and b.

  **Call shape [`ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L1763):**

  ```lm2
  geo\collision\libccd\ccdVec3Dist2(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-267)

  Source: [vec3.h:133](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L133) · [vec3.h:136](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_327f50326bad13d0).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Dist2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L136)

- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1782)

  Returns true if a and b equal.

  **Call shape [`ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L1782):**

  ```lm2
  geo\collision\libccd\ccdVec3Eq(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-255)

  Source: [vec3.h:123](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L123) · [vec3.h:126](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_9fc95c637d97b8f2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Eq](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L126)

- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1792)

  Returns squared length of vector.

  **Call shape [`ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L1792):**

  ```lm2
  geo\collision\libccd\ccdVec3Len2(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-262)

  Source: [vec3.h:128](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L128) · [vec3.h:131](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_5109b193bd6148bd).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Len2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L131)

- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1734)

  Normalizes given vector to unit length.

  **Call shape [`ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L1734):**

  ```lm2
  geo\collision\libccd\ccdVec3Normalize(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-313)

  Source: [vec3.h:166](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L166) · [vec3.h:169](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_37658ec0b8f4e19a).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Normalize](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L169)

- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1584)

  d = d * k;

  **Call shape [`ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L1584):**

  ```lm2
  geo\collision\libccd\ccdVec3Scale(input_d input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-306)

  Source: [vec3.h:161](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L161) · [vec3.h:164](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_01c6a315019a2b31).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Scale](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L164)

- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1600)

  **Call shape [`ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L1600):**

  ```lm2
  geo\collision\libccd\ccdVec3Set(input_v input_x input_y input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-274)

  Source: [vec3.h:139](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_114136701cd97310).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Set](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L139)

- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1640)

  Substracts coordinates of vector w from vector v. v = v - w

  **Call shape [`ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L1640):**

  ```lm2
  geo\collision\libccd\ccdVec3Sub(input_v input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-286)

  Source: [vec3.h:146](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L146) · [vec3.h:149](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_4bbf79f8cdcee0c5).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Sub](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L149)

- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1669)

  d = v - w

  **Call shape [`ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L1669):**

  ```lm2
  geo\collision\libccd\ccdVec3Sub2(input_d input_v input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-292)

  Source: [vec3.h:156](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L156) · [vec3.h:159](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_f885b45c72994398).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Sub2](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L159)

- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1797)

  **Call shape [`ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L1797):**

  ```lm2
  geo\collision\libccd\ccdVec3X(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-240)

  Source: [vec3.h:119](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_d58b5c578838b73b).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3X](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L119)

- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1802)

  **Call shape [`ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L1802):**

  ```lm2
  geo\collision\libccd\ccdVec3Y(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-245)

  Source: [vec3.h:120](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_a95d6466c4e2de16).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Y](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L120)

- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1807)

  **Call shape [`ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L1807):**

  ```lm2
  geo\collision\libccd\ccdVec3Z(input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibccd%2Fsrc%2Fccd%2Fvec3.h&lang=en#line-250)

  Source: [vec3.h:121](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/text_hash_extra_libccd.md#method-capi_c6ff774bbae17ca2).

  **Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Collision detection](https://en.wikipedia.org/wiki/Collision_detection) · [Repository: libccd: ccdVec3Z](https://github.com/danfis/libccd/blob/7931e764a19ef6b21b443376c699bbc9c6d4fba8/src/ccd/vec3.h#L121)

[All operator groups](../operators.en.md)
