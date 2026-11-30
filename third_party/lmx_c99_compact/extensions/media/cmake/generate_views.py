#!/usr/bin/env python3
"""Build-tree-only, checked C99 compatibility views; upstream stays intact."""
import sys
import re
import difflib
import hashlib
import json
import shutil
from pathlib import Path

src, out = map(Path, sys.argv[1:])
out.mkdir(parents=True, exist_ok=True)
changes = []


def write_changed(path, text):
    if not path.exists() or path.read_text() != text:
        path.write_text(text)


def emit(name, original, text):
    (out / name).parent.mkdir(parents=True, exist_ok=True)
    write_changed(out / name, text)
    changes.append({
        "view": name, "source": str(original.relative_to(src)),
        "original_sha256": hashlib.sha256(original.read_bytes()).hexdigest(),
        "view_sha256": hashlib.sha256(text.encode()).hexdigest()
    })
    write_changed(out / (name + ".patch"), "".join(difflib.unified_diff(
        original.read_text().splitlines(True), text.splitlines(True),
        fromfile=str(original.relative_to(src)), tofile=name)))


def replace_once(text, before, after):
    assert text.count(before) == 1, (before, text.count(before))
    return text.replace(before, after)


p = src / "jo_gif/jo_gif.cpp"
t = "#include <stdbool.h>\n#include <stdio.h>\n" + p.read_text()
assert t.count("= {}") == 2
t = t.replace("= {}", "= {0}").replace("#include <memory.h>", "#include <string.h>")
t = replace_once(t, "#ifndef JO_GIF_HEADER_FILE_ONLY", "#ifdef LMX_JO_GIF_IMPLEMENTATION")
emit("jo_gif.h", p, t)

p = src / "jo_mpeg/jo_mpeg.cpp"
t = "#include <stdio.h>\n" + p.read_text()
t = replace_once(t, "#ifndef JO_MPEG_HEADER_FILE_ONLY", "#ifdef LMX_JO_MPEG_IMPLEMENTATION")
emit("jo_mpeg.h", p, t)

p = src / "jo_mp1/jo_mp1.cpp"
t = "#include <stdbool.h>\n#include <stdio.h>\n" + p.read_text()
assert t.count("short *&output, int &outputSize, int &hz, int &channels") == 2
t = t.replace("short *&output, int &outputSize, int &hz, int &channels",
              "short **output, int *outputSize, int *hz, int *channels")
t = t.replace("int &at, int num", "int *at_ptr, int num")
a = t.index("static unsigned jo_readBits(")
b = t.index("\n}", a) + 2
t = t[:a] + re.sub(r"\bat\b", "(*at_ptr)", t[a:b]) + t[b:]
a = t.index("\nbool jo_read_mp1(")
a = t.index("{", a)
b = t.index("\n}", a) + 2
part = t[a:b]
for word in ["outputSize", "output", "channels", "hz"]:
    part = re.sub(r"\b" + word + r"\b", "(*" + word + ")", part)
part = re.sub(r"jo_readBits\(data,\s*at,", "jo_readBits(data, &at,", part)
part = part.replace("int(sum * 0x8000)", "(int)(sum * 0x8000)")
t = t[:a] + part + t[b:]
t = replace_once(t, "#ifndef JO_MP1_HEADER_FILE_ONLY", "#ifdef LMX_JO_MP1_IMPLEMENTATION")
emit("jo_mp1.h", p, t)

p = src / "minih264/minih264e.h"
t = p.read_text()
a = t.index("#if !defined(MINIH264_ONLY_SIMD)")
b = t.index("#define H264E_CONFIGS_COUNT", a)
t = t[:a] + """/* LMX C99 view: select the upstream scalar implementation. */
#define H264E_ENABLE_SSE2 0
#define H264E_ENABLE_NEON 0
#define H264E_ENABLE_PLAIN_C 1

""" + t[b:]
t = replace_once(t, "return H264E_STATUS_SUCCESS;\n};",
                 "return H264E_STATUS_SUCCESS;\n}")
emit("minih264e.h", p, t)

p = src / "pl_mpeg/pl_mpeg.h"
emit("pl_mpeg.h", p, "#include <stddef.h>\n#include <stdio.h>\n" + p.read_text())

