#ifndef NC_AUDIO_PLAN_TYPES_H
#define NC_AUDIO_PLAN_TYPES_H

/* Memory layouts for the edit actor. Every piece in a track occupies
 * one slot. Only a non-constant fade adds a shared envelope. */
typedef struct NcAuRamp {
    struct NcAuRamp *previous;
    int refs, origin, duration, rising;
} NcAuRamp;

typedef struct {
    void *samples;
    NcAuRamp *ramp;
    double gain;
    int start, first, count;
} NcAuPiece;

typedef struct {
    NcAuPiece *parts;
    int frames, channels, rate, used, room, revision, refs;
} NcAuTrack;

typedef struct {
    NcAuTrack *tracks[2];
    int cursor[2], anchor[2];
    int beforeCursor[2], beforeAnchor[2], afterCursor[2], afterAnchor[2];
} NcAuVersion;
#endif
