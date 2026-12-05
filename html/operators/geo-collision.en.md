# Intersections and collisions

Intersections and collisions — the cute_c2 and libccd libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo\collision`.

Define each object's geometry and transform before testing a collision. Two-dimensional primitives can be tested directly; GJK and MPR use application methods that return a convex body's support point in a given direction.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_c2 | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L7) | Two-dimensional collision tests, manifolds and distance queries for primitive convex shapes. |
| libccd | [Help](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/geo.lm2#L1518) | Collision detection for convex shapes uses application-supplied support mappings and GJK or MPR algorithms. |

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

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/geo.lm2#L2319)
- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/geo.lm2#L2349)
- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/geo.lm2#L2363)

<a id="purpose-intersection"></a>
## Intersections and collisions

An intersection test reports whether contact exists. A contact-manifold or penetration query additionally computes information for resolving the collision.

| Arguments | Meaning and use |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | cute_c2 2D shapes, their types and transforms into a common space. |
| `obj1`, `obj2`, `ccd` | libccd 3D objects and settings containing support-function callbacks. |
| `out`, `m`, `outA`, `outB` | Collision result, manifold or nearest points on the shapes. |
| `use_radius`, `iterations`, `cache` | Whether to include shape radii, iteration-count destination and reusable GJK cache. |

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/geo.lm2#L2299)
- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/geo.lm2#L2309)
- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/geo.lm2#L2310)
- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/geo.lm2#L2315)
- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/geo.lm2#L2320)
- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/geo.lm2#L2368)
- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/geo.lm2#L2369) — Computes penetration of obj2 into obj1.
- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/geo.lm2#L2370) — This function computes separation vector of two objects.
- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/geo.lm2#L2372)

<a id="example-capi_6bc0a889cada71cd"></a>
### Example: `geo\collision\ccdGJKIntersect`

Test two axis-aligned boxes with half-extent 1 and centers (0,0,0) and (3,0,0); they do not intersect.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\collision\libccd\prepared\ccdGJKIntersect(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_obj1` | A live native box fixture with center [0,0,0] and half extent 1. |
| `arg_obj2` | A live native box fixture with center [3,0,0] and half extent 1. |
| `arg_ccd` | A ccd_t initialized with CCD_INIT, support1/support2 mappings for these boxes, center callbacks, and max_iterations=128. |

Conditions of this example:

- Use the pinned double-precision ccd_real_t profile from the retained geometry fixture.
- Support callbacks choose the signed extreme corner immediately; they neither retain the temporary direction pointer nor depend on Message replies.
- The collision query borrows both shapes and the ccd configuration. The fixture owns callback code and all native objects.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx#L70)


<a id="purpose-shapes"></a>
## Shapes and bounds

| Arguments | Meaning and use |
| --- | --- |
| `A`, `B` | Pair of 2D shapes: circle, capsule, AABB or polygon as named by the method. |
| `ax`, `bx`, `bx_ptr` | Shape transforms into a common coordinate space. |
| `m`, `out` | Destinations for the manifold or intersection result. |
| `verts`, `count`, `p` | Array of 2D vertices, vertex count and polygon being constructed. |

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/geo.lm2#L2285)
- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L2286)
- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L2287)
- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L2288)
- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2289)
- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L2290)
- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L2295)
- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L2296)
- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2297)
- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L2298)
- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/geo.lm2#L2300)
- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/geo.lm2#L2301)
- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L2302)
- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/geo.lm2#L2303)
- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/geo.lm2#L2304)
- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/geo.lm2#L2305)
- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2306)
- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L2307)
- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/geo.lm2#L2318)
- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/geo.lm2#L2323)
- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2347)
- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/geo.lm2#L2348)
- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/geo.lm2#L2350)
- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/geo.lm2#L2351)
- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/geo.lm2#L2352)
- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/geo.lm2#L2353)

<a id="example-capi_c7c06695b6a0cf60"></a>
### Example: `geo\collision\c2CircletoCircle`