# TinyMidiLoader was retained as a declaration-only header. Its anonymous
# payload members are not C99. Keep a named, shared library/consumer view;
# never create global key/velocity/program macros to emulate those members.
p = src / "tinysoundfont/tml.h"
t = p.read_text()
a = t.index("\tunion\n\t{", t.index("typedef struct tml_message"))
b = t.index("\n\n\t// The pointer to the next message", a)
t = t[:a] + """\t/* LMX C99 view: named payload members; use the target's public header. */
\tunion
\t{
\t\tstruct
\t\t{
\t\t\tunion { char key, control, program, channel_pressure; } first;
\t\t\tunion { char velocity, key_pressure, control_value; } second;
\t\t} bytes;
\t\tunsigned short pitch_bend;
\t\tunsigned char raw[2]; /* Tempo bytes following channel; no struct punning. */
\t} data;""" + t[b:]
for field, member in {
    "key": "data.bytes.first.key", "control": "data.bytes.first.control",
    "program": "data.bytes.first.program", "channel_pressure": "data.bytes.first.channel_pressure",
    "velocity": "data.bytes.second.velocity", "key_pressure": "data.bytes.second.key_pressure",
    "control_value": "data.bytes.second.control_value", "pitch_bend": "data.pitch_bend",
}.items():
    t = re.sub(r"->" + field + r"\b", "->" + member, t)

# Real callback signatures and a field-wise stream adapter avoid calls through
# incompatible function types and aliasing unrelated public stream structs.
t = replace_once(t, "static int tml_stream_stdio_read(FILE* f, void* ptr, unsigned int size) { return (int)fread(ptr, 1, size, f); }",
    "static int tml_stream_stdio_read(void* data, void* ptr, unsigned int size) { return (int)fread(ptr, 1, size, (FILE*)data); }")
t = replace_once(t, "(int(*)(void*,void*,unsigned int))&tml_stream_stdio_read", "tml_stream_stdio_read")
t = replace_once(t, "static int tml_stream_memory_read(struct tml_stream_memory* m, void* ptr, unsigned int size) { if (size > m->total - m->pos) size = m->total - m->pos; TML_MEMCPY(ptr, m->buffer+m->pos, size); m->pos += size; return size; }",
    "static int tml_stream_memory_read(void* data, void* ptr, unsigned int size) { struct tml_stream_memory* m = (struct tml_stream_memory*)data; if (size > m->total - m->pos) size = m->total - m->pos; if (size) TML_MEMCPY(ptr, m->buffer+m->pos, size); m->pos += size; return (int)size; }")
t = replace_once(t, "(int(*)(void*,void*,unsigned int))&tml_stream_memory_read", "tml_stream_memory_read")
t = replace_once(t, "\tf.buffer = (const char*)buffer;", "\tif (!buffer || size < 14) return TML_NULL;\n\tf.buffer = (const char*)buffer;")
t = replace_once(t, "\treturn tml_load((struct tml_stream*)stream);", """\tstruct tml_stream input;
\tif (!stream || !stream->read) return TML_NULL;
\tinput.data = stream->data;
\tinput.read = stream->read;
\treturn tml_load(&input);""")

# Tempo storage previously accessed a tml_message through an unrelated struct.
for i, member in enumerate(("channel", "data.raw[0]", "data.raw[1]")):
    t = replace_once(t, "((struct tml_tempomsg*)evt)->Tempo[%d] = metadata[%d];" % (i, i),
        "evt->%s = metadata[%d];" % (member, i))
t = replace_once(t, "unsigned char* Tempo = ((struct tml_tempomsg*)Msg)->Tempo;",
    "unsigned char Tempo[3] = { Msg->channel, Msg->data.raw[0], Msg->data.raw[1] };")
t = replace_once(t, "\tunsigned char* Tempo;\n\tif (!msg || msg->type != TML_SET_TEMPO) return 0;\n\tTempo = ((struct tml_tempomsg*)msg)->Tempo;\n\treturn ((Tempo[0]<<16)|(Tempo[1]<<8)|Tempo[2]);",
    "\tif (!msg || msg->type != TML_SET_TEMPO) return 0;\n\treturn ((msg->channel<<16)|(msg->data.raw[0]<<8)|msg->data.raw[1]);")

# Reject invalid lengths before pointer arithmetic, preserve allocations on
# failed realloc, and check the two required MIDI header fields independently.
t = replace_once(t, "#ifdef TML_IMPLEMENTATION\n", "#ifdef TML_IMPLEMENTATION\n#include <limits.h>\n#include <stddef.h>\n#include \"tsf.h\"\n")
t = replace_once(t, "\t// Parse MIDI header", "\tif (!stream || !stream->read) return TML_NULL;\n\t// Parse MIDI header")
t = replace_once(t, "if (num_tracks <= 0 && division <= 0)", "if (num_tracks <= 0 || division <= 0)")
t = replace_once(t, "\ttracksEnd = &tracks[num_tracks];", "\tif (!tracks) return TML_NULL;\n\ttracksEnd = &tracks[num_tracks];")
t = replace_once(t, "\t\tp->buf += tml_readvariablelength(p);\n\t\tif (p->buf > p->buf_end) { TML_WARN(\"Unexpected end of file\"); p->buf = p->buf_end; return -1; }",
    "\t\tint length = tml_readvariablelength(p);\n\t\tif (length < 0 || (size_t)length > (size_t)(p->buf_end - p->buf)) { TML_WARN(\"Unexpected end of file\"); return -1; }\n\t\tp->buf += length;")
