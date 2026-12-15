# D1 part 1 boundaries

The shape and F-cell writers and their plan facts are prepared but not called by the ordinary lowerer. The call-target rewiring, frame publication and restoration, demand and escaping-place changes remain outside this slice. The round-trip fixture exercises the writers directly; it is not a full D1 lowering.

`Typing.known_relation` is a separate tri-state query. For owner-form facts it requires a proven Binding kind; different known kinds do not merge, and signatures remain unknown until Binding supplies their alias identity. A named result without a proven identity also remains unknown.

`Types.find` is a read-only search mirroring the present interner key; this slice leaves the existing interner search intact. When D1 connects, the interner must use that same finder so there is one search path. The execution-local `FrameTypes` canonical-arena guard is outside this neutral slice; the invariant about local descriptors must be established before relying on shared/local classification in connected lowering.