Test overlap of two unit circles whose centers are one unit apart.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: geo\collision\cute_c2\prepared\c2CircletoCircle(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `A` | A c2Circle value with p = (0, 0) and r = 1. |
| `B` | A c2Circle value with p = (1, 0) and r = 1. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx#L64)


<a id="purpose-measures"></a>
## Distances, areas and orientation

A distance query finds closest points; a raycast finds a ray–shape intersection. Direction, ray length and shape transforms are supplied explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `P`, `a`, `b`, `c`, `d` | Point and segment endpoints/triangle vertices for distance computation. |
| `witness` | Destination for the closest point on the shape. |
| `q`, `angle`, `axis` | Quaternion, angle in radians and rotation axis for setting/querying orientation. |

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/geo.lm2#L2314)
- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/geo.lm2#L2385)
- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/geo.lm2#L2389)
- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/geo.lm2#L2391) — Dot product of two vectors.
- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/geo.lm2#L2395)
- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/geo.lm2#L2396)

<a id="purpose-support"></a>
## Contexts and calculation options

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Vectors, transforms or quaternions for auxiliary arithmetic. In `ccdVec3*`, a mutable first argument receives the result. |
| `dest`, `src`, `out` | Explicit copy destination/source and result location. |
| `x`, `y`, `z`, `radians` | Component coordinates and rotation angle in radians. |
| `s`, `k`, `val`, `lo`, `hi` | Scalar multiplier, fill value or clamping bounds. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/geo.lm2#L2291)
- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/geo.lm2#L2292)
- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/geo.lm2#L2293)
- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/geo.lm2#L2294)
- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/geo.lm2#L2308)
- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/geo.lm2#L2311)
- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/geo.lm2#L2312)
- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/geo.lm2#L2313)
- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/geo.lm2#L2316)
- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/geo.lm2#L2317)
- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/geo.lm2#L2321)
- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/geo.lm2#L2322)
- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/geo.lm2#L2324)
- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/geo.lm2#L2325)
- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/geo.lm2#L2326)
- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/geo.lm2#L2327)
- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/geo.lm2#L2328)
- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/geo.lm2#L2329)
- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/geo.lm2#L2330)
- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/geo.lm2#L2331)
- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/geo.lm2#L2332)
- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/geo.lm2#L2333)
- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/geo.lm2#L2334)
- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/geo.lm2#L2335)
- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/geo.lm2#L2336)
- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/geo.lm2#L2337)
- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/geo.lm2#L2338)
- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/geo.lm2#L2339)
- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/geo.lm2#L2340)
- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/geo.lm2#L2341)
- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/geo.lm2#L2342)
- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/geo.lm2#L2343)
- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/geo.lm2#L2344)
- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/geo.lm2#L2345)
- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/geo.lm2#L2346)
- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/geo.lm2#L2354)
- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/geo.lm2#L2355)
- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/geo.lm2#L2356)
- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/geo.lm2#L2357)
- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/geo.lm2#L2358)
- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/geo.lm2#L2359)
- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/geo.lm2#L2360)
- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/geo.lm2#L2361)
- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/geo.lm2#L2362)
- [`geo\collision\c2V`](../../docs/core_catalog/bindings/geo.lm2#L2364)
- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/geo.lm2#L2365)
- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/geo.lm2#L2366)
- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/geo.lm2#L2367)
- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/geo.lm2#L2371)
- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/geo.lm2#L2373) — Computes penetration of obj2 into obj1.
- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/geo.lm2#L2374)
- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/geo.lm2#L2375)
- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/geo.lm2#L2376)
- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/geo.lm2#L2377)
- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/geo.lm2#L2378)
- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/geo.lm2#L2379)
- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/geo.lm2#L2380)
- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/geo.lm2#L2381)
- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/geo.lm2#L2382) — Rotate vector v by quaternion q.
- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/geo.lm2#L2383)
- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/geo.lm2#L2384)
- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/geo.lm2#L2386)
- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/geo.lm2#L2387) — Adds coordinates of vector w to vector v. v = v + w
- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/geo.lm2#L2388)
- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/geo.lm2#L2390)
- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/geo.lm2#L2392)
- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/geo.lm2#L2393)
- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/geo.lm2#L2394) — Normalizes given vector to unit length.
- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/geo.lm2#L2397)
- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/geo.lm2#L2398)
- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/geo.lm2#L2399) — Substracts coordinates of vector w from vector v. v = v - w
- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/geo.lm2#L2400)
- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/geo.lm2#L2401)
- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/geo.lm2#L2402)
- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/geo.lm2#L2403)

[All operator groups](../operators.en.md)
