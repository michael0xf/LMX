# Intersections and collisions

Intersections and collisions — the cute_c2 and libccd libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `geo\collision`.

Define each object's geometry and transform before testing a collision. Two-dimensional primitives can be tested directly; GJK and MPR use application methods that return a convex body's support point in a given direction.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cute_c2 | [Help](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3) | Two-dimensional collision tests, manifolds and distance queries for primitive convex shapes. |
| libccd | [Help](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3) | Collision detection for convex shapes uses application-supplied support mappings and GJK or MPR algorithms. |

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

- [`geo\collision\c2Inflate`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1213)
- [`geo\collision\c2Project`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1609)
- [`geo\collision\c2Transform`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1797)

<a id="purpose-intersection"></a>
## Intersections and collisions

An intersection test reports whether contact exists. A contact-manifold or penetration query additionally computes information for resolving the collision.

| Arguments | Meaning and use |
| --- | --- |
| `A`, `B`, `typeA`, `typeB`, `ax`, `bx`, `ax_ptr`, `bx_ptr` | cute_c2 2D shapes, their types and transforms into a common space. |
| `obj1`, `obj2`, `ccd` | libccd 3D objects and settings containing support-function callbacks. |
| `out`, `m`, `outA`, `outB` | Collision result, manifold or nearest points on the shapes. |
| `use_radius`, `iterations`, `cache` | Whether to include shape radii, iteration-count destination and reusable GJK cache. |

- [`geo\collision\c2CastRay`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L927)
- [`geo\collision\c2Collide`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1067)
- [`geo\collision\c2Collided`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1085)
- [`geo\collision\c2GJK`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1154)
- [`geo\collision\c2Intersect`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1227)
- [`geo\collision\ccdGJKIntersect`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L378)
- [`geo\collision\ccdGJKPenetration`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L392) — Computes penetration of obj2 into obj1.
- [`geo\collision\ccdGJKSeparate`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L409) — This function computes separation vector of two objects.
- [`geo\collision\ccdMPRIntersect`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L436)

<a id="example-capi_6bc0a889cada71cd"></a>
### Example: `geo\collision\ccdGJKIntersect`

