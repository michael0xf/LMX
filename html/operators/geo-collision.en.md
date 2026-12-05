# Intersections and collisions

Intersections and collisions — the cute_c2 and libccd libraries.

[All operator groups](../operators.en.md)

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

- `geo\collision\c2Inflate`
- `geo\collision\c2Project`
- `geo\collision\c2Transform`

<a id="purpose-intersection"></a>
## Intersections and collisions

An intersection test reports whether contact exists. A contact-manifold or penetration query additionally computes information for resolving the collision.

- `geo\collision\c2CastRay`
- `geo\collision\c2Collide`
- `geo\collision\c2Collided`
- `geo\collision\c2GJK`
- `geo\collision\c2Intersect`
- `geo\collision\ccdGJKIntersect`
- `geo\collision\ccdGJKPenetration` — Computes penetration of obj2 into obj1.
- `geo\collision\ccdGJKSeparate` — This function computes separation vector of two objects.
- `geo\collision\ccdMPRIntersect`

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

- `geo\collision\c2AABBtoAABB`
- `geo\collision\c2AABBtoAABBManifold`
- `geo\collision\c2AABBtoCapsule`
- `geo\collision\c2AABBtoCapsuleManifold`
- `geo\collision\c2AABBtoPoly`
- `geo\collision\c2AABBtoPolyManifold`
- `geo\collision\c2CapsuletoCapsule`
- `geo\collision\c2CapsuletoCapsuleManifold`
- `geo\collision\c2CapsuletoPoly`
- `geo\collision\c2CapsuletoPolyManifold`
- `geo\collision\c2CircletoAABB`
- `geo\collision\c2CircletoAABBManifold`
- `geo\collision\c2CircletoCapsule`
- `geo\collision\c2CircletoCapsuleManifold`
- `geo\collision\c2CircletoCircle`
- `geo\collision\c2CircletoCircleManifold`
- `geo\collision\c2CircletoPoly`
- `geo\collision\c2CircletoPolyManifold`
- `geo\collision\c2Hull`
- `geo\collision\c2MakePoly`
- `geo\collision\c2PolytoPoly`
- `geo\collision\c2PolytoPolyManifold`
- `geo\collision\c2RaytoAABB`
- `geo\collision\c2RaytoCapsule`
- `geo\collision\c2RaytoCircle`
- `geo\collision\c2RaytoPoly`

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

- `geo\collision\c2Dot`
- `geo\collision\ccdQuatSetAngleAxis`
- `geo\collision\ccdVec3Cross`
- `geo\collision\ccdVec3Dot` — Dot product of two vectors.
- `geo\collision\ccdVec3PointSegmentDist2`
- `geo\collision\ccdVec3PointTriDist2`

<a id="purpose-support"></a>
## Contexts and calculation options

- `geo\collision\c2Absv`
- `geo\collision\c2Add`
- `geo\collision\c2BBVerts`
- `geo\collision\c2CCW90`
- `geo\collision\c2Clampv`
- `geo\collision\c2Det2`
- `geo\collision\c2Dist`
- `geo\collision\c2Div`
- `geo\collision\c2Hmax`
- `geo\collision\c2Hmin`
- `geo\collision\c2Len`
- `geo\collision\c2Lerp`
- `geo\collision\c2Maxv`
- `geo\collision\c2Minv`
- `geo\collision\c2Mulmm`
- `geo\collision\c2MulmmT`
- `geo\collision\c2Mulmv`
- `geo\collision\c2MulmvT`
- `geo\collision\c2Mulrr`
- `geo\collision\c2MulrrT`
- `geo\collision\c2Mulrv`
- `geo\collision\c2MulrvT`
- `geo\collision\c2Mulvs`
- `geo\collision\c2Mulvv`
- `geo\collision\c2Mulxh`
- `geo\collision\c2MulxhT`
- `geo\collision\c2Mulxv`
- `geo\collision\c2MulxvT`
- `geo\collision\c2Mulxx`
- `geo\collision\c2MulxxT`
- `geo\collision\c2Neg`
- `geo\collision\c2Norm`
- `geo\collision\c2Norms`
- `geo\collision\c2Origin`
- `geo\collision\c2Parallel`
- `geo\collision\c2Rot`
- `geo\collision\c2RotIdentity`
- `geo\collision\c2RotX`
- `geo\collision\c2RotY`
- `geo\collision\c2SafeNorm`
- `geo\collision\c2SinCos`
- `geo\collision\c2Skew`
- `geo\collision\c2Sub`
- `geo\collision\c2TOI`
- `geo\collision\c2V`
- `geo\collision\c2xIdentity`
- `geo\collision\ccdEq`
- `geo\collision\ccdFirstDirDefault`
- `geo\collision\ccdIsZero`
- `geo\collision\ccdMPRPenetration` — Computes penetration of obj2 into obj1.
- `geo\collision\ccdQuatCopy`
- `geo\collision\ccdQuatInvert`
- `geo\collision\ccdQuatInvert2`
- `geo\collision\ccdQuatLen`
- `geo\collision\ccdQuatLen2`
- `geo\collision\ccdQuatMul`
- `geo\collision\ccdQuatMul2`
- `geo\collision\ccdQuatNormalize`
- `geo\collision\ccdQuatRotVec` — Rotate vector v by quaternion q.
- `geo\collision\ccdQuatScale`
- `geo\collision\ccdQuatSet`
- `geo\collision\ccdSign`
- `geo\collision\ccdVec3Add` — Adds coordinates of vector w to vector v. v = v + w
- `geo\collision\ccdVec3Copy`
- `geo\collision\ccdVec3Dist2`
- `geo\collision\ccdVec3Eq`
- `geo\collision\ccdVec3Len2`
- `geo\collision\ccdVec3Normalize` — Normalizes given vector to unit length.
- `geo\collision\ccdVec3Scale`
- `geo\collision\ccdVec3Set`
- `geo\collision\ccdVec3Sub` — Substracts coordinates of vector w from vector v. v = v - w
- `geo\collision\ccdVec3Sub2`
- `geo\collision\ccdVec3X`
- `geo\collision\ccdVec3Y`
- `geo\collision\ccdVec3Z`

[All operator groups](../operators.en.md)