t = replace_once(t, "\t\tif (meta_type < 0) { TML_WARN(\"Unexpected end of file\"); return -1; }\n\t\tif (buflen > 0 && (p->buf += buflen) > p->buf_end) { TML_WARN(\"Unexpected end of file\"); p->buf = p->buf_end; return -1; }",
    "\t\tif (meta_type < 0 || buflen < 0 || (size_t)buflen > (size_t)(p->buf_end - p->buf)) { TML_WARN(\"Unexpected end of file\"); return -1; }\n\t\tp->buf += buflen;")
t = replace_once(t, "\t\tp->message_array_size += (!p->message_array_size ? 64 : (p->message_array_size > 4096 ? 1024 : p->message_array_size));\n\t\t*f = (tml_message*)TML_REALLOC(*f, p->message_array_size * sizeof(tml_message));\n\t\tif (!*f) { TML_ERROR(\"Out of memory\"); return -1; }", """\t\tint growth = (!p->message_array_size ? 64 : (p->message_array_size > 4096 ? 1024 : p->message_array_size));
\t\ttml_message* grown;
\t\tif (p->message_array_size > INT_MAX - growth ||
\t\t    (size_t)(p->message_array_size + growth) > (size_t)-1 / sizeof(tml_message)) return -1;
\t\tgrown = (tml_message*)TML_REALLOC(*f, (size_t)(p->message_array_size + growth) * sizeof(tml_message));
\t\tif (!grown) { TML_ERROR("Out of memory"); return -1; }
\t\t*f = grown;
\t\tp->message_array_size += growth;""")
t = replace_once(t, "\t\ttrack_length = track_header[7] | (track_header[6] << 8) | (track_header[5] << 16) | (track_header[4] << 24);",
    "\t\tif (track_header[4] & 0x80) { TML_WARN(\"Invalid MTrk length\"); break; }\n\t\ttrack_length = (int)((unsigned int)track_header[7] | ((unsigned int)track_header[6] << 8) | ((unsigned int)track_header[5] << 16) | ((unsigned int)track_header[4] << 24));")
t = replace_once(t, "\t\tif (stream->read(stream->data, trackbuf, track_length) != track_length)",
    "\t\tif (track_length == 0) continue;\n\t\tif (!trackbuf) break;\n\t\tif (stream->read(stream->data, trackbuf, track_length) != track_length)")
t = replace_once(t, "\t\tt->Idx = p.message_count;", "\t\tp.last_status = 0; /* Running status is local to one track. */\n\t\tt->Idx = p.message_count;")