Test two axis-aligned boxes with half-extent 1 and centers (0,0,0) and (3,0,0); they do not intersect.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libccd\capi_6bc0a889cada71cd(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/text_hash_extra_libccd.help.lmx#L69)


<a id="purpose-shapes"></a>
## Shapes and bounds

| Arguments | Meaning and use |
| --- | --- |
| `A`, `B` | Pair of 2D shapes: circle, capsule, AABB or polygon as named by the method. |
| `ax`, `bx`, `bx_ptr` | Shape transforms into a common coordinate space. |
| `m`, `out` | Destinations for the manifold or intersection result. |
| `verts`, `count`, `p` | Array of 2D vertices, vertex count and polygon being constructed. |

- [`geo\collision\c2AABBtoAABB`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L738)
- [`geo\collision\c2AABBtoAABBManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L751)
- [`geo\collision\c2AABBtoCapsule`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L765)
- [`geo\collision\c2AABBtoCapsuleManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L778)
- [`geo\collision\c2AABBtoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L792)
- [`geo\collision\c2AABBtoPolyManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L806)
- [`geo\collision\c2CapsuletoCapsule`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L871)
- [`geo\collision\c2CapsuletoCapsuleManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L884)
- [`geo\collision\c2CapsuletoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L898)
- [`geo\collision\c2CapsuletoPolyManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L912)
- [`geo\collision\c2CircletoAABB`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L943)
- [`geo\collision\c2CircletoAABBManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L956)
- [`geo\collision\c2CircletoCapsule`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L970)
- [`geo\collision\c2CircletoCapsuleManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L983)
- [`geo\collision\c2CircletoCircle`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L997)
- [`geo\collision\c2CircletoCircleManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1010)
- [`geo\collision\c2CircletoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1024)
- [`geo\collision\c2CircletoPolyManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1038)
- [`geo\collision\c2Hull`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1200)
- [`geo\collision\c2MakePoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1268)
- [`geo\collision\c2PolytoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1578)
- [`geo\collision\c2PolytoPolyManifold`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1593)
- [`geo\collision\c2RaytoAABB`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1622)
- [`geo\collision\c2RaytoCapsule`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1636)
- [`geo\collision\c2RaytoCircle`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1650)
- [`geo\collision\c2RaytoPoly`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1664)

<a id="example-capi_c7c06695b6a0cf60"></a>
### Example: `geo\collision\c2CircletoCircle`

Test overlap of two unit circles whose centers are one unit apart.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_bundles_extra_cute_c2\capi_c7c06695b6a0cf60(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `A` | A c2Circle value with p = (0, 0) and r = 1. |
| `B` | A c2Circle value with p = (1, 0) and r = 1. |

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx#L46) · [LMX test](../../docs/core_catalog/bindings/bundles_extra_cute_c2.help.lmx#L63)


<a id="purpose-measures"></a>
## Distances, areas and orientation

A distance query finds closest points; a raycast finds a ray–shape intersection. Direction, ray length and shape transforms are supplied explicitly.

| Arguments | Meaning and use |
| --- | --- |
| `P`, `a`, `b`, `c`, `d` | Point and segment endpoints/triangle vertices for distance computation. |
| `witness` | Destination for the closest point on the shape. |
| `q`, `angle`, `axis` | Quaternion, angle in radians and rotation axis for setting/querying orientation. |

- [`geo\collision\c2Dot`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1141)
- [`geo\collision\ccdQuatSetAngleAxis`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L610)
- [`geo\collision\ccdVec3Cross`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L662)
- [`geo\collision\ccdVec3Dot`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L689) — Dot product of two vectors.
- [`geo\collision\ccdVec3PointSegmentDist2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L739)
- [`geo\collision\ccdVec3PointTriDist2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L754)

<a id="purpose-support"></a>
## Contexts and calculation options

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `v`, `w`, `q` | Vectors, transforms or quaternions for auxiliary arithmetic. In `ccdVec3*`, a mutable first argument receives the result. |
| `dest`, `src`, `out` | Explicit copy destination/source and result location. |
| `x`, `y`, `z`, `radians` | Component coordinates and rotation angle in radians. |
| `s`, `k`, `val`, `lo`, `hi` | Scalar multiplier, fill value or clamping bounds. |

- [`geo\collision\c2Absv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L821)
- [`geo\collision\c2Add`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L833)
- [`geo\collision\c2BBVerts`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L846)
- [`geo\collision\c2CCW90`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L859)
- [`geo\collision\c2Clampv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1053)
- [`geo\collision\c2Det2`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1102)
- [`geo\collision\c2Dist`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1115)
- [`geo\collision\c2Div`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1128)
- [`geo\collision\c2Hmax`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1176)
- [`geo\collision\c2Hmin`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1188)
- [`geo\collision\c2Len`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1242)
- [`geo\collision\c2Lerp`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1254)
- [`geo\collision\c2Maxv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1280)
- [`geo\collision\c2Minv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1293)
- [`geo\collision\c2Mulmm`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1306)
- [`geo\collision\c2MulmmT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1319)
- [`geo\collision\c2Mulmv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1332)
- [`geo\collision\c2MulmvT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1345)
- [`geo\collision\c2Mulrr`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1358)
- [`geo\collision\c2MulrrT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1371)
- [`geo\collision\c2Mulrv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1384)
- [`geo\collision\c2MulrvT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1397)
- [`geo\collision\c2Mulvs`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1410)
- [`geo\collision\c2Mulvv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1423)
- [`geo\collision\c2Mulxh`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1436)
- [`geo\collision\c2MulxhT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1449)
- [`geo\collision\c2Mulxv`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1462)
- [`geo\collision\c2MulxvT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1475)
- [`geo\collision\c2Mulxx`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1488)
- [`geo\collision\c2MulxxT`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1501)
- [`geo\collision\c2Neg`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1514)
- [`geo\collision\c2Norm`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1526)
- [`geo\collision\c2Norms`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1538)
- [`geo\collision\c2Origin`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1552)
- [`geo\collision\c2Parallel`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1564)
- [`geo\collision\c2Rot`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1679)
- [`geo\collision\c2RotIdentity`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1691)
- [`geo\collision\c2RotX`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1702)
- [`geo\collision\c2RotY`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1714)
- [`geo\collision\c2SafeNorm`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1726)
- [`geo\collision\c2SinCos`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1738)
- [`geo\collision\c2Skew`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1752)
- [`geo\collision\c2Sub`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1764)
- [`geo\collision\c2TOI`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1777)
- [`geo\collision\c2V`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1810)
- [`geo\collision\c2xIdentity`](../../docs/core_catalog/bindings/bundles_extra_cute_c2.lm3#L1823)
- [`geo\collision\ccdEq`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L351)
- [`geo\collision\ccdFirstDirDefault`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L364)
- [`geo\collision\ccdIsZero`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L424)
- [`geo\collision\ccdMPRPenetration`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L450) — Computes penetration of obj2 into obj1.
- [`geo\collision\ccdQuatCopy`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L467)
- [`geo\collision\ccdQuatInvert`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L480)
- [`geo\collision\ccdQuatInvert2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L492)
- [`geo\collision\ccdQuatLen`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L505)
- [`geo\collision\ccdQuatLen2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L517)
- [`geo\collision\ccdQuatMul`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L529)
- [`geo\collision\ccdQuatMul2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L542)
- [`geo\collision\ccdQuatNormalize`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L556)
- [`geo\collision\ccdQuatRotVec`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L568) — Rotate vector v by quaternion q.
- [`geo\collision\ccdQuatScale`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L581)
- [`geo\collision\ccdQuatSet`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L594)
- [`geo\collision\ccdSign`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L624)
- [`geo\collision\ccdVec3Add`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L636) — Adds coordinates of vector w to vector v. v = v + w
- [`geo\collision\ccdVec3Copy`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L649)
- [`geo\collision\ccdVec3Dist2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L676)
- [`geo\collision\ccdVec3Eq`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L702)
- [`geo\collision\ccdVec3Len2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L715)
- [`geo\collision\ccdVec3Normalize`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L727) — Normalizes given vector to unit length.
- [`geo\collision\ccdVec3Scale`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L770)
- [`geo\collision\ccdVec3Set`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L783)
- [`geo\collision\ccdVec3Sub`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L798) — Substracts coordinates of vector w from vector v. v = v - w
- [`geo\collision\ccdVec3Sub2`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L811)
- [`geo\collision\ccdVec3X`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L825)
- [`geo\collision\ccdVec3Y`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L837)
- [`geo\collision\ccdVec3Z`](../../docs/core_catalog/bindings/text_hash_extra_libccd.lm3#L849)

[All operator groups](../operators.en.md)