# A small hostile file can imply decades of elapsed time. Validate in double
# before integer conversion, and validate every accumulated tick before adding.
t = replace_once(t, "\t\tint step_smallest, msec, tempo_msec = 0;", "\t\tunsigned int step_smallest;\n\t\tint msec, tempo_msec = 0;")
t = replace_once(t, "\t\tfor (step_smallest = 0; step_smallest != 0x7fffffff; ticks += step_smallest)\n\t\t{\n\t\t\tstep_smallest = 0x7fffffff;\n\t\t\tmsec = tempo_msec + (int)((ticks - tempo_ticks) * ticks2time);", """\t\tfor (;;)
\t\t{
\t\t\tdouble timestamp;
\t\t\tstep_smallest = UINT_MAX;
\t\t\tif (ticks < tempo_ticks) goto tml_time_failure;
\t\t\ttimestamp = (double)tempo_msec + (double)(ticks - tempo_ticks) * ticks2time;
\t\t\tif (!(timestamp >= 0.0 && timestamp <= (double)INT_MAX)) goto tml_time_failure;
\t\t\tmsec = (int)timestamp;""")
t = replace_once(t, "\t\t\t\tfor (Msg = &messages[t->Idx], MsgEnd = &messages[t->End]; Msg != MsgEnd && t->Ticks + Msg->time == ticks; Msg++, t->Idx++)\n\t\t\t\t{\n\t\t\t\t\tt->Ticks += Msg->time;", """\t\t\t\tfor (Msg = &messages[t->Idx], MsgEnd = &messages[t->End]; Msg != MsgEnd; Msg++, t->Idx++)
\t\t\t\t{
\t\t\t\t\tif (Msg->time > UINT_MAX - t->Ticks) goto tml_time_failure;
\t\t\t\t\tif (t->Ticks + Msg->time != ticks) break;
\t\t\t\t\tt->Ticks += Msg->time;""")
t = replace_once(t, "\t\t\t\tif (Msg != MsgEnd && t->Ticks + Msg->time > ticks)\n\t\t\t\t{\n\t\t\t\t\tint step = (int)(t->Ticks + Msg->time - ticks);\n\t\t\t\t\tif (step < step_smallest) step_smallest = step;\n\t\t\t\t}\n\t\t\t}\n\t\t}\n\t\tif (PrevMessage)", """\t\t\t\tif (Msg != MsgEnd)
\t\t\t\t{
\t\t\t\t\tunsigned int next_tick, step;
\t\t\t\t\tif (Msg->time > UINT_MAX - t->Ticks) goto tml_time_failure;
\t\t\t\t\tnext_tick = t->Ticks + Msg->time;
\t\t\t\t\tif (next_tick <= ticks) goto tml_time_failure;
\t\t\t\t\tstep = next_tick - ticks;
\t\t\t\t\tif (step < step_smallest) step_smallest = step;
\t\t\t\t}
\t\t\t}
\t\t\tif (step_smallest == UINT_MAX) break;
\t\t\tif (step_smallest > UINT_MAX - ticks) goto tml_time_failure;
\t\t\tticks += step_smallest;
\t\t}
\t\tif (PrevMessage)""")
t = replace_once(t, "\treturn messages;\n}\n\nTMLDEF tml_message* tml_load_tsf_stream", """\treturn messages;

tml_time_failure:
\tTML_FREE(tracks);
\tTML_FREE(messages);
\treturn TML_NULL;
}

TMLDEF tml_message* tml_load_tsf_stream""")
emit("tinysoundfont/tml.h", p, t)

# libwebp uses object addresses as function-pointer sentinel values.
# Real private functions of the same signature preserve sentinel semantics.
# This is a generated complete source view, for upstream relative includes.
_patched_webp = {"src/dsp/cpu.h", "sharpyuv/sharpyuv.c", "src/enc/vp8l_enc.c"}
def copy_original(source, destination):
    source, destination = Path(source), Path(destination)
    relative = source.relative_to(src / "libwebp").as_posix()
    if relative in _patched_webp and destination.exists():
        return str(destination)
    if not destination.exists() or source.read_bytes() != destination.read_bytes():
        shutil.copy2(source, destination)
    return str(destination)

shutil.copytree(src / "libwebp", out / "webp", dirs_exist_ok=True,
                copy_function=copy_original)
p = src / "libwebp/src/dsp/cpu.h"
t = p.read_text()
t = replace_once(t, "typedef int (*VP8CPUInfo)(CPUFeature feature);",
    """typedef int (*VP8CPUInfo)(CPUFeature feature);
/* LMX C99: private function pointer sentinel, never called. */
static inline int LmxWebpUninitializedCPUInfo(CPUFeature feature) {
  (void)feature;
  return 0;
}""")
assert t.count("(VP8CPUInfo)&func##_last_cpuinfo_used") == 2
t = t.replace("(VP8CPUInfo)&func##_last_cpuinfo_used", "LmxWebpUninitializedCPUInfo")
emit("webp/src/dsp/cpu.h", p, t)
p = src / "libwebp/sharpyuv/sharpyuv.c"
t = p.read_text()
t = t.replace("(VP8CPUInfo)&sharpyuv_last_cpuinfo_used", "LmxWebpUninitializedCPUInfo")
assert t.count("(VP8CPUInfo)&SharpYuvGetCPUInfo") == 2
t = t.replace("(VP8CPUInfo)&SharpYuvGetCPUInfo", "LmxWebpUninitializedCPUInfo")
emit("webp/sharpyuv/sharpyuv.c", p, t)
p = src / "libwebp/src/enc/vp8l_enc.c"
t = p.read_text()
assert t.count("&histo->category[kHistoPairs[*min_entropy_ix]") == 2
t = t.replace("&histo->category[kHistoPairs[*min_entropy_ix]",
              "(const HistogramBuckets*)&histo->category[kHistoPairs[*min_entropy_ix]")
emit("webp/src/enc/vp8l_enc.c", p, t)
write_changed(out / "views.json", json.dumps(changes, indent=2) + "\n")
