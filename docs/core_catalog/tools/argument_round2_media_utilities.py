#!/usr/bin/env python3
"""Recover remaining media/utility argument meanings from pinned API contracts.

The bilingual operation roles are authored explanations, labelled as inferences.
Only still-empty slots are proposed; existing meanings and C contracts are inputs.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re

from argument_help import enrich_argument_meanings
from argument_inferred_semantics import (Evidence, collect_inferred_meanings, read_json,
                                        compile_rules, rule_meaning, pcre_substitutions)
from argument_documentation import _declarations, _source_data, _same_signature, _substitute


COMPONENTS = {
    'bundles_extra:gb', 'media:h264bsd', 'base:klib', 'knowledge_extra:pcre2',
    'media:dr_wav', 'base:libsodium', 'base:sljit', 'base:stc', 'bundles_extra:cute_c2',
    'text_hash_extra:xxhash_modern', 'systems:libvterm', 'geospatial:shapelib',
    'systems:monocypher', 'media:libwebp', 'bundles_extra:ea_libc', 'text_hash_extra:isocline',
    'xlsxio:expat', 'documents:cgltf', 'media:dr_mp3', 'geospatial:h3', 'bundles_extra:cute_net',
    'media:pl_mpeg', 'media:dr_flac', 'documents:tomlc99', 'base:mbedtls',
    'bundles_extra:cute_sound', 'media:TinySoundFont', 'systems:cjson', 'media:minimp3',
    'pdf_extra:pdfio', 'knowledge_extra:libxls', 'bundles_extra:cute_sync',
    'geospatial:minmea', 'geospatial:rtree', 'bundles_extra:cute_spritebatch',
    'text_paths:utf8', 'bundles_extra:cute_png', 'documents:ezxml', 'systems:microtar',
    'core_helpers:ryu', 'core_helpers:tlsf', 'documents:gumbo', 'bundles_extra:cute_tiled',
    'text_hash_extra:inih', 'systems:tinydir', 'media:jo_gif', 'documents:yxml',
    'text_hash_extra:libtess2', 'documents:md4c', 'systems:tinycthread',
    'extras:tiny_regex_c', 'bundles_extra:cute_aseprite', 'text_hash_extra:libunibreak',
    'extras:whereami', 'media:jo_mpeg', 'text_hash_extra:libdivsufsort',
    'documents:fast_obj', 'systems:jsmn', 'media:jo_mp1', 'knowledge_extra:matio',
}
DRWAV = 'third_party/lmx_c99_compact/vendor/dr_libs/dr_wav.h'


def build_rules():
    rules = []

    def add(key, component, symbol, names, en, ru, *, evidence=(), **constraints):
        rules.append({'id': 'round2-media-' + key, 'component': re.escape(component),
                      'symbol': symbol, 'name': names, 'en': en, 'ru': ru,
                      'kind': 'inferred_operation_role',
                      **({'evidence': [{'path': path, 'marker': marker} for path, marker in evidence]}
                         if evidence else {}), **constraints})

    def wav(key, symbol, names, en, ru, marker=None, **constraints):
        add('wav-' + key, 'media:dr_wav', symbol, names, en, ru,
            evidence=[(DRWAV, marker)] if marker else (), **constraints)

    sample_formats = {
        'u8': ('unsigned 8-bit PCM samples', 'беззнаковых 8-битных PCM-отсчётов'),
        's16': ('signed 16-bit PCM samples', 'знаковых 16-битных PCM-отсчётов'),
        's24': ('packed signed 24-bit PCM samples', 'упакованных знаковых 24-битных PCM-отсчётов'),
        's32': ('signed 32-bit PCM samples', 'знаковых 32-битных PCM-отсчётов'),
        'f32': ('32-bit floating-point samples', '32-битных отсчётов с плавающей точкой'),
        'f64': ('64-bit floating-point samples', '64-битных отсчётов с плавающей точкой'),
        'alaw': ('A-law encoded samples', 'отсчётов, закодированных по A-закону'),
        'mulaw': ('mu-law encoded samples', 'отсчётов, закодированных по мю-закону'),
    }
    for suffix, (en, ru) in sample_formats.items():
        wav('convert-in-' + suffix, 'drwav_' + suffix + '_to_.*', 'pIn',
            'Input array of ' + en + ' to convert.', 'Входной массив ' + ru + ' для преобразования.')
        wav('convert-out-' + suffix, 'drwav_.*_to_' + suffix, 'pOut',
            'Destination array receiving the converted ' + en + '.',
            'Целевой массив для записи преобразованных ' + ru + '.')
    wav('convert-count', 'drwav_(?:u8|s16|s24|s32|f32|f64|alaw|mulaw)_to_.*', 'sampleCount',
        'Number of individual samples to convert; this count is not a multichannel frame count.',
        'Число преобразуемых отдельных отсчётов; это не число многоканальных кадров.')
    for bits in (16, 32, 64):
        wav('bytes-' + str(bits), 'drwav_bytes_to_[usf]' + str(bits), 'data',
            f'Source sequence of {bits // 8} bytes from the WAV stream representing the value to decode.',
            f'Исходная последовательность из {bits // 8} байт WAV-потока, представляющая декодируемое значение.',
            '/* Converts bytes from a wav stream to a sized type of native endian. */')
    wav('fourcc', 'drwav_fourcc_equal', 'a|b',
        'One of the two four-byte RIFF chunk identifiers being compared.',
        'Один из двух сравниваемых четырёхбайтных идентификаторов блока RIFF.',
        '/* Compares a four-character-code for the purpose of checking the type of a RIFF chunk. */')
    wav('guid', 'drwav_guid_equal', 'a|b',
        'One of the two 16-byte Wave64 chunk identifiers being compared.',
        'Один из двух сравниваемых 16-байтных идентификаторов блока Wave64.',
        '/* Compares a GUID for the purpose of checking the type of a Wave64 chunk. */')
    wav('format-chunk', 'drwav_fmt_get_format', 'pFMT',
        'Parsed WAV format chunk, including the format tag and extensible subformat used to identify the audio encoding.',
        'Разобранный блок формата WAV: тег формата и расширенный подформат, по которым определяется кодирование звука.',
        'DRWAV_API drwav_uint16 drwav_fmt_get_format(const drwav_fmt* pFMT);')
    wav('free', 'drwav_free', 'p',
        'Memory block allocated by dr_wav, such as a decoded audio buffer or detached metadata, to release.',
        'Освобождаемый блок памяти, выделенный dr_wav: например буфер декодированного звука или отделённые метаданные.',
        '/* Frees data that was allocated internally by dr_wav. */')
    wav('cursor', 'drwav_get_cursor_in_pcm_frames', 'pCursor',
        'Receives the current read position measured in PCM frames from the start of the audio.',
        'Принимает текущую позицию чтения в PCM-кадрах от начала звука.')
    wav('length', 'drwav_get_length_in_pcm_frames', 'pLength',
        'Receives the total length of the audio measured in PCM frames.',
        'Принимает полную длину звука, измеренную в PCM-кадрах.')
    wav('seek-frame', 'drwav_seek_to_pcm_frame', 'targetFrameIndex',
        'Index of the PCM frame to seek to, counted from the beginning of the audio stream.',
        'Индекс PCM-кадра, к которому нужно перейти, считая от начала аудиопотока.')
    for name, en, ru in [
        ('onRead', 'Callback that reads bytes from the input stream and returns the number actually read.',
         'Обработчик чтения байтов из входного потока; возвращает число фактически прочитанных байтов.'),
        ('onSeek', 'Callback that moves the position in the underlying stream relative to the requested origin.',
         'Обработчик перемещения позиции в исходном потоке относительно указанной точки отсчёта.'),
        ('onTell', 'Callback that reports the current byte position in the underlying stream.',
         'Обработчик, сообщающий текущую позицию в исходном потоке в байтах.'),
        ('onWrite', 'Callback that writes supplied bytes to the output stream and returns the number actually written.',
         'Обработчик записи переданных байтов в выходной поток; возвращает число фактически записанных байтов.'),
        ('onChunk', 'Callback invoked for additional chunks encountered while opening the audio container.',
         'Обработчик дополнительных блоков, обнаруженных при открытии аудиоконтейнера.'),
        ('pReadSeekTellUserData', 'Application context passed to the read, seek and tell callbacks.',
         'Контекст приложения, передаваемый обработчикам чтения, перемещения и получения позиции.'),
        ('pChunkUserData', 'Application context passed to the chunk-enumeration callback.',
         'Контекст приложения, передаваемый обработчику перечисления блоков.'),
    ]:
        wav('callback-' + name, 'drwav_(?:init.*|open_and_read_.*)', name, en, ru)
    wav('flags', 'drwav_init.*', 'flags',
        'Loading-option bit mask: sequential reading avoids backwards seeks; metadata collection is selected by DRWAV_WITH_METADATA.',
        'Битовая маска параметров загрузки: последовательное чтение исключает перемещения назад; DRWAV_WITH_METADATA выбирает сбор метаданных.',
        '/* Flags to pass into drwav_init_ex(), etc. */')
    wav('wide-filename', 'drwav_(?:init_file.*|open_file_.*)_w', 'filename',
        'Filesystem path of the audio file, supplied as a wide-character string.',
        'Путь к звуковому файлу в виде строки из широких символов.')
    wav('format', 'drwav_(?:init.*write.*|target_write_size_bytes)', 'pFormat',
        'Output audio description: container, encoding, channel count, sample rate and bits per sample.',
        'Описание выходного звука: контейнер, кодирование, число каналов, частота дискретизации и разрядность отсчёта.')
    wav('sequential-samples', 'drwav_init.*write_sequential.*', 'totalSampleCount',
        'Total number of individual samples to write, including samples from every channel; used to size the sequential file header.',
        'Полное число записываемых отдельных отсчётов всех каналов; используется для расчёта заголовка при последовательной записи.')
    wav('sequential-frames', 'drwav_init.*write_sequential.*', 'totalPCMFrameCount',
        'Total number of PCM frames to write; each frame contains one sample for every channel.',
        'Полное число записываемых PCM-кадров; каждый кадр содержит по одному отсчёту каждого канала.')
    wav('target-frames', 'drwav_target_write_size_bytes', 'totalFrameCount',
        'Number of PCM frames whose encoded data and container overhead are included in the size estimate.',
        'Число PCM-кадров, для которых оценивается размер звуковых данных вместе с блоками контейнера.')
    wav('memory-input', 'drwav_(?:init_memory(?:_ex|_with_metadata)?|open_memory_and_read_.*)', 'data',
        'Memory buffer containing the encoded WAV/audio-container file to open and decode.',
        'Буфер памяти с закодированным файлом WAV или поддерживаемым аудиоконтейнером для открытия и декодирования.')
    wav('memory-output', 'drwav_init_memory_write.*', 'ppData',
        'Receives the allocated output-file buffer; use the completed buffer after drwav_uninit and release it with drwav_free.',
        'Принимает адрес выделенного буфера выходного файла; готовый буфер используется после drwav_uninit и освобождается через drwav_free.',
        'The buffer will remain allocated even after drwav_uninit() is called. The buffer should not be considered valid')
    wav('memory-output-size', 'drwav_init_memory_write.*', 'pDataSize',
        'Receives the current size, in bytes, of the encoded output-file buffer.',
        'Принимает текущий размер буфера закодированного выходного файла в байтах.')
    wav('metadata', 'drwav_(?:init_write_with_metadata|target_write_size_bytes)', 'pMetadata',
        'Array of additional container metadata to write or include in the target-size estimate.',
        'Массив дополнительных метаданных контейнера для записи или учёта при оценке размера.')
    wav('metadata-count', 'drwav_(?:init_write_with_metadata|target_write_size_bytes)', 'metadataCount',
        'Number of metadata records in the pMetadata array.',
        'Число записей метаданных в массиве pMetadata.')
    for name, en, ru in [
        ('channelsOut', 'Receives the number of channels in the decoded audio.', 'Принимает число каналов декодированного звука.'),
        ('sampleRateOut', 'Receives the audio sample rate in hertz.', 'Принимает частоту дискретизации звука в герцах.'),
        ('totalFrameCountOut', 'Receives the number of PCM frames in the returned decoded-audio buffer.',
         'Принимает число PCM-кадров в возвращённом буфере декодированного звука.'),
    ]:
        wav('decode-' + name, 'drwav_open_.*read_pcm_frames.*', name, en, ru)
    wav('read-frames', 'drwav_read_pcm_frames.*', 'framesToRead',
        'Maximum number of PCM frames to read; a frame contains one sample per audio channel.',
        'Максимальное число читаемых PCM-кадров; кадр содержит по одному отсчёту каждого аудиоканала.')
    wav('read-output', 'drwav_read_pcm_frames.*', 'pBufferOut',
        'Buffer receiving the read PCM frames in the sample format and byte order selected by this read operation.',
        'Буфер для записи прочитанных PCM-кадров в формате отсчётов и порядке байтов, выбранных этой операцией чтения.')
    wav('read-bytes', 'drwav_read_raw', 'bytesToRead',
        'Maximum number of bytes of raw, internally encoded audio data to read.',
        'Максимальное число читаемых байтов звуковых данных в их внутреннем кодировании.')
    wav('raw-output', 'drwav_read_raw', 'pBufferOut',
        'Buffer receiving raw audio bytes; a null buffer advances the stream without copying the bytes.',
        'Буфер для прочитанных байтов звуковых данных; нулевой адрес перемещает позицию без копирования байтов.',
        'pBufferOut can be NULL in which case a seek will be performed.\n\nReturns the number of bytes actually read.')
    wav('write-frames', 'drwav_write_pcm_frames.*', 'framesToWrite',
        'Number of PCM frames supplied for writing; each frame includes a sample for every channel.',
        'Число PCM-кадров, переданных для записи; каждый кадр включает отсчёт каждого канала.')
    wav('write-data', 'drwav_write_pcm_frames.*', 'pData',
        'Input PCM frames to write, in the configured sample representation and the byte order of this write variant.',
        'Входные PCM-кадры для записи в настроенном представлении отсчётов и порядке байтов выбранного варианта записи.')
    wav('write-byte-count', 'drwav_write_raw', 'bytesToWrite',
        'Number of raw audio-data bytes supplied for writing.', 'Число байтов звуковых данных, переданных для записи без преобразования.')
    wav('write-raw-data', 'drwav_write_raw', 'pData',
        'Raw audio-data bytes to append to the output audio-data chunk.',
        'Байты звуковых данных, добавляемые в выходной блок звука без преобразования.')
    for name, en, ru in [('pMajor', 'major', 'основной'), ('pMinor', 'minor', 'дополнительный'), ('pRevision', 'revision', 'исправляющий')]:
        wav('version-' + name, 'drwav_version', name,
            f'Receives the {en} component of the dr_wav library version.',
            f'Принимает {ru} номер в версии библиотеки dr_wav.')
    additional_audio_rules(add)
    minimp3_soundfont_rules(add)
    crypto_rules(add)
    video_audio_rules(add)
    sljit_stc_rules(add)
    gb_rules(add)
    klib_rules(add)
    text_runtime_rules(add)
    geometry_terminal_rules(add)
    document_rules(add)
    small_bundle_rules(add)
    small_utility_rules(add)
    return rules


def additional_audio_rules(add):
    """dr_mp3/dr_flac expose byte I/O, PCM output and distinct metadata objects."""
    for component, prefix in [('media:dr_mp3', 'drmp3'), ('media:dr_flac', 'drflac')]:
        common = [
            ('allocator', '.*', 'pAllocationCallbacks',
             'Allocation, reallocation and release callbacks together with their application context.',
             'Обработчики выделения, изменения размера и освобождения памяти вместе с их контекстом приложения.'),
            ('onRead', '.*', 'onRead', 'Callback that reads encoded stream bytes and returns the number actually read.',
             'Обработчик чтения байтов закодированного потока; возвращает число фактически прочитанных байтов.'),
            ('onSeek', '.*', 'onSeek', 'Callback that changes the byte position in the underlying stream.',
             'Обработчик изменения позиции в исходном потоке, измеренной в байтах.'),
            ('onTell', '.*', 'onTell', 'Callback that reports the current byte position in the underlying stream.',
             'Обработчик, сообщающий текущую позицию в исходном потоке в байтах.'),
            ('onMeta', '.*', 'onMeta', 'Callback receiving the metadata records found while opening the stream.',
             'Обработчик записей метаданных, обнаруженных при открытии потока.'),
            ('metadata-context', '.*', 'pUserDataMeta', 'Application context supplied to the metadata callback.',
             'Контекст приложения, передаваемый обработчику метаданных.'),
            ('memory-input', '.*(?:memory|memory_with_metadata).*', 'pData|data',
             'Memory buffer containing the complete encoded audio stream to decode.',
             'Буфер памяти с закодированным аудиопотоком для декодирования.'),
            ('memory-size', '.*(?:memory|memory_with_metadata).*', 'dataSize',
             'Number of encoded audio bytes available in the input memory buffer.',
             'Число байтов закодированного звука, доступных во входном буфере памяти.'),
            ('free', prefix + '_free', 'p', 'Memory allocated by this decoder library to release.',
             'Освобождаемый блок памяти, выделенный этой библиотекой декодирования.'),
        ]
        for key, symbol, names, en, ru in common:
            add(prefix + '-' + key, component, symbol, names, en, ru)
        for name, en, ru in [('pMajor', 'major', 'основной'), ('pMinor', 'minor', 'дополнительный'), ('pRevision', 'revision', 'исправляющий')]:
            add(prefix + '-' + name, component, prefix + '_version', name,
                f'Receives the {en} component of the library version.',
                f'Принимает {ru} номер в версии библиотеки.')
        add(prefix + '-wide-path', component, '.*_w', 'pFilePath|pFileName',
            'Filesystem path of the encoded audio file as a wide-character string.',
            'Путь к закодированному звуковому файлу в виде строки из широких символов.')
        add(prefix + '-narrow-path', component, '(?!.*_w$).*', 'pFilePath|filePath',
            'Filesystem path of the encoded audio file to open.', 'Путь к открываемому файлу с закодированным звуком.')
    def mp(key, symbol, names, en, ru):
        add('mp3-' + key, 'media:dr_mp3', symbol, names, en, ru)
    for key, symbol, names, en, ru in [
        ('alloc-bytes', 'drmp3_malloc', 'sz', 'Number of heap bytes to allocate.', 'Число выделяемых байтов памяти.'),
        ('read-frames', 'drmp3_read_pcm_frames_.*', 'framesToRead',
         'Maximum number of decoded PCM frames to read; each contains one sample per channel.',
         'Максимальное число читаемых декодированных PCM-кадров, содержащих по одному отсчёту каждого канала.'),
        ('seek-frame', 'drmp3_seek_to_pcm_frame', 'frameIndex',
         'PCM-frame index to seek to from the start of decoded audio, distinct from an encoded MP3-frame number.',
         'Индекс PCM-кадра от начала декодированного звука для перехода; это не номер сжатого MP3-кадра.'),
        ('config-out', 'drmp3_open_.*', 'pConfig',
         'Receives the decoded stream channel count and sample rate.',
         'Принимает число каналов и частоту дискретизации декодированного потока.'),
        ('frames-out', 'drmp3_open_.*', 'pTotalFrameCount',
         'Receives the number of PCM frames in the returned decoded sample array.',
         'Принимает число PCM-кадров в возвращённом массиве декодированных отсчётов.'),
        ('mp3-count', 'drmp3_get_mp3_and_pcm_frame_count', 'pMP3FrameCount',
         'Receives the count of compressed MP3 frames in the stream.', 'Принимает число сжатых MP3-кадров в потоке.'),
        ('pcm-count', 'drmp3_get_mp3_and_pcm_frame_count', 'pPCMFrameCount',
         'Receives the count of decoded multichannel PCM frames in the stream.',
         'Принимает число декодированных многоканальных PCM-кадров в потоке.'),
        ('seek-count-input', 'drmp3_bind_seek_table', 'seekPointCount',
         'Number of entries in the seek-point table bound to the decoder.',
         'Число записей таблицы точек перехода, подключаемой к декодеру.'),
        ('seek-count-inout', 'drmp3_calculate_seek_points', 'pSeekPointCount',
         'On input, requested number of seek points; on output, actual number generated, which may be smaller.',
         'На входе — требуемое число точек перехода; на выходе — фактически созданное число, которое может быть меньше.'),
        ('seek-table-input', 'drmp3_bind_seek_table', 'pSeekPoints',
         'Seek-point entries mapping stream byte offsets to PCM positions; the decoder references this array while it is bound.',
         'Точки перехода, связывающие байтовые смещения потока с PCM-позициями; декодер ссылается на массив, пока тот подключён.'),
        ('seek-table-output', 'drmp3_calculate_seek_points', 'pSeekPoints',
         'Destination array for calculated seek points; its capacity covers the requested input count.',
         'Целевой массив вычисленных точек перехода с вместимостью для запрошенного на входе числа записей.'),
        ('low-decoder', 'drmp3dec_(?:init|decode_frame)', 'dec',
         'Low-level MP3 decoder state, including synthesis history and the compressed-data reservoir.',
         'Состояние низкоуровневого MP3-декодера, включающее историю синтеза и резервуар сжатых данных.'),
        ('encoded-frame', 'drmp3dec_decode_frame', 'mp3',
         'Input bytes containing the MP3 frame to locate and decode.', 'Входные байты, содержащие MP3-кадр для поиска и декодирования.'),
        ('encoded-frame-size', 'drmp3dec_decode_frame', 'mp3_bytes',
         'Number of input MP3 bytes available to the low-level decoder.', 'Число входных MP3-байтов, доступных низкоуровневому декодеру.'),
        ('low-output', 'drmp3dec_decode_frame', 'pcm',
         'Destination buffer for the frame\'s decoded interleaved PCM samples.',
         'Целевой буфер декодированных PCM-отсчётов кадра с чередованием каналов.'),
        ('low-info', 'drmp3dec_decode_frame', 'info',
         'Receives frame byte consumption, channel count, sample rate, MPEG layer and bitrate.',
         'Принимает число занятых кадром байтов, число каналов, частоту дискретизации, слой MPEG и битрейт.'),
        ('convert-in', 'drmp3dec_f32_to_s16', 'in',
         'Input array of floating-point audio samples.', 'Входной массив звуковых отсчётов с плавающей точкой.'),
        ('convert-out', 'drmp3dec_f32_to_s16', 'out',
         'Destination array for signed 16-bit PCM samples.', 'Целевой массив знаковых 16-битных PCM-отсчётов.'),
        ('convert-count', 'drmp3dec_f32_to_s16', 'num_samples',
         'Number of individual samples to convert.', 'Число преобразуемых отдельных отсчётов.'),
    ]:
        mp(key, symbol, names, en, ru)
    for suffix, en, ru in [('f32', '32-bit floating-point', '32-битных отсчётов с плавающей точкой'),
                           ('s16', 'signed 16-bit integer', 'знаковых 16-битных отсчётов')]:
        mp('read-output-' + suffix, 'drmp3_read_pcm_frames_' + suffix, 'pBufferOut',
           f'Destination array of interleaved {en} PCM samples.',
           f'Целевой массив PCM из {ru} с чередованием каналов.')
    def flac(key, symbol, names, en, ru):
        add('flac-' + key, 'media:dr_flac', symbol, names, en, ru)
    for key, symbol, names, en, ru in [
        ('channels', 'drflac_open_.*read_pcm_frames_.*', 'channels',
         'Receives the channel count of the decoded FLAC audio.', 'Принимает число каналов декодированного FLAC-звука.'),
        ('rate', 'drflac_open_.*read_pcm_frames_.*', 'sampleRate',
         'Receives the decoded audio sample rate, in hertz.', 'Принимает частоту дискретизации декодированного звука в герцах.'),
        ('frames', 'drflac_open_.*read_pcm_frames_.*', 'totalPCMFrameCount',
         'Receives the number of PCM frames in the decoded output.', 'Принимает число PCM-кадров в декодированном результате.'),
        ('container', 'drflac_open_with_metadata_relaxed', 'container',
         'Container format expected for headerless/recoverable FLAC input, such as native FLAC or Ogg encapsulation.',
         'Ожидаемый контейнер FLAC-потока при открытии без полного заголовка: собственный FLAC или упаковка Ogg.'),
        ('cue-iterator', 'drflac_(?:init_cuesheet_track_iterator|next_cuesheet_track)', 'pIter',
         'CUESHEET iterator retaining the current track position and tracks still available.',
         'Итератор CUESHEET, сохраняющий текущую позицию в дорожках и оставшееся число дорожек.'),
        ('cue-track', 'drflac_next_cuesheet_track', 'pCuesheetTrack',
         'Receives the next parsed CUESHEET track record, including its offset and index entries.',
         'Принимает следующую разобранную запись дорожки CUESHEET, включая смещение и индексные записи.'),
        ('cue-count', 'drflac_init_cuesheet_track_iterator', 'trackCount',
         'Number of CUESHEET track records available in the metadata block.',
         'Число записей дорожек CUESHEET, доступных в блоке метаданных.'),
        ('cue-data', 'drflac_init_cuesheet_track_iterator', 'pTrackData',
         'Encoded CUESHEET track data from the FLAC metadata block.',
         'Закодированные данные дорожек CUESHEET из блока метаданных FLAC.'),
        ('comment-iterator', 'drflac_(?:init_vorbis_comment_iterator|next_vorbis_comment)', 'pIter',
         'Vorbis-comment iterator retaining the next comment position and remaining comment count.',
         'Итератор Vorbis-комментариев, сохраняющий позицию следующего комментария и оставшееся число комментариев.'),
        ('comment-count', 'drflac_init_vorbis_comment_iterator', 'commentCount',
         'Number of Vorbis-comment records in the supplied metadata.', 'Число записей Vorbis-комментариев в переданных метаданных.'),
        ('comment-data', 'drflac_init_vorbis_comment_iterator', 'pComments',
         'Encoded length-prefixed Vorbis-comment records from the FLAC metadata block.',
         'Закодированные записи Vorbis-комментариев с префиксами длины из блока метаданных FLAC.'),
        ('comment-length', 'drflac_next_vorbis_comment', 'pCommentLengthOut',
         'Receives the byte length of the returned comment, which has no terminating zero byte.',
         'Принимает длину возвращённого комментария в байтах; завершающего нулевого байта у него нет.'),
    ]:
        flac(key, symbol, names, en, ru)


def minimp3_soundfont_rules(add):
    def mini(key, symbol, names, en, ru):
        add('mini-' + key, 'media:minimp3', symbol, names, en, ru)
    for key, symbol, names, en, ru in [
        ('extended-decoder', 'mp3dec_ex_.*', 'dec',
         'Streaming MP3 decoder with its input source, seek index, sample positions and buffered PCM output.',
         'Потоковый MP3-декодер: источник данных, индекс переходов, позиции отсчётов и буфер PCM-результата.'),
        ('low-decoder', 'mp3dec_(?:init|load.*)', 'dec',
         'MP3 synthesis state containing the sample-history filters and compressed-data reservoir.',
         'Состояние синтеза MP3 с историей фильтров и резервуаром сжатых данных.'),
        ('encoded-input', 'mp3dec_(?:detect_buf|load_buf|iterate_buf|ex_open_buf)', 'buf',
         'Input memory containing compressed MPEG audio frames.', 'Входная память со сжатыми кадрами MPEG-звука.'),
        ('io-buffer', 'mp3dec_(?:detect_cb|load_cb|iterate_cb)', 'buf',
         'Working input buffer filled with compressed bytes read through the I/O callbacks.',
         'Рабочий входной буфер, заполняемый сжатыми байтами через обработчики ввода-вывода.'),
        ('io-callbacks', '.*', 'io',
         'Read and seek callbacks, with separate application contexts for each callback.',
         'Обработчики чтения и перемещения, каждый со своим контекстом приложения.'),
        ('wide-path', '.*_w', 'file_name',
         'Filesystem path of the MPEG audio file as a wide-character string.',
         'Путь к файлу MPEG-звука в виде строки из широких символов.'),
        ('open-flags', 'mp3dec_ex_open.*', 'flags',
         'Decoder option mask selecting byte-based or sample-based seeking and whether the initial duration scan is skipped.',
         'Маска параметров декодера: переход по байтам или отсчётам и возможность пропустить начальное сканирование длительности.'),
        ('seek-position', 'mp3dec_ex_seek', 'position',
         'Target stream byte offset or decoded-sample index, according to the seek mode selected when the decoder was opened.',
         'Целевое байтовое смещение потока или индекс декодированного отсчёта согласно режиму перехода, выбранному при открытии декодера.'),
        ('read-buffer', 'mp3dec_ex_read', 'buf',
         'Destination array for decoded PCM samples, with capacity for the requested sample count.',
         'Целевой массив декодированных PCM-отсчётов с вместимостью для запрошенного числа отсчётов.'),
        ('frame-buffer', 'mp3dec_ex_read_frame', 'buf',
         'Receives a pointer to the decoder\'s available PCM sample segment for the current frame.',
         'Принимает указатель на доступный участок PCM-отсчётов текущего кадра во внутреннем буфере декодера.'),
        ('sample-count', 'mp3dec_ex_read', 'samples',
         'Requested number of individual PCM samples, including the samples of all channels.',
         'Запрошенное число отдельных PCM-отсчётов, включая отсчёты всех каналов.'),
        ('maximum-samples', 'mp3dec_ex_read_frame', 'max_samples',
         'Maximum number of individual PCM samples to expose from this frame, including all channels.',
         'Максимальное число отдельных PCM-отсчётов всех каналов, выдаваемых из этого кадра.'),
        ('frame-info', 'mp3dec_ex_read_frame', 'frame_info',
         'Receives the frame byte span, channels, sample rate, MPEG layer and bitrate.',
         'Принимает размер кадра в байтах, число каналов, частоту дискретизации, слой MPEG и битрейт.'),
        ('file-info', 'mp3dec_load.*', 'info',
         'Receives the allocated decoded sample buffer, total sample count including channels, and audio format information.',
         'Принимает выделенный буфер декодированных отсчётов, их общее число с учётом каналов и сведения о формате звука.'),
        ('iterate-callback', 'mp3dec_iterate.*', 'callback',
         'Callback receiving each encoded frame, its byte offset and size, and parsed MPEG audio format information.',
         'Обработчик каждого сжатого кадра, получающий его байтовое смещение, размер и разобранные сведения о формате MPEG-звука.'),
        ('progress', 'mp3dec_load.*', 'progress_cb',
         'Progress callback receiving the input size, current byte offset and frame format information.',
         'Обработчик хода декодирования, получающий размер входных данных, текущее байтовое смещение и сведения о формате кадра.'),
        ('convert-in', 'mp3dec_f32_to_s16', 'in', 'Input floating-point audio samples.', 'Входные звуковые отсчёты с плавающей точкой.'),
        ('convert-out', 'mp3dec_f32_to_s16', 'out', 'Destination signed 16-bit PCM sample array.', 'Целевой массив знаковых 16-битных PCM-отсчётов.'),
        ('convert-count', 'mp3dec_f32_to_s16', 'num_samples', 'Number of individual samples to convert.', 'Число преобразуемых отдельных отсчётов.'),
    ]:
        mini(key, symbol, names, en, ru)
    def sf(key, symbol, names, en, ru, **constraints):
        add('soundfont-' + key, 'media:TinySoundFont', symbol, names, en, ru, **constraints)
    for key, symbol, names, en, ru in [
        ('midi-list', 'tml_(?:free|get_info)', 'f|first_message',
         'First message of the linked list of loaded MIDI events, with event timing and channel data.',
         'Первое сообщение связного списка загруженных MIDI-событий с их временем и данными каналов.'),
        ('tempo-message', 'tml_get_tempo_value', 'set_tempo_message',
         'MIDI tempo-change message whose tempo is read in microseconds per quarter note.',
         'MIDI-сообщение изменения темпа, из которого читается число микросекунд на четвертную ноту.'),
        ('tml-stream', 'tml_load', 'stream',
         'MIDI input stream containing a byte-read callback and its custom context.',
         'Входной MIDI-поток с обработчиком чтения байтов и пользовательским контекстом.'),
        ('tsf-stream', 'tsf_load|tml_load_tsf_stream', 'stream',
         'Input stream with custom context and callbacks for reading bytes and skipping forward.',
         'Входной поток с пользовательским контекстом и обработчиками чтения байтов и пропуска данных вперёд.'),
        ('midi-memory', 'tml_load_memory', 'buffer', 'Memory containing an encoded MIDI file.', 'Память, содержащая закодированный MIDI-файл.'),
        ('font-memory', 'tsf_load_memory', 'buffer', 'Memory containing a SoundFont SF2 bank.', 'Память, содержащая банк SoundFont SF2.'),
        ('memory-size', '(?:tml|tsf)_load_memory', 'size', 'Number of bytes available in the input file buffer.', 'Число доступных байтов во входном файловом буфере.'),
        ('bank', 'tsf_.*', 'bank', 'SoundFont instrument-bank number used to select a preset.', 'Номер инструментального банка SoundFont для выбора пресета.'),
        ('preset-number', 'tsf_.*', 'preset_number', 'Preset number within the selected SoundFont bank.', 'Номер пресета внутри выбранного банка SoundFont.'),
        ('preset-index', 'tsf_.*', 'preset_index', 'Zero-based index in the loaded SoundFont\'s preset array.', 'Индекс пресета в массиве загруженного SoundFont, начиная с нуля.'),
        ('key', 'tsf_.*', 'key', 'MIDI note number from 0 to 127; 60 denotes middle C.', 'Номер MIDI-ноты от 0 до 127; 60 обозначает до первой октавы.'),
        ('velocity', 'tsf_.*', 'vel', 'Normalized note velocity from 0 to 1; zero requests note-off.', 'Нормированная сила нажатия от 0 до 1; ноль запрашивает выключение ноты.'),
        ('channel', 'tsf_channel_.*', 'channel', 'Synthesizer channel selecting its current preset, controllers and active notes.', 'Канал синтезатора, выбирающий его текущий пресет, контроллеры и звучащие ноты.'),
        ('pan', 'tsf_channel_set_pan', 'pan', 'Stereo pan: 0 is left, 1 is right, and 0.5 is the centre.', 'Стереопанорама: 0 — слева, 1 — справа, 0,5 — по центру.'),
        ('volume', 'tsf_channel_set_volume', 'volume', 'Linear channel-volume multiplier; 1 is the unattenuated level.', 'Линейный множитель громкости канала; 1 соответствует уровню без ослабления.'),
        ('pitch-range', 'tsf_channel_set_pitchrange', 'pitch_range', 'Pitch-wheel excursion in semitones in either direction from the centre.', 'Отклонение высоты колёсиком в полутонах в каждую сторону от среднего положения.'),
        ('pitch-wheel', 'tsf_channel_set_pitchwheel', 'pitch_wheel', 'Pitch-wheel position from 0 to 16383; 8192 is the unshifted centre.', 'Положение колёсика высоты от 0 до 16383; 8192 — центр без изменения высоты.'),
        ('tuning', 'tsf_channel_set_tuning', 'tuning', 'Channel tuning shift in semitones relative to the standard tuning.', 'Смещение настройки канала в полутонах относительно стандартного строя.'),
        ('sustain', 'tsf_channel_set_sustain', 'flag_sustain', 'Nonzero enables the sustain pedal; zero releases sustained notes and disables sustain.', 'Ненулевое значение включает педаль удержания; ноль отпускает удержанные ноты и выключает удержание.'),
        ('controller', 'tsf_channel_midi_control', 'controller', 'MIDI Control Change controller number, selecting the channel control to update.', 'Номер MIDI-контроллера Control Change, выбирающий изменяемый параметр канала.'),
        ('control-value', 'tsf_channel_midi_control', 'control_value', 'Value carried by the MIDI Control Change message for the selected controller.', 'Значение MIDI-сообщения Control Change для выбранного контроллера.'),
        ('render-buffer', 'tsf_render_float', 'buffer', 'Output floating-point sample buffer, with space for samples multiplied by the output channel count.', 'Выходной буфер отсчётов с плавающей точкой, рассчитанный на samples, умноженное на число выходных каналов.'),
        ('render-count', 'tsf_render_float', 'samples', 'Number of output sample positions per channel to synthesize; stereo requires twice as many scalar buffer elements.', 'Число синтезируемых позиций отсчётов на канал; для стерео требуется вдвое больше скалярных элементов буфера.'),
    ]:
        sf(key, symbol, names, en, ru)
    # CPP_DEFAULT0 is a declaration macro attached to these real parameters.
    # Keep the retained native slot name; anchor its role to the exact signature.
    sf('mix-default', 'tsf_render_(?:short|float)', 'CPP_DEFAULT0',
       'Mixing flag: zero clears the output buffer before rendering; nonzero adds audio to its existing contents.',
       'Флаг смешивания: ноль очищает выходной буфер перед синтезом, ненулевое значение добавляет звук к имеющемуся содержимому.',
       c_type=r'int flag_mixing')
    sf('drums-default', 'tsf_channel_set_presetnumber', 'CPP_DEFAULT0',
       'Drum-channel flag: zero selects ordinary instrument rules; nonzero applies MIDI percussion-channel preset rules.',
       'Флаг ударного канала: ноль выбирает обычные инструментальные правила, ненулевое значение применяет правила MIDI-пресетов ударных.',
       c_type=r'int flag_mididrums')
    sf('gain-default', 'tsf_set_output', 'CPP_DEFAULT0',
       'Global output gain in decibels: positive values amplify and negative values attenuate.',
       'Общее выходное усиление в децибелах: положительные значения усиливают звук, отрицательные ослабляют.',
       c_type=r'float global_gain_db')


def role_table(add, prefix, component, table, *, evidence=()):
    """Compact authored rows: symbol selector ; name selector ; EN ; RU.

    Semicolons delimit this tool's data rows, not LMX call arguments.
    Selectors remain exact/full regular-expression matches in the collector.
    """
    for index, row in enumerate(table.strip().splitlines(), 1):
        symbol, names, en, ru = (field.strip() for field in row.split(' ; '))
        # The common engine compares cleaned native identifiers without leading underscores.
        names = re.sub(r'(^|\|)_+', r'\1', names)
        add(f'{prefix}-{index}', component, symbol, names, en, ru, evidence=evidence)


def crypto_rules(add):
    role_table(add, 'monocypher', 'systems:monocypher', r'''
crypto_aead_.* ; ctx ; Authenticated-stream state holding the encryption key, nonce and block counter. ; Состояние потока с аутентификацией: ключ шифрования, одноразовый номер и счётчик блоков.
crypto_aead_.* ; key ; 32-byte secret key used to encrypt and authenticate the message. ; 32-байтный секретный ключ для шифрования и аутентификации сообщения.
crypto_aead_init_djb ; nonce ; 8-byte nonce selecting this authenticated stream under the key. ; 8-байтный одноразовый номер, выбирающий этот поток с аутентификацией при данном ключе.
crypto_aead_init_ietf ; nonce ; 12-byte nonce selecting this authenticated stream under the key. ; 12-байтный одноразовый номер, выбирающий этот поток с аутентификацией при данном ключе.
crypto_aead_(?:init_x|lock|unlock) ; nonce ; 24-byte nonce selecting this XChaCha20 message or stream under the key. ; 24-байтный одноразовый номер, выбирающий сообщение или поток XChaCha20 при данном ключе.
crypto_aead_(?:lock|write) ; cipher_text ; Destination for the encrypted message bytes. ; Буфер для записи байтов зашифрованного сообщения.
crypto_aead_(?:lock|write) ; mac ; Destination for the 16-byte message authentication tag. ; Буфер для записи 16-байтного кода аутентификации сообщения.
crypto_aead_(?:lock|write) ; plain_text ; Original message bytes to encrypt and authenticate. ; Исходные байты сообщения для шифрования и аутентификации.
crypto_aead_(?:unlock|read) ; cipher_text ; Encrypted message bytes to authenticate and decrypt. ; Байты зашифрованного сообщения для проверки подлинности и расшифрования.
crypto_aead_(?:unlock|read) ; mac ; Supplied 16-byte authentication tag to verify against the message. ; Переданный 16-байтный код аутентификации, сверяемый с сообщением.
crypto_aead_(?:unlock|read) ; plain_text ; Destination for the decrypted message bytes when authentication succeeds. ; Буфер для записи расшифрованных байтов сообщения при успешной проверке подлинности.
crypto_aead_.* ; ad ; Additional message-associated bytes authenticated together with the ciphertext but left unencrypted. ; Дополнительные связанные с сообщением байты, проверяемые вместе с шифротекстом и остающиеся незашифрованными.
crypto_aead_.* ; text_size ; Length of the plaintext and ciphertext buffers in bytes. ; Длина открытого текста и шифротекста в байтах.
crypto_argon2 ; hash ; Destination for the password-derived key bytes. ; Буфер для записи байтов ключа, полученного из пароля.
crypto_argon2 ; work_area ; Caller-provided working memory for Argon2 blocks, sized from the configured memory cost. ; Рабочая память для блоков Argon2, предоставленная вызывающим кодом в соответствии с настроенным расходом памяти.
crypto_argon2 ; config ; Argon2 variant, memory-block count, pass count and parallelism-lane count. ; Вариант Argon2, число блоков памяти, число проходов и число полос параллелизма.
crypto_argon2 ; inputs ; Password and salt byte sequences, each accompanied by its length. ; Байтовые последовательности пароля и соли вместе с их длинами.
crypto_argon2 ; extras ; Optional secret key and additional authenticated data, with their byte lengths. ; Дополнительный секретный ключ и связанные данные вместе с их длинами в байтах.
crypto_blake2b.* ; ctx ; Incremental BLAKE2b state containing the chaining value, buffered input, byte count and selected digest length. ; Состояние пошагового BLAKE2b: промежуточный хеш, буфер входа, счётчик байтов и выбранная длина результата.
crypto_blake2b.* ; hash ; Destination buffer receiving the BLAKE2b digest of the selected length. ; Буфер для записи хеша BLAKE2b выбранной длины.
crypto_blake2b.* ; hash_size ; Requested BLAKE2b digest length in bytes. ; Требуемая длина хеша BLAKE2b в байтах.
crypto_blake2b.* ; key ; Secret key bytes for the keyed BLAKE2b calculation. ; Байты секретного ключа для вычисления BLAKE2b с ключом.
crypto_(?:blake2b.*|sha512.*|poly1305.*) ; message ; Message bytes, or the next message fragment, incorporated into the hash or authenticator. ; Байты сообщения или его очередного фрагмента, включаемые в хеш либо код аутентификации.
crypto_(?:ed25519|eddsa)(?:_ph)?_sign ; signature ; Destination for the 64-byte digital signature. ; Буфер для записи 64-байтной цифровой подписи.
crypto_(?:ed25519|eddsa)(?:_ph)?_(?:check|check_equation) ; signature ; 64-byte digital signature whose validity is checked. ; 64-байтная цифровая подпись, подлинность которой проверяется.
crypto_(?:ed25519|eddsa)(?:_ph)?_(?:check|check_equation) ; public_key ; Signer's 32-byte public key used to verify the signature. ; 32-байтный открытый ключ подписавшего, используемый для проверки подписи.
crypto_(?:ed25519|eddsa)(?:_ph)?_sign ; secret_key ; Signer's 64-byte secret-key representation used to create the signature. ; 64-байтное представление секретного ключа подписывающего для создания подписи.
crypto_(?:ed25519|eddsa)_(?:sign|check) ; message ; Original message bytes to sign or whose signature is being verified. ; Исходные байты подписываемого сообщения либо сообщения, подпись которого проверяется.
crypto_ed25519_ph_(?:sign|check) ; message_hash ; 64-byte precomputed SHA-512 digest of the message for the prehash signature variant. ; Заранее вычисленный 64-байтный хеш SHA-512 сообщения для варианта подписи с предварительным хешированием.
crypto_(?:ed25519|eddsa)_key_pair ; public_key ; Destination for the generated 32-byte signing public key. ; Буфер для записи созданного 32-байтного открытого ключа подписи.
crypto_(?:ed25519|eddsa)_key_pair ; secret_key ; Destination for the generated 64-byte signing secret-key representation. ; Буфер для записи созданного 64-байтного представления секретного ключа подписи.
crypto_(?:ed25519|eddsa|elligator)_key_pair ; seed ; Mutable 32-byte random seed from which the key pair is derived. ; Изменяемое 32-байтное случайное начальное значение, из которого получается пара ключей.
crypto_eddsa_check_equation ; h_ram ; Reduced 32-byte challenge scalar derived from the signature commitment, public key and message. ; Приведённый 32-байтный скаляр проверки, полученный из компоненты подписи, открытого ключа и сообщения.
crypto_eddsa_mul_add ; r ; Destination for the scalar (a × b + c) reduced modulo the group order. ; Буфер для скаляра (a × b + c), приведённого по модулю порядка группы.
crypto_eddsa_mul_add ; a|b ; One of the two input scalar factors in (a × b + c). ; Один из двух входных скалярных множителей в выражении (a × b + c).
crypto_eddsa_mul_add ; c ; Input scalar added to the product a × b before reduction. ; Входной скаляр, добавляемый к произведению a × b перед приведением.
crypto_eddsa_reduce ; reduced ; Destination for the 32-byte little-endian scalar reduced modulo the group order. ; Буфер для 32-байтного скаляра с младшими байтами вперёд, приведённого по модулю порядка группы.
crypto_eddsa_reduce ; expanded ; Input 64-byte little-endian integer to reduce modulo the group order. ; Входное 64-байтное целое с младшими байтами вперёд для приведения по модулю порядка группы.
crypto_eddsa_scalarbase ; point ; Destination for the encoded curve point obtained by multiplying the base point by scalar. ; Буфер для закодированной точки кривой, полученной умножением базовой точки на scalar.
crypto_eddsa_scalarbase ; scalar ; 32-byte scalar multiplier of the curve's base point. ; 32-байтный скалярный множитель базовой точки кривой.
crypto_eddsa_trim_scalar ; out ; Destination for the scalar after applying the EdDSA bit-clamping rules. ; Буфер для скаляра после установки и очистки битов по правилам EdDSA.
crypto_eddsa_trim_scalar ; in ; Input scalar bytes to which the EdDSA bit-clamping rules are applied. ; Входные байты скаляра, к которым применяются правила установки и очистки битов EdDSA.
crypto_eddsa_to_x25519 ; x25519 ; Destination for the public key converted to the X25519 curve representation. ; Буфер для открытого ключа, преобразованного в представление кривой X25519.
crypto_eddsa_to_x25519 ; eddsa ; Encoded EdDSA public key to convert to X25519. ; Закодированный открытый ключ EdDSA для преобразования в X25519.
crypto_x25519_to_eddsa ; eddsa ; Destination for the public key converted to the EdDSA curve representation. ; Буфер для открытого ключа, преобразованного в представление кривой EdDSA.
crypto_x25519_to_eddsa ; x25519 ; Encoded X25519 public key to convert to EdDSA. ; Закодированный открытый ключ X25519 для преобразования в EdDSA.
crypto_elligator_map ; curve ; Destination for the encoded curve point mapped from the hidden representative. ; Буфер для закодированной точки кривой, полученной из скрытого представителя.
crypto_elligator_map ; hidden ; 32-byte Elligator representative to map to a curve point. ; 32-байтный представитель Elligator для отображения в точку кривой.
crypto_elligator_rev ; curve ; Encoded curve point for which an Elligator representative is sought. ; Закодированная точка кривой, для которой ищется представитель Elligator.
crypto_elligator_(?:rev|key_pair) ; hidden ; Destination for the 32-byte Elligator representative of the public curve point. ; Буфер для 32-байтного представителя Elligator открытой точки кривой.
crypto_elligator_rev ; tweak ; Bit choices selecting an inverse representative and the two padding bits of its encoding. ; Биты выбора обратного представителя и двух дополнительных битов его кодирования.
crypto_elligator_key_pair ; secret_key ; Destination for the 32-byte secret scalar paired with the hidden public-key representative. ; Буфер для 32-байтного секретного скаляра, соответствующего скрытому представлению открытого ключа.
crypto_poly1305.* ; ctx ; Incremental Poly1305 state containing the accumulator, key material and partially filled message block. ; Состояние пошагового Poly1305: накопитель, ключевой материал и частично заполненный блок сообщения.
crypto_poly1305.* ; mac ; Destination for the 16-byte Poly1305 message authentication tag. ; Буфер для записи 16-байтного кода аутентификации сообщения Poly1305.
crypto_poly1305.* ; key ; 32-byte one-time authentication key for Poly1305. ; 32-байтный одноразовый ключ аутентификации Poly1305.
crypto_sha512(?:_init|_update|_final) ; ctx ; Incremental SHA-512 state holding the hash accumulator, input count and buffered partial block. ; Состояние пошагового SHA-512: накопленный хеш, счётчик входа и буфер неполного блока.
crypto_sha512(?:_final)? ; hash ; Destination for the 64-byte SHA-512 digest. ; Буфер для записи 64-байтного хеша SHA-512.
crypto_sha512_hmac.* ; ctx ; Incremental HMAC-SHA-512 state containing the keyed hash calculation. ; Состояние пошагового вычисления хеша с ключом HMAC-SHA-512.
crypto_sha512_hmac.* ; hmac ; Destination for the 64-byte HMAC-SHA-512 authentication code. ; Буфер для записи 64-байтного кода аутентификации HMAC-SHA-512.
crypto_sha512_hmac.* ; key ; Secret key bytes used by HMAC-SHA-512. ; Байты секретного ключа, используемого HMAC-SHA-512.
crypto_sha512_hkdf.* ; okm ; Destination for the derived output key material. ; Буфер для записи полученного выходного ключевого материала.
crypto_sha512_hkdf ; ikm ; Input key material from which HKDF extracts a pseudorandom key. ; Входной ключевой материал, из которого HKDF извлекает псевдослучайный ключ.
crypto_sha512_hkdf ; salt ; Salt bytes used during the HKDF extraction stage. ; Байты соли, используемые на этапе извлечения HKDF.
crypto_sha512_hkdf.* ; info ; Application-specific context bytes that distinguish the derived key's purpose. ; Байты контекста приложения, различающие назначения получаемых ключей.
crypto_sha512_hkdf_expand ; prk ; Pseudorandom key produced by the HKDF extraction stage. ; Псевдослучайный ключ, полученный на этапе извлечения HKDF.
crypto_verify(?:16|32|64) ; a|b ; One of the two fixed-length byte sequences compared for equality. ; Одна из двух байтовых последовательностей фиксированной длины, сравниваемых на равенство.
crypto_wipe ; secret ; Memory containing sensitive bytes to overwrite. ; Память с секретными байтами, которую требуется перезаписать.
crypto_wipe ; size ; Number of bytes to overwrite in the secret memory region. ; Число перезаписываемых байтов в области секретной памяти.
crypto_x25519 ; raw_shared_secret ; Destination for the raw 32-byte shared curve value before key derivation. ; Буфер для исходного 32-байтного общего значения кривой до получения из него ключа.
crypto_x25519 ; your_secret_key ; Local participant's 32-byte secret scalar. ; 32-байтный секретный скаляр своего участника обмена.
crypto_x25519 ; their_public_key ; Remote participant's 32-byte encoded public curve point. ; 32-байтная закодированная открытая точка кривой другого участника обмена.
crypto_x25519_public_key ; public_key ; Destination for the 32-byte X25519 public key derived from the secret scalar. ; Буфер для 32-байтного открытого ключа X25519, полученного из секретного скаляра.
crypto_x25519_public_key ; secret_key ; 32-byte secret scalar from which the public key is derived. ; 32-байтный секретный скаляр, из которого получается открытый ключ.
crypto_x25519_dirty_(?:small|fast) ; pk ; Destination for the public curve point suitable for Elligator reverse mapping. ; Буфер для открытой точки кривой, подходящей для обратного отображения Elligator.
crypto_x25519_dirty_(?:small|fast) ; sk ; Secret scalar used by the Elligator-compatible public-key calculation. ; Секретный скаляр для вычисления открытого ключа, совместимого с Elligator.
crypto_x25519_inverse ; blind_salt ; Destination for the curve point after scalar division by the private key. ; Буфер для точки кривой после скалярного деления на закрытый ключ.
crypto_x25519_inverse ; private_key ; Secret scalar whose multiplicative inverse is applied to the curve point. ; Секретный скаляр, обратный множитель которого применяется к точке кривой.
crypto_x25519_inverse ; curve_point ; Encoded curve point to divide by the private scalar. ; Закодированная точка кривой для деления на закрытый скаляр.
''')
    role_table(add, 'mbedtls', 'base:mbedtls', r'''
mbedtls_.*_self_test ; verbose ; Nonzero requests progress and result messages from the self-test. ; Ненулевое значение включает сообщения о ходе и результатах самопроверки.
mbedtls_calloc ; n ; Number of zero-initialized elements to allocate. ; Число выделяемых элементов с начальным нулевым содержимым.
mbedtls_calloc ; size ; Size of one allocated element in bytes. ; Размер одного выделяемого элемента в байтах.
mbedtls_free ; ptr ; Previously allocated memory block to release. ; Ранее выделенный блок памяти для освобождения.
mbedtls_ecp_(?:get_type|group_init) ; grp ; Elliptic-curve group context holding the curve's domain parameters. ; Контекст группы эллиптической кривой, содержащий параметры кривой.
mbedtls_md_(?:init|free) ; ctx ; Message-digest context whose algorithm-specific state is initialized or released. ; Контекст хеширования, состояние выбранного алгоритма которого инициализируется либо освобождается.
mbedtls_pk_(?:ec|rsa) ; pk ; Generic public-key container from which the algorithm-specific key context is obtained. ; Общий контейнер открытого ключа, из которого извлекается контекст ключа конкретного алгоритма.
mbedtls_platform_entropy_poll ; data ; Callback context slot retained for the entropy-source interface and unused by the standard platform implementation. ; Место контекста обработчика, предусмотренное интерфейсом источника энтропии и не используемое стандартной платформенной реализацией.
mbedtls_platform_entropy_poll ; output ; Destination for bytes obtained from the platform entropy source. ; Буфер для байтов, полученных из платформенного источника энтропии.
mbedtls_platform_entropy_poll ; len ; Maximum number of entropy bytes requested. ; Максимальное число запрошенных байтов энтропии.
mbedtls_platform_entropy_poll ; olen ; Receives the number of entropy bytes actually written. ; Принимает число фактически записанных байтов энтропии.
mbedtls_platform_std_nv_seed_read ; buf ; Destination for random-seed bytes read from persistent storage. ; Буфер для байтов начального случайного состояния, прочитанных из постоянного хранилища.
mbedtls_platform_std_nv_seed_write ; buf ; Random-seed bytes to save in persistent storage. ; Байты начального случайного состояния для сохранения в постоянном хранилище.
mbedtls_platform_win32_v?snprintf ; s ; Destination character buffer for the formatted output. ; Символьный буфер для записи форматированного результата.
mbedtls_platform_win32_v?snprintf ; n ; Destination capacity in bytes, including room for the terminating zero. ; Вместимость целевого буфера в байтах, включая место для завершающего нуля.
mbedtls_psa_get_stats ; stats ; Receives PSA keystore resource counts, including occupied key slots and persistent or external keys. ; Принимает сведения о расходе ресурсов хранилища PSA, включая занятые места ключей и постоянные либо внешние ключи.
mbedtls_ssl_ciphersuite_from_id ; ciphersuite_id ; Numeric TLS cipher-suite identifier to look up. ; Числовой идентификатор искомого набора шифров TLS.
mbedtls_ssl_ciphersuite_from_string ; ciphersuite_name ; Textual TLS cipher-suite name to look up. ; Текстовое имя искомого набора шифров TLS.
mbedtls_ssl_ciphersuite_get_.* ; info ; Cipher-suite descriptor containing its identifier, name and algorithm selection. ; Описание набора шифров с его идентификатором, именем и выбранными алгоритмами.
mbedtls_ssl_cookie_.* ; ctx ; DTLS cookie context holding the secret used to create and verify client cookies. ; Контекст cookie DTLS, хранящий секрет для создания и проверки клиентских cookie.
mbedtls_ssl_cookie_setup ; f_rng ; Random-byte callback used to generate the cookie-authentication key. ; Обработчик получения случайных байтов для создания ключа аутентификации cookie.
mbedtls_ssl_cookie_setup ; p_rng ; Application context supplied to the random-byte callback. ; Контекст приложения, передаваемый обработчику получения случайных байтов.
mbedtls_ssl_get_srtp_profile_as_string ; profile ; DTLS-SRTP protection-profile identifier whose textual name is requested. ; Идентификатор профиля защиты DTLS-SRTP, текстовое имя которого требуется получить.
mbedtls_x509_crt_restart_(?:init|free) ; ctx ; Restartable certificate-verification context retaining progress across interrupted elliptic-curve operations. ; Контекст возобновляемой проверки сертификата, сохраняющий ход прерываемых операций с эллиптическими кривыми.
psa_extend_key_usage_flags ; usage_flags ; In/out key-usage mask: hash-signing or hash-verification permission adds the corresponding message permission. ; Входная и выходная маска использования ключа: разрешение подписи или проверки хеша добавляет соответствующее разрешение для сообщения.
''')
    sodium_rules(add)


def sodium_rules(add):
    role_table(add, 'sodium', 'base:libsodium', r'''
crypto_aead_aes256gcm_encrypt_detached_afternm ; maclen_p ; Receives the length in bytes of the separately produced authentication tag. ; Принимает длину в байтах отдельно сформированного кода аутентификации.
crypto_core_ed25519_from_hash ; h ; Hash bytes to map deterministically to an encoded Ed25519 group element. ; Байты хеша для детерминированного отображения в закодированный элемент группы Ed25519.
crypto_core_(?:ed25519|ristretto255)_random ; p ; Destination for the encoded randomly generated group element. ; Буфер для закодированного случайно созданного элемента группы.
crypto_core_(?:ed25519|ristretto255)_scalar_(?:add|sub|mul) ; z ; Destination for the scalar arithmetic result modulo the group order. ; Буфер для результата скалярной арифметики по модулю порядка группы.
crypto_core_(?:ed25519|ristretto255)_scalar_(?:add|sub|mul) ; x ; Left scalar operand of addition, subtraction or multiplication. ; Левый скалярный операнд сложения, вычитания либо умножения.
crypto_core_(?:ed25519|ristretto255)_scalar_(?:add|sub|mul) ; y ; Right scalar operand of addition, subtraction or multiplication. ; Правый скалярный операнд сложения, вычитания либо умножения.
crypto_core_(?:ed25519|ristretto255)_scalar_complement ; comp ; Destination for 1 minus the input scalar, modulo the group order. ; Буфер для разности единицы и входного скаляра по модулю порядка группы.
crypto_core_(?:ed25519|ristretto255)_scalar_invert ; recip ; Destination for the scalar's multiplicative inverse modulo the group order. ; Буфер для обратного скалярного множителя по модулю порядка группы.
crypto_core_(?:ed25519|ristretto255)_scalar_negate ; neg ; Destination for the additive inverse of the scalar modulo the group order. ; Буфер для противоположного по сложению скаляра по модулю порядка группы.
crypto_core_(?:ed25519|ristretto255)_scalar_(?:complement|invert|negate) ; s ; Input scalar for the selected unary operation modulo the group order. ; Входной скаляр выбранной унарной операции по модулю порядка группы.
crypto_core_(?:hchacha20|hsalsa20|salsa20|salsa2012|salsa208) ; out ; Destination for the output block of the selected cipher-core transformation. ; Буфер для выходного блока выбранного преобразования ядра шифра.
crypto_core_keccak1600_extract_bytes ; bytes ; Destination for bytes extracted from the Keccak state. ; Буфер для байтов, извлекаемых из состояния Keccak.
crypto_core_keccak1600_xor_bytes ; bytes ; Input bytes XORed into the Keccak state at the specified offset. ; Входные байты, накладываемые исключающим ИЛИ на состояние Keccak с заданного смещения.
crypto_core_keccak1600_(?:extract|xor)_bytes ; offset ; Starting byte offset within the Keccak state. ; Начальное смещение в байтах внутри состояния Keccak.
crypto_core_keccak1600_(?:extract|xor)_bytes ; length ; Number of state bytes to extract or combine with the input. ; Число байтов состояния для извлечения либо объединения со входом.
crypto_generichash_blake2b_(?:init_)?salt_personal ; personal ; Fixed-length personalization bytes distinguishing this BLAKE2b application. ; Байты персонализации фиксированной длины, различающие применения BLAKE2b.
crypto_ipcrypt(?:_nd|_ndx|_pfx)?_encrypt ; out ; Destination for the encrypted binary IP-address representation. ; Буфер для зашифрованного двоичного представления IP-адреса.
crypto_ipcrypt(?:_nd|_ndx|_pfx)?_decrypt ; out ; Destination for the decrypted binary IP-address representation. ; Буфер для расшифрованного двоичного представления IP-адреса.
crypto_ipcrypt_(?:nd|ndx)_encrypt ; t ; Tweak bytes selecting a nondeterministic encryption instance for this address. ; Байты дополнительного параметра, выбирающего вариант недетерминированного шифрования этого адреса.
crypto_kdf(?:_blake2b)?_derive_from_key ; subkey ; Destination for the key derived from the master key, context and subkey identifier. ; Буфер для ключа, полученного из главного ключа, контекста и идентификатора производного ключа.
crypto_kdf(?:_blake2b)?_derive_from_key ; subkey_id ; Numeric identifier distinguishing derived subkeys within the same context. ; Числовой идентификатор, различающий производные ключи внутри одного контекста.
crypto_kdf(?:_blake2b)?_derive_from_key ; ctx ; Fixed-length context label separating independent uses of the master key. ; Метка контекста фиксированной длины, разделяющая независимые применения главного ключа.
crypto_kdf_hkdf_sha(?:256|512)_expand ; out ; Destination for expanded HKDF output key material. ; Буфер для выходного ключевого материала этапа расширения HKDF.
crypto_kdf_hkdf_sha(?:256|512)_expand ; ctx ; Application-specific context bytes incorporated into HKDF expansion. ; Байты контекста приложения, включаемые в расширение HKDF.
crypto_kdf_hkdf_sha(?:256|512)_expand ; prk ; Input pseudorandom key produced by HKDF extraction or key generation. ; Входной псевдослучайный ключ, полученный извлечением HKDF либо генерацией ключа.
crypto_kdf_hkdf_sha(?:256|512)_(?:extract|extract_final|keygen) ; prk ; Destination for the pseudorandom key used by HKDF expansion. ; Буфер для псевдослучайного ключа, используемого на этапе расширения HKDF.
crypto_kdf_hkdf_sha(?:256|512)_extract(?:_update)? ; ikm ; Input key material, or its next fragment, for HKDF extraction. ; Входной ключевой материал либо его очередной фрагмент для этапа извлечения HKDF.
crypto_kem(?:_mlkem768|_xwing)?_(?:enc|enc_deterministic|dec) ; ss ; Destination for the shared secret produced by encapsulation or recovered by decapsulation. ; Буфер для общего секрета, созданного инкапсуляцией либо восстановленного декапсуляцией.
crypto_kem(?:_mlkem768|_xwing)?_enc(?:_deterministic)? ; ct ; Destination for the encapsulation ciphertext sent to the holder of the secret key. ; Буфер для шифротекста инкапсуляции, передаваемого обладателю секретного ключа.
crypto_kem(?:_mlkem768|_xwing)?_dec ; ct ; Received encapsulation ciphertext from which the shared secret is recovered. ; Полученный шифротекст инкапсуляции, из которого восстанавливается общий секрет.
crypto_kx_(?:client|server)_session_keys ; rx ; Destination for the local receiving-direction session key. ; Буфер для сеансового ключа направления приёма своего участника.
crypto_kx_(?:client|server)_session_keys ; tx ; Destination for the local transmitting-direction session key. ; Буфер для сеансового ключа направления передачи своего участника.
crypto_kx_.* ; client_pk ; Client's public key included in the session-key derivation. ; Открытый ключ клиента, участвующий в получении сеансовых ключей.
crypto_kx_.* ; client_sk ; Client's secret key used for its side of the key exchange. ; Секретный ключ клиента, используемый на его стороне обмена ключами.
crypto_kx_.* ; server_pk ; Server's public key included in the session-key derivation. ; Открытый ключ сервера, участвующий в получении сеансовых ключей.
crypto_kx_.* ; server_sk ; Server's secret key used for its side of the key exchange. ; Секретный ключ сервера, используемый на его стороне обмена ключами.
crypto_pwhash.* ; alg ; Password-hashing algorithm identifier selecting the derivation variant. ; Идентификатор алгоритма хеширования пароля, выбирающий вариант получения ключа.
crypto_pwhash(?:_argon2i|_argon2id|_scryptsalsa208sha256)?_str(?:_alg)? ; out ; Destination for the encoded password-verification string, including algorithm parameters and salt. ; Буфер для строки проверки пароля, содержащей параметры алгоритма и соль.
crypto_pwhash_scryptsalsa208sha256_ll ; N ; scrypt CPU and memory cost parameter controlling the number of mixing iterations. ; Параметр затрат процессора и памяти scrypt, задающий число итераций перемешивания.
crypto_pwhash_scryptsalsa208sha256_ll ; r ; scrypt block-size parameter controlling the size of each mixing block. ; Параметр размера блока scrypt, задающий размер каждого блока перемешивания.
crypto_pwhash_scryptsalsa208sha256_ll ; p ; scrypt parallelization parameter controlling the number of independent block sequences. ; Параметр параллелизма scrypt, задающий число независимых последовательностей блоков.
crypto_pwhash_scryptsalsa208sha256_ll ; buf ; Destination for the password-derived output key bytes. ; Буфер для выходных байтов ключа, полученного из пароля.
crypto_scalarmult.* ; q ; Destination for the encoded curve point produced by scalar multiplication. ; Буфер для закодированной точки кривой, полученной скалярным умножением.
crypto_scalarmult.* ; n ; Input scalar multiplier, normally the secret part of the curve operation. ; Входной скалярный множитель, обычно секретная часть операции на кривой.
crypto_scalarmult.* ; p ; Encoded input curve point to multiply by the scalar. ; Закодированная входная точка кривой для умножения на скаляр.
crypto_secretstream_xchacha20poly1305_init_pull ; header ; Received stream header used to initialize authenticated decryption. ; Полученный заголовок потока для инициализации расшифрования с аутентификацией.
crypto_secretstream_xchacha20poly1305_init_push ; header ; Destination for the stream header to transmit with the encrypted stream. ; Буфер для заголовка потока, передаваемого вместе с зашифрованным потоком.
crypto_secretstream_xchacha20poly1305_pull ; tag_p ; Receives the authenticated chunk tag, such as message, rekey or final-chunk indication. ; Принимает проверенную метку блока: например обычное сообщение, смена ключа либо последний блок.
crypto_secretstream_xchacha20poly1305_push ; tag ; Authenticated tag describing this chunk's role in the stream. ; Аутентифицируемая метка, описывающая роль этого блока в потоке.
crypto_sign ; sm ; Destination for the signed-message representation containing the signature and message. ; Буфер для представления подписанного сообщения, включающего подпись и текст сообщения.
crypto_sign(?:_ed25519|_edwards25519sha512batch)? ; smlen_p ; Receives the total length in bytes of the signed-message output. ; Принимает полную длину выходного подписанного сообщения в байтах.
crypto_sign_ed25519_pk_to_curve25519 ; curve25519_pk ; Destination for the public key converted to Curve25519. ; Буфер для открытого ключа, преобразованного в Curve25519.
crypto_sign_ed25519_pk_to_curve25519 ; ed25519_pk ; Ed25519 public key to convert to Curve25519. ; Открытый ключ Ed25519 для преобразования в Curve25519.
crypto_sign_ed25519_sk_to_curve25519 ; curve25519_sk ; Destination for the secret key converted to Curve25519. ; Буфер для секретного ключа, преобразованного в Curve25519.
crypto_sign_ed25519_sk_to_curve25519 ; ed25519_sk ; Ed25519 secret-key representation to convert to Curve25519. ; Представление секретного ключа Ed25519 для преобразования в Curve25519.
crypto_verify_(?:16|32|64) ; x|y ; One of the fixed-size byte sequences compared for equality. ; Одна из байтовых последовательностей фиксированного размера, сравниваемых на равенство.
crypto_xof_.* ; out ; Destination for bytes emitted by the extendable-output hash function. ; Буфер для байтов, выдаваемых хеш-функцией с расширяемым выходом.
crypto_xof_.*_init_with_domain ; domain ; Domain-separation byte distinguishing this use of the sponge construction. ; Байт разделения областей, различающий это применение губчатой конструкции.
randombytes(?:_buf|_buf_deterministic)? ; buf ; Destination to fill with generated random bytes. ; Буфер для заполнения созданными случайными байтами.
randombytes_buf(?:_deterministic)? ; size ; Number of random bytes to generate in the destination. ; Число случайных байтов для записи в целевой буфер.
randombytes_buf_deterministic ; seed ; Fixed-length seed determining the reproducible random-byte sequence. ; Начальное значение фиксированной длины, определяющее воспроизводимую последовательность случайных байтов.
randombytes_set_implementation ; impl ; Random-generator implementation containing the callbacks used for byte generation and lifecycle operations. ; Реализация генератора случайных чисел с обработчиками получения байтов и операций жизненного цикла.
randombytes_uniform ; upper_bound ; Exclusive upper bound of the uniformly sampled nonnegative integer range. ; Исключённая верхняя граница диапазона равномерно выбираемого неотрицательного целого.
sodium_(?:add|sub) ; a ; Little-endian unsigned integer buffer updated in place by addition or subtraction. ; Буфер беззнакового целого с младшими байтами вперёд, изменяемый на месте сложением либо вычитанием.
sodium_(?:add|sub) ; b ; Little-endian unsigned integer to add to or subtract from a. ; Беззнаковое целое с младшими байтами вперёд для прибавления к a либо вычитания из a.
sodium_(?:add|sub) ; len ; Byte width of both fixed-width integer operands. ; Разрядность обоих целочисленных операндов, выраженная числом байтов.
sodium_allocarray ; count ; Number of array elements to allocate in protected memory. ; Число элементов массива для выделения в защищённой памяти.
sodium_allocarray ; size ; Size of one array element in bytes. ; Размер одного элемента массива в байтах.
sodium_malloc ; size ; Number of payload bytes to allocate in protected memory. ; Число байтов данных для выделения в защищённой памяти.
sodium_(?:free|mprotect_noaccess|mprotect_readonly|mprotect_readwrite) ; ptr ; Protected allocation whose storage is released or whose access protection is changed. ; Защищённый блок памяти, который освобождается либо для которого меняется режим доступа.
sodium_(?:base642bin|hex2bin) ; bin ; Destination for the decoded binary bytes. ; Буфер для декодированных двоичных байтов.
sodium_(?:base642bin|hex2bin) ; bin_maxlen ; Capacity of the binary destination buffer in bytes. ; Вместимость двоичного выходного буфера в байтах.
sodium_base642bin ; b64 ; Base64 text to decode into binary data. ; Текст Base64 для декодирования в двоичные данные.
sodium_hex2bin ; hex ; Hexadecimal text to decode into binary data. ; Шестнадцатеричный текст для декодирования в двоичные данные.
sodium_(?:base642bin|hex2bin) ; ignore ; Characters permitted to be skipped while decoding the text. ; Символы, которые разрешается пропускать при декодировании текста.
sodium_(?:base642bin|hex2bin) ; b64_end|hex_end ; Receives a pointer to the first input character not consumed by decoding. ; Принимает указатель на первый входной символ, не обработанный декодированием.
sodium_(?:base642bin|bin2base64|base64_encoded_len) ; variant ; Base64 alphabet and padding variant used by the conversion. ; Вариант алфавита и дополнения Base64, используемый преобразованием.
sodium_base64_encoded_len ; bin_len ; Number of binary input bytes whose encoded text capacity is calculated. ; Число двоичных входных байтов, для которых рассчитывается вместимость закодированного текста.
sodium_bin2base64 ; b64 ; Destination for the zero-terminated Base64 text. ; Буфер для текста Base64 с завершающим нулём.
sodium_bin2base64 ; b64_maxlen ; Capacity of the text destination in bytes, including its terminating zero. ; Вместимость текстового выходного буфера в байтах, включая завершающий ноль.
sodium_bin2hex ; hex ; Destination for the zero-terminated hexadecimal text. ; Буфер для шестнадцатеричного текста с завершающим нулём.
sodium_bin2hex ; hex_maxlen ; Capacity of the hexadecimal destination in bytes, including its terminating zero. ; Вместимость шестнадцатеричного выходного буфера в байтах, включая завершающий ноль.
sodium_bin2(?:hex|base64) ; bin ; Input binary bytes to encode as text. ; Входные двоичные байты для кодирования в текст.
sodium_bin2ip ; bin ; 16-byte binary IP-address representation to format as text. ; 16-байтное двоичное представление IP-адреса для преобразования в текст.
sodium_bin2ip ; ip_maxlen ; Capacity in bytes of the textual IP-address destination. ; Вместимость буфера текстового IP-адреса в байтах.
sodium_ip2bin ; bin ; Destination for the parsed 16-byte binary IP-address representation. ; Буфер для разобранного 16-байтного двоичного представления IP-адреса.
sodium_compare ; b1_|b2_ ; One of the little-endian unsigned byte-array integers whose ordering is compared. ; Одно из беззнаковых целых в виде массива с младшими байтами вперёд, порядок которых сравнивается.
sodium_memcmp ; b1_|b2_ ; One of the byte sequences checked for equality in constant time. ; Одна из байтовых последовательностей, равенство которых проверяется за постоянное время.
sodium_(?:compare|memcmp) ; len ; Number of bytes participating in the comparison. ; Число байтов, участвующих в сравнении.
sodium_increment ; n ; Little-endian unsigned integer buffer incremented in place. ; Буфер беззнакового целого с младшими байтами вперёд, увеличиваемого на месте на единицу.
sodium_is_zero ; n ; Byte sequence tested for an entirely zero value. ; Байтовая последовательность, проверяемая на полностью нулевое содержимое.
sodium_memzero ; pnt ; Memory region whose contents are securely overwritten with zeros. ; Область памяти, содержимое которой надёжно перезаписывается нулями.
sodium_memzero ; len ; Number of bytes to overwrite in the destination region. ; Число перезаписываемых байтов в целевой области.
sodium_stackzero ; len ; Number of stack-memory bytes to overwrite with zeros. ; Число байтов стековой памяти для перезаписи нулями.
sodium_pad ; padded_buflen_p ; Receives the total byte length after block padding is added. ; Принимает полную длину в байтах после добавления блочного дополнения.
sodium_pad ; buf ; In/out message buffer extended with padding up to a whole number of blocks. ; Входной и выходной буфер сообщения, дополняемый до целого числа блоков.
sodium_pad ; unpadded_buflen ; Original message length in bytes before padding. ; Исходная длина сообщения в байтах до дополнения.
sodium_pad ; max_buflen ; Total writable capacity of the message buffer in bytes. ; Полная доступная для записи вместимость буфера сообщения в байтах.
sodium_(?:pad|unpad) ; blocksize ; Padding block size in bytes. ; Размер блока дополнения в байтах.
sodium_unpad ; unpadded_buflen_p ; Receives the original message length after valid padding is removed. ; Принимает исходную длину сообщения после удаления корректного дополнения.
sodium_unpad ; buf ; Padded message bytes whose trailing padding is checked. ; Байты дополненного сообщения, для которых проверяется заключительное дополнение.
sodium_unpad ; padded_buflen ; Total input byte length including the padding. ; Полная длина входа в байтах вместе с дополнением.
sodium_set_misuse_handler ; handler ; Callback invoked when libsodium detects incorrect API use requiring termination. ; Обработчик, вызываемый при обнаружении некорректного использования API, требующего завершения работы.
''')


def video_audio_rules(add):
    role_table(add, 'plmpeg', 'media:pl_mpeg', r'''
plm_(?:audio_create_with_buffer|video_create_with_buffer|create_with_buffer|demux_create) ; destroy_when_done ; Nonzero transfers responsibility for destroying the supplied input buffer to the created decoder or demuxer. ; Ненулевое значение передаёт созданному декодеру либо демультиплексору обязанность уничтожить переданный входной буфер.
plm_(?:buffer_)?create_with_file ; close_when_done ; Nonzero requests closing the supplied file handle when the owning object is destroyed. ; Ненулевое значение требует закрыть переданный файловый дескриптор при уничтожении владеющего объекта.
plm_(?:buffer_)?create_with_memory ; free_when_done ; Nonzero requests freeing the supplied, uncopied memory when the owning object is destroyed. ; Ненулевое значение требует освободить переданную без копирования память при уничтожении владеющего объекта.
plm_(?:buffer_)?create_with_memory ; bytes ; Memory containing the encoded MPEG stream, retained without copying. ; Память с закодированным MPEG-потоком, сохраняемая без копирования.
plm_(?:buffer_)?create_with_memory ; length ; Length of the encoded input stream in bytes. ; Длина закодированного входного потока в байтах.
plm_buffer_create_(?:for_appending|with_capacity) ; initial_capacity|capacity ; Initial buffer capacity in bytes before any automatic growth. ; Начальная вместимость буфера в байтах до автоматического расширения.
plm_buffer_create_with_callbacks ; load_callback ; Callback that supplies more encoded bytes when the input buffer needs them. ; Обработчик, предоставляющий дополнительные закодированные байты по запросу входного буфера.
plm_buffer_create_with_callbacks ; seek_callback ; Callback that moves the custom input source to a requested byte position. ; Обработчик перемещения пользовательского источника к заданной позиции в байтах.
plm_buffer_create_with_callbacks ; tell_callback ; Callback that reports the custom input source's current byte position. ; Обработчик получения текущей позиции пользовательского источника в байтах.
plm_buffer_create_with_callbacks ; length ; Total length in bytes of the custom input source. ; Полная длина пользовательского входного источника в байтах.
plm_(?:buffer_create_with_callbacks|buffer_set_load_callback|set_audio_decode_callback|set_video_decode_callback) ; user ; Application context passed unchanged to the installed callback. ; Контекст приложения, передаваемый установленному обработчику без изменения.
plm_buffer_set_load_callback ; fp ; Callback invoked when more encoded input bytes are required. ; Обработчик, вызываемый при необходимости дополнительных закодированных входных байтов.
plm_buffer_write ; bytes ; Encoded stream bytes to copy into the input buffer. ; Закодированные байты потока для копирования во входной буфер.
plm_buffer_write ; length ; Number of encoded bytes to append to the input buffer. ; Число закодированных байтов для добавления во входной буфер.
plm_decode ; seconds ; Playback-time increment in seconds through which audio and video are decoded. ; Приращение времени воспроизведения в секундах, до которого декодируются звук и видео.
plm_(?:audio|video)_set_time ; time ; New internal decoder timestamp in seconds. ; Новая внутренняя временная отметка декодера в секундах.
plm_demux_.* ; self ; MPEG program-stream demuxer holding its input buffer, parsed headers and current packet position. ; Демультиплексор программного MPEG-потока с входным буфером, разобранными заголовками и текущей позицией пакета.
plm_demux_(?:get_duration|get_start_time|seek) ; type ; MPEG packet stream identifier selecting the desired audio or video stream. ; Идентификатор потока MPEG-пакетов, выбирающий требуемый аудиопоток либо видеопоток.
plm_(?:demux_)?probe ; probesize ; Maximum number of encoded bytes to inspect while discovering audio and video streams. ; Максимальное число закодированных байтов для просмотра при обнаружении аудио- и видеопотоков.
plm_(?:demux_seek|seek|seek_frame) ; time ; Target playback time in seconds relative to the beginning of the stream. ; Требуемое время воспроизведения в секундах относительно начала потока.
plm_demux_seek ; force_intra ; Nonzero restricts the search to video packets containing an independently decodable intra frame. ; Ненулевое значение ограничивает поиск видеопакетами с независимо декодируемым внутрикадровым изображением.
plm_seek(?:_frame)? ; seek_exact ; Nonzero decodes up to the exact target time, while zero selects the preceding intra frame. ; Ненулевое значение декодирует до точного времени, а ноль выбирает предшествующий внутрикадровый кадр.
plm_frame_to_.* ; frame ; Decoded video frame containing dimensions and separate Y, Cr and Cb sample planes. ; Декодированный видеокадр с размерами и отдельными плоскостями отсчётов Y, Cr и Cb.
plm_frame_to_.* ; dest ; Destination for interleaved colour pixels in the channel order named by the conversion. ; Буфер для чередующихся цветовых компонентов в порядке каналов, указанном в имени преобразования.
plm_frame_to_.* ; stride ; Byte distance between the starts of consecutive destination image rows. ; Расстояние в байтах между началами последовательных строк выходного изображения.
plm_set_audio_decode_callback ; fp ; Callback receiving decoded PCM sample blocks as playback advances. ; Обработчик получения блоков декодированных PCM-отсчётов по мере воспроизведения.
plm_set_video_decode_callback ; fp ; Callback receiving decoded video frames as playback advances. ; Обработчик получения декодированных видеокадров по мере воспроизведения.
plm_set_audio_enabled ; enabled ; Nonzero enables audio decoding and zero disables it. ; Ненулевое значение включает декодирование звука, ноль выключает его.
plm_set_video_enabled ; enabled ; Nonzero enables video decoding and zero disables it. ; Ненулевое значение включает декодирование видео, ноль выключает его.
plm_set_audio_lead_time ; lead_time ; Number of seconds by which audio decoding leads the playback clock. ; Число секунд, на которое декодирование звука опережает часы воспроизведения.
plm_set_audio_stream ; stream_index ; Index from 0 to 3 selecting the audio stream to decode. ; Индекс от 0 до 3, выбирающий декодируемый аудиопоток.
plm_set_loop ; loop ; Nonzero restarts playback when the end of the stream is reached. ; Ненулевое значение повторно запускает воспроизведение при достижении конца потока.
plm_video_set_no_delay ; no_delay ; Nonzero enables low-delay decoding under the assumption that the video contains no B frames. ; Ненулевое значение включает декодирование с малой задержкой при предположении, что видео не содержит B-кадров.
''')
    role_table(add, 'cutesound', 'bundles_extra:cute_sound', r'''
cs_error_as_string ; error ; Audio-library error code whose explanatory text is requested. ; Код ошибки аудиобиблиотеки, для которого запрашивается поясняющий текст.
cs_(?:free_audio_source|get_channel_count|get_sample_count|get_sample_rate|music_crossfade|music_play|music_switch_to|play_sound) ; audio ; Loaded PCM audio source containing sample data, channel layout and sample rate. ; Загруженный источник PCM-звука с данными отсчётов, расположением каналов и частотой дискретизации.
cs_init ; play_frequency_in_Hz ; Output playback sample rate in hertz. ; Частота дискретизации выходного воспроизведения в герцах.
cs_(?:init|set_global_user_allocator_context) ; user_allocator_context ; Custom context forwarded to the application's audio-memory allocator. ; Пользовательский контекст, передаваемый выделителю памяти для звука.
cs_(?:load_.*|read_mem_.*) ; err ; Receives the error code explaining why audio loading failed. ; Принимает код ошибки, объясняющий неудачу загрузки звука.
cs_load_(?:ogg|wav)_rw ; rw|context ; SDL input-stream object used to read the encoded audio file. ; Объект входного потока SDL для чтения закодированного звукового файла.
cs_read_mem_(?:ogg|wav) ; memory ; Memory containing the encoded Ogg or WAV audio file. ; Память с закодированным звуковым файлом Ogg либо WAV.
cs_read_mem_(?:ogg|wav) ; size ; Length of the encoded audio buffer in bytes. ; Длина буфера закодированного звука в байтах.
cs_music_.* ; fade_in_time ; Duration in seconds of the fade from silence to the music volume. ; Продолжительность нарастания от тишины до громкости музыки в секундах.
cs_music_.* ; fade_out_time ; Duration in seconds of the fade from the current music volume to silence. ; Продолжительность затухания текущей громкости музыки до тишины в секундах.
cs_music_crossfade ; cross_fade_time ; Duration in seconds of overlapping fade-out of the old music and fade-in of the new music. ; Продолжительность в секундах одновременного затухания прежней и нарастания новой музыки.
cs_(?:music_set_loop|sound_set_is_looped) ; true_to_loop|true_for_looped ; True repeats the audio after its end, and false plays it once. ; Истина повторяет звук после окончания, ложь воспроизводит его один раз.
cs_(?:music_set_pitch|sound_set_pitch) ; pitch ; Playback-rate multiplier controlling pitch, with 1 preserving the original rate. ; Множитель скорости воспроизведения, управляющий высотой тона: 1 сохраняет исходную скорость.
cs_(?:music_set_time|sound_set_time) ; time_in_seconds ; Playback position in seconds from the start of the sound. ; Позиция воспроизведения в секундах от начала звука.
cs_.* ; volume_0_to_1 ; Linear volume level from 0 for silence to 1 for full volume. ; Линейный уровень громкости от 0 для тишины до 1 для полной громкости.
cs_(?:set_global_pan|sound_set_pan) ; pan_0_to_1 ; Stereo position from 0 at the left speaker to 1 at the right, with 0.5 centred. ; Стереоположение от 0 у левого динамика до 1 у правого, с центром в 0,5.
cs_(?:set_global_pause|sound_set_is_paused) ; true_for_paused ; True pauses playback and false allows it to continue. ; Истина приостанавливает воспроизведение, ложь разрешает его продолжение.
cs_on_music_finished_callback ; on_finish ; Callback invoked by the mixer when the current music finishes. ; Обработчик, вызываемый микшером после завершения текущей музыки.
cs_on_sound_finished_callback ; on_finish ; Callback invoked by the mixer with the identifier of a sound that has finished. ; Обработчик, вызываемый микшером с идентификатором завершившегося звука.
cs_on_.*_finished_callback ; udata ; Application context passed to the sound-completion callback. ; Контекст приложения, передаваемый обработчику завершения звука.
cs_play_sound ; params ; Initial sound settings: pause and loop flags, volume, pan, pitch and start time in seconds. ; Начальные настройки звука: флаги паузы и повтора, громкость, панорама, высота тона и время начала в секундах.
cs_sound_.* ; sound ; Identifier of a particular playing sound instance, distinct from the reusable audio source. ; Идентификатор конкретного воспроизводимого экземпляра звука, отдельного от повторно используемого источника.
cs_set_(?:context_ptr|global_context) ; ctx|context ; Audio-library context containing the active mixer and playback state. ; Контекст аудиобиблиотеки, содержащий действующий микшер и состояние воспроизведения.
cs_update ; dt ; Elapsed time in seconds since the previous update, used to advance music fades and transitions. ; Время в секундах после предыдущего обновления для продвижения затуханий и переходов музыки.
''')
    webp_rules(add)
    h264_rules(add)


def webp_rules(add):
    role_table(add, 'webp', 'media:libwebp', r'''
SharpYuvComputeConversionMatrix ; yuv_color_space ; YUV colour-space definition containing luma coefficients, sample depth and range. ; Определение цветового пространства YUV с коэффициентами яркости, разрядностью отсчётов и диапазоном.
SharpYuvComputeConversionMatrix ; matrix ; Destination for the calculated RGB-to-YUV conversion coefficients. ; Буфер для вычисленных коэффициентов преобразования RGB в YUV.
SharpYuvGetConversionMatrix ; matrix_type ; Identifier of the predefined YUV colour-space matrix to select. ; Идентификатор выбираемой предопределённой матрицы цветового пространства YUV.
SharpYuvOptionsInit(?:Internal)? ; yuv_matrix ; RGB-to-YUV coefficient matrix retained in the conversion options. ; Матрица коэффициентов RGB в YUV, сохраняемая в настройках преобразования.
SharpYuvOptionsInit(?:Internal)? ; options ; Destination options object initialized with the matrix and default transfer function. ; Объект настроек, инициализируемый матрицей и передаточной функцией по умолчанию.
SharpYuvOptionsInitInternal ; version ; Caller ABI version used to check compatibility with the linked SharpYuv library. ; Версия ABI вызывающего кода для проверки совместимости с подключённой библиотекой SharpYuv.
SharpYuvConvertWithOptions ; rgb_step ; Byte distance between horizontally adjacent input pixels for each RGB channel. ; Расстояние в байтах между соседними по горизонтали входными пикселями каждого RGB-канала.
SharpYuvConvertWithOptions ; rgb_stride ; Byte distance between consecutive input rows for each RGB channel. ; Расстояние в байтах между последовательными входными строками каждого RGB-канала.
SharpYuvConvertWithOptions ; rgb_bit_depth ; Bit depth of an input RGB component: 8, 10, 12 or 16 bits. ; Разрядность входной RGB-компоненты: 8, 10, 12 либо 16 бит.
SharpYuvConvertWithOptions ; yuv_bit_depth ; Bit depth of an output YUV component: 8, 10 or 12 bits. ; Разрядность выходной YUV-компоненты: 8, 10 либо 12 бит.
SharpYuvConvertWithOptions ; width ; Image width in pixels before chroma subsampling. ; Ширина изображения в пикселях до прореживания цветности.
SharpYuvConvertWithOptions ; height ; Image height in pixels before chroma subsampling. ; Высота изображения в пикселях до прореживания цветности.
SharpYuvConvertWithOptions ; options ; Conversion settings selecting the RGB-to-YUV matrix and transfer function. ; Настройки преобразования, выбирающие матрицу RGB в YUV и передаточную функцию.
WebPAnimDecoder(?:NewInternal|OptionsInit|OptionsInitInternal) ; dec_options|options ; Animation decoder settings, including output colour mode and threading choice. ; Настройки декодера анимации, включая выходной цветовой режим и использование потоков.
WebPAnimEncoder(?:NewInternal|OptionsInit|OptionsInitInternal) ; enc_options|options ; Animation encoder settings controlling loop behaviour, key frames, compression and verbosity. ; Настройки кодера анимации, управляющие повтором, ключевыми кадрами, сжатием и сообщениями.
WebP.*Internal ; version|abi_version ; Caller ABI version checked against the linked WebP library. ; Версия ABI вызывающего кода, сверяемая с подключённой библиотекой WebP.
WebPBlendAlpha ; background_rgb ; Background colour packed as a 24-bit RGB triplet for compositing transparent pixels. ; Цвет фона, упакованный в 24-битную тройку RGB, для смешивания прозрачных пикселей.
WebPConfigLosslessPreset ; level ; Lossless effort level from 0 for fastest encoding to 9 for strongest compression. ; Уровень затрат сжатия без потерь: от 0 для самого быстрого кодирования до 9 для наибольшего сжатия.
WebPConfig(?:InitInternal|Preset) ; preset ; Image-content preset used to initialize encoder parameters. ; Пресет содержимого изображения для начальной настройки кодера.
WebPConfig(?:InitInternal|Preset) ; quality ; Initial encoding quality factor for the chosen preset. ; Начальный коэффициент качества кодирования для выбранного пресета.
WebPDecode(?:ARGB|BGRA|BGR|RGBA|RGB)Into ; output_buffer ; Caller-allocated destination for decoded pixels in the function's specified channel order. ; Выделенный вызывающим кодом буфер для декодированных пикселей в порядке каналов выбранной функции.
WebP(?:Decode.*Into|INewRGB) ; output_stride ; Byte distance between consecutive rows in the output pixel buffer. ; Расстояние в байтах между последовательными строками выходного буфера пикселей.
WebP(?:DecodeYUV|IDecGetYUV|IDecGetYUVA) ; stride ; Receives the byte distance between consecutive rows of the decoded luma plane. ; Принимает расстояние в байтах между последовательными строками декодированной плоскости яркости.
WebP(?:DecodeYUV|IDecGetYUV|IDecGetYUVA) ; uv_stride ; Receives the shared byte distance between consecutive rows in the U and V chroma planes. ; Принимает общее расстояние в байтах между последовательными строками плоскостей цветности U и V.
WebP(?:DecodeYUVInto|INewYUVA?) ; luma_stride ; Byte distance between rows in the destination luma plane. ; Расстояние в байтах между строками целевой плоскости яркости.
WebPDemuxGetChunk ; fourcc ; Four-byte chunk identifier, such as ICCP, EXIF or XMP followed by a space. ; Четырёхбайтный идентификатор блока, например ICCP, EXIF либо XMP с пробелом в конце.
WebPDemuxGetChunk ; chunk_number ; One-based occurrence number of the requested chunk, or zero for its last occurrence. ; Номер вхождения требуемого блока, начиная с единицы, либо ноль для последнего вхождения.
WebPDemuxGetFrame ; frame_number ; One-based animation-frame number, or zero for the last frame. ; Номер кадра анимации, начиная с единицы, либо ноль для последнего кадра.
WebPDemuxGetI ; feature ; Container feature to query, such as canvas dimensions, loop count or format flags. ; Запрашиваемое свойство контейнера, например размеры холста, число повторов либо флаги формата.
WebPDemux(?:Internal|Partial) ; state ; Receives the demuxing state indicating header progress, complete parsing or an error. ; Принимает состояние разбора контейнера: ход чтения заголовка, завершение либо ошибку.
WebPDemuxInternal ; allow_partial ; Nonzero permits creating a demuxer from incomplete container data. ; Ненулевое значение разрешает создавать демультиплексор по неполным данным контейнера.
WebPEncode.* ; stride ; Byte distance between consecutive rows of the input pixels. ; Расстояние в байтах между последовательными строками входных пикселей.
WebPEncode.* ; quality_factor ; Lossy encoding quality from 0 to 100, with larger values retaining more detail. ; Качество сжатия с потерями от 0 до 100: большие значения сохраняют больше деталей.
WebPFree ; ptr ; Buffer allocated by a WebP allocation or decoding function to release. ; Буфер, выделенный функцией памяти либо декодирования WebP, для освобождения.
WebPGetFeatures(?:Internal)? ; features ; Receives bitstream properties such as image dimensions, alpha presence, animation and format. ; Принимает свойства потока: размеры изображения, наличие прозрачности и анимации, формат.
WebPIDecGet(?:RGB|YUV|YUVA) ; last_y ; Receives the last row reached by the incremental decoder. ; Принимает последнюю строку, достигнутую пошаговым декодером.
WebPIDecGetRGB ; stride ; Receives the byte distance between rows of the decoded RGB pixel buffer. ; Принимает расстояние в байтах между строками декодированного RGB-буфера.
WebPIDecGetYUVA ; a ; Receives the alpha-plane pointer, or a null pointer when no alpha information is present. ; Принимает указатель на плоскость прозрачности либо нулевой указатель при её отсутствии.
WebPIDecGetYUVA ; a_stride ; Receives the byte distance between rows of the alpha plane. ; Принимает расстояние в байтах между строками плоскости прозрачности.
WebPIDecodedArea ; left ; Receives the left pixel coordinate of the currently displayable rectangle. ; Принимает левую координату в пикселях области, которую уже можно отображать.
WebPIDecodedArea ; top ; Receives the top pixel coordinate of the currently displayable rectangle. ; Принимает верхнюю координату в пикселях области, которую уже можно отображать.
WebPINewRGB ; csp ; Output colour mode selecting channel order, alpha handling and sample packing. ; Выходной цветовой режим, выбирающий порядок каналов, обработку прозрачности и упаковку отсчётов.
WebPINewRGB ; output_buffer ; Optional preallocated pixel destination, or null to request internal allocation when decoding starts. ; Необязательный заранее выделенный буфер пикселей либо ноль для внутреннего выделения при начале декодирования.
WebPINewYUVA ; a ; Optional destination alpha plane, or null when no caller-provided alpha buffer is supplied. ; Необязательная выходная плоскость прозрачности либо ноль при отсутствии предоставленного буфера прозрачности.
WebPINewYUVA ; a_stride ; Byte distance between rows of the caller-provided alpha plane. ; Расстояние в байтах между строками предоставленной плоскости прозрачности.
WebPIs(?:Alpha|Premultiplied|RGB)Mode ; mode ; Colour mode tested for alpha support, premultiplied components or RGB representation. ; Цветовой режим, проверяемый на наличие прозрачности, предварительного умножения компонентов либо представления RGB.
WebPMalloc ; size ; Number of bytes to allocate for a buffer later released with WebPFree. ; Число байтов выделяемого буфера, впоследствии освобождаемого через WebPFree.
WebPMemoryWrite ; data ; Next block of encoded WebP bytes to append to the memory writer. ; Очередной блок закодированных байтов WebP для добавления в записываемый буфер памяти.
WebPMemoryWriter(?:Clear|Init) ; writer ; Memory-writer state containing the accumulated encoded buffer, its size and capacity. ; Состояние записи в память с накопленным закодированным буфером, его размером и вместимостью.
WebPMuxCreateInternal ; copy_data ; Nonzero copies the supplied WebP data, while zero allows the mux object to reference it. ; Ненулевое значение копирует переданные данные WebP, ноль разрешает объекту контейнера ссылаться на них.
WebPPictureARGBToYUVADithered ; colorspace ; Target YUV colour-space and alpha-mode selection. ; Выбор целевого цветового пространства YUV и режима прозрачности.
WebPPictureARGBToYUVADithered ; dithering ; Dither strength from 0 for none to 1 for the maximum. ; Сила дизеринга от 0 при его отсутствии до 1 при максимальной силе.
WebPPicture(?:Crop|View) ; left ; Left coordinate in source-image pixels of the requested rectangle. ; Левая координата требуемого прямоугольника в пикселях исходного изображения.
WebPPicture(?:Crop|View) ; top ; Top coordinate in source-image pixels of the requested rectangle. ; Верхняя координата требуемого прямоугольника в пикселях исходного изображения.
WebPPictureDistortion ; result ; Five output distortion values in decibels, ordered B, G, R, alpha and all channels. ; Пять выходных значений искажения в децибелах в порядке B, G, R, прозрачность и все каналы.
WebPPlaneDistortion ; src ; Source image-plane samples to compare with the reference. ; Отсчёты исходной плоскости изображения для сравнения с эталоном.
WebPPlaneDistortion ; ref ; Reference image-plane samples used by the distortion calculation. ; Отсчёты эталонной плоскости изображения для расчёта искажения.
WebPPlaneDistortion ; src_stride|ref_stride ; Byte distance between rows of the corresponding source or reference plane. ; Расстояние в байтах между строками соответствующей исходной либо эталонной плоскости.
WebPPlaneDistortion ; x_step ; Byte distance between horizontally adjacent samples in the compared planes. ; Расстояние в байтах между соседними по горизонтали отсчётами сравниваемых плоскостей.
WebPPlaneDistortion ; distortion ; Receives the raw accumulated distortion before conversion to the reporting metric. ; Принимает исходное накопленное искажение до преобразования в итоговую метрику.
WebPPlaneDistortion ; result ; Receives the refined logarithmic distortion metric. ; Принимает итоговую логарифмическую метрику искажения.
''')
    for channel, en, ru in [('r','red','красного'),('g','green','зелёного'),('b','blue','синего')]:
        add('sharp-rgb-'+channel, 'media:libwebp', 'SharpYuvConvertWithOptions', channel+'_ptr',
            f'Input {en}-channel samples, stored as 8-bit or 16-bit elements according to rgb_bit_depth.',
            f'Входные отсчёты {ru} канала в 8- либо 16-битных элементах согласно rgb_bit_depth.')
    for channel, en, ru in [('y','luma','яркости'),('u','U chroma','цветности U'),('v','V chroma','цветности V')]:
        add('sharp-yuv-'+channel, 'media:libwebp', 'SharpYuvConvertWithOptions', channel+'_ptr',
            f'Destination {en} samples, stored according to yuv_bit_depth.',
            f'Выходные отсчёты {ru}, хранимые согласно yuv_bit_depth.')
        add('sharp-stride-'+channel, 'media:libwebp', 'SharpYuvConvertWithOptions', channel+'_stride',
            f'Byte distance between rows of the output {en} plane.', f'Расстояние в байтах между строками выходной плоскости {ru}.')
    for channel in ('u','v'):
        add('webp-chroma-stride-'+channel, 'media:libwebp', 'WebP(?:DecodeYUVInto|INewYUVA?)',channel+'_stride',
            f'Byte distance between rows of the destination {channel.upper()} chroma plane.',
            f'Расстояние в байтах между строками целевой плоскости цветности {channel.upper()}.')
    for mode in ('rgb','rgba','rgbx','bgr','bgra','bgrx'):
        add('webp-in-'+mode, 'media:libwebp', 'WebP(?:Encode.*|PictureImport.*)', mode,
            f'Input pixels packed in {mode.upper()} channel order'+(', with the X component ignored.' if 'x' in mode else '.'),
            f'Входные пиксели с порядком компонентов {mode.upper()}'+('; компонент X игнорируется.' if 'x' in mode else '.'))
        add('webp-in-stride-'+mode, 'media:libwebp', 'WebPPictureImport.*', mode+'_stride',
            f'Byte distance between rows of the input {mode.upper()} pixels.',
            f'Расстояние в байтах между строками входных пикселей {mode.upper()}.')


def h264_rules(add):
    role_table(add, 'h264', 'media:h264bsd', r'''
abs ; a ; Signed integer whose absolute value is requested. ; Знаковое целое, модуль которого требуется получить.
clip ; x ; Lower bound of the permitted value interval. ; Нижняя граница разрешённого интервала значений.
clip ; y ; Upper bound of the permitted value interval. ; Верхняя граница разрешённого интервала значений.
clip ; z ; Value to clamp between the lower and upper bounds. ; Значение для ограничения нижней и верхней границами.
h264bsdActivateParamSets ; ppsId ; Picture-parameter-set identifier selecting the PPS and its associated sequence parameters. ; Идентификатор набора параметров изображения, выбирающий PPS и связанные параметры последовательности.
h264bsd(?:ActivateParamSets|MarkDecRefPic) ; isIdr ; Flag indicating an instantaneous-decoder-refresh picture that resets reference-picture dependencies. ; Флаг изображения мгновенного обновления декодера, сбрасывающего зависимости от опорных изображений.
h264bsdCheckAccessUnitBoundary ; nuNext ; Parsed NAL header of the next unit, used to determine whether a new access unit begins. ; Разобранный заголовок следующего блока NAL для определения начала новой единицы доступа.
h264bsdCheckAccessUnitBoundary ; accessUnitBoundaryFlag ; Receives whether the next NAL unit begins a new access unit. ; Принимает признак начала новой единицы доступа следующим блоком NAL.
h264bsdCheck.* ; nalUnitType ; NAL-unit category controlling which slice-header fields are present. ; Категория блока NAL, определяющая наличие полей заголовка среза.
h264bsdCheckDeltaPicOrderCnt ; picOrderPresentFlag ; Picture-parameter-set flag controlling the presence of the second picture-order-count delta. ; Флаг набора параметров изображения, определяющий наличие второй поправки порядка изображения.
h264bsdCheckDeltaPicOrderCnt ; deltaPicOrderCnt ; Receives the picture-order-count delta values peeked from the slice header. ; Принимает значения поправок порядка изображения, просмотренные в заголовке среза.
h264bsdCheckDeltaPicOrderCntBottom ; deltaPicOrderCntBottom ; Receives the bottom-field picture-order-count delta from the slice header. ; Принимает поправку порядка нижнего поля изображения из заголовка среза.
h264bsd(?:CheckFrameNum|CheckIdrPicId|InitDpb|ResetDpb) ; maxFrameNum ; Frame-number modulus defining the coded frame-number range and wraparound. ; Модуль номера кадра, определяющий диапазон кодируемых номеров и их циклический переход.
h264bsdCheckFrameNum ; frameNum ; Receives the frame number peeked from the slice header. ; Принимает номер кадра, просмотренный в заголовке среза.
h264bsdCheckGapsInFrameNum ; frameNum ; Current frame number checked for a gap relative to prior reference pictures. ; Текущий номер кадра для проверки пропуска относительно прежних опорных изображений.
h264bsdCheckGapsInFrameNum ; isRefPic ; Flag indicating whether the current picture is used as a reference. ; Флаг использования текущего изображения как опорного.
h264bsdCheckGapsInFrameNum ; gapsAllowed ; Sequence-parameter flag permitting missing frame numbers. ; Флаг параметров последовательности, разрешающий пропущенные номера кадров.
h264bsdCheckIdrPicId ; idrPicId ; Receives the instantaneous-decoder-refresh picture identifier from the slice header. ; Принимает идентификатор изображения мгновенного обновления декодера из заголовка среза.
h264bsdCheckPicOrderCntLsb ; picOrderCntLsb ; Receives the coded least-significant part of the picture-order count. ; Принимает закодированную младшую часть счётчика порядка изображения.
h264bsdCheckPpsId ; ppsId ; Receives the picture-parameter-set identifier referenced by the slice. ; Принимает идентификатор набора параметров изображения, на который ссылается срез.
h264bsdCheckPriorPicsFlag ; noOutputOfPriorPicsFlag ; Receives the flag suppressing output of pictures preceding the refresh picture. ; Принимает флаг запрета вывода изображений, предшествующих обновляющему изображению.
h264bsdCheckRedundantPicCnt ; redundantPicCnt ; Receives the redundant-picture count from the slice header. ; Принимает счётчик избыточного изображения из заголовка среза.
h264bsdClearMbLayer ; pMbLayer ; Macroblock-layer records whose per-block decoding data is cleared. ; Записи слоя макроблоков, данные декодирования которых очищаются.
h264bsdClearMbLayer ; size ; Number of bytes in the macroblock-layer memory region to clear. ; Число байтов очищаемой области памяти слоя макроблоков.
h264bsd(?:ComputeSliceGroupMap|DecodeSliceGroupMap) ; sliceGroupChangeCycle ; Slice-group change-cycle value controlling the current dynamic slice-group map. ; Значение цикла изменения групп срезов, определяющее текущую динамическую карту групп.
h264bsd(?:Conceal|DecodeMacroblockLayer) ; sliceType ; Coded slice category selecting intra/inter decoding or concealment behaviour. ; Кодированная категория среза, выбирающая внутри- либо межкадровое декодирование или скрытие ошибок.
h264bsdConvertTo.* ; width ; Width in pixels of the source YCbCr image. ; Ширина исходного изображения YCbCr в пикселях.
h264bsdConvertTo.* ; height ; Height in pixels of the source YCbCr image. ; Высота исходного изображения YCbCr в пикселях.
h264bsdConvertTo.* ; data ; Decoded planar YCbCr 4:2:0 samples to convert to the requested packed colour format. ; Декодированные плоские отсчёты YCbCr 4:2:0 для преобразования в выбранный упакованный цветовой формат.
h264bsdCountLeadingZeros ; value ; Bit pattern whose most significant zero run is counted within the selected width. ; Битовая последовательность, в которой подсчитывается начальная цепочка нулей выбранной разрядности.
h264bsdCountLeadingZeros ; length ; Number of low-order bits forming the inspected bit field, at most 32. ; Число младших битов, образующих просматриваемое поле, не более 32.
h264bsdCroppingParams ; croppingFlag ; Receives whether the active sequence parameters specify picture cropping. ; Принимает признак наличия обрезки изображения в действующих параметрах последовательности.
h264bsdCroppingParams ; left ; Receives the left cropping offset in pixels. ; Принимает смещение обрезки слева в пикселях.
h264bsdCroppingParams ; top ; Receives the top cropping offset in pixels. ; Принимает смещение обрезки сверху в пикселях.
h264bsdCroppingParams ; width ; Receives the cropped image width in pixels. ; Принимает ширину обрезанного изображения в пикселях.
h264bsdCroppingParams ; height ; Receives the cropped image height in pixels. ; Принимает высоту обрезанного изображения в пикселях.
h264bsd(?:Decode|ExtractNalUnit) ; byteStrm|pByteStream ; Encoded H.264 byte stream containing the NAL unit to read. ; Закодированный байтовый поток H.264, содержащий читаемый блок NAL.
h264bsd(?:Decode|ExtractNalUnit) ; len ; Number of encoded bytes available in the supplied stream buffer. ; Число доступных закодированных байтов в переданном буфере потока.
h264bsd(?:Decode|ExtractNalUnit) ; readBytes ; Receives the number of input bytes consumed. ; Принимает число использованных входных байтов.
h264bsd(?:Decode|MarkDecRefPic) ; picId ; Application-assigned picture identifier retained for later output. ; Присвоенный приложением идентификатор изображения, сохраняемый для последующего вывода.
h264bsdDecodeExpGolomb.* ; value ; Receives the integer decoded from the selected Exp-Golomb representation. ; Принимает целое, декодированное из выбранного представления Экспоненты — Голомба.
h264bsdDecodeExpGolombMapped ; isIntra ; Selects the intra-macroblock rather than inter-macroblock coded-block-pattern mapping. ; Выбирает таблицу кодированных блоков внутрикадрового макроблока вместо межкадрового.
h264bsdDecodeExpGolombTruncated ; greaterThanOne ; Selects Exp-Golomb decoding when the range exceeds one, or the single-bit special case otherwise. ; Выбирает декодирование Экспоненты — Голомба при диапазоне больше единицы либо специальный однобитный случай.
h264bsd(?:DecodeMacroblock|InterPrediction|IntraPrediction|Intra4x4Prediction) ; pMbLayer|mbLayer ; Parsed macroblock-layer data containing prediction modes, motion information and residual coefficients. ; Разобранные данные слоя макроблока: режимы предсказания, сведения о движении и остаточные коэффициенты.
h264bsdDecodeMacroblock ; qpY ; In/out luma quantization parameter carried from the slice and updated for the macroblock. ; Входной и выходной параметр квантования яркости, наследуемый от среза и обновляемый для макроблока.
h264bsd.* ; mbNum ; Index of the current macroblock in picture raster order. ; Индекс текущего макроблока в растровом порядке изображения.
h264bsd.* ; constrainedIntraPredFlag|constrainedIntraPred ; Nonzero prevents using inter-predicted neighbouring macroblocks for intra prediction. ; Ненулевое значение запрещает использовать соседние межкадровые макроблоки для внутрикадрового предсказания.
h264bsdDecodeMacroblockLayer ; pMbLayer ; Destination for decoded macroblock syntax, prediction data and residual coefficients. ; Структура для декодированного синтаксиса макроблока, данных предсказания и остаточных коэффициентов.
h264bsd(?:DecodeMacroblockLayer|ReorderRefPicList) ; numRefIdxActive ; Number of active reference-picture indices available to the slice. ; Число активных индексов опорных изображений, доступных срезу.
h264bsdDecodeNalUnit ; pNalUnit ; Receives the parsed NAL header, including unit type and reference-picture priority. ; Принимает разобранный заголовок NAL, включая тип блока и приоритет опорного изображения.
h264bsdDecodePicOrderCnt ; poc ; In/out state retaining prior picture-order calculations for the next picture. ; Входное и выходное состояние, сохраняющее прежние расчёты порядка для следующего изображения.
h264bsdDecodePicOrderCnt ; sliceHeader ; Current slice header containing frame number and picture-order-count fields. ; Заголовок текущего среза с номером кадра и полями счётчика порядка изображения.
h264bsd(?:DecodePicOrderCnt|DecodeSliceHeader) ; pNalUnit ; Current NAL header specifying the unit type and whether the picture is a reference. ; Текущий заголовок NAL, задающий тип блока и использование изображения как опорного.
h264bsdDecodeResidualBlockCavlc ; coeffLevel ; Destination for the decoded nonzero transform-coefficient levels. ; Буфер для декодированных уровней ненулевых коэффициентов преобразования.
h264bsdDecodeResidualBlockCavlc ; nc ; Neighbour-derived nonzero-coefficient context selecting the CAVLC coefficient-token table. ; Контекст ненулевых коэффициентов из соседних блоков для выбора таблицы токенов CAVLC.
h264bsdDecodeResidualBlockCavlc ; maxNumCoeff ; Maximum number of coefficients in the residual block being decoded. ; Максимальное число коэффициентов декодируемого остаточного блока.
h264bsdDecodeSeiMessage ; pSeiMessage ; Destination structure for supplemental enhancement information decoded from the NAL payload. ; Структура для дополнительных сведений улучшения, декодированных из содержимого NAL.
h264bsdDecodeSeiMessage ; numSliceGroups ; Number of picture slice groups used to interpret supplemental slice-group information. ; Число групп срезов изображения для разбора дополнительных сведений о группах.
h264bsdDecodeSliceData ; pSliceHeader ; Parsed current slice header determining slice type, macroblock range and decoding parameters. ; Разобранный заголовок текущего среза, задающий тип, диапазон макроблоков и параметры декодирования.
h264bsdDecodeSliceHeader ; pSliceHeader ; Destination for parsed slice-header fields and reference-picture instructions. ; Структура для разобранных полей заголовка среза и указаний об опорных изображениях.
h264bsdDecodeSliceGroupMap ; map ; Destination array assigning each picture macroblock to a slice group. ; Выходной массив, сопоставляющий каждому макроблоку изображения группу срезов.
h264bsd(?:DecodeSliceGroupMap|InitMbNeighbours) ; picWidth ; Picture width measured in macroblocks. ; Ширина изображения, измеренная в макроблоках.
h264bsdDecodeSliceGroupMap ; picHeight ; Picture height measured in macroblocks. ; Высота изображения, измеренная в макроблоках.
h264bsdDecodeVuiParameters ; pVuiParameters ; Destination for video usability information, including aspect ratio, colour, timing and buffering fields. ; Структура для сведений об использовании видео: пропорциях пикселя, цвете, времени и буферизации.
h264bsd(?:Interpolate.*|FillBlock|FillRow7) ; ref|pRef ; Reference-picture samples from which prediction or edge-extended pixels are read. ; Отсчёты опорного изображения, из которых читаются пиксели предсказания либо продолжения края.
h264bsd(?:Interpolate.*|FillBlock) ; x0 ; Integer horizontal coordinate of the requested prediction or reference block. ; Целая горизонтальная координата требуемого блока предсказания либо опорного блока.
h264bsd(?:Interpolate.*|FillBlock) ; y0 ; Integer vertical coordinate of the requested prediction or reference block. ; Целая вертикальная координата требуемого блока предсказания либо опорного блока.
h264bsd(?:Interpolate.*|FillBlock) ; width ; Width of the reference sample plane in pixels. ; Ширина опорной плоскости отсчётов в пикселях.
h264bsd(?:Interpolate.*|FillBlock) ; height ; Height of the reference sample plane in pixels. ; Высота опорной плоскости отсчётов в пикселях.
h264bsd(?:Interpolate.*|PredictSamples) ; partWidth|chromaPartWidth ; Width in samples of the predicted partition. ; Ширина предсказываемой части в отсчётах.
h264bsd(?:Interpolate.*|PredictSamples) ; partHeight|chromaPartHeight ; Height in samples of the predicted partition. ; Высота предсказываемой части в отсчётах.
h264bsdInterpolateChroma.* ; predPartChroma ; Destination for interpolated chroma samples of the predicted partition. ; Буфер для интерполированных отсчётов цветности предсказываемой части.
h264bsdInterpolateChroma.* ; xFrac ; Horizontal fractional motion offset in eighths of a chroma sample. ; Дробное горизонтальное смещение движения в восьмых долях отсчёта цветности.
h264bsdInterpolateChroma.* ; yFrac ; Vertical fractional motion offset in eighths of a chroma sample. ; Дробное вертикальное смещение движения в восьмых долях отсчёта цветности.
h264bsdInterpolate.* ; mb ; Destination macroblock buffer for interpolated luma prediction samples. ; Буфер макроблока для интерполированных отсчётов предсказания яркости.
h264bsdInterpolate.* ; horOffset ; Selects the horizontal quarter-sample position on either side of the half-sample estimate. ; Выбирает горизонтальную четверть отсчёта по одну из сторон от полуотсчётного предсказания.
h264bsdInterpolate.* ; verOffset ; Selects the vertical quarter-sample position on either side of the half-sample estimate. ; Выбирает вертикальную четверть отсчёта по одну из сторон от полуотсчётного предсказания.
h264bsdInterpolateHorVerQuarter ; horVerOffset ; Two-bit selector for the horizontal and vertical quarter-sample position. ; Двухбитный выбор горизонтального и вертикального положения четверти отсчёта.
h264bsdFillBlock ; fill ; Destination for the reference block, extended by edge pixels where necessary. ; Буфер для опорного блока, при необходимости продолженного крайними пикселями.
h264bsdFillBlock ; blockWidth ; Width in pixels of the output reference block. ; Ширина выходного опорного блока в пикселях.
h264bsdFillBlock ; blockHeight ; Height in pixels of the output reference block. ; Высота выходного опорного блока в пикселях.
h264bsdFillBlock ; fillScanLength ; Destination row length in pixels, including the distance to the next row. ; Длина выходной строки в пикселях, задающая расстояние до следующей строки.
h264bsdFillRow7 ; fill ; Destination row receiving copied samples and replicated edge pixels. ; Выходная строка для скопированных отсчётов и повторённых крайних пикселей.
h264bsdFillRow7 ; left ; Number of pixels to fill by repeating the left edge sample. ; Число пикселей, заполняемых повторением левого крайнего отсчёта.
h264bsdFillRow7 ; center ; Number of central pixels to copy from the reference row. ; Число центральных пикселей для копирования из опорной строки.
h264bsdFillRow7 ; right ; Number of pixels to fill by repeating the right edge sample. ; Число пикселей, заполняемых повторением правого крайнего отсчёта.
h264bsd(?:GetBits|FlushBits) ; numBits ; Number of bits to consume from the encoded stream. ; Число битов для потребления из закодированного потока.
h264bsdGetNeighbourMb ; neighbour ; Relative neighbour position selecting the macroblock to inspect. ; Относительное положение соседа, выбирающее просматриваемый макроблок.
h264bsdGetNeighbourPels ; above ; Destination for samples from macroblocks above the current macroblock. ; Буфер для отсчётов макроблоков над текущим макроблоком.
h264bsdGetNeighbourPels ; left ; Destination for samples from macroblocks to the left of the current macroblock. ; Буфер для отсчётов макроблоков слева от текущего макроблока.
h264bsdGetRefPicData ; index ; Index selecting a reference picture from the decoded-picture buffer. ; Индекс для выбора опорного изображения из буфера декодированных изображений.
h264bsd(?:Init|InitDpb|ResetDpb) ; noOutputReordering|noReordering ; Nonzero disables display-order reordering of decoded pictures. ; Ненулевое значение выключает переупорядочение декодированных изображений для показа.
h264bsd(?:InitDpb|ResetDpb|InitMbNeighbours|NextMbAddress) ; picSizeInMbs ; Total number of macroblocks in one picture. ; Полное число макроблоков одного изображения.
h264bsd(?:InitDpb|ResetDpb) ; numRefFrames ; Maximum number of reference pictures retained by the decoded-picture buffer. ; Максимальное число опорных изображений, сохраняемых буфером декодированных изображений.
h264bsdIntra.*Prediction ; above ; Already reconstructed upper-neighbour samples used for intra prediction. ; Уже восстановленные отсчёты верхних соседей для внутрикадрового предсказания.
h264bsdIntra.*Prediction ; left ; Already reconstructed left-neighbour samples used for intra prediction. ; Уже восстановленные отсчёты левых соседей для внутрикадрового предсказания.
h264bsd(?:Intra.*Prediction|WriteOutputBlocks) ; residual ; Residual transform blocks added to the predicted sample values. ; Остаточные блоки преобразования, добавляемые к предсказанным значениям отсчётов.
h264bsdIntraChromaPrediction ; predMode ; Chroma intra-prediction mode selecting the directional or DC predictor. ; Режим внутрикадрового предсказания цветности, выбирающий направленное либо постоянное предсказание.
h264bsd(?:DecodeMacroblock|InterPrediction|Intra.*Prediction|PredictSamples) ; data ; Macroblock sample buffer receiving reconstructed or predicted luma and chroma values. ; Буфер отсчётов макроблока для восстановленных либо предсказанных значений яркости и цветности.
h264bsdMarkDecRefPic ; mark ; Parsed reference-picture marking instructions controlling short- and long-term reference retention. ; Разобранные указания пометки опорных изображений для хранения краткосрочных и долгосрочных опор.
h264bsdMarkDecRefPic ; frameNum ; Coded frame number assigned to the reference picture. ; Кодированный номер кадра, назначенный опорному изображению.
h264bsdMarkDecRefPic ; picOrderCnt ; Picture-order count used to place the picture in display order. ; Счётчик порядка изображения для его размещения в порядке показа.
h264bsdMarkDecRefPic ; numErrMbs ; Number of erroneous macroblocks concealed in the picture. ; Число ошибочных макроблоков изображения, скрытых восстановлением.
h264bsdMarkSliceCorrupted ; firstMbInSlice ; Address of the first macroblock in the slice being marked corrupted. ; Адрес первого макроблока среза, помечаемого как повреждённый.
h264bsd(?:MbPartPredMode|NumMbPart|PredModeIntra16x16) ; mbType ; Coded macroblock type determining partitioning and prediction mode. ; Кодированный тип макроблока, определяющий разбиение и режим предсказания.
h264bsd(?:NumSubMbPart|SubMbPartMode) ; subMbType ; Coded sub-macroblock type determining its partitions and prediction mode. ; Кодированный тип подмакроблока, определяющий его части и режим предсказания.
h264bsdNeighbour4x4Block. ; blockIndex ; Index of the current 4×4 block for locating the requested neighbour. ; Индекс текущего блока 4×4 для поиска требуемого соседа.
h264bsdNextMbAddress ; pSliceGroupMap ; Map from macroblock addresses to slice-group identifiers. ; Карта соответствия адресов макроблоков идентификаторам групп срезов.
h264bsdNextMbAddress ; currMbAddr ; Current macroblock address after which the next member of the same slice group is sought. ; Текущий адрес макроблока, после которого ищется следующий участник той же группы срезов.
h264bsdNextOutputPicture.* ; picId ; Receives the application-assigned identifier of the returned picture. ; Принимает присвоенный приложением идентификатор возвращаемого изображения.
h264bsdNextOutputPicture.* ; isIdrPic ; Receives whether the returned picture is an instantaneous-decoder-refresh picture. ; Принимает признак того, что возвращаемое изображение является изображением мгновенного обновления декодера.
h264bsdNextOutputPicture.* ; numErrMbs ; Receives the number of concealed erroneous macroblocks in the returned picture. ; Принимает число скрытых ошибочных макроблоков в возвращаемом изображении.
h264bsdPredictSamples ; mv ; Motion vector selecting the reference-sample position for this partition. ; Вектор движения, выбирающий положение опорных отсчётов для этой части.
h264bsdPredictSamples ; xA ; Horizontal pixel coordinate of the current macroblock. ; Горизонтальная координата текущего макроблока в пикселях.
h264bsdPredictSamples ; yA ; Vertical pixel coordinate of the current macroblock. ; Вертикальная координата текущего макроблока в пикселях.
h264bsdPredictSamples ; partX ; Horizontal offset of the predicted partition inside the macroblock. ; Горизонтальное смещение предсказываемой части внутри макроблока.
h264bsdPredictSamples ; partY ; Vertical offset of the predicted partition inside the macroblock. ; Вертикальное смещение предсказываемой части внутри макроблока.
h264bsdProcess(?:Block|ChromaDc|LumaDc) ; data ; In/out transform coefficients replaced by inverse-scaled and transformed residual data. ; Входные и выходные коэффициенты, заменяемые остаточными данными после обратного масштабирования и преобразования.
h264bsdProcess(?:Block|ChromaDc|LumaDc) ; qp ; Quantization parameter used for inverse scaling of the residual coefficients. ; Параметр квантования для обратного масштабирования остаточных коэффициентов.
h264bsdProcessBlock ; skip ; Nonzero skips coefficient zero when its DC component is processed separately. ; Ненулевое значение пропускает нулевой коэффициент, если постоянная компонента обрабатывается отдельно.
h264bsdProcessBlock ; coeffMap ; Low 16 bits mark nonzero coefficients, with bit i corresponding to coefficient i. ; Младшие 16 битов отмечают ненулевые коэффициенты: бит i соответствует коэффициенту i.
h264bsdReorderRefPicList ; order ; Slice-header instructions specifying changes to the reference-picture list order. ; Указания заголовка среза об изменении порядка списка опорных изображений.
h264bsdReorderRefPicList ; currFrameNum ; Current coded frame number used to interpret relative reference-picture numbers. ; Текущий кодированный номер кадра для разбора относительных номеров опорных изображений.
h264bsdSampleAspectRatio ; sarWidth ; Receives the horizontal component of the sample-aspect-ratio pair. ; Принимает горизонтальную компоненту отношения сторон отсчёта.
h264bsdSampleAspectRatio ; sarHeight ; Receives the vertical component of the sample-aspect-ratio pair. ; Принимает вертикальную компоненту отношения сторон отсчёта.
h264bsd(?:WriteMacroblock|WriteOutputBlocks) ; data ; Reconstructed macroblock sample array to copy into the output picture. ; Массив восстановленных отсчётов макроблока для копирования в выходное изображение.
''')


def sljit_stc_rules(add):
    role_table(add, 'sljit', 'base:sljit', r'''
sljit_alloc_memory ; size ; Number of auxiliary bytes to allocate with the compiler's lifetime. ; Число вспомогательных байтов для выделения на время жизни компилятора.
sljit_allocate_stack ; start_size ; Initially committed stack size in bytes. ; Начальный размер обеспеченной памятью части стека в байтах.
sljit_allocate_stack ; max_size ; Maximum reserved stack size in bytes. ; Максимальный зарезервированный размер стека в байтах.
sljit_.* ; allocator_data ; Custom context forwarded to the configured compiler or stack memory allocator. ; Пользовательский контекст, передаваемый настроенному выделителю памяти компилятора либо стека.
sljit_.* ; exec_allocator_data ; Custom context forwarded to the executable-memory allocator. ; Пользовательский контекст, передаваемый выделителю исполняемой памяти.
sljit_cmp_info ; type ; Comparison condition whose native support or emulation properties are queried. ; Условие сравнения, для которого запрашивается поддержка процессором либо свойства эмуляции.
sljit_deserialize_compiler ; buffer ; Serialized compiler-state bytes to reconstruct into a compiler instance. ; Байты сериализованного состояния для восстановления экземпляра компилятора.
sljit_deserialize_compiler ; size ; Serialized input buffer length in bytes. ; Длина сериализованного входного буфера в байтах.
sljit_deserialize_compiler ; options ; Deserialization option flags controlling restoration of compiler state. ; Флаги десериализации, управляющие восстановлением состояния компилятора.
sljit_serialize_compiler ; options ; Serialization option flags selecting which compiler information to retain. ; Флаги сериализации, выбирающие сохраняемые сведения компилятора.
sljit_serialize_compiler ; size ; Receives the serialized output buffer size in bytes. ; Принимает размер сериализованного выходного буфера в байтах.
sljit_emit_aligned_label ; buffers ; Linked descriptors of read-only data blocks placed at the aligned label. ; Связанные описатели блоков данных для чтения, размещаемых у выровненной метки.
sljit_emit_atomic_(?:load|store) ; mem_reg ; General-purpose register containing the address of the atomically accessed memory. ; Регистр общего назначения с адресом памяти, к которой выполняется атомарный доступ.
sljit_emit_atomic_store ; temp_reg ; Scratch register initially holding the corresponding atomic-load value for compare-and-swap. ; Временный регистр, первоначально содержащий значение соответствующей атомарной загрузки для сравнения с обменом.
sljit_emit_atomic_store ; src_reg ; Register holding the new value to store atomically. ; Регистр с новым значением для атомарной записи.
sljit_emit_(?:call|icall|enter)|sljit_set_context ; arg_types ; Encoded return type and ordered argument types defining the generated function's calling convention. ; Кодированные тип результата и упорядоченные типы аргументов, определяющие соглашение вызова создаваемой функции.
sljit_emit_(?:call|icall) ; type ; Call-convention and call-behaviour flags for the emitted function call. ; Флаги соглашения и поведения создаваемого вызова функции.
sljit_emit_(?:cmp|fcmp|jump|ijump|select|fselect|op_flags) ; type ; Branch or selection condition, together with the operation's supported condition flags. ; Условие перехода либо выбора вместе с поддерживаемыми флагами этой операции.
sljit_emit_(?:enter)|sljit_set_context ; options ; Function-context options controlling calling convention, prologue and register handling. ; Настройки контекста функции, управляющие соглашением вызова, прологом и обращением с регистрами.
sljit_emit_enter|sljit_set_context ; scratches ; Encoded counts of scratch registers available to the generated function. ; Кодированные количества временных регистров, доступных создаваемой функции.
sljit_emit_enter|sljit_set_context ; saveds ; Encoded counts of callee-preserved registers used by the generated function. ; Кодированные количества сохраняемых вызываемой стороной регистров, используемых создаваемой функцией.
sljit_emit_enter|sljit_set_context ; local_size ; Number of bytes reserved for local data in the function's stack frame. ; Число байтов, резервируемых под локальные данные в стековом кадре функции.
sljit_emit_const ; init_value ; Initial value of the emitted constant that can later be patched. ; Начальное значение создаваемой константы, которую впоследствии можно изменить.
sljit_emit_fcopy ; freg ; Floating-point register participating in the bit-preserving transfer. ; Регистр с плавающей точкой, участвующий в передаче без изменения битов.
sljit_emit_fcopy ; reg ; Integer register or register pair participating in the bit-preserving transfer. ; Целочисленный регистр либо пара регистров, участвующие в передаче без изменения битов.
sljit_emit_fset(?:32|64) ; freg ; Floating-point destination register receiving the immediate value. ; Целевой регистр с плавающей точкой для непосредственного значения.
sljit_emit_fset(?:32|64) ; value ; Floating-point constant to load into the selected register. ; Константа с плавающей точкой для загрузки в выбранный регистр.
sljit_emit_f?mem(?:_update)? ; type ; Load/store kind, data width and supported memory-address update flags. ; Вид загрузки либо записи, разрядность данных и поддерживаемые флаги изменения адреса памяти.
sljit_emit_f?mem(?:_update)? ; freg|reg ; Register holding the value to store or receiving the value loaded from memory. ; Регистр со значением для записи либо принимающий значение из памяти.
sljit_emit_f?mem(?:_update)? ; mem ; Memory operand encoding the base register and optional index register. ; Операнд памяти, кодирующий базовый и необязательный индексный регистр.
sljit_emit_f?mem(?:_update)? ; memw ; Address displacement or index shift associated with the memory operand. ; Смещение адреса либо сдвиг индекса, связанный с операндом памяти.
sljit_emit_(?:icall|ijump|return_to) ; src ; Operand selecting the target function or continuation address. ; Операнд, задающий адрес целевой функции либо продолжения.
sljit_emit_(?:icall|ijump|return_to) ; srcw ; Immediate target address or addressing extension associated with src. ; Непосредственный целевой адрес либо расширение адресации, связанное с src.
sljit_emit_op2_shift ; shift_arg ; Immediate shift amount applied to the shifted-add operand. ; Непосредственная величина сдвига операнда сложения со сдвигом.
sljit_emit_shift_into ; src1_reg ; Register holding the first word of the combined shift. ; Регистр с первым словом составного сдвига.
sljit_emit_shift_into ; src2_reg ; Register supplying bits shifted into the first word. ; Регистр, предоставляющий биты, вдвигаемые в первое слово.
sljit_emit_shift_into ; src3 ; Operand selecting the shift amount. ; Операнд, задающий величину сдвига.
sljit_emit_shift_into ; src3w ; Immediate shift amount or addressing extension associated with src3. ; Непосредственная величина сдвига либо расширение адресации, связанное с src3.
sljit_emit_(?:select|fselect) ; src2_reg|src2_freg ; Register holding the alternative value selected when the condition is false. ; Регистр с альтернативным значением, выбираемым при ложном условии.
sljit_emit_op_custom ; instruction ; Native instruction bytes to insert into the generated code. ; Байты машинной инструкции для вставки в создаваемый код.
sljit_emit_op_custom ; size ; Number of bytes in the supplied native instruction. ; Число байтов переданной машинной инструкции.
sljit_emit_.*|sljit_get_local_base ; dst ; Destination operand encoding a register or memory location. ; Целевой операнд, кодирующий регистр либо место в памяти.
sljit_emit_.*|sljit_get_local_base ; dstw ; Address displacement or index shift associated with a memory destination. ; Смещение адреса либо сдвиг индекса, связанное с целью в памяти.
sljit_emit_.* ; dst_reg ; General-purpose destination register receiving the operation result. ; Целевой регистр общего назначения, принимающий результат операции.
sljit_emit_.* ; dst_freg ; Floating-point destination register receiving the operation result. ; Целевой регистр с плавающей точкой, принимающий результат операции.
sljit_emit_.* ; src ; Source operand encoding a register, immediate value or memory location. ; Исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти.
sljit_emit_.* ; srcw ; Immediate value, memory displacement or index shift associated with src. ; Непосредственное значение, смещение памяти либо сдвиг индекса, связанное с src.
sljit_emit_.* ; src1 ; First source operand encoding a register, immediate value or memory location. ; Первый исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти.
sljit_emit_.* ; src1w ; Immediate value or addressing extension associated with the first source operand. ; Непосредственное значение либо расширение адресации первого исходного операнда.
sljit_emit_.* ; src2 ; Second source operand encoding a register, immediate value or memory location. ; Второй исходный операнд, кодирующий регистр, непосредственное значение либо место в памяти.
sljit_emit_.* ; src2w ; Immediate value or addressing extension associated with the second source operand. ; Непосредственное значение либо расширение адресации второго исходного операнда.
sljit_emit_.* ; op ; SLJIT opcode combined with supported operand-width and result-flag modifiers. ; Код операции SLJIT вместе с поддерживаемыми модификаторами разрядности операндов и флагов результата.
sljit_emit_simd_.* ; type ; SIMD operation flags selecting vector width, element width and operation-specific modes. ; Флаги SIMD-операции, выбирающие ширину вектора, ширину элемента и режимы конкретной операции.
sljit_emit_simd_(?:mov|lane_mov) ; vreg ; Vector register loaded or stored according to the operation's direction flag. ; Векторный регистр, загружаемый либо записываемый согласно флагу направления операции.
sljit_emit_simd_(?:extend|replicate|lane_replicate) ; vreg ; Vector destination register receiving widened or replicated elements. ; Целевой векторный регистр для расширенных либо повторённых элементов.
sljit_emit_simd_sign ; vreg ; Source vector whose element sign bits are collected. ; Исходный вектор, из элементов которого собираются знаковые биты.
sljit_emit_simd_op2 ; dst_vreg ; Vector destination register receiving the SIMD result. ; Целевой векторный регистр, принимающий результат SIMD.
sljit_emit_simd_op2 ; src1_vreg ; First vector source register for the SIMD operation. ; Первый исходный векторный регистр SIMD-операции.
sljit_emit_simd_lane_mov ; lane_index ; Zero-based index of the vector lane being transferred. ; Индекс передаваемого элемента вектора, начиная с нуля.
sljit_emit_simd_lane_replicate ; src_lane_index ; Zero-based source lane whose value is broadcast to all destination lanes. ; Индекс исходного элемента, начиная с нуля, значение которого повторяется во всех целевых элементах.
sljit_emit_simd_(?:mov|lane_mov) ; srcdst ; Register or memory operand used as source or destination according to the load/store flag. ; Операнд регистра либо памяти, используемый как источник либо цель согласно флагу загрузки или записи.
sljit_emit_simd_(?:mov|lane_mov) ; srcdstw ; Immediate value or addressing extension for the transfer operand. ; Непосредственное значение либо расширение адресации операнда передачи.
sljit_free_code ; code ; Generated executable code allocation to release. ; Блок созданного исполняемого кода для освобождения.
sljit_(?:free_stack|stack_resize) ; stack ; Growable stack descriptor containing the current and reserved address ranges. ; Описатель расширяемого стека с текущим и зарезервированным диапазонами адресов.
sljit_generate_code ; options ; Code-generation flags controlling executable allocation and supported generation options. ; Флаги генерации кода, управляющие исполняемой памятью и поддерживаемыми настройками генерации.
sljit_get_(?:const_addr|next_const) ; const_ ; Emitted patchable-constant descriptor whose code address or next list entry is requested. ; Описатель созданной изменяемой константы, для которой запрашивается адрес кода либо следующая запись списка.
sljit_get_local_base ; offset ; Byte offset relative to the generated function's local-stack base. ; Смещение в байтах относительно базы локального стека создаваемой функции.
sljit_get_register_index ; type ; Register class: general-purpose, floating-point or a supported SIMD width. ; Класс регистра: общего назначения, с плавающей точкой либо поддерживаемой ширины SIMD.
sljit_get_register_index ; reg ; Abstract SLJIT register identifier to translate to a native register number. ; Абстрактный идентификатор регистра SLJIT для преобразования в номер машинного регистра.
sljit_has_cpu_feature ; feature_type ; CPU capability identifier whose availability is queried. ; Идентификатор возможности процессора, наличие которой запрашивается.
sljit_read_only_buffer_.* ; addr ; Address of the generated read-only data region whose write access is changed. ; Адрес созданной области данных для чтения, режим записи которой изменяется.
sljit_read_only_buffer_.* ; size ; Length in bytes of the data region whose write access is changed. ; Длина в байтах области данных, режим записи которой изменяется.
sljit_.* ; executable_offset ; Address difference between the writable and executable mappings of generated code. ; Разность адресов отображений созданного кода для записи и исполнения.
sljit_set_const ; addr ; Address of the emitted constant patch site. ; Адрес места изменения созданной константы.
sljit_set_const ; op ; Original move opcode used when the patchable constant was emitted. ; Исходный код операции переноса, использованный при создании изменяемой константы.
sljit_set_const ; new_constant ; Replacement value to write into the generated constant instruction. ; Новое значение для записи в созданную инструкцию константы.
sljit_set_current_flags ; current_flags ; Description of the current condition flags after custom or externally tracked instructions. ; Описание текущих флагов условий после пользовательских либо отдельно отслеживаемых инструкций.
sljit_set_function_context ; func_ptr ; Receives a callable function pointer backed by the supplied context descriptor. ; Принимает вызываемый указатель функции, основанный на переданном описателе контекста.
sljit_set_function_context ; context ; Function-context descriptor receiving the entry address and architecture-specific context registers. ; Описатель контекста функции для адреса входа и архитектурных регистров контекста.
sljit_set_function_context ; addr ; Generated code entry address to place in the function descriptor. ; Адрес входа созданного кода для помещения в описатель функции.
sljit_set_function_context ; func ; Existing function supplying the architecture-specific execution context. ; Существующая функция, предоставляющая архитектурный контекст исполнения.
sljit_set_jump_addr ; addr ; Address of the emitted jump or call patch site. ; Адрес места изменения созданного перехода либо вызова.
sljit_set_jump_addr ; new_target ; Replacement jump or call destination address. ; Новый целевой адрес перехода либо вызова.
sljit_set_target ; target ; Absolute target address assigned to the emitted jump or address reference. ; Абсолютный целевой адрес, назначаемый созданному переходу либо ссылке на адрес.
sljit_stack_resize ; new_start ; Requested new lower address of the committed stack region. ; Требуемый новый нижний адрес обеспеченной памятью области стека.
sljit_stack_resize ; extra_allocation ; Additional bytes to commit beyond the requested minimum when extending the stack. ; Дополнительные байты для выделения сверх запрошенного минимума при расширении стека.
''')
    role_table(add, 'stc', 'base:stc', r'''
GetSystemTimeAsFileTime ; arg1 ; Destination for the Windows system time in FILETIME representation. ; Структура для системного времени Windows в представлении FILETIME.
Sleep ; arg1 ; Time interval in milliseconds for which the current thread yields execution. ; Интервал в миллисекундах, на который текущий поток уступает исполнение.
c_(?:basehash_n|hash_n) ; key ; Input bytes whose hash is calculated. ; Входные байты, хеш которых вычисляется.
c_(?:basehash_n|hash_n) ; len ; Number of input bytes included in the hash. ; Число входных байтов, включаемых в хеш.
c_next_pow2 ; n ; Integer capacity rounded up to a power of two. ; Целая вместимость, округляемая вверх до степени двойки.
c_popcount ; x ; Integer word whose set bits are counted. ; Целое слово, единичные биты которого подсчитываются.
c_strnstrn ; slen ; Length in bytes of the bounded text being searched. ; Длина в байтах ограниченного текста, в котором выполняется поиск.
c_strnstrn ; needle ; Byte sequence to locate within the bounded text. ; Байтовая последовательность для поиска в ограниченном тексте.
c_strnstrn ; nlen ; Length in bytes of the searched-for sequence. ; Длина искомой последовательности в байтах.
cbits_(?:drop|move|resize|set_all|set_pattern|size|take|copy) ; self ; Dynamic bit-array state containing its allocated words and logical bit count. ; Состояние динамического битового массива с выделенными словами и логическим числом битов.
cbits_(?:clone|copy) ; other ; Source bit array whose contents are copied. ; Исходный битовый массив, содержимое которого копируется.
cbits_take ; other ; Bit array whose owned storage is transferred to the destination. ; Битовый массив, владение памятью которого передаётся целевому объекту.
cbits_(?:resize|with_pattern|with_size) ; size ; Logical number of bits in the resulting bit array. ; Логическое число битов получаемого битового массива.
cbits_(?:resize|with_size) ; value ; Initial value assigned to newly created bits. ; Начальное значение, назначаемое вновь создаваемым битам.
cbits_set_all ; value ; Boolean value written to every bit in the array. ; Логическое значение, записываемое во все биты массива.
cbits_(?:set_pattern|with_pattern) ; pattern ; Machine-word bit pattern repeated across the bit-array storage. ; Битовый узор машинного слова, повторяемый по памяти битового массива.
cco_.* ; tm ; Coroutine timer state retaining the start time and requested duration. ; Состояние таймера сопрограммы с временем начала и заданной длительностью.
cco_(?:make_timer_sec|sleep_sec|start_timer_sec) ; sec ; Requested timer or sleep duration in seconds. ; Требуемая длительность таймера либо ожидания в секундах.
cco_taskrunner ; co ; Coroutine task-runner state retaining the active task and scheduler progress. ; Состояние исполнителя задач сопрограмм с активной задачей и ходом планирования.
coption_get ; argc ; Number of command-line entries in argv. ; Число элементов командной строки в argv.
coption_get ; argv ; Command-line argument strings scanned for options. ; Строки аргументов командной строки, просматриваемые в поиске параметров.
coption_get ; shortopts ; Short-option specification, including markers for required or optional option values. ; Описание коротких параметров с отметками обязательных либо необязательных значений.
coption_get ; longopts ; Long-option descriptor array containing names, value requirements and returned option codes. ; Массив описаний длинных параметров с именами, требованиями к значениям и возвращаемыми кодами.
coption_permute_ ; argv ; In/out argument-pointer array in which one entry is moved left while intervening entries shift right. ; Входной и выходной массив указателей аргументов, в котором один элемент переносится влево, а промежуточные сдвигаются вправо.
coption_permute_ ; j ; Index of the argument entry moved to the left. ; Индекс элемента аргументов, перемещаемого влево.
coption_permute_ ; n ; Number of positions by which argv[j] is moved to the left. ; Число позиций, на которое argv[j] перемещается влево.
crand(?:32|64)_make_uniform ; low ; Inclusive lower bound of the uniform integer distribution. ; Включённая нижняя граница равномерного целочисленного распределения.
crand(?:32|64)_make_uniform ; high ; Inclusive upper bound of the uniform integer distribution. ; Включённая верхняя граница равномерного целочисленного распределения.
crand(?:32|64)_.* ; rng ; Mutable random-generator state advanced when values are drawn. ; Изменяемое состояние генератора случайных чисел, продвигаемое при извлечении значений.
crand(?:32|64)_.* ; stream ; Sequence selector distinguishing independent random-generator streams. ; Выбор последовательности, различающий независимые потоки генератора случайных чисел.
crand(?:32|64)_uniform(?:_r)? ; d ; Prepared uniform-distribution parameters containing the integer interval and sampling factors. ; Подготовленные параметры равномерного распределения с целочисленным интервалом и коэффициентами выборки.
crand64_normal(?:_r)? ; d ; Normal-distribution state containing mean, deviation and any cached sample. ; Состояние нормального распределения со средним, отклонением и возможным сохранённым отсчётом.
cregex_.* ; re ; Regular-expression object containing the compiled pattern and capture-group metadata. ; Объект регулярного выражения со скомпилированным шаблоном и сведениями о группах захвата.
cregex_.* ; pattern ; Regular-expression text to compile for matching or replacement. ; Текст регулярного выражения для компиляции и поиска либо замены.
cregex_.* ; input ; Text or bounded string view searched for regular-expression matches. ; Текст либо ограниченный строковый срез для поиска совпадений регулярного выражения.
cregex_match_next(?:_sv)? ; match ; In/out match views retaining the previous match and receiving the next match and capture groups. ; Входные и выходные срезы совпадений, сохраняющие прежнее совпадение и принимающие следующее вместе с группами захвата.
cregex_match(?:_aio|_pro|_sv)? ; match ; Output string-view array for the whole match and captured groups. ; Выходной массив строковых срезов для полного совпадения и захваченных групп.
cregex_(?:compile_pro|make) ; cflags ; Pattern-compilation flags such as case-insensitive or dot-matches-newline behaviour. ; Флаги компиляции шаблона, например игнорирование регистра либо совпадение точки с переводом строки.
cregex_match_pro ; mflags ; Match-search flags controlling how the compiled expression is applied. ; Флаги поиска совпадений, управляющие применением скомпилированного выражения.
cregex_replace.* ; replace ; Replacement template inserted for a match, including supported capture references. ; Шаблон замены, вставляемый вместо совпадения, включая поддерживаемые ссылки на группы.
cregex_replace.* ; count ; Maximum number of matches to replace. ; Максимальное число заменяемых совпадений.
cregex_replace.* ; transform ; Optional callback converting a captured group into replacement text in the supplied result string. ; Необязательный обработчик преобразования захваченной группы в текст замены в переданной результирующей строке.
cregex_replace_pro ; rflags ; Replacement flags controlling match iteration and output construction. ; Флаги замены, управляющие перебором совпадений и построением результата.
cregex_replace_aio_pro ; crflags ; Combined pattern-compilation and replacement option flags. ; Объединённые флаги компиляции шаблона и настроек замены.
(?:csview|zsview)_.* ; self ; String-view descriptor containing a borrowed character pointer and byte length. ; Описатель строкового среза с заимствованным указателем символов и длиной в байтах.
(?:csview|zsview)_.* ; sv|zs ; Borrowed text view containing the characters and explicit byte length to inspect or slice. ; Заимствованный текстовый срез с символами и явной длиной в байтах для просмотра либо выделения части.
(?:csview|zsview)_(?:cmp|eq|icmp|ieq) ; x|y ; One of the two borrowed string views being compared. ; Один из двух сравниваемых заимствованных строковых срезов.
csview_i?equals_sv ; sv1|sv2 ; One of the two string views checked for equality. ; Один из двух строковых срезов, проверяемых на равенство.
csview_find_sv ; search ; Bounded text sequence to locate within the source view. ; Ограниченная текстовая последовательность для поиска в исходном срезе.
zsview_find ; search ; Zero-terminated substring to locate within the source view. ; Подстрока с завершающим нулём для поиска в исходном срезе.
(?:csview|zsview)_(?:advance|next) ; it ; UTF-8 iterator retaining the current character view and end position. ; Итератор UTF-8, сохраняющий срез текущего символа и конечную позицию.
(?:csview|zsview)_advance ; u8pos ; Signed number of Unicode code points by which to advance the iterator. ; Знаковое число кодовых точек Unicode, на которое перемещается итератор.
(?:csview|zsview)_u8_.* ; u8pos ; Starting position counted in Unicode code points. ; Начальная позиция, отсчитываемая в кодовых точках Unicode.
(?:csview|zsview)_u8_.* ; u8len ; Number of Unicode code points to include in the resulting view. ; Число кодовых точек Unicode, включаемых в получаемый срез.
csview_slice ; p1 ; Inclusive starting byte offset of the slice. ; Включённое начальное смещение среза в байтах.
csview_slice ; p2 ; Exclusive ending byte offset of the slice. ; Исключённое конечное смещение среза в байтах.
(?:csview|zsview)_(?:subview|subview_pro|from_pos) ; pos ; Starting byte offset of the requested view. ; Начальное смещение требуемого среза в байтах.
(?:csview|zsview)_(?:subview|subview_pro|tail|with_n) ; len|n ; Length in bytes of the requested text view. ; Длина требуемого текстового среза в байтах.
csview_token ; sep ; Text separator delimiting successive tokens. ; Текстовый разделитель последовательных токенов.
csview_token ; pos ; In/out byte offset indicating where the next token scan begins. ; Входное и выходное смещение в байтах, задающее начало поиска следующего токена.
''')


def gb_rules(add):
    role_table(add, 'gb', 'bundles_extra:gb', r'''
gb_(?:adler32|crc32|crc64|fnv32a?|fnv64a?|murmur32(?:_seed)?|murmur64(?:_seed)?) ; data ; Input byte sequence used to calculate the checksum or hash. ; Входная байтовая последовательность для вычисления контрольной суммы либо хеша.
gb_(?:adler32|crc32|crc64|fnv32a?|fnv64a?|murmur32(?:_seed)?|murmur64(?:_seed)?) ; len ; Number of input bytes included in the checksum or hash. ; Число входных байтов, включаемых в контрольную сумму либо хеш.
gb_affinity_.* ; a ; CPU-affinity descriptor mapping processor cores to their hardware threads. ; Описатель привязки к процессору, сопоставляющий ядра аппаратным потокам.
gb_affinity_.* ; core ; Processor-core index within the discovered CPU topology. ; Индекс процессорного ядра в обнаруженной топологии процессора.
gb_affinity_set ; thread ; Hardware-thread index within the selected processor core. ; Индекс аппаратного потока внутри выбранного процессорного ядра.
gb_align_forward ; ptr ; Address to round forward to the requested alignment boundary. ; Адрес для округления вперёд до требуемой границы выравнивания.
gb_alloc(?:_align|_copy|_copy_align)? ; size ; Number of payload bytes to allocate or copy into the allocation. ; Число байтов данных для выделения либо копирования в выделенный блок.
gb_alloc_str_len ; len ; Number of string bytes to copy before appending a terminating zero. ; Число копируемых байтов строки перед добавлением завершающего нуля.
gb_allocation_header ; data ; User-data address whose preceding allocation metadata is requested. ; Адрес пользовательских данных, для которого запрашиваются предшествующие метаданные выделения.
gb_allocation_header_fill ; header ; Allocation-header storage receiving block-size and alignment bookkeeping. ; Память заголовка выделения для учёта размера блока и выравнивания.
gb_allocation_header_fill ; data ; Aligned payload address associated with the allocation header. ; Выровненный адрес данных, связанный с заголовком выделения.
gb_allocation_header_fill ; size ; Block-size bookkeeping value stored in the allocation header, in bytes. ; Учётное значение размера блока, сохраняемое в заголовке выделения, в байтах.
gb_.*_allocator_proc ; allocator_data ; State of the selected arena, pool, free-list, scratch or heap allocator. ; Состояние выбранного выделителя арены, пула, списка свободных блоков, временной памяти либо кучи.
gb_.*_allocator_proc ; type ; Allocation operation selector: allocate, free, free-all or resize. ; Выбор операции памяти: выделение, освобождение, освобождение всех блоков либо изменение размера.
gb_.*_allocator_proc ; size ; Requested allocation or resized payload length in bytes. ; Требуемая длина выделяемых либо изменяемых данных в байтах.
gb_.*_allocator_proc ; old_memory ; Existing allocation passed to a free or resize operation. ; Существующий выделенный блок, передаваемый операции освобождения либо изменения размера.
gb_.*_allocator_proc ; old_size ; Previous payload length in bytes for the existing allocation. ; Прежняя длина данных существующего выделенного блока в байтах.
gb_.*_allocator_proc ; flags ; Allocation flags, including whether newly allocated memory should be cleared. ; Флаги выделения, включая необходимость очистки вновь выделенной памяти.
gb_(?:arena_init.*|free_list_init.*|scratch_memory_init) ; size ; Byte capacity of the backing memory region. ; Вместимость опорной области памяти в байтах.
gb_(?:arena_init_from_memory|free_list_init|scratch_memory_init) ; start ; Start of the caller-provided memory region used as allocator storage. ; Начало предоставленной вызывающим кодом области, используемой выделителем памяти.
gb_assert_handler ; prefix ; Diagnostic prefix identifying the assertion category. ; Начальная часть диагностики, обозначающая категорию проверки.
gb_assert_handler ; condition ; Source text of the condition that failed the assertion. ; Исходный текст условия, не прошедшего проверку.
gb_assert_handler ; file ; Source-file path at which the assertion failed. ; Путь исходного файла, в котором не прошла проверка.
gb_assert_handler ; line ; Source line number at which the assertion failed. ; Номер строки исходного файла, в которой не прошла проверка.
gb_assert_handler ; msg ; Additional formatted explanation of the failed assertion. ; Дополнительное форматированное пояснение неудачной проверки.
gb_atomic.*_compare_exchange ; expected ; Expected old value whose equality permits the atomic replacement. ; Ожидаемое прежнее значение, равенство которому разрешает атомарную замену.
gb_atomic.*_(?:compare_exchange|exchanged) ; desired ; New value written by the atomic exchange when its condition is satisfied. ; Новое значение, записываемое атомарным обменом при выполнении его условия.
gb_atomic.*_fetch_add ; operand ; Value added atomically to the stored value. ; Значение, атомарно прибавляемое к хранимому значению.
gb_atomic.*_fetch_and ; operand ; Bit mask combined atomically with the stored value using AND. ; Битовая маска, атомарно объединяемая с хранимым значением операцией И.
gb_atomic.*_fetch_or ; operand ; Bit mask combined atomically with the stored value using OR. ; Битовая маска, атомарно объединяемая с хранимым значением операцией ИЛИ.
gb_atomic.*_spin_lock ; time_out ; Retry-count limit for acquiring the spin lock, with a negative value allowing unlimited retries. ; Предел числа повторов захвата спин-блокировки, отрицательное значение разрешает неограниченные повторы.
gb_atomic.*_store ; value ; New value to write atomically. ; Новое значение для атомарной записи.
gb_(?:binary_search|reverse|shuffle|sort) ; base ; First element of the array being searched or rearranged. ; Первый элемент просматриваемого либо переставляемого массива.
gb_(?:binary_search|reverse|shuffle|sort) ; count ; Number of elements in the array. ; Число элементов массива.
gb_(?:binary_search|reverse|shuffle|sort) ; size ; Size of one array element in bytes. ; Размер одного элемента массива в байтах.
gb_(?:binary_search|sort) ; compare_proc ; Element-comparison callback returning ordering information. ; Обработчик сравнения элементов, возвращающий сведения об их порядке.
gb_binary_search ; key ; Search key compared with sorted array elements. ; Ключ поиска, сравниваемый с элементами упорядоченного массива.
gb_char_(?:first|last)_occurence ; c ; Character whose occurrence is sought in the input string. ; Символ, вхождение которого ищется во входной строке.
gb_char_(?:is_.*|to_.*)|gb_(?:hex_)?digit_to_int ; c ; Character whose classification or converted value is requested. ; Символ, для которого запрашивается категория либо преобразованное значение.
gb_count_set_bits ; mask ; Integer bit mask whose one bits are counted. ; Целочисленная битовая маска, единичные биты которой подсчитываются.
gb_(?:default_resize_align|resize|resize_align) ; ptr ; Existing allocated block to resize while preserving its contents. ; Существующий выделенный блок для изменения размера с сохранением содержимого.
gb_(?:default_resize_align|resize|resize_align) ; old_size ; Previous block size in bytes. ; Прежний размер блока в байтах.
gb_(?:default_resize_align|resize|resize_align) ; new_size ; Requested new block size in bytes. ; Требуемый новый размер блока в байтах.
gb_dll_load ; filepath ; Filesystem path of the shared library to load. ; Путь файловой системы к загружаемой динамической библиотеке.
gb_dll_(?:proc_address|unload) ; dll ; Loaded shared-library handle used for symbol lookup or unloading. ; Дескриптор загруженной динамической библиотеки для поиска символа либо выгрузки.
gb_dll_proc_address ; proc_name ; Exported symbol name whose function address is requested. ; Имя экспортируемого символа, адрес функции которого запрашивается.
gb_endian_swap.* ; i ; Integer value whose byte order is reversed. ; Целое значение, порядок байтов которого обращается.
gb_exit ; code ; Process termination status returned to the operating system. ; Код завершения процесса, возвращаемый операционной системе.
gb_file_(?:copy|move) ; existing_filename ; Path of the existing source file. ; Путь существующего исходного файла.
gb_file_(?:copy|move) ; new_filename ; Destination path for the copied or moved file. ; Целевой путь копируемого либо перемещаемого файла.
gb_file_copy ; fail_if_exists ; Nonzero rejects copying when the destination already exists. ; Ненулевое значение запрещает копирование при уже существующем целевом файле.
gb_file_(?:exists|last_write_time|read_contents) ; filepath ; Filesystem path of the file to inspect or read. ; Путь файловой системы к просматриваемому либо читаемому файлу.
gb_file_free_contents ; fc ; Whole-file buffer descriptor retaining its allocation and byte length. ; Описатель буфера полного файла с выделенной памятью и длиной в байтах.
gb_file_get_standard ; std ; Standard stream selector for input, output or error output. ; Выбор стандартного потока ввода, вывода либо вывода ошибок.
gb_file_new ; fd ; Native file descriptor wrapped by the gb file object. ; Системный файловый дескриптор, оборачиваемый файловым объектом gb.
gb_file_new ; ops ; File-operation callbacks implementing reading, writing, seeking and closing. ; Обработчики файловых операций чтения, записи, перемещения и закрытия.
gb_file_open_mode ; mode ; File-opening mode specifying read, write and append access. ; Режим открытия файла, задающий доступ для чтения, записи и добавления.
gb_file_read.* ; buffer ; Destination for bytes read from the file. ; Буфер для байтов, прочитанных из файла.
gb_file_write.* ; buffer ; Input bytes to write to the file. ; Входные байты для записи в файл.
gb_file_(?:read|write)(?:_at(?:_check)?)? ; size ; Requested byte count for the file transfer. ; Требуемое число байтов файловой передачи.
gb_file_(?:read_at.*|write_at.*|seek) ; offset ; Byte position in the file at which the operation starts. ; Позиция в байтах внутри файла, с которой начинается операция.
gb_file_read_at_check ; bytes_read ; Receives the number of bytes actually read. ; Принимает число фактически прочитанных байтов.
gb_file_write_at_check ; bytes_written ; Receives the number of bytes actually written. ; Принимает число фактически записанных байтов.
gb_file_read_contents ; zero_terminate ; Nonzero appends a zero byte to the loaded file buffer for string use. ; Ненулевое значение добавляет нулевой байт к загруженному файлу для использования как строки.
gb_file_truncate ; size ; Requested new file length in bytes. ; Требуемая новая длина файла в байтах.
gb_free ; ptr ; Allocation owned by the selected allocator to release. ; Блок памяти выбранного выделителя для освобождения.
gb_free_list_.* ; fl ; Free-list allocator state containing available blocks and allocation accounting. ; Состояние выделителя со списком свободных блоков и учётом выделений.
gb_[iu]64_to_str ; value ; Integer to format as a textual number. ; Целое для форматирования в текстовое число.
gb_[iu]64_to_str|gb_str_to_[iu]64 ; base ; Numeral radix used for integer formatting or parsing. ; Основание системы счисления для форматирования либо разбора целого.
gb_ini_error_string ; err ; INI parser error value whose explanatory text is requested. ; Значение ошибки разбора INI, для которого запрашивается поясняющий текст.
gb_ini_parse(?:_file)? ; handler_func ; Callback receiving each parsed INI section, key and value. ; Обработчик получения разобранных раздела, ключа и значения INI.
gb_ini_parse(?:_file)? ; data ; Application context passed to the INI entry callback. ; Контекст приложения, передаваемый обработчику записей INI.
gb_is_power_of_two ; x ; Integer tested for being a positive power of two. ; Целое, проверяемое на положительную степень двойки.
gb_key_state_update ; s ; Key-state record retaining current press and transition flags. ; Запись состояния клавиши с текущим нажатием и флагами переходов.
gb_key_state_update ; is_down ; Current physical key state, true when pressed. ; Текущее физическое состояние клавиши: истина при нажатии.
gb_memr?chr ; data ; Memory range searched for the requested byte. ; Область памяти, в которой ищется требуемый байт.
gb_memr?chr ; byte_value ; Byte value sought in the memory range. ; Значение байта, искомое в области памяти.
gb_memset ; data ; Destination memory range to fill with one repeated byte. ; Целевая область памяти для заполнения повторяющимся байтом.
gb_memset ; byte_value ; Byte value copied into every destination position. ; Значение байта, записываемое в каждую позицию цели.
gb_memcompare ; s1|s2 ; One of the two memory ranges compared byte by byte. ; Одна из двух побайтно сравниваемых областей памяти.
gb_memswap ; i|j ; One of the two memory regions whose contents are exchanged. ; Одна из двух областей памяти, содержимое которых обменивается.
gb_(?:mem.*|zero_size) ; size ; Number of bytes in the memory operation. ; Число байтов операции с памятью.
gb_platform_init_with_.* ; window_title ; Initial window-title text. ; Начальный текст заголовка окна.
gb_platform_init_with_.*|gb_video_mode ; width ; Requested display or window width in pixels. ; Требуемая ширина экрана либо окна в пикселях.
gb_platform_init_with_.*|gb_video_mode ; height ; Requested display or window height in pixels. ; Требуемая высота экрана либо окна в пикселях.
gb_platform_init_with_.* ; window_flags ; Window-creation flags selecting visibility, decoration and display behaviour. ; Флаги создания окна, выбирающие видимость, оформление и поведение отображения.
gb_platform_init_with_opengl ; major ; Major version of the requested OpenGL context. ; Основной номер требуемой версии контекста OpenGL.
gb_platform_init_with_opengl ; minor ; Minor version of the requested OpenGL context. ; Дополнительный номер требуемой версии контекста OpenGL.
gb_platform_init_with_opengl ; core ; Nonzero requests an OpenGL core-profile context. ; Ненулевое значение запрашивает основной профиль контекста OpenGL.
gb_platform_init_with_opengl ; compatible ; Nonzero requests an OpenGL compatibility-profile context. ; Ненулевое значение запрашивает профиль совместимости контекста OpenGL.
gb_platform_set_controller_vibration ; index ; Controller index whose vibration motors are adjusted. ; Индекс контроллера, вибромоторы которого настраиваются.
gb_platform_set_controller_vibration ; left_motor ; Requested normalized vibration strength for the left motor. ; Требуемая нормированная сила вибрации левого мотора.
gb_platform_set_controller_vibration ; right_motor ; Requested normalized vibration strength for the right motor. ; Требуемая нормированная сила вибрации правого мотора.
gb_platform_set_mouse_position ; x ; Horizontal mouse position in window-client pixels. ; Горизонтальная позиция мыши в пикселях клиентской области окна.
gb_platform_set_mouse_position ; y ; Vertical mouse position in window-client pixels. ; Вертикальная позиция мыши в пикселях клиентской области окна.
gb_platform_set_window_position ; x ; Horizontal screen position of the window. ; Горизонтальная позиция окна на экране.
gb_platform_set_window_position ; y ; Vertical screen position of the window. ; Вертикальная позиция окна на экране.
gb_platform_show_cursor ; show ; Nonzero shows the mouse cursor and zero hides it. ; Ненулевое значение показывает курсор мыши, ноль скрывает его.
gb_platform_toggle_fullscreen ; fullscreen_desktop ; Selects desktop-sized borderless fullscreen behaviour when enabling fullscreen. ; Выбирает полноэкранный режим без рамки с размером рабочего стола при его включении.
gb_pointer_(?:add|add_const|sub|sub_const) ; ptr ; Base address to which a byte displacement is added or from which it is subtracted. ; Базовый адрес, к которому добавляется либо из которого вычитается байтовое смещение.
gb_pointer_diff ; begin ; Starting address of the byte-distance calculation. ; Начальный адрес расчёта расстояния в байтах.
gb_pointer_diff ; end ; Ending address of the byte-distance calculation. ; Конечный адрес расчёта расстояния в байтах.
gb_pool_init(?:_align)? ; num_blocks ; Number of fixed-size blocks reserved in the pool. ; Число блоков фиксированного размера, резервируемых в пуле.
gb_pool_init(?:_align)? ; block_size ; Payload size of one pool block in bytes. ; Размер данных одного блока пула в байтах.
gb_pool_init_align ; block_align ; Required address alignment of each pool block in bytes. ; Требуемое выравнивание адреса каждого блока пула в байтах.
gb_radix_sort_.* ; items ; Integer array sorted in place by radix. ; Целочисленный массив, сортируемый на месте по разрядам.
gb_radix_sort_.* ; temp ; Temporary array with room for count elements used between radix passes. ; Временный массив вместимостью count элементов для промежуточных проходов по разрядам.
gb_radix_sort_.* ; count ; Number of integer elements to sort. ; Число сортируемых целочисленных элементов.
gb_random_range_.* ; lower_inc ; Inclusive lower bound of the generated random range. ; Включённая нижняя граница диапазона случайного значения.
gb_random_range_.* ; higher_inc ; Inclusive upper bound of the generated random range. ; Включённая верхняя граница диапазона случайного значения.
gb_scratch_.* ; s ; Scratch-memory allocator state retaining the ring-buffer storage and allocation positions. ; Состояние выделителя временной памяти с кольцевым буфером и позициями выделений.
gb_scratch_memory_is_in_use ; ptr ; Address tested for lying in the active scratch-allocation region. ; Адрес, проверяемый на принадлежность активной области выделения временной памяти.
gb_semaphore_post ; count ; Number of semaphore permits to release. ; Число освобождаемых разрешений семафора.
gb_(?:set|unset)_env ; name ; Environment-variable name to assign or remove. ; Имя переменной окружения для назначения либо удаления.
gb_set_env ; value ; New textual value of the environment variable. ; Новое текстовое значение переменной окружения.
gb_sleep_ms ; ms ; Requested sleep interval in milliseconds. ; Требуемый интервал ожидания в миллисекундах.
gb_snprintf(?:_va)? ; n ; Capacity of the formatted-output destination in bytes. ; Вместимость буфера форматированного вывода в байтах.
gb_str_concat ; src_a ; First string segment copied into the concatenation result. ; Первый строковый фрагмент, копируемый в результат объединения.
gb_str_concat ; src_b ; Second string segment appended after the first. ; Второй строковый фрагмент, добавляемый после первого.
gb_str_has_prefix ; prefix ; Text that must match the start of the input string. ; Текст, который должен совпасть с началом входной строки.
gb_str_has_suffix ; suffix ; Text that must match the end of the input string. ; Текст, который должен совпасть с концом входной строки.
gb_str_to_.* ; end_ptr ; Receives a pointer to the first character not consumed by number parsing. ; Принимает указатель на первый символ, не использованный при разборе числа.
gb_strn?cmp ; s1|s2 ; One of the two strings compared lexicographically. ; Одна из двух строк, сравниваемых лексикографически.
gb_string_append_fmt ; fmt ; Format string describing the text to append. ; Строка формата, описывающая добавляемый текст.
gb_string_append(?:_length|c) ; other ; Source text or byte sequence to append to the dynamic string. ; Исходный текст либо байтовая последовательность для добавления в динамическую строку.
gb_string_append_rune|gb_utf8_encode_rune ; r ; Unicode code point to encode as UTF-8. ; Кодовая точка Unicode для кодирования в UTF-8.
gb_string_make_length ; str ; Input bytes copied into the new dynamic string. ; Входные байты, копируемые в новую динамическую строку.
gb_string_make_reserve ; capacity ; Initial dynamic-string capacity in bytes. ; Начальная вместимость динамической строки в байтах.
gb_string_make_space_for ; add_len ; Number of additional payload bytes to reserve after the current string. ; Число дополнительных байтов данных для резервирования после текущей строки.
gb_string_trim ; cut_set ; Set of characters removed from both ends of the string. ; Набор символов, удаляемых с обоих концов строки.
gb_strlcpy ; len ; Destination capacity including space for the terminating zero. ; Вместимость цели, включая место для завершающего нуля.
gb_strncmp ; len ; Maximum number of character bytes to compare. ; Максимальное число сравниваемых байтов символов.
gb_strncpy ; len ; Number of destination character positions copied or zero-padded. ; Число целевых позиций символов, копируемых либо дополняемых нулями.
gb_strnlen|gb_utf8_strnlen ; max_len ; Maximum number of input bytes to inspect. ; Максимальное число просматриваемых входных байтов.
gb_strtok ; output ; Destination buffer for the next token's text. ; Выходной буфер для текста следующего токена.
gb_strtok ; src ; Input string position from which token scanning begins. ; Позиция входной строки, с которой начинается поиск токена.
gb_strtok ; delimit ; Set of separator characters delimiting tokens. ; Набор символов-разделителей, ограничивающих токены.
gb_sync_.* ; s ; Synchronization barrier state containing the target count and arrived-thread count. ; Состояние барьера синхронизации с требуемым числом участников и числом прибывших потоков.
gb_sync_set_target ; count ; Number of thread arrivals required to release the barrier. ; Число прибытий потоков, необходимое для освобождения барьера.
gb_temp_arena_memory_end ; tmp_mem ; Saved arena checkpoint whose temporary allocations are discarded on restoration. ; Сохранённая позиция арены, при восстановлении которой отбрасываются временные выделения.
gb_thread_set_name ; name ; Human-readable thread name assigned for diagnostics. ; Читаемое имя потока, назначаемое для диагностики.
gb_thread_start(?:_with_stack)? ; proc ; Entry callback executed by the new thread. ; Начальный обработчик, выполняемый новым потоком.
gb_thread_start(?:_with_stack)? ; data ; Application context made available to the thread entry callback. ; Контекст приложения, предоставляемый начальному обработчику потока.
gb_thread_start_with_stack ; stack_size ; Requested thread stack size in bytes. ; Требуемый размер стека потока в байтах.
gb_ucs2_to_utf8(?:_buf)? ; str ; Zero-terminated sequence of 16-bit character units to encode as UTF-8. ; Последовательность 16-битных кодовых единиц с завершающим нулём для кодирования в UTF-8.
gb_ucs2_to_utf8 ; buffer ; Destination for UTF-8 encoded bytes and the terminating zero. ; Буфер для байтов UTF-8 и завершающего нуля.
gb_ucs2_to_utf8 ; len ; Capacity of the UTF-8 destination in bytes. ; Вместимость выходного буфера UTF-8 в байтах.
gb_utf8_to_ucs2(?:_buf)? ; str ; Zero-terminated UTF-8 text to decode into 16-bit character units. ; Текст UTF-8 с завершающим нулём для декодирования в 16-битные кодовые единицы.
gb_utf8_to_ucs2 ; buffer ; Destination for 16-bit character units and their terminating zero. ; Буфер для 16-битных кодовых единиц и завершающего нуля.
gb_utf8_to_ucs2 ; len ; Capacity of the destination measured in 16-bit character units. ; Вместимость цели, измеренная в 16-битных кодовых единицах.
gb_utf8_(?:codepoint_size|decode|strlen|strnlen) ; str ; UTF-8 byte sequence to inspect, decode or count. ; Байтовая последовательность UTF-8 для просмотра, декодирования либо подсчёта.
gb_utf8_decode ; codepoint ; Receives the Unicode code point decoded from the first UTF-8 sequence. ; Принимает кодовую точку Unicode, декодированную из первой последовательности UTF-8.
gb_utf8_encode_rune ; buf ; Destination with room for up to four UTF-8 bytes encoding one code point. ; Буфер вместимостью до четырёх байтов UTF-8 для кодирования одной кодовой точки.
gb_video_mode ; bits_per_pixel ; Colour depth of the requested display mode in bits per pixel. ; Глубина цвета требуемого режима экрана в битах на пиксель.
gb_video_mode_get_fullscreen_modes ; modes ; Destination array for available fullscreen display-mode descriptions. ; Выходной массив описаний доступных полноэкранных режимов.
gb_video_mode_get_fullscreen_modes ; max_mode_count ; Maximum number of display-mode records the destination can hold. ; Максимальное число записей режимов экрана, помещающихся в цели.
gb_video_mode_is_valid ; mode ; Display-mode description containing width, height and colour depth to validate. ; Проверяемое описание режима экрана с шириной, высотой и глубиной цвета.
gb_virtual_memory ; data ; Base address of the virtual-memory region represented by the returned descriptor. ; Базовый адрес области виртуальной памяти, представляемой возвращаемым описателем.
gb_virtual_memory|gb_vm_alloc|gb_vm_trim ; size ; Size in bytes of the virtual-memory region to describe, allocate or retain. ; Размер в байтах области виртуальной памяти для описания, выделения либо сохранения.
gb_virtual_memory_page_size ; alignment_out ; Receives the platform virtual-memory allocation alignment in bytes. ; Принимает платформенное выравнивание выделения виртуальной памяти в байтах.
gb_vm_alloc ; addr ; Requested virtual base address, or null to let the operating system choose. ; Требуемый базовый виртуальный адрес либо ноль для выбора операционной системой.
gb_vm_(?:free|purge|trim) ; vm ; Virtual-memory descriptor containing the mapped address and byte length. ; Описатель виртуальной памяти с отображённым адресом и длиной в байтах.
gb_vm_trim ; lead_size ; Number of leading bytes to discard before the retained virtual-memory region. ; Число отбрасываемых начальных байтов перед сохраняемой областью виртуальной памяти.
gb_zero_size ; ptr ; Start of the memory region to clear to zero. ; Начало области памяти для обнуления.
''')


def klib_rules(add):
    role_table(add, 'klib', 'base:klib', r'''
bgzf_.* ; fp ; Blocked-gzip stream state containing the file handle and compressed/uncompressed block buffers. ; Состояние потока блочного gzip с файловым дескриптором и буферами сжатого и распакованного блока.
bgzf_flush_try ; size ; Number of additional uncompressed bytes whose fit is checked before flushing the block. ; Число дополнительных несжатых байтов, вместимость которых проверяется перед сбросом блока.
bgzf_open ; mode ; File access and compression mode string for the BGZF stream. ; Строка режима файлового доступа и сжатия потока BGZF.
calloc2 ; n_row ; Number of separately allocated rows in the two-dimensional array. ; Число отдельно выделяемых строк двумерного массива.
calloc2 ; n_col ; Number of zero-initialized elements in each row. ; Число элементов с нулевым начальным содержимым в каждой строке.
calloc2 ; size ; Size in bytes of one array element. ; Размер одного элемента массива в байтах.
hmm_.* ; hp ; Hidden Markov model parameters: state and symbol counts, transition probabilities and emission probabilities. ; Параметры скрытой марковской модели: числа состояний и символов, вероятности переходов и эмиссий.
hmm_.* ; hd ; Observation-sequence state containing symbols, forward/backward tables and decoded state paths. ; Состояние последовательности наблюдений с символами, прямыми и обратными таблицами и декодированными путями состояний.
hmm_.* ; he ; Expected transition and emission counts, together with the cached EM objective contribution. ; Ожидаемые числа переходов и эмиссий вместе с сохранённым вкладом в целевую функцию EM.
hmm_add_expect ; he0 ; Source expected counts added to the destination statistics. ; Исходные ожидаемые числа, добавляемые к целевой статистике.
hmm_add_expect ; he1 ; In/out expected counts accumulating the source statistics. ; Входные и выходные ожидаемые числа, накапливающие исходную статистику.
hmm_(?:new_data|simulate) ; L ; Number of observed or simulated symbols in the sequence. ; Число наблюдаемых либо моделируемых символов последовательности.
hmm_new_data ; seq ; Encoded observation symbols whose likelihood and state path will be analysed. ; Закодированные символы наблюдений для анализа правдоподобия и пути состояний.
hmm_new_par ; m ; Number of possible observation symbols in the model alphabet. ; Число возможных символов наблюдения в алфавите модели.
hmm_new_par ; n ; Number of hidden states in the model. ; Число скрытых состояний модели.
hmm_post_state ; u ; One-based position in the observation sequence for which posterior state probabilities are calculated. ; Позиция в последовательности наблюдений, начиная с единицы, для расчёта апостериорных вероятностей состояний.
hmm_post_state ; prob ; Output array receiving one posterior probability per hidden state. ; Выходной массив для одной апостериорной вероятности на скрытое состояние.
kba_.* ; kba|ba_ ; Block-arena allocator state containing allocated chunks and the saved allocation checkpoint. ; Состояние блочной арены с выделенными участками и сохранённой позицией выделения.
kbi_DNAcount64 ; y ; Packed DNA symbols encoded with two bits per nucleotide. ; Упакованные символы ДНК с двумя битами на нуклеотид.
kbi_DNAcount64 ; c ; Two-bit nucleotide code whose occurrences are counted. ; Двухбитный код нуклеотида, вхождения которого подсчитываются.
kbi_popcount64 ; y ; 64-bit word whose one bits are counted. ; 64-битное слово, единичные биты которого подсчитываются.
k(?:calloc|malloc|free|realloc|relocate)|km_(?:destroy|stat_print) ; km ; Memory-pool allocator state, or null for the standard allocation path where supported. ; Состояние выделителя пула памяти либо ноль для стандартного выделения там, где это поддерживается.
kcalloc ; count ; Number of zero-initialized elements to allocate. ; Число выделяемых элементов с нулевым начальным содержимым.
kcalloc ; size ; Size of one allocated element in bytes. ; Размер одного выделяемого элемента в байтах.
kmalloc|krealloc ; size ; Requested allocation size in bytes. ; Требуемый размер выделения в байтах.
kfree|krealloc ; ptr ; Existing memory-pool allocation to release or resize. ; Существующее выделение пула памяти для освобождения либо изменения размера.
krelocate ; ap ; Existing allocation copied into a new pool block and then freed. ; Существующее выделение, копируемое в новый блок пула и затем освобождаемое.
krelocate ; n_bytes ; Number of bytes copied into the replacement allocation. ; Число байтов, копируемых в заменяющее выделение.
kclose ; handle ; Opaque opened-input handle whose associated resources are released. ; Непрозрачный дескриптор открытого входа, связанные ресурсы которого освобождаются.
ke_(?:destroy|eval.*|print|set_.*|unset) ; ke|e ; Parsed expression containing its operators, variables and bound function values. ; Разобранное выражение с операторами, переменными и привязанными значениями функций.
ke_eigen_sd ; max_iter ; Maximum number of iterations allowed by the eigenvalue solver. ; Максимальное число итераций, разрешённых решателю собственных значений.
ke_eval ; _i ; Receives the evaluated value when the expression result is an integer. ; Принимает вычисленное значение при целочисленном результате выражения.
ke_eval ; _r ; Receives the evaluated value when the expression result is real. ; Принимает вычисленное значение при вещественном результате выражения.
ke_eval ; _s ; Receives the string pointer when the expression result is textual. ; Принимает указатель строки при текстовом результате выражения.
ke_eval ; ret_type ; Receives the evaluated result's type discriminator. ; Принимает признак типа вычисленного результата.
ke_(?:eval_int|eval_real|parse) ; err ; Receives parsing or evaluation error information. ; Принимает сведения об ошибке разбора либо вычисления.
ke_parse ; _s ; Expression text to parse into the internal expression representation. ; Текст выражения для разбора во внутреннее представление.
ke_set_(?:int|real|str) ; var ; Name of the expression variable whose value is assigned. ; Имя переменной выражения, которой назначается значение.
ke_set_(?:int|real|str) ; x ; Integer, real or string value assigned to the selected expression variable. ; Целое, вещественное либо строковое значение выбранной переменной выражения.
ke_set_real_func[12] ; name ; Function name made callable inside parsed expressions. ; Имя функции, делаемой доступной для вызова внутри разобранных выражений.
ke_set_real_func[12] ; func ; Native real-valued callback with the function's declared arity. ; Машинный обработчик с вещественным результатом и объявленным числом аргументов.
ketopt_permute ; argv ; Argument-pointer array rearranged by moving one entry left. ; Массив указателей аргументов, переставляемый переносом одного элемента влево.
ketopt_permute ; j ; Index of the argument entry to move. ; Индекс перемещаемого элемента аргументов.
ketopt_permute ; n ; Number of positions by which the selected entry moves left. ; Число позиций переноса выбранного элемента влево.
kf_betai ; a|b ; Shape parameter of the regularized incomplete beta function. ; Параметр формы регуляризованной неполной бета-функции.
kf_betai ; x ; Upper integration limit of the regularized incomplete beta function. ; Верхняя граница интегрирования регуляризованной неполной бета-функции.
kf_erfc ; x ; Real argument of the complementary error function. ; Вещественный аргумент дополнительной функции ошибок.
kf_gamma[pq] ; s ; Shape parameter of the regularized incomplete gamma function. ; Параметр формы регуляризованной неполной гамма-функции.
kf_gamma[pq] ; z ; Integration-boundary argument of the incomplete gamma function. ; Аргумент границы интегрирования неполной гамма-функции.
kf_lgamma ; z ; Argument whose gamma function's logarithm is calculated. ; Аргумент, логарифм гамма-функции которого вычисляется.
kgetline|kput.*|ks_(?:len|release|resize|str)|ksplit|k(?:v)?sprintf ; s ; Dynamic string holding its character buffer, current byte length and allocated capacity. ; Динамическая строка с символьным буфером, текущей длиной в байтах и выделенной вместимостью.
kgetline ; fgets ; Line-read callback supplying text from the custom input stream. ; Обработчик построчного чтения текста из пользовательского входного потока.
kgetline ; fp ; Custom input-stream context passed to the line-read callback. ; Контекст пользовательского входного потока, передаваемый обработчику построчного чтения.
kh_hash_bytes ; len ; Number of bytes in the hashed key. ; Число байтов хешируемого ключа.
kh_hash_bytes ; s ; Byte sequence used as the hash-table key. ; Байтовая последовательность, используемая как ключ хеш-таблицы.
kh_hash_str ; s ; Zero-terminated string whose key hash is calculated. ; Строка с завершающим нулём, для которой вычисляется хеш ключа.
kh_hash_uint(?:32|64) ; x ; Unsigned integer key whose hash is calculated. ; Беззнаковый целочисленный ключ, хеш которого вычисляется.
km_init2 ; km_par ; Optional parent memory pool supplying backing allocations. ; Необязательный родительский пул памяти, предоставляющий опорные выделения.
km_init2 ; min_core_size ; Minimum backing-block size for the new memory pool, in bytes. ; Минимальный размер опорного блока нового пула памяти в байтах.
km_stat ; _km ; Memory pool whose allocation statistics are inspected. ; Пул памяти, статистика выделений которого просматривается.
km_stat ; s ; Destination for pool statistics such as available bytes, block count and core count. ; Структура для статистики пула: доступных байтов, числа блоков и опорных участков.
kmemmem ; _str ; Bounded input byte sequence in which the pattern is sought. ; Ограниченная входная байтовая последовательность для поиска шаблона.
kmemmem|kstrnstr ; n ; Maximum number of input bytes searched. ; Максимальное число входных байтов, охватываемых поиском.
kmemmem ; _pat ; Byte pattern to locate in the input. ; Байтовый шаблон для поиска во входе.
kmemmem ; m ; Pattern length in bytes. ; Длина шаблона в байтах.
kmemmem|kstrnstr|kstrstr ; _prep ; In/out pointer to reusable pattern-preprocessing data for repeated substring searches. ; Входной и выходной указатель на повторно используемые данные подготовки шаблона для поиска подстрок.
kstrnstr|kstrstr ; pat ; Zero-terminated substring to locate. ; Искомая подстрока с завершающим нулём.
kmin_(?:brent|hj) ; func ; Objective-function callback whose minimum is sought. ; Обработчик целевой функции, минимум которой ищется.
kmin_(?:brent|hj) ; data ; Application context passed to objective-function evaluations. ; Контекст приложения, передаваемый при вычислениях целевой функции.
kmin_brent ; a ; Lower endpoint of the one-dimensional search interval. ; Нижний конец одномерного интервала поиска.
kmin_brent ; b ; Upper endpoint of the one-dimensional search interval. ; Верхний конец одномерного интервала поиска.
kmin_brent ; tol ; Convergence tolerance for the one-dimensional minimization. ; Допуск сходимости одномерной минимизации.
kmin_brent ; xmin ; Receives the argument at the located function minimum. ; Принимает аргумент найденного минимума функции.
kmin_hj ; n ; Number of coordinates in the optimization vector. ; Число координат вектора оптимизации.
kmin_hj ; x ; In/out coordinate vector containing the initial guess and updated minimizer. ; Входной и выходной вектор координат с начальным приближением и обновлённым минимумом.
kmin_hj ; r ; Initial relative search-step factor, also used to shrink the search radius. ; Начальный относительный множитель шага поиска, также используемый для уменьшения радиуса.
kmin_hj ; eps ; Search-radius threshold for terminating the minimization. ; Порог радиуса поиска для завершения минимизации.
kmin_hj ; max_calls ; Upper limit used to stop further objective-function evaluations. ; Верхний предел для прекращения дальнейших вычислений целевой функции.
kmp_(?:alloc|destroy|free) ; mp ; Fixed-size object-pool state managing allocated and reusable slots. ; Состояние пула объектов фиксированного размера с выделенными и повторно используемыми местами.
kmp_free ; p ; Object slot returned to the pool for reuse. ; Место объекта, возвращаемое в пул для повторного использования.
kmp_init ; sz ; Size of one pooled object in bytes. ; Размер одного объекта пула в байтах.
kn_format ; node ; Parsed Newick/NHX tree-node array whose subtree is formatted. ; Массив разобранных узлов дерева Newick/NHX для форматирования поддерева.
kn_format ; root ; Index of the root node of the subtree to format. ; Индекс корневого узла форматируемого поддерева.
kn_format ; s ; Dynamic string receiving the serialized tree text. ; Динамическая строка для сериализованного текста дерева.
kn_parse ; nhx ; Newick/NHX tree text to parse. ; Текст дерева Newick/NHX для разбора.
kn_parse ; _n ; Receives the number of parsed tree nodes. ; Принимает число разобранных узлов дерева.
kn_parse ; _error ; Receives tree-parser error information. ; Принимает сведения об ошибке разбора дерева.
knet_.* ; fp ; Network-file state wrapping a local file, HTTP or FTP input and its current position. ; Состояние сетевого файла с локальным, HTTP- либо FTP-входом и текущей позицией.
knet_dopen|kurl_dopen ; fd ; Existing native file descriptor wrapped by the stream. ; Существующий системный файловый дескриптор, оборачиваемый потоком.
knet_open ; fn ; Local path or supported network URL of the input file. ; Локальный путь либо поддерживаемый сетевой URL входного файла.
knet_(?:open|dopen) ; mode ; Stream access-mode string used when opening the source. ; Строка режима доступа потока при открытии источника.
knet_read|kurl_read ; buf ; Destination buffer receiving input bytes. ; Целевой буфер для входных байтов.
knet_read ; len ; Maximum number of bytes requested from the stream. ; Максимальное число байтов, запрошенных из потока.
knet_seek|kurl_seek ; off|offset ; Byte displacement used to reposition the stream. ; Байтовое смещение для изменения позиции потока.
knet_seek|kurl_seek ; whence ; Origin for the displacement: beginning, current position or end where supported. ; Точка отсчёта смещения: начало, текущая позиция либо конец там, где это поддерживается.
kopen ; fd ; Receives the native descriptor of the opened input. ; Принимает системный дескриптор открытого входа.
kputc_? ; c ; Character byte appended to the dynamic string. ; Байт символа, добавляемый в динамическую строку.
kput(?:l|uw|w) ; c ; Integer formatted in decimal and appended to the dynamic string. ; Целое, форматируемое в десятичной записи и добавляемое в динамическую строку.
kputs|kputsn_? ; p ; Source string or byte sequence appended to the dynamic string. ; Исходная строка либо байтовая последовательность для добавления в динамическую строку.
kputsn_? ; l ; Number of source bytes appended. ; Число добавляемых исходных байтов.
kr_.*_r ; r ; Mutable pseudorandom-generator state retaining its internal words. ; Изменяемое состояние генератора псевдослучайных чисел с его внутренними словами.
kr_splitmix64 ; x ; Input word mixed into a pseudorandom 64-bit value. ; Входное слово для перемешивания в псевдослучайное 64-битное значение.
ks_resize ; size ; Required dynamic-string capacity in bytes. ; Требуемая вместимость динамической строки в байтах.
ksa_.* ; n ; Number of symbols in the sequence being suffix-sorted or transformed. ; Число символов последовательности для суффиксной сортировки либо преобразования.
ksa_.* ; k ; Size of the encoded input alphabet. ; Размер алфавита закодированного входа.
ksa_sa(?:64)? ; suffix_array ; Output array receiving starting positions of suffixes in sorted order. ; Выходной массив начальных позиций суффиксов в отсортированном порядке.
kson_by_(?:index|key) ; p ; JSON array or object node whose child is looked up. ; Узел массива либо объекта JSON, дочерний элемент которого ищется.
kson_by_index ; i ; Zero-based index of the requested JSON array element. ; Индекс требуемого элемента массива JSON, начиная с нуля.
kson_by_key ; key ; JSON object member name to look up. ; Имя искомого поля объекта JSON.
kson_by_path|kson_format ; root ; Root node of the parsed JSON subtree to traverse or serialize. ; Корневой узел разобранного поддерева JSON для обхода либо сериализации.
kson_by_path ; path_len ; Number of path components used to traverse the JSON tree. ; Число компонентов пути для обхода дерева JSON.
kson_destroy ; kson ; Parsed JSON document owning its node and text storage. ; Разобранный документ JSON, владеющий памятью узлов и текста.
kson_parse ; json ; JSON text to parse into a tree of nodes. ; Текст JSON для разбора в дерево узлов.
ksplit(?:_core)? ; delimiter ; Delimiter character used to split the text into fields. ; Символ-разделитель для разбиения текста на поля.
ksplit ; n ; Receives the number of resulting fields. ; Принимает число полученных полей.
ksplit_core ; s ; Mutable text split by replacing delimiters with zero bytes. ; Изменяемый текст, разбиваемый заменой разделителей нулевыми байтами.
ksplit_core ; _max ; In/out capacity of the array of field offsets. ; Входная и выходная вместимость массива смещений полей.
ksplit_core ; _offsets ; In/out pointer to the array receiving field-start offsets. ; Входной и выходной указатель массива для смещений начал полей.
kstrtok ; sep ; Set of delimiter characters separating tokens. ; Набор символов-разделителей токенов.
kstrtok ; aux ; Tokenizer state preserving the current token boundaries and scan position. ; Состояние выделения токенов с границами текущего токена и позицией просмотра.
kt_for|kt_forpool_init|kt_pipeline ; n_threads ; Number of worker threads requested for parallel processing. ; Число рабочих потоков, запрашиваемых для параллельной обработки.
kt_for|kt_forpool ; func ; Callback processing one indexed work item and receiving the worker-thread index. ; Обработчик одного элемента работы по индексу с получением индекса рабочего потока.
kt_for|kt_forpool ; data ; Shared application context passed to each work-item callback. ; Общий контекст приложения, передаваемый каждому обработчику элемента работы.
kt_for|kt_forpool ; n ; Number of indexed work items to process. ; Число обрабатываемых элементов работы с индексами.
kt_forpool(?:_destroy)? ; _fp ; Reusable worker-pool state used to dispatch indexed parallel tasks. ; Повторно используемое состояние пула работников для распределения параллельных задач по индексам.
kt_pipeline ; func ; Pipeline callback processing a particular stage and its current item. ; Обработчик конвейера для выполнения определённого этапа над текущим элементом.
kt_pipeline ; shared_data ; Shared application context passed to pipeline-stage callbacks. ; Общий контекст приложения, передаваемый обработчикам этапов конвейера.
kt_pipeline ; n_steps ; Number of processing stages in the pipeline. ; Число этапов обработки в конвейере.
kurl_.* ; ku ; Buffered URL/file input state retaining transport, buffer and current byte position. ; Состояние буферизованного входа URL либо файла с транспортом, буфером и текущей позицией в байтах.
kurl_buflen ; len ; Requested input-buffer capacity in bytes. ; Требуемая вместимость входного буфера в байтах.
kurl_open ; opt ; URL-stream configuration containing transport and buffering options. ; Настройки URL-потока с параметрами транспорта и буферизации.
lmx_klib_strdup ; s ; Zero-terminated string copied into a newly allocated buffer. ; Строка с завершающим нулём для копирования в новый выделенный буфер.
''')


def text_runtime_rules(add):
    role_table(add, 'xxhash', 'text_hash_extra:xxhash_modern', r'''
XXH3_hashLong_(?:64|128)b_default ; secret|seed64 ; Compatibility argument ignored by this variant, which uses the built-in default secret. ; Аргумент совместимости, игнорируемый этим вариантом, который использует встроенную таблицу смешивания.
XXH3_hashLong_(?:64|128)b_withSecret ; seed64 ; Compatibility seed argument ignored by this custom-secret variant. ; Начальное значение для совместимости, игнорируемое этим вариантом с пользовательской таблицей смешивания.
XXH3_hashLong_(?:64|128)b_withSeed ; secret ; Compatibility argument ignored because this variant derives a secret from its seed. ; Аргумент совместимости, игнорируемый потому, что этот вариант получает таблицу смешивания из начального значения.
XXH128_mix32B ; acc ; Current two-word 128-bit accumulator combined with the next 32 input bytes. ; Текущий двухсловный 128-битный накопитель для объединения со следующими 32 входными байтами.
XXH128_mix32B ; input_1|input_2 ; One of the two 16-byte input regions combined into the accumulator. ; Одна из двух 16-байтных входных областей, объединяемых с накопителем.
XXH.* ; len ; Length of the input region in bytes. ; Длина входной области в байтах.
XXH.* ; align ; Selector indicating whether the input address satisfies the native-load alignment requirement. ; Признак соответствия входного адреса требованиям выравнивания машинной загрузки.
XXH(?:32|64)_initAccs ; acc ; Destination array for the initialized hash-accumulator lanes. ; Выходной массив для инициализированных элементов накопителя хеша.
XXH(?:32|64)_mergeAccs ; acc ; Input accumulator lanes folded into the final combined hash state. ; Входные элементы накопителя, сворачиваемые в итоговое объединённое состояние хеша.
XXH(?:32|64)_consumeLong ; acc ; In/out accumulator lanes updated while consuming long input blocks. ; Входные и выходные элементы накопителя, обновляемые при обработке длинных входных блоков.
XXH3_mix2Accs ; acc ; Pair of accumulator lanes combined with secret bytes. ; Пара элементов накопителя, объединяемая с байтами таблицы смешивания.
XXH3_(?:accumulate.*|scalarRound|scalarScrambleRound|scrambleAcc.*|hashLong_internal_loop|digest_long) ; acc ; In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. ; Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки.
XXH.* ; secret ; Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. ; Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша.
XXH3_.* ; seed64 ; 64-bit seed selecting this hash's initial mixing values. ; 64-битное начальное значение, выбирающее исходные величины смешивания хеша.
XXH3_128bits_internal ; f_hl128 ; Implementation callback used to hash long inputs into a 128-bit result. ; Обработчик реализации хеширования длинного входа в 128-битный результат.
XXH3_64bits_internal ; f_hashLong ; Implementation callback used to hash long inputs into a 64-bit result. ; Обработчик реализации хеширования длинного входа в 64-битный результат.
XXH3_.* ; f_acc ; Selected scalar or vectorized implementation for accumulating input stripes. ; Выбранная скалярная либо векторная реализация накопления входных полос.
XXH3_.* ; f_scramble ; Selected implementation for scrambling the accumulator lanes between blocks. ; Выбранная реализация перемешивания элементов накопителя между блоками.
XXH3_.* ; f_initSec ; Selected implementation for deriving a custom secret from the seed. ; Выбранная реализация получения пользовательской таблицы смешивания из начального значения.
XXH3_accumulate_sve ; nbStripes ; Number of 64-byte input stripes to accumulate. ; Число входных полос по 64 байта для накопления.
XXH3_combine16 ; dst ; In/out 16-byte secret region combined with the supplied 128-bit hash. ; Входная и выходная 16-байтная область таблицы смешивания для объединения с переданным 128-битным хешем.
XXH3_combine16 ; h128 ; Two-word 128-bit hash mixed into the destination secret region. ; Двухсловный 128-битный хеш, смешиваемый с целевой областью таблицы.
XXH3_(?:digest_long|update|update_regular) ; state ; Streaming XXH3 state containing accumulators, buffered input, total byte count and secret selection. ; Состояние потокового XXH3 с накопителями, буфером входа, общим числом байтов и выбором таблицы смешивания.
XXH3_initCustomSecret_.* ; customSecret ; Destination for the seed-derived secret bytes used by XXH3. ; Буфер для полученных из начального значения байтов таблицы смешивания XXH3.
XXH3_scalar(?:Scramble)?Round ; lane ; Zero-based accumulator-lane index processed by this scalar round. ; Индекс элемента накопителя, начиная с нуля, обрабатываемого этим скалярным раундом.
XXH_mult32to64_add64 ; lhs|rhs ; Integer operand whose low 32 bits participate in the product. ; Целочисленный операнд, младшие 32 бита которого участвуют в произведении.
XXH_mult32to64_add64 ; acc ; 64-bit addend combined with the 32-by-32-bit product. ; 64-битное слагаемое для объединения с произведением двух 32-битных чисел.
XXH_read(?:BE|LE)(?:32|64)|XXH_readLE(?:32|64)_align ; memPtr|ptr ; Input address of the fixed-width integer bytes to load in the specified byte order. ; Входной адрес байтов целого фиксированной разрядности для загрузки в заданном порядке байтов.
XXH_vec_loadu|XXH_vld1q_u64 ; ptr ; Input memory address from which the vector elements are loaded. ; Адрес входной памяти, из которой загружаются элементы вектора.
XXH_vec_mul[eo] ; a|b ; Input vector supplying the even or odd 32-bit lanes selected by this multiplication. ; Входной вектор с чётными либо нечётными 32-битными элементами, выбранными этим умножением.
XXH_vec_revb ; val ; Vector whose element byte order is reversed. ; Вектор, порядок байтов элементов которого обращается.
XXH_vmlal_(?:high|low)_u32 ; acc ; 64-bit vector accumulator to which selected 32-bit lane products are added. ; 64-битный векторный накопитель для добавления произведений выбранных 32-битных элементов.
XXH_vmlal_(?:high|low)_u32 ; lhs|rhs ; Input vector supplying the high or low lanes used as multiplication factors. ; Входной вектор с верхними либо нижними элементами, используемыми как множители.
XXH_writeLE64 ; v64 ; 64-bit value written to memory in little-endian byte order. ; 64-битное значение для записи в память младшими байтами вперёд.
XXH_xorshift64 ; v64 ; Input word combined by XOR with its shifted copy. ; Входное слово для объединения исключающим ИЛИ со своей сдвинутой копией.
XXH_xorshift64 ; shift ; Number of bits by which the input word is shifted before XOR. ; Число битов сдвига входного слова перед исключающим ИЛИ.
''')
    isocline_rules(add)
    pcre_rules(add)


def isocline_rules(add):
    role_table(add, 'isocline', 'text_hash_extra:isocline', r'''
ic_.* ; cenv ; Completion environment retaining the input, cursor, callback context and collected suggestions. ; Окружение дополнения с вводом, курсором, контекстом обработчика и собранными предложениями.
ic_add_completion(?:_ex|_prim)? ; completion ; Replacement text inserted when the user accepts this completion. ; Текст замены, вставляемый при принятии пользователем этого дополнения.
ic_add_completion(?:_ex|_prim)? ; display ; Optional menu label shown instead of the literal completion text. ; Необязательная подпись меню, показываемая вместо буквального текста дополнения.
ic_add_completion(?:_ex|_prim)? ; help ; Explanatory help displayed alongside the completion candidate. ; Поясняющая подсказка, отображаемая рядом с вариантом дополнения.
ic_add_completion_prim ; delete_before ; Number of input bytes before the cursor replaced by the completion. ; Число входных байтов перед курсором, заменяемых дополнением.
ic_add_completion_prim ; delete_after ; Number of input bytes after the cursor replaced by the completion. ; Число входных байтов после курсора, заменяемых дополнением.
ic_add_completions ; completions ; Zero-terminated array of candidate completion strings. ; Массив строк вариантов дополнения, завершаемый нулевым указателем.
ic_(?:add_completions|complete_.*) ; prefix ; Input prefix for which matching completion candidates are requested. ; Префикс ввода, для которого запрашиваются подходящие варианты дополнения.
ic_char_is_.* ; s ; UTF-8 bytes of the character being classified. ; Байты UTF-8 классифицируемого символа.
ic_char_is_.* ; len ; Byte length of the UTF-8 character being classified. ; Длина классифицируемого символа UTF-8 в байтах.
ic_complete_filename ; dir_separator ; Separator appended after a completed directory name, or zero to append none. ; Разделитель, добавляемый после дополненного имени каталога, либо ноль без добавления.
ic_complete_filename ; roots ; Semicolon-separated root-directory list, or null for the current directory. ; Список корневых каталогов через точку с запятой либо ноль для текущего каталога.
ic_complete_filename ; extensions ; Semicolon-separated allowed-extension list, or null to accept every extension. ; Список разрешённых расширений через точку с запятой либо ноль для любого расширения.
ic_complete_(?:qword(?:_ex)?|word) ; fun ; User callback that produces completions for the current extracted word. ; Пользовательский обработчик вариантов дополнения текущего выделенного слова.
ic_complete_(?:qword(?:_ex)?|word) ; is_word_char ; Character-class callback defining which UTF-8 characters belong to a completion word. ; Обработчик класса символов, определяющий принадлежность символов UTF-8 дополняемому слову.
ic_complete_qword_ex ; escape_char ; Character used to escape special characters in a quoted completion word. ; Символ экранирования специальных символов дополняемого слова в кавычках.
ic_complete_qword_ex ; quote_chars ; Set of quotation characters recognized around a completion word. ; Набор символов кавычек, распознаваемых вокруг дополняемого слова.
ic_completion_input ; cursor ; Receives the current cursor position within the completion input. ; Принимает текущую позицию курсора во входе дополнения.
ic_free ; p ; Memory returned by isocline allocation or line-reading functions to release. ; Память, полученная функциями выделения либо чтения строки isocline, для освобождения.
ic_highlight(?:_formatted)? ; henv ; Highlighting environment associating style spans with the current edited input. ; Окружение подсветки, связывающее стили участков с текущим редактируемым вводом.
ic_highlight ; pos ; Starting input position of the text span to style. ; Начальная позиция участка ввода, к которому применяется стиль.
ic_highlight ; count ; Number of input positions covered by the style span. ; Число позиций ввода, охватываемых участком стиля.
ic_highlight|ic_term_style ; style ; Named style or style specification applied to the selected text. ; Именованный стиль либо описание стиля для выбранного текста.
ic_highlight_formatted ; input ; Original edited text whose characters must match the formatted version after tags are removed. ; Исходный редактируемый текст, символы которого должны совпадать с форматированной версией после удаления тегов.
ic_highlight_formatted ; formatted ; The same input text annotated with bbcode style tags. ; Тот же входной текст, снабжённый тегами стилей bbcode.
ic_history_add ; entry ; Input line added to the editable command history. ; Строка ввода, добавляемая в редактируемую историю команд.
ic_init_custom_alloc ; _malloc ; Custom callback allocating a block of the requested byte size. ; Пользовательский обработчик выделения блока требуемого размера в байтах.
ic_init_custom_alloc ; _realloc ; Custom callback resizing a previously allocated block. ; Пользовательский обработчик изменения размера ранее выделенного блока.
ic_init_custom_alloc ; _free ; Custom callback releasing a previously allocated block. ; Пользовательский обработчик освобождения ранее выделенного блока.
ic_(?:is_token|match_any_token|match_token) ; s ; Text inspected for a token beginning at the given position. ; Текст, просматриваемый в поиске токена с заданной позиции.
ic_(?:is_token|match_any_token|match_token) ; pos ; Starting position at which a token match is tested. ; Начальная позиция проверки совпадения токена.
ic_(?:is_token|match_any_token|match_token) ; is_token_char ; Character-class callback defining membership in a token. ; Обработчик класса символов, определяющий принадлежность токену.
ic_match_any_token ; tokens ; Zero-terminated array of candidate token strings. ; Массив строк вариантов токенов, завершаемый нулевым указателем.
ic_match_token ; token ; Token text to match at the selected position. ; Текст токена для сравнения в выбранной позиции.
ic_i?starts_with ; s ; Text whose initial characters are compared with a prefix. ; Текст, начальные символы которого сравниваются с префиксом.
ic_i?starts_with ; prefix ; Prefix text tested against the beginning of the input. ; Текст префикса для проверки начала входа.
ic_malloc ; sz ; Number of bytes requested from the configured allocator. ; Число байтов, запрашиваемых у настроенного выделителя памяти.
ic_(?:next|prev)_char ; s ; UTF-8 text in which the adjacent code-point boundary is located. ; Текст UTF-8 для поиска соседней границы кодовой точки.
ic_(?:next|prev)_char ; pos ; Current byte offset from which the adjacent UTF-8 boundary is sought. ; Текущее байтовое смещение, от которого ищется соседняя граница UTF-8.
ic_print(?:ln)?|ic_term_write(?:ln)? ; s ; Text to write to the terminal. ; Текст для записи в терминал.
ic_strdup ; s ; Zero-terminated string copied with the configured isocline allocator. ; Строка с завершающим нулём, копируемая настроенным выделителем isocline.
ic_readline_ex ; prompt_text ; Prompt text displayed before the editable input line. ; Текст приглашения перед редактируемой строкой ввода.
ic_readline_ex ; completer ; Callback producing completion suggestions for this input line. ; Обработчик вариантов дополнения этой строки ввода.
ic_readline_ex ; completer_arg ; Application context passed to the line's completion callback. ; Контекст приложения, передаваемый обработчику дополнения строки.
ic_readline_ex|ic_set_default_highlighter ; highlighter ; Callback assigning syntax styles to the edited input. ; Обработчик назначения синтаксических стилей редактируемому вводу.
ic_readline_ex ; highlighter_arg ; Application context passed to the line's highlighting callback. ; Контекст приложения, передаваемый обработчику подсветки строки.
ic_set_default_highlighter ; arg ; Application context passed to the default highlighting callback. ; Контекст приложения, передаваемый обработчику подсветки по умолчанию.
ic_set_hint_delay ; delay_ms ; Delay in milliseconds before a completion hint is shown. ; Задержка в миллисекундах перед показом подсказки дополнения.
ic_set_history ; fname ; File path used to persist command history, or null for history kept only in memory. ; Путь файла для сохранения истории команд либо ноль для хранения только в памяти.
ic_set_history ; max_entries ; Maximum number of command-history entries retained. ; Максимальное число сохраняемых записей истории команд.
ic_set_(?:insertion|matching)_braces ; brace_pairs ; Paired opening and closing characters used for automatic insertion or matching. ; Парные открывающие и закрывающие символы для автоматической вставки либо поиска пары.
ic_set_prompt_marker ; prompt_marker ; Marker shown with the first line's input prompt. ; Маркер, показываемый с приглашением первой строки ввода.
ic_set_prompt_marker ; continuation_prompt_marker ; Marker shown for continuation lines in multiline input. ; Маркер продолжения строк многострочного ввода.
ic_set_tty_esc_delay ; initial_delay_ms ; Millisecond timeout after an initial escape byte while waiting for a terminal key sequence. ; Тайм-аут в миллисекундах после начального байта Escape при ожидании последовательности клавиши терминала.
ic_set_tty_esc_delay ; followup_delay_ms ; Millisecond timeout for subsequent bytes of a terminal escape sequence. ; Тайм-аут в миллисекундах для последующих байтов управляющей последовательности терминала.
ic_style_open ; fmt ; Style specification opened for subsequent formatted text. ; Описание стиля, открываемого для последующего форматированного текста.
ic_term_color_(?:ansi|rgb) ; foreground ; True selects the foreground colour and false selects the background colour. ; Истина выбирает цвет символов, ложь выбирает цвет фона.
ic_term_color_ansi ; color ; ANSI terminal palette colour index. ; Индекс цвета палитры терминала ANSI.
ic_term_color_rgb ; color ; RGB colour packed into a 24-bit value. ; Цвет RGB, упакованный в 24-битное значение.
ic_term_v?writef ; fmt ; Format string used to compose terminal output. ; Строка формата для построения вывода терминала.
''')
    for name, en, ru in [
        ('auto_tab','automatic completion after an unambiguous result','автоматическое дополнение после однозначного результата'),
        ('beep','the audible terminal bell','звуковой сигнал терминала'),
        ('brace_insertion','automatic insertion of matching closing braces','автоматическую вставку парных закрывающих скобок'),
        ('brace_matching','visual highlighting of matching braces','визуальную подсветку парных скобок'),
        ('color','coloured terminal output','цветной вывод терминала'),
        ('completion_preview','preview of the selected completion in the edited line','предпросмотр выбранного дополнения в редактируемой строке'),
        ('highlight','syntax highlighting of the edited input','синтаксическую подсветку редактируемого ввода'),
        ('hint','inline completion hints','подсказки дополнения внутри строки'),
        ('history_duplicates','duplicate entries in the command history','повторяющиеся записи истории команд'),
        ('inline_help','inline help for completion candidates','подсказки внутри строки для вариантов дополнения'),
        ('multiline','multiline input editing','редактирование многострочного ввода'),
        ('multiline_indent','automatic indentation of continuation lines','автоматический отступ строк продолжения')]:
        add('ic-enable-'+name,'text_hash_extra:isocline','ic_enable_'+name,'enable',
            'True enables '+en+' and false disables it.', 'Истина включает '+ru+', ложь выключает.')
    for name,en,ru in [('bold','bold text','полужирный текст'),('italic','italic text','курсив'),
                       ('reverse','reversed foreground and background colours','обмен цветов текста и фона'),
                       ('underline','underlined text','подчёркнутый текст')]:
        add('ic-term-'+name,'text_hash_extra:isocline','ic_term_'+name,'enable',
            'True enables '+en+' and false disables it.', 'Истина включает '+ru+', ложь выключает.')


def pcre_rules(add):
    role_table(add, 'pcre', 'knowledge_extra:pcre2', r'''
pcre2_compile_.* ; patlen ; Pattern length in code units, or PCRE2_ZERO_TERMINATED for a zero-terminated pattern. ; Длина шаблона в кодовых единицах либо PCRE2_ZERO_TERMINATED для шаблона с завершающим нулём.
pcre2_compile_.* ; errorptr ; Receives the compilation error code when the pattern cannot be compiled. ; Принимает код ошибки компиляции, если шаблон невозможно скомпилировать.
pcre2_compile_.* ; erroroffset ; Receives the error position as a code-unit offset in the pattern. ; Принимает позицию ошибки как смещение в кодовых единицах шаблона.
pcre2_(?:config|pattern_info)_.* ; what ; Selector identifying the library configuration or compiled-pattern property to query. ; Выбор запрашиваемой настройки библиотеки либо свойства скомпилированного шаблона.
pcre2_(?:config|pattern_info)_.* ; where ; Destination whose pointed-to type must match the selected property. ; Цель, тип содержимого которой должен соответствовать выбранному свойству.
pcre2_(?:convert_context_.*|pattern_convert_.*|set_glob_.*) ; ccontext ; Pattern-conversion context retaining allocation callbacks, glob escaping and path-separator rules. ; Контекст преобразования шаблонов с обработчиками памяти, правилами экранирования glob и разделителем пути.
pcre2_converted_pattern_free_.* ; converted ; Converted pattern buffer allocated by PCRE2 to release. ; Буфер преобразованного шаблона, выделенный PCRE2, для освобождения.
pcre2_(?:dfa_match|jit_match|match)_.* ; length ; Subject-text length in code units, or the supported zero-terminated-length sentinel. ; Длина исследуемого текста в кодовых единицах либо поддерживаемое специальное значение для завершающего нуля.
pcre2_(?:dfa_match|jit_match|match)_.* ; start_offset ; Code-unit offset in the subject at which matching starts. ; Смещение в кодовых единицах исследуемого текста, с которого начинается поиск совпадений.
pcre2_dfa_match_.* ; workspace ; Caller-provided integer workspace storing active DFA matching states. ; Предоставленный вызывающим кодом целочисленный рабочий массив для активных состояний поиска DFA.
pcre2_dfa_match_.* ; wscount ; Number of integer entries available in the DFA workspace. ; Число целочисленных элементов, доступных в рабочем массиве DFA.
pcre2_get_error_message_.* ; enumber ; PCRE2 error code to convert to explanatory text. ; Код ошибки PCRE2 для преобразования в поясняющий текст.
pcre2_get_error_message_.* ; buffer ; Destination for the error message in the selected code-unit width. ; Буфер для сообщения об ошибке с выбранной шириной кодовой единицы.
pcre2_get_error_message_.* ; size ; Capacity of the error-message buffer measured in code units. ; Вместимость буфера сообщения об ошибке в кодовых единицах.
pcre2_jit_compile_.* ; options ; JIT compilation options selecting complete or partial matching modes. ; Настройки JIT-компиляции, выбирающие режимы полного либо частичного совпадения.
pcre2_next_match_.* ; pstart_offset ; In/out subject offset adjusted for the next non-overlapping match. ; Входное и выходное смещение текста, изменяемое для следующего неперекрывающегося совпадения.
pcre2_next_match_.* ; poptions ; In/out matching options adjusted to handle continuation after the previous match. ; Входные и выходные настройки поиска, изменяемые для продолжения после прежнего совпадения.
pcre2_pattern_convert_.* ; plength ; Input pattern length in code units. ; Длина входного шаблона в кодовых единицах.
pcre2_pattern_convert_.* ; buffptr ; In/out pointer selecting a supplied buffer or receiving the allocated converted pattern. ; Входной и выходной указатель для выбора предоставленного буфера либо получения выделенного преобразованного шаблона.
pcre2_pattern_convert_.* ; bufflenptr ; In/out buffer capacity and resulting converted-pattern length in code units. ; Входная и выходная вместимость буфера и длина полученного преобразованного шаблона в кодовых единицах.
pcre2_regerror ; errcode ; POSIX regular-expression error code to format as text. ; Код ошибки регулярного выражения POSIX для форматирования в текст.
pcre2_regerror|pcre2_regexec|pcre2_regfree ; preg ; POSIX regular-expression object retaining the compiled pattern and error metadata. ; Объект регулярного выражения POSIX со скомпилированным шаблоном и сведениями об ошибке.
pcre2_regerror ; errbuf ; Destination for the zero-terminated error message. ; Буфер для сообщения об ошибке с завершающим нулём.
pcre2_regexec ; nmatch ; Number of match-range entries available in pmatch. ; Число записей диапазонов совпадения, доступных в pmatch.
pcre2_regexec ; pmatch ; Output array of subject offsets for the whole match and captured subexpressions. ; Выходной массив смещений текста для полного совпадения и захваченных подвыражений.
pcre2_regexec ; eflags ; POSIX execution flags controlling boundary and matching behaviour. ; Флаги выполнения POSIX, управляющие границами и поведением поиска.
pcre2_serialize_(?:decode|encode)_.* ; number_of_codes ; Number of compiled pattern objects to restore or serialize. ; Число объектов скомпилированных шаблонов для восстановления либо сериализации.
pcre2_serialize_(?:decode|get_number_of_codes)_.* ; bytes ; Serialized PCRE2 pattern data to decode or inspect. ; Сериализованные данные шаблонов PCRE2 для декодирования либо просмотра.
pcre2_serialize_encode_.* ; serialized_bytes ; Receives the allocated serialized-pattern byte buffer. ; Принимает выделенный байтовый буфер сериализованных шаблонов.
pcre2_serialize_encode_.* ; serialized_size ; Receives the serialized buffer length in bytes. ; Принимает длину сериализованного буфера в байтах.
pcre2_serialize_free_.* ; bytes ; Serialized-pattern buffer allocated by PCRE2 to release. ; Буфер сериализованных шаблонов, выделенный PCRE2, для освобождения.
pcre2_set_bsr_.* ; value ; Backslash-R newline convention: Unicode line endings or the restricted CR/LF set. ; Соглашение перевода строки для обратной косой черты с R: переводы строк Unicode либо ограниченный набор CR/LF.
pcre2_set_glob_escape_.* ; escape ; Character used to escape glob metacharacters during conversion. ; Символ экранирования метасимволов glob при преобразовании.
pcre2_set_glob_separator_.* ; separator ; Path-separator character recognized during glob conversion. ; Символ разделителя пути, распознаваемый при преобразовании glob.
pcre2_set_max_pattern_compiled_length_.* ; length ; Maximum permitted size of the compiled-pattern allocation in bytes. ; Максимальный разрешённый размер выделения скомпилированного шаблона в байтах.
pcre2_set_max_pattern_length_.* ; length ; Maximum permitted input-pattern length in code units. ; Максимальная разрешённая длина входного шаблона в кодовых единицах.
pcre2_set_max_varlookbehind_.* ; limit ; Maximum character length allowed for variable-length lookbehind assertions. ; Максимальная длина в символах для проверок назад переменной длины.
pcre2_set_newline_.* ; newline ; Newline convention used when compiling the pattern. ; Соглашение перевода строки, используемое при компиляции шаблона.
pcre2_set_offset_limit_.* ; limit ; Maximum subject offset at which an unanchored match may begin. ; Максимальное смещение текста, с которого может начаться непривязанное совпадение.
pcre2_set_optimize_.* ; directive ; Optimization directive enabling or disabling the selected compile-time optimization. ; Директива оптимизации, включающая либо выключающая выбранную оптимизацию компиляции.
pcre2_set_recursion_limit_.* ; limit ; Matching-depth limit configured through the legacy recursion-limit interface. ; Предел глубины поиска, задаваемый через прежний интерфейс ограничения рекурсии.
pcre2_set_substitute_case_callout_.* ; substitute_case_callout ; Callback performing case conversion of replacement text during substitution. ; Обработчик преобразования регистра текста замены во время подстановки.
pcre2_set_substitute_case_callout_.* ; substitute_case_callout_data ; Application context passed to the substitution case-conversion callback. ; Контекст приложения, передаваемый обработчику преобразования регистра при подстановке.
pcre2_substitute_.* ; subject ; Original subject text in which matches are replaced. ; Исходный исследуемый текст, в котором заменяются совпадения.
pcre2_substitute_.* ; length ; Subject length in code units, or PCRE2_ZERO_TERMINATED. ; Длина исследуемого текста в кодовых единицах либо PCRE2_ZERO_TERMINATED.
pcre2_substitute_.* ; start_offset ; Starting match-search offset in subject code units. ; Начальное смещение поиска совпадений в кодовых единицах исследуемого текста.
pcre2_substitute_.* ; options ; Matching and substitution flags selecting global replacement and replacement-text interpretation. ; Флаги поиска и подстановки, выбирающие глобальную замену и интерпретацию текста замены.
pcre2_substitute_.* ; replacement ; Replacement template containing literal text and supported capture references. ; Шаблон замены с буквальным текстом и поддерживаемыми ссылками на группы захвата.
pcre2_substitute_.* ; rlength ; Replacement-template length in code units, or PCRE2_ZERO_TERMINATED. ; Длина шаблона замены в кодовых единицах либо PCRE2_ZERO_TERMINATED.
pcre2_substitute_.* ; buffer ; Destination for the text produced by substitution. ; Буфер для текста, полученного подстановкой.
pcre2_substitute_.* ; blength ; In/out output-buffer capacity and resulting text length, measured in code units. ; Входная и выходная вместимость выходного буфера и длина результата в кодовых единицах.
pcre2_substring_.* ; stringname ; Name of the captured group to locate in the pattern or match result. ; Имя захваченной группы для поиска в шаблоне либо результате совпадения.
pcre2_substring_.* ; stringnumber ; Capture-group number, with zero selecting the complete match. ; Номер группы захвата, причём ноль выбирает полное совпадение.
pcre2_substring_copy_.* ; buffer ; Caller-provided destination for the captured substring and terminating zero. ; Предоставленный вызывающим кодом буфер для захваченной подстроки и завершающего нуля.
pcre2_substring_copy_.* ; sizeptr ; In/out destination capacity and copied substring length, measured in code units. ; Входная и выходная вместимость цели и длина скопированной подстроки в кодовых единицах.
pcre2_substring_(?:get|length)_.* ; sizeptr ; Receives the captured substring length in code units. ; Принимает длину захваченной подстроки в кодовых единицах.
pcre2_substring_get_.* ; stringptr ; Receives an allocated copy of the captured substring. ; Принимает выделенную копию захваченной подстроки.
pcre2_substring_free_.* ; string ; Captured-substring buffer allocated by PCRE2 to release. ; Буфер захваченной подстроки, выделенный PCRE2, для освобождения.
pcre2_substring_list_free_.* ; list ; Allocated list of captured-substring copies to release. ; Выделенный список копий захваченных подстрок для освобождения.
pcre2_substring_list_get_.* ; listptr ; Receives an allocated array of pointers to captured-substring copies. ; Принимает выделенный массив указателей на копии захваченных подстрок.
pcre2_substring_list_get_.* ; lengthsptr ; Receives the corresponding array of substring lengths in code units. ; Принимает соответствующий массив длин подстрок в кодовых единицах.
pcre2_substring_nametable_scan_.* ; firstptr ; Receives the first name-table entry matching the requested capture name. ; Принимает первую запись таблицы имён, соответствующую требуемому имени группы захвата.
pcre2_substring_nametable_scan_.* ; lastptr ; Receives the last name-table entry matching the requested capture name. ; Принимает последнюю запись таблицы имён, соответствующую требуемому имени группы захвата.
''')


def geometry_terminal_rules(add):
    role_table(add, 'cute-c2', 'bundles_extra:cute_c2', r'''
c2(?:CastRay|Rayto.*) ; A ; Ray containing origin, direction and maximum travel parameter. ; Луч с началом, направлением и максимальным параметром продвижения.
c2(?:AABBto.*|Capsuleto.*|Circleto.*|Polyto.*|Collid.*|GJK|TOI) ; A ; First collision shape, represented by its bounds, centre/radius, capsule endpoints or polygon vertices. ; Первая проверяемая фигура, представленная границами, центром и радиусом, концами капсулы либо вершинами многоугольника.
c2(?:.*to.*|CastRay|Collid.*|GJK|TOI) ; B ; Second collision shape or ray-test target, in the representation selected by its shape type. ; Вторая фигура столкновения либо цель проверки луча в представлении выбранного типа фигуры.
c2Collided? ; ax ; Optional model-to-world transform for polygon A; ignored for boxes, circles and capsules, with null selecting the identity. ; Необязательное преобразование многоугольника A из локальных координат в мировые; для прямоугольников, окружностей и капсул игнорируется, ноль выбирает тождественное преобразование.
c2(?:Collided?|CastRay) ; bx ; Optional model-to-world transform for polygon B; ignored for boxes, circles and capsules, with null selecting the identity. ; Необязательное преобразование многоугольника B из локальных координат в мировые; для прямоугольников, окружностей и капсул игнорируется, ноль выбирает тождественное преобразование.
c2.* ; ax|ax_ptr ; Optional rotation and translation mapping shape A's local coordinates into the common collision space. ; Необязательные поворот и перенос из локальных координат фигуры A в общее пространство проверки столкновений.
c2.* ; bx|bx_ptr ; Optional rotation and translation mapping shape B's local coordinates into the common collision space. ; Необязательные поворот и перенос из локальных координат фигуры B в общее пространство проверки столкновений.
c2.* ; typeA ; Shape-kind tag identifying how the A pointer is interpreted. ; Признак вида фигуры, определяющий интерпретацию указателя A.
c2.* ; typeB ; Shape-kind tag identifying how the B pointer is interpreted. ; Признак вида фигуры, определяющий интерпретацию указателя B.
c2.* ; m ; Output contact manifold with contact points, penetration depths and a normal from A to B. ; Выходное описание контакта с точками, глубинами проникновения и нормалью от A к B.
c2(?:CastRay|Rayto.*) ; out ; Receives ray-hit distance parameter and the unit surface normal at impact. ; Принимает параметр расстояния попадания луча и единичную нормаль поверхности в месте контакта.
c2BBVerts ; out ; Destination for the four corner vertices of the axis-aligned box. ; Буфер для четырёх угловых вершин прямоугольника с осями, параллельными координатным.
c2BBVerts ; bb ; Axis-aligned box defined by its minimum and maximum corner coordinates. ; Прямоугольник с осями, параллельными координатным, заданный минимальным и максимальным углами.
c2(?:Absv|CCW90|Hmax|Hmin|Len|Neg|Norm|SafeNorm|Skew) ; a ; Two-dimensional vector transformed, normalized or reduced by the selected operation. ; Двумерный вектор для преобразования, нормализации либо свёртки выбранной операцией.
c2(?:Add|Sub|Det2|Dot|Lerp|Maxv|Minv|Mulvv|Parallel) ; a ; First two-dimensional vector operand. ; Первый двумерный векторный операнд.
c2(?:Add|Sub|Det2|Dot|Lerp|Maxv|Minv|Mulvv|Parallel) ; b ; Second two-dimensional vector operand. ; Второй двумерный векторный операнд.
c2Clampv ; a ; Vector whose coordinates are clamped independently. ; Вектор, координаты которого ограничиваются независимо.
c2Clampv ; lo ; Per-coordinate lower bounds of the permitted vector range. ; Покомпонентные нижние границы разрешённого диапазона вектора.
c2Clampv ; hi ; Per-coordinate upper bounds of the permitted vector range. ; Покомпонентные верхние границы разрешённого диапазона вектора.
c2Div|c2Mulvs ; a ; Two-dimensional vector to divide or multiply by the scalar. ; Двумерный вектор для деления либо умножения на скаляр.
c2Div ; b ; Scalar divisor applied to both vector coordinates. ; Скалярный делитель обеих координат вектора.
c2Mulvs ; b ; Scalar multiplier applied to both vector coordinates. ; Скалярный множитель обеих координат вектора.
c2(?:Dist|Project|Origin) ; h ; Half-space boundary described by its normal and signed offset from the origin. ; Граница полуплоскости, заданная нормалью и знаковым смещением от начала координат.
c2(?:Dist|Project) ; p ; Point whose signed distance or projection onto the boundary is calculated. ; Точка для расчёта знакового расстояния либо проекции на границу.
c2GJK ; outA ; Optional destination for the closest point on shape A. ; Необязательная цель для ближайшей точки фигуры A.
c2GJK ; outB ; Optional destination for the closest point on shape B. ; Необязательная цель для ближайшей точки фигуры B.
c2GJK|c2TOI ; use_radius ; Nonzero includes the rounded radius of circles and capsules in the distance or impact calculation. ; Ненулевое значение учитывает радиус окружностей и капсул при расчёте расстояния либо контакта.
c2GJK ; iterations ; Optional destination for the number of GJK iterations performed. ; Необязательная цель для числа выполненных итераций GJK.
c2GJK ; cache ; In/out simplex cache retaining support-point indices and metrics for repeated distance queries. ; Входной и выходной кеш симплекса с индексами опорных точек и метриками для повторных запросов расстояния.
c2Hull ; verts ; In/out vertex array rearranged to contain the convex hull. ; Входной и выходной массив вершин, переставляемый для представления выпуклой оболочки.
c2Hull|c2Norms ; count ; Number of vertices supplied in the polygon array. ; Число вершин в переданном массиве многоугольника.
c2Norms ; verts ; Ordered polygon vertices from which edge normals are calculated. ; Упорядоченные вершины многоугольника для расчёта нормалей рёбер.
c2Norms ; norms ; Destination array for one normal per polygon edge. ; Выходной массив для одной нормали на ребро многоугольника.
c2Inflate ; shape ; Mutable collision shape to enlarge or shrink. ; Изменяемая фигура столкновения для увеличения либо уменьшения.
c2Inflate ; type ; Shape-kind tag selecting the appropriate inflation procedure. ; Признак вида фигуры, выбирающий способ увеличения.
c2Inflate ; skin_factor ; Signed distance added to the shape's radius or supporting boundaries. ; Знаковое расстояние, добавляемое к радиусу либо опорным границам фигуры.
c2Intersect ; a|b ; One endpoint of the segment intersecting the clipping boundary. ; Один конец отрезка, пересекающего границу отсечения.
c2Intersect ; da ; Signed boundary distance of endpoint a. ; Знаковое расстояние конца a до границы.
c2Intersect ; db ; Signed boundary distance of endpoint b. ; Знаковое расстояние конца b до границы.
c2Lerp ; t ; Interpolation fraction, with 0 selecting a and 1 selecting b. ; Доля интерполяции: 0 выбирает a, 1 выбирает b.
c2MakePoly ; p ; In/out polygon whose supplied vertices are converted to a convex hull with edge normals. ; Входной и выходной многоугольник, переданные вершины которого преобразуются в выпуклую оболочку с нормалями рёбер.
c2Parallel ; kTol ; Componentwise tolerance after scaling the vectors to equal length. ; Покомпонентный допуск после приведения векторов к одинаковой длине.
c2Rot|c2SinCos|c2Transform ; radians ; Rotation angle measured in radians. ; Угол поворота, измеренный в радианах.
c2Rot[XY] ; r ; Rotation represented by its sine and cosine. ; Поворот, представленный синусом и косинусом.
c2SinCos ; s ; Receives the sine of the supplied angle. ; Принимает синус переданного угла.
c2SinCos ; c ; Receives the cosine of the supplied angle. ; Принимает косинус переданного угла.
c2TOI ; vA ; Linear displacement of shape A during the normalized motion interval. ; Линейное перемещение фигуры A за нормированный интервал движения.
c2TOI ; vB ; Linear displacement of shape B during the normalized motion interval. ; Линейное перемещение фигуры B за нормированный интервал движения.
c2Transform ; p ; Translation vector of the constructed rigid transform. ; Вектор переноса создаваемого жёсткого преобразования.
c2V ; x ; Horizontal coordinate of the constructed vector. ; Горизонтальная координата создаваемого вектора.
c2V ; y ; Vertical coordinate of the constructed vector. ; Вертикальная координата создаваемого вектора.
''')
    for pattern, typ, en, ru in [
        ('c2Mulm.*','c2m','2×2 matrix','матрица 2×2'),
        ('c2Mulr.*','c2r','Rotation represented by sine and cosine','Поворот, представленный синусом и косинусом'),
        ('c2Mulx.*','c2x','Rigid transform containing rotation and translation','Жёсткое преобразование с поворотом и переносом')]:
        add('c2-left-'+typ, 'bundles_extra:cute_c2', pattern, 'a',
            en+' applied to the right operand, inversely or transposed in the T variant.',
            ru+'; задаёт преобразование правого операнда, обратное либо транспонированное в варианте T.', c_type=typ)
    for typ,en,ru in [('c2v','Vector being transformed','Преобразуемый вектор'),('c2m','Right-hand matrix factor','Правый матричный множитель'),
                      ('c2r','Right-hand rotation factor','Правый множитель поворота'),('c2x','Right-hand rigid-transform factor','Правый множитель жёсткого преобразования'),
                      ('c2h','Half-space boundary being transformed','Преобразуемая граница полуплоскости')]:
        add('c2-right-'+typ,'bundles_extra:cute_c2','c2Mul.*','b',en+'.',ru+'.',c_type=typ)
    geospatial_rules(add)
    terminal_rules(add)
    ea_libc_rules(add)


def geospatial_rules(add):
    role_table(add, 'shape', 'geospatial:shapelib', r'''
DBFGetFieldInfo ; pszFieldName ; Destination for the selected field's name. ; Буфер для имени выбранного поля.
DBF.* ; pszFieldName ; Database-field name to create or look up. ; Имя поля базы данных для создания либо поиска.
DBF.* ; eType ; Logical DBF field type selecting text, number, date or logical storage. ; Логический тип поля DBF, выбирающий текстовое, числовое, календарное либо логическое хранение.
DBF.* ; chType ; Native one-character DBF field-type code. ; Собственный однобуквенный код типа поля DBF.
DBF.* ; nWidth ; Field width in bytes in each fixed-width DBF record. ; Ширина поля в байтах каждой записи DBF фиксированного размера.
DBF.* ; nDecimals ; Number of decimal fractional digits declared for the numeric field. ; Объявленное число десятичных знаков дробной части числового поля.
DBF.* ; iField ; Zero-based index of the database column. ; Индекс столбца базы данных, начиная с нуля.
DBF.* ; iShape|hEntity ; Zero-based row or shape-record index in the attribute table. ; Индекс строки либо записи фигуры в таблице атрибутов, начиная с нуля.
DBF.* ; pszDBFFile|pszFilename ; Filesystem path of the DBF attribute file to open or create. ; Путь файла атрибутов DBF для открытия либо создания.
DBF.* ; pszCodePage ; Code-page identifier specifying the text encoding of DBF fields. ; Идентификатор кодовой страницы, задающий кодирование текста полей DBF.
(?:DBF|SHP|SBN).* ; psHooks ; Custom file-I/O, numeric-conversion and diagnostic hooks used to access the dataset. ; Пользовательские обработчики файлового ввода-вывода, преобразования чисел и диагностики для доступа к набору данных.
SASetup(?:Default|Utf8)Hooks ; psHooks ; Hook table initialized with standard file operations or their UTF-8 path variant. ; Таблица обработчиков, инициализируемая стандартными файловыми операциями либо их вариантом с путями UTF-8.
DBFGetFieldInfo ; pnWidth ; Receives the selected field's fixed width in bytes. ; Принимает фиксированную ширину выбранного поля в байтах.
DBFGetFieldInfo ; pnDecimals ; Receives the number of decimal fractional digits declared for the field. ; Принимает объявленное число десятичных знаков дробной части поля.
DBFMarkRecordDeleted ; bIsDeleted ; Nonzero sets the record's deletion marker, while zero clears it. ; Ненулевое значение устанавливает отметку удаления записи, ноль снимает её.
(?:DBF|SHP).* ; pszAccess ; File-access mode selecting reading or updating of the dataset. ; Режим файлового доступа для чтения либо изменения набора данных.
DBFReorderFields ; panMap ; New-position array containing the old field index to place at each position. ; Массив новых позиций с прежним индексом поля, помещаемого в каждую позицию.
DBFSetLastModifiedDate ; nYYSince1900 ; Modification year stored as the number of years since 1900. ; Год изменения, хранимый как число лет после 1900 года.
DBFSetLastModifiedDate ; nMM ; Modification month number from 1 to 12. ; Номер месяца изменения от 1 до 12.
DBFSetLastModifiedDate ; nDD ; Modification day of the month. ; День месяца изменения.
DBFSetWriteEndOfFileChar ; bWriteFlag ; Nonzero requests writing the DBF end-of-file marker. ; Ненулевое значение запрашивает запись маркера конца файла DBF.
DBFWriteAttributeDirectly ; pValue ; Already formatted field bytes copied directly into the fixed-width record. ; Заранее форматированные байты поля для прямого копирования в запись фиксированного размера.
DBFWriteDateAttribute ; dateFieldValue ; Date components to encode into the selected DBF field. ; Компоненты даты для кодирования в выбранное поле DBF.
DBFWriteDoubleAttribute ; dFieldValue ; Real numeric value assigned to the selected field. ; Вещественное числовое значение выбранного поля.
DBFWriteIntegerAttribute ; nFieldValue ; Integer value assigned to the selected field. ; Целое значение выбранного поля.
DBFWriteLogicalAttribute ; lFieldValue ; DBF logical-value character written to the selected field. ; Символ логического значения DBF для записи в выбранное поле.
DBFWriteStringAttribute ; pszFieldValue ; Text value written to the selected database field. ; Текстовое значение для записи в выбранное поле базы данных.
DBFWriteTuple ; pRawTuple ; Complete raw fixed-width DBF record bytes to write. ; Полные исходные байты записи DBF фиксированного размера для записи.
SBN.* ; hSBN ; Open on-disk SBN spatial-index handle used to locate candidate shapes. ; Дескриптор открытого дискового пространственного индекса SBN для поиска возможных фигур.
SBNOpenDiskTree ; pszSBNFilename ; Filesystem path of the SBN spatial-index file. ; Путь файла пространственного индекса SBN.
(?:SBN|SHP).* ; padfBoundsMin ; Minimum coordinates of the query or root bounding box, one per dimension. ; Минимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение.
(?:SBN|SHP).* ; padfBoundsMax ; Maximum coordinates of the query or root bounding box, one per dimension. ; Максимальные координаты поискового либо корневого ограничивающего прямоугольника, по одной на измерение.
(?:SBN|SHP).* ; pnShapeCount ; Receives the number of candidate shape identifiers returned by the spatial query. ; Принимает число идентификаторов возможных фигур, возвращённых пространственным запросом.
SBNSearchDiskTreeInteger ; bMinX ; Quantized minimum horizontal coordinate of the search rectangle. ; Квантованная минимальная горизонтальная координата поискового прямоугольника.
SBNSearchDiskTreeInteger ; bMinY ; Quantized minimum vertical coordinate of the search rectangle. ; Квантованная минимальная вертикальная координата поискового прямоугольника.
SBNSearchDiskTreeInteger ; bMaxX ; Quantized maximum horizontal coordinate of the search rectangle. ; Квантованная максимальная горизонтальная координата поискового прямоугольника.
SBNSearchDiskTreeInteger ; bMaxY ; Quantized maximum vertical coordinate of the search rectangle. ; Квантованная максимальная вертикальная координата поискового прямоугольника.
SBNSearchFreeIds ; panShapeId ; Allocated array of spatial-search result identifiers to release. ; Выделенный массив идентификаторов результата пространственного поиска для освобождения.
SHPCheckBoundsOverlap ; padfBox1Min|padfBox2Min ; Minimum coordinate vector of one of the two compared bounding boxes. ; Вектор минимальных координат одного из двух сравниваемых ограничивающих прямоугольников.
SHPCheckBoundsOverlap ; padfBox1Max|padfBox2Max ; Maximum coordinate vector of one of the two compared bounding boxes. ; Вектор максимальных координат одного из двух сравниваемых ограничивающих прямоугольников.
SHPCheckBoundsOverlap|SHPCreateTree ; nDimension ; Number of coordinate dimensions used by the bounding boxes. ; Число координатных измерений, используемых ограничивающими прямоугольниками.
SHP.* ; hDiskTree ; Open disk-backed QIX spatial-index handle. ; Дескриптор открытого дискового пространственного индекса QIX.
SHP.* ; pszShapeFile ; Filesystem base path of the shapefile geometry dataset. ; Базовый путь файловой системы к геометрическому набору shapefile.
SHP.* ; nShapeType|nSHPType ; Geometry type code, such as point, polyline, polygon or multipatch. ; Код типа геометрии, например точка, ломаная, многоугольник либо составная поверхность.
SHPCreateObject ; nShapeId ; Shape record identifier stored in the created geometry object. ; Идентификатор записи фигуры, сохраняемый в создаваемом геометрическом объекте.
SHPCreateObject ; nParts ; Number of constituent parts or rings in the geometry. ; Число составных частей либо колец геометрии.
SHPCreateObject ; panPartStart ; Vertex-array starting index of each geometry part. ; Начальный индекс каждой части геометрии в массиве вершин.
SHPCreateObject ; panPartType ; Type code of each geometry part, particularly for multipatch objects. ; Код типа каждой части геометрии, в особенности составных поверхностей.
SHPCreate(?:Simple)?Object ; nVertices ; Total number of vertices in the supplied coordinate arrays. ; Полное число вершин в переданных массивах координат.
SHPCreate(?:Simple)?Object ; padfX ; Array of horizontal X coordinates, one per vertex. ; Массив горизонтальных координат X, по одной на вершину.
SHPCreate(?:Simple)?Object ; padfY ; Array of vertical Y coordinates, one per vertex. ; Массив вертикальных координат Y, по одной на вершину.
SHPCreate(?:Simple)?Object ; padfZ ; Optional array of elevation Z coordinates, one per vertex. ; Необязательный массив высотных координат Z, по одной на вершину.
SHPCreateObject ; padfM ; Optional array of per-vertex measure values. ; Необязательный массив измеряемых значений для каждой вершины.
SHPCreateTree ; nMaxDepth ; Maximum subdivision depth of the spatial search tree. ; Максимальная глубина разбиения дерева пространственного поиска.
SHP.* ; hTree ; In-memory spatial tree retaining bounding boxes and shape identifiers. ; Пространственное дерево в памяти с ограничивающими прямоугольниками и идентификаторами фигур.
SHPGetInfo ; pnEntities ; Receives the number of geometry records in the dataset. ; Принимает число геометрических записей набора данных.
SHPGetInfo ; pnShapeType ; Receives the dataset's geometry-type code. ; Принимает код типа геометрии набора данных.
SHPGetInfo ; padfMinBound ; Receives the minimum dataset bounds for X, Y, Z and M. ; Принимает минимальные границы набора данных по X, Y, Z и M.
SHPGetInfo ; padfMaxBound ; Receives the maximum dataset bounds for X, Y, Z and M. ; Принимает максимальные границы набора данных по X, Y, Z и M.
SHPOpenDiskTree ; pszQIXFilename ; Filesystem path of the QIX spatial-index file. ; Путь файла пространственного индекса QIX.
SHPOpenLLEx ; bRestoreSHX ; Nonzero allows rebuilding a missing or damaged SHX index from geometry records. ; Ненулевое значение разрешает восстановление отсутствующего либо повреждённого индекса SHX по геометрическим записям.
SHPPartTypeName ; nPartType ; Multipatch part-type code whose name is requested. ; Код типа части составной поверхности, имя которого запрашивается.
SHPReadObject ; iShape ; Zero-based index of the geometry record to read. ; Индекс читаемой геометрической записи, начиная с нуля.
SHPWriteObject ; iShape ; Geometry record index to replace, or -1 to append a new record. ; Индекс заменяемой геометрической записи либо -1 для добавления новой.
SHPSetFastModeReadObject ; bFastMode ; Nonzero enables reuse of an internal geometry object during reading. ; Ненулевое значение включает повторное использование внутреннего геометрического объекта при чтении.
SHPWriteTree(?:LL)? ; pszFilename ; Destination path for the serialized spatial tree. ; Целевой путь сериализованного пространственного дерева.
''')
    role_table(add, 'h3', 'geospatial:h3', r'''
areNeighborCells ; out ; Receives whether the two cells share an edge. ; Принимает признак общего ребра у двух ячеек.
cellToBoundary|directedEdgeToBoundary ; gp|gb ; Destination boundary containing the vertex count and geographic coordinates in radians. ; Выходная граница с числом вершин и географическими координатами в радианах.
cellToCenterChild|cellToChildren|cellToChildrenSize|childPosToCell ; childRes ; Resolution of the requested descendant cells, from 0 to 15. ; Разрешение требуемых дочерних ячеек от 0 до 15.
cellToChildPos|cellToParent ; parentRes ; Resolution of the ancestor cell used for the hierarchy operation. ; Разрешение предковой ячейки, используемой операцией иерархии.
cellToChildPos ; out ; Receives the cell's position in the ordered children of the selected ancestor. ; Принимает позицию ячейки в упорядоченных потомках выбранного предка.
cellToChildrenSize ; out ; Receives the number of descendants at the requested resolution. ; Принимает число потомков на требуемом разрешении.
cellToLocalIj|localIjToCell ; mode ; Coordinate-conversion mode, currently required to be zero. ; Режим преобразования координат, который в текущем API должен быть нулевым.
cellToLocalIj ; out ; Receives local integer I/J grid coordinates relative to the origin cell. ; Принимает локальные целочисленные координаты сетки I/J относительно исходной ячейки.
localIjToCell ; ij ; Local integer I/J coordinates interpreted relative to the origin cell. ; Локальные целочисленные координаты I/J относительно исходной ячейки.
cellToVertex ; vertexNum ; Zero-based corner number within the cell boundary. ; Номер угла границы ячейки, начиная с нуля.
cellsToLinkedMultiPolygon|compactCells ; numHexes ; Number of input H3 cell indices. ; Число входных индексов ячеек H3.
cellsToLinkedMultiPolygon ; out ; Destination linked polygon structure receiving outer loops and holes. ; Выходная связная структура многоугольников для внешних контуров и отверстий.
childPosToCell ; childPos ; Ordered descendant position identifying a child at the requested resolution. ; Позиция в порядке потомков, определяющая дочернюю ячейку требуемого разрешения.
constructCell|latLngToCell|getHexagon.*|getNumCells|getPentagons|uncompactCells(?:Size)?|maxPolygonToCellsSize(?:Experimental)?|polygonToCells(?:Experimental)? ; res ; H3 grid resolution from 0 for the coarsest cells to 15 for the finest. ; Разрешение сетки H3 от 0 для самых крупных ячеек до 15 для самых мелких.
constructCell ; baseCellNumber ; Base-cell number selecting the root cell of the index hierarchy. ; Номер базовой ячейки, выбирающий корень иерархии индекса.
constructCell ; digits ; Resolution-by-resolution child-direction digits forming the cell index. ; Цифры направлений дочерних ячеек по уровням разрешения, образующие индекс ячейки.
degsToRads ; degrees ; Angle in degrees to convert to radians. ; Угол в градусах для преобразования в радианы.
radsToDegs ; radians ; Angle in radians to convert to degrees. ; Угол в радианах для преобразования в градусы.
describeH3Error ; err ; H3 error code whose explanatory text is requested. ; Код ошибки H3, для которого запрашивается поясняющий текст.
destroyLinkedMultiPolygon ; polygon ; Linked geographic polygon structure whose allocated loops and vertices are released. ; Связная структура географических многоугольников, выделенные контуры и вершины которой освобождаются.
getIndexDigit ; res ; Hierarchy resolution whose child-direction digit is requested. ; Разрешение иерархии, для которого запрашивается цифра направления потомка.
gridDisk.*|gridDisksUnsafe|gridRing.*|maxGrid(?:Disk|Ring)Size ; k ; Grid radius measured in cell-to-cell steps from the origin. ; Радиус сетки, измеренный переходами между ячейками от исходной ячейки.
gridDiskDistances.* ; distances ; Output array of step distances corresponding to the returned cell indices. ; Выходной массив расстояний в переходах, соответствующих возвращённым индексам ячеек.
gridDisksUnsafe ; length ; Number of origin cells whose grid disks are generated. ; Число исходных ячеек, для которых строятся диски сетки.
gridDistance ; distance ; Receives the shortest grid-step distance between the cells. ; Принимает кратчайшее расстояние между ячейками в переходах сетки.
gridPathCellsSize ; size ; Receives the number of cells needed to store the grid path. ; Принимает число ячеек, необходимое для хранения пути по сетке.
h3ToString ; sz ; Capacity of the textual index buffer in bytes, including the terminating zero. ; Вместимость буфера текстового индекса в байтах, включая завершающий ноль.
maxFaceCount ; out ; Receives the maximum number of icosahedron faces intersected by the cell. ; Принимает максимальное число граней икосаэдра, пересекаемых ячейкой.
maxGrid(?:Disk|Ring)Size ; out ; Receives the maximum number of cell indices required for the requested grid neighbourhood. ; Принимает максимальное число индексов ячеек, требуемое для заданной окрестности сетки.
maxPolygonToCellsSize(?:Experimental)?|polygonToCells(?:Experimental)? ; geoPolygon|polygon ; Geographic polygon containing an outer loop and optional holes, with angular coordinates in radians. ; Географический многоугольник с внешним контуром и необязательными отверстиями, с угловыми координатами в радианах.
maxPolygonToCellsSize|polygonToCells ; flags ; Reserved polygon-fill options, required to be zero by this API variant. ; Зарезервированные настройки заполнения многоугольника, которые в этом варианте API должны быть нулевыми.
maxPolygonToCellsSizeExperimental|polygonToCellsExperimental ; flags ; Containment selection: cell centre, full cell, any overlap or bounding-box overlap. ; Выбор включения: центр ячейки, вся ячейка, любое пересечение либо пересечение ограничивающего прямоугольника.
maxPolygonToCellsSize(?:Experimental)? ; out ; Receives an upper bound on the number of output cell indices needed for polygon coverage. ; Принимает верхнюю оценку числа выходных индексов ячеек для покрытия многоугольника.
polygonToCellsExperimental ; size ; Capacity of the output array measured in H3 indices. ; Вместимость выходного массива, измеренная в индексах H3.
uncompactCells(?:Size)? ; numCompacted ; Number of input compacted cell indices. ; Число входных индексов уплотнённых ячеек.
uncompactCells ; numOut ; Capacity of the expanded output cell-index array. ; Вместимость выходного массива развёрнутых индексов ячеек.
uncompactCellsSize ; out ; Receives the required number of cell indices after expansion to the target resolution. ; Принимает требуемое число индексов ячеек после развёртывания до целевого разрешения.
''')
    for symbol,en,ru in [('cellAreaKm2','cell area in square kilometres','площадь ячейки в квадратных километрах'),
                         ('cellAreaM2','cell area in square metres','площадь ячейки в квадратных метрах'),
                         ('cellAreaRads2','cell area in steradians (square radians)','площадь ячейки в стерадианах (квадратных радианах)'),
                         ('edgeLengthKm','directed-edge length in kilometres','длину направленного ребра в километрах'),
                         ('edgeLengthM','directed-edge length in metres','длину направленного ребра в метрах'),
                         ('edgeLengthRads','directed-edge angular length in radians','угловую длину направленного ребра в радианах')]:
        add('h3-measure-'+symbol,'geospatial:h3',symbol,'out|length','Receives the '+en+'.','Принимает '+ru+'.')


def terminal_rules(add):
    role_table(add, 'vterm', 'systems:libvterm', r'''
vterm_.* ; vt ; Virtual terminal instance retaining its dimensions, parser and input/output state. ; Экземпляр виртуального терминала с размерами, разборщиком и состоянием ввода-вывода.
vterm_build ; builder ; Terminal-construction settings containing dimensions, allocation hooks and builder options. ; Настройки создания терминала с размерами, обработчиками памяти и параметрами построения.
vterm_check_version ; major ; Major API version expected by the caller. ; Основной номер версии API, ожидаемой вызывающим кодом.
vterm_check_version ; minor ; Minor API version expected by the caller. ; Дополнительный номер версии API, ожидаемой вызывающим кодом.
vterm_color_(?:indexed|rgb) ; col ; Destination colour descriptor initialized as indexed or RGB. ; Описатель цвета, инициализируемый индексным либо RGB-представлением.
vterm_color_indexed ; idx ; Terminal colour-palette index. ; Индекс цветовой палитры терминала.
vterm_color_rgb ; red ; Red component from 0 to 255. ; Красная компонента от 0 до 255.
vterm_color_rgb ; green ; Green component from 0 to 255. ; Зелёная компонента от 0 до 255.
vterm_color_rgb ; blue ; Blue component from 0 to 255. ; Синяя компонента от 0 до 255.
vterm_color_is_equal ; a|b ; One of the two terminal colour descriptions compared for equality. ; Одно из двух описаний цвета терминала, сравниваемых на равенство.
vterm_copy_cells ; dest ; Destination cell rectangle receiving the copied contents. ; Целевой прямоугольник ячеек для копируемого содержимого.
vterm_copy_cells ; src ; Source cell rectangle whose contents are copied. ; Исходный прямоугольник ячеек, содержимое которого копируется.
vterm_copy_cells ; copycell ; Callback copying one cell from a source position to a destination position. ; Обработчик копирования одной ячейки из исходной позиции в целевую.
vterm_.* ; user ; Application context passed unchanged to the installed terminal callbacks. ; Контекст приложения, передаваемый установленным обработчикам терминала без изменения.
vterm_get_attr_type|vterm_state_get_penattr ; attr ; Text-pen attribute identifier, such as bold, underline or foreground colour. ; Идентификатор атрибута вывода текста, например полужирности, подчёркивания либо цвета символов.
vterm_get_prop_type|vterm_state_set_termprop ; prop ; Terminal-property identifier selecting cursor, title, alternate-screen or another terminal property. ; Идентификатор свойства терминала для выбора курсора, заголовка, альтернативного экрана либо другого свойства.
vterm_get_size ; rowsp ; Receives the terminal height in character-cell rows. ; Принимает высоту терминала в строках символьных ячеек.
vterm_get_size ; colsp ; Receives the terminal width in character-cell columns. ; Принимает ширину терминала в столбцах символьных ячеек.
vterm_input_write ; bytes ; Terminal input bytes, including text and escape sequences, to parse. ; Входные байты терминала, включая текст и управляющие последовательности, для разбора.
vterm_input_write ; len ; Number of supplied input bytes. ; Число переданных входных байтов.
vterm_keyboard_key ; key ; Symbolic non-character key identifier to encode for the terminal. ; Символический идентификатор несимвольной клавиши для кодирования терминалом.
vterm_keyboard_unichar ; c ; Unicode code point of the typed character. ; Кодовая точка Unicode введённого символа.
vterm_(?:keyboard_.*|mouse_.*) ; mod ; Active Shift, Alt and Control modifier-key mask. ; Маска активных модификаторов Shift, Alt и Control.
vterm_mouse_button ; button ; Mouse-button number whose state is reported. ; Номер кнопки мыши, состояние которой передаётся.
vterm_mouse_button ; pressed ; True reports a button press and false reports a release. ; Истина сообщает о нажатии кнопки, ложь — об отпускании.
vterm_mouse_move ; row ; Mouse position in terminal-cell rows. ; Позиция мыши в строках ячеек терминала.
vterm_mouse_move ; col ; Mouse position in terminal-cell columns. ; Позиция мыши в столбцах ячеек терминала.
vterm_new(?:_with_allocator)?|vterm_set_size ; rows ; Terminal height measured in character-cell rows. ; Высота терминала, измеренная строками символьных ячеек.
vterm_new(?:_with_allocator)?|vterm_set_size ; cols ; Terminal width measured in character-cell columns. ; Ширина терминала, измеренная столбцами символьных ячеек.
vterm_new_with_allocator ; funcs ; Custom allocation and deallocation callback table. ; Таблица пользовательских обработчиков выделения и освобождения памяти.
vterm_new_with_allocator ; allocdata ; Application context passed to the memory-allocation callbacks. ; Контекст приложения, передаваемый обработчикам выделения памяти.
vterm_output_read ; buffer ; Destination for bytes generated by terminal keyboard, mouse or response handling. ; Буфер для байтов, созданных обработкой клавиатуры, мыши либо ответов терминала.
vterm_output_read ; len ; Maximum number of queued output bytes to copy. ; Максимальное число копируемых выходных байтов из очереди.
vterm_output_set_callback ; func ; Callback receiving bytes generated for the terminal's external peer. ; Обработчик получения байтов, созданных для внешней стороны терминала.
vterm_parser_set_callbacks ; callbacks ; Parser callback table handling text, controls and escape-sequence events. ; Таблица обработчиков разбора текста, управляющих символов и событий управляющих последовательностей.
vterm_parser_set_emit_nul ; emit ; True requests parser events for NUL bytes instead of silently ignoring them. ; Истина запрашивает события разбора для нулевых байтов вместо их пропуска.
vterm_pos_cmp ; a|b ; One of two terminal row/column positions compared in reading order. ; Одна из двух позиций строка/столбец терминала, сравниваемых в порядке чтения.
vterm_rect_contains ; r ; Cell rectangle whose containment is tested. ; Прямоугольник ячеек, принадлежность которому проверяется.
vterm_rect_contains ; p ; Row/column position tested for lying inside the rectangle. ; Позиция строка/столбец, проверяемая на нахождение внутри прямоугольника.
vterm_rect_move ; rect ; In/out cell rectangle translated by the specified offsets. ; Входной и выходной прямоугольник ячеек, переносимый на заданные смещения.
vterm_rect_move ; row_delta ; Signed vertical translation in cell rows. ; Знаковый вертикальный перенос в строках ячеек.
vterm_rect_move ; col_delta ; Signed horizontal translation in cell columns. ; Знаковый горизонтальный перенос в столбцах ячеек.
vterm_screen_.* ; screen ; Terminal-screen layer retaining cells, damage tracking and screen callbacks. ; Экранный слой терминала с ячейками, учётом изменённых областей и обработчиками экрана.
vterm_screen_convert_color_to_rgb ; col ; In/out colour whose palette-index representation is resolved to RGB. ; Входной и выходной цвет, индексное представление которого преобразуется в RGB.
vterm_screen_enable_altscreen ; altscreen ; Nonzero enables support for a separate alternate screen buffer. ; Ненулевое значение включает поддержку отдельного альтернативного экранного буфера.
vterm_screen_enable_reflow ; reflow ; True enables rewrapping screen content when terminal width changes. ; Истина включает повторный перенос содержимого экрана при изменении ширины терминала.
vterm_screen_get_attrs_extent ; extent ; Receives the cell rectangle sharing the selected attributes around the position. ; Принимает прямоугольник ячеек с выбранными общими атрибутами вокруг позиции.
vterm_screen_get_attrs_extent ; attrs ; Attribute mask selecting which text properties define the matching extent. ; Маска атрибутов, выбирающая свойства текста для определения общей области.
vterm_screen_(?:get_attrs_extent|get_cell|is_eol) ; pos ; Screen-cell row and column to inspect. ; Строка и столбец просматриваемой экранной ячейки.
vterm_screen_get_cell ; cell ; Receives the cell's characters, width, text attributes and colours. ; Принимает символы, ширину, атрибуты текста и цвета ячейки.
vterm_screen_get_chars ; chars ; Destination array for Unicode code points extracted from the screen region. ; Выходной массив кодовых точек Unicode, извлечённых из области экрана.
vterm_screen_get_chars ; len ; Capacity of the destination array in Unicode code points. ; Вместимость выходного массива в кодовых точках Unicode.
vterm_screen_get_text ; len ; Capacity in bytes of the destination UTF-8 text buffer. ; Вместимость выходного текстового буфера UTF-8 в байтах.
vterm_screen_get_(?:chars|text) ; rect ; Cell rectangle from which text is extracted. ; Прямоугольник ячеек, из которого извлекается текст.
vterm_(?:screen|state)_reset ; hard ; Nonzero requests a full reset, while zero performs a soft reset. ; Ненулевое значение запрашивает полный сброс, ноль выполняет мягкий сброс.
vterm_screen_set_callbacks ; callbacks ; Screen callback table handling damage, scrolling, cursor movement and screen properties. ; Таблица экранных обработчиков изменений, прокрутки, движения курсора и свойств экрана.
vterm_screen_set_damage_merge ; size ; Granularity used to merge damaged screen regions before notification. ; Детальность объединения изменённых областей экрана перед уведомлением.
vterm_(?:screen|state)_set_default_colors ; default_fg ; Default foreground colour used by terminal text. ; Цвет символов по умолчанию для текста терминала.
vterm_(?:screen|state)_set_default_colors ; default_bg ; Default background colour used by terminal cells. ; Цвет фона по умолчанию для ячеек терминала.
vterm_(?:screen|state)_set_unrecognised_fallbacks ; fallbacks ; Fallback callback table for escape sequences not handled by the normal state parser. ; Таблица резервных обработчиков управляющих последовательностей, не обработанных обычным разбором состояния.
vterm_scroll_rect ; rect ; Cell rectangle within which scrolling and exposed-area erasure occur. ; Прямоугольник ячеек, внутри которого выполняются прокрутка и очистка открывшейся области.
vterm_scroll_rect ; downward ; Signed vertical scroll displacement in rows. ; Знаковое вертикальное смещение прокрутки в строках.
vterm_scroll_rect ; rightward ; Signed horizontal scroll displacement in columns. ; Знаковое горизонтальное смещение прокрутки в столбцах.
vterm_scroll_rect ; moverect ; Callback moving the preserved cell rectangle to its new position. ; Обработчик переноса сохраняемого прямоугольника ячеек в новую позицию.
vterm_scroll_rect ; eraserect ; Callback clearing the rectangle exposed by scrolling. ; Обработчик очистки прямоугольника, открывшегося после прокрутки.
vterm_set_utf8 ; is_utf8 ; Nonzero selects UTF-8 input decoding and zero selects the terminal's byte mode. ; Ненулевое значение выбирает декодирование входа UTF-8, ноль — байтовый режим терминала.
vterm_state_.* ; state ; Terminal-state layer retaining cursor, pen attributes, modes, palette and callbacks. ; Слой состояния терминала с курсором, атрибутами текста, режимами, палитрой и обработчиками.
vterm_state_get_cursorpos ; cursorpos ; Receives the current cursor row and column. ; Принимает текущие строку и столбец курсора.
vterm_state_get_default_colors ; default_fg ; Receives the default foreground colour. ; Принимает цвет символов по умолчанию.
vterm_state_get_default_colors ; default_bg ; Receives the default background colour. ; Принимает цвет фона по умолчанию.
vterm_state_get_lineinfo ; row ; Zero-based row whose line-mode information is queried. ; Строка, начиная с нуля, для которой запрашиваются сведения о режиме.
vterm_state_(?:get|set)_palette_color ; index ; Colour-palette entry index. ; Индекс элемента цветовой палитры.
vterm_state_get_palette_color ; col ; Receives the colour stored at the requested palette index. ; Принимает цвет, хранимый по требуемому индексу палитры.
vterm_state_set_palette_color ; col ; New colour assigned to the selected palette entry. ; Новый цвет выбранного элемента палитры.
vterm_state_get_penattr ; val ; Receives the selected text attribute in its corresponding value representation. ; Принимает выбранный атрибут текста в соответствующем представлении значения.
vterm_state_set_termprop ; val ; New property value in the representation required by the selected property. ; Новое значение свойства в представлении, требуемом выбранным свойством.
vterm_state_send_selection ; mask ; Selection-target mask identifying the clipboard or other selection destination. ; Маска целей выделения, определяющая буфер обмена либо другой получатель выделения.
vterm_state_send_selection ; frag ; Text fragment and continuation flags forming the transmitted selection content. ; Текстовый фрагмент и флаги продолжения передаваемого содержимого выделения.
vterm_state_set_bold_highbright ; bold_is_highbright ; Nonzero maps bold low-index colours to the bright palette range. ; Ненулевое значение отображает полужирные цвета младших индексов в яркую часть палитры.
vterm_state_set_callbacks ; callbacks ; State callback table for cursor, text, mode, property and scrolling changes. ; Таблица обработчиков состояния для изменений курсора, текста, режимов, свойств и прокрутки.
vterm_state_set_selection_callbacks ; callbacks ; Callback table for terminal selection and clipboard operations. ; Таблица обработчиков выделения терминала и операций буфера обмена.
vterm_state_set_selection_callbacks ; buffer ; Caller-provided working buffer for selection text processing. ; Предоставленный вызывающим кодом рабочий буфер обработки текста выделения.
vterm_state_set_selection_callbacks ; buflen ; Selection working-buffer capacity in bytes. ; Вместимость рабочего буфера выделения в байтах.
''')


def ea_libc_rules(add):
    role_table(add, 'ea-libc', 'bundles_extra:ea_libc', r'''
lmx_ea_(?:abs|labs|llabs|imaxabs|fabs|fabsf) ; value ; Signed integer or floating-point value whose absolute magnitude is requested. ; Знаковое целое либо значение с плавающей точкой, модуль которого запрашивается.
lmx_ea_fls.* ; value ; Integer whose most significant set-bit position is located. ; Целое, позиция старшего единичного бита которого определяется.
lmx_ea_(?:div|ldiv|lldiv|imaxdiv) ; a ; Integer dividend used to calculate quotient and remainder. ; Целое делимое для вычисления частного и остатка.
lmx_ea_(?:div|ldiv|lldiv|imaxdiv) ; b ; Nonzero integer divisor used to calculate quotient and remainder. ; Ненулевой целый делитель для вычисления частного и остатка.
lmx_ea_(?:bsearch|heapsort(?:_r)?|qsort(?:_r)?) ; base ; First element of the array being searched or sorted. ; Первый элемент массива для поиска либо сортировки.
lmx_ea_(?:bsearch|heapsort(?:_r)?|qsort(?:_r)?) ; count ; Number of array elements participating in the operation. ; Число элементов массива, участвующих в операции.
lmx_ea_(?:bsearch|heapsort(?:_r)?|qsort(?:_r)?) ; size ; Size in bytes of one array element. ; Размер одного элемента массива в байтах.
lmx_ea_(?:bsearch|heapsort(?:_r)?|qsort(?:_r)?) ; compare ; Comparison callback returning negative, zero or positive according to element ordering. ; Обработчик сравнения с отрицательным, нулевым либо положительным результатом согласно порядку элементов.
lmx_ea_(?:heapsort_r|qsort_r) ; context ; Application context passed as the first argument of the comparison callback. ; Контекст приложения, передаваемый первым аргументом обработчика сравнения.
lmx_ea_bsearch ; key ; Key compared against sorted array elements. ; Ключ, сравниваемый с элементами отсортированного массива.
lmx_ea_calloc ; count ; Number of zero-initialized elements to allocate. ; Число выделяемых элементов с нулевым начальным содержимым.
lmx_ea_calloc ; size ; Size of one allocated element in bytes. ; Размер одного выделяемого элемента в байтах.
lmx_ea_(?:is.*|toascii|tolower|toupper) ; ch ; Input character value interpreted by the facade's ASCII classification and case rules. ; Входное значение символа, интерпретируемое правилами классификации и регистра ASCII этого интерфейса.
lmx_ea_(?:isw.*|tow.*|wcwidth) ; codepoint ; Wide-character value used for classification, case conversion or terminal-column width. ; Значение широкого символа для классификации, преобразования регистра либо определения ширины в столбцах терминала.
lmx_ea_memr?chr ; src ; Input memory region searched for a matching byte. ; Входная область памяти для поиска совпадающего байта.
lmx_ea_memr?chr ; value ; Byte value to locate, obtained by unsigned-character conversion. ; Искомое значение байта, получаемое преобразованием к беззнаковому символу.
lmx_ea_memcmp ; a|b ; One of the two memory regions compared lexicographically as unsigned bytes. ; Одна из двух областей памяти, лексикографически сравниваемых как беззнаковые байты.
lmx_ea_mem(?:chr|rchr|cmp|cpy|move|set) ; n ; Number of bytes to inspect, copy, move or fill. ; Число байтов для просмотра, копирования, перемещения либо заполнения.
lmx_ea_memmem ; hay ; Bounded byte sequence in which the needle is sought. ; Ограниченная байтовая последовательность, в которой ищется образец.
lmx_ea_memmem ; hay_n ; Length of the searched memory region in bytes. ; Длина просматриваемой области памяти в байтах.
lmx_ea_memmem ; needle ; Byte pattern to locate within the searched memory. ; Байтовый образец для поиска в просматриваемой памяти.
lmx_ea_memmem ; needle_n ; Byte length of the searched-for pattern. ; Длина искомого образца в байтах.
lmx_ea_memset ; dst ; Destination memory region filled with the repeated byte. ; Целевая область памяти для заполнения повторяющимся байтом.
lmx_ea_memset ; value ; Value converted to an unsigned byte and written to every destination position. ; Значение, преобразуемое к беззнаковому байту и записываемое в каждую позицию цели.
lmx_ea_rand_r ; state ; In/out pseudorandom-generator state advanced for the next result. ; Входное и выходное состояние генератора псевдослучайных чисел, продвигаемое для следующего результата.
lmx_ea_str(?:cmp|coll|ncmp) ; a|b ; One of the two zero-terminated strings compared for ordering. ; Одна из двух строк с завершающим нулём, сравниваемых по порядку.
lmx_ea_strtok(?:_r)? ; s ; Mutable text to tokenize, or null to continue the previous scan. ; Изменяемый текст для выделения токенов либо ноль для продолжения прежнего просмотра.
lmx_ea_strtok(?:_r)? ; delimiters ; Set of delimiter characters separating tokens. ; Набор символов-разделителей токенов.
lmx_ea_strtok_r ; state ; In/out scan position retained between tokenization calls. ; Входная и выходная позиция просмотра, сохраняемая между вызовами выделения токенов.
lmx_ea_strto(?:ll|ull) ; s ; Textual integer representation to parse. ; Текстовое представление целого для разбора.
lmx_ea_strto(?:ll|ull) ; end ; Receives a pointer to the first character not consumed by number parsing. ; Принимает указатель на первый символ, не использованный при разборе числа.
lmx_ea_strto(?:ll|ull) ; base ; Numeral radix from 2 to 36, or zero for prefix-based automatic detection. ; Основание системы счисления от 2 до 36 либо ноль для автоматического определения по префиксу.
lmx_ea_str(?:chr|chrnul|rchr) ; c ; Character value whose first or last occurrence is requested. ; Значение символа, первое либо последнее вхождение которого запрашивается.
lmx_ea_str(?:cspn|spn|pbrk) ; reject|accept ; Set of characters defining the rejected or accepted portion of the scan. ; Набор символов, определяющий отклоняемую либо принимаемую часть просмотра.
lmx_ea_strn?str ; needle ; Zero-terminated substring sought within the input string. ; Подстрока с завершающим нулём, искомая во входной строке.
lmx_ea_strncmp ; n ; Maximum number of character bytes to compare. ; Максимальное число сравниваемых байтов символов.
lmx_ea_strndup ; n ; Maximum number of source bytes copied before appending a terminating zero. ; Максимальное число копируемых исходных байтов перед добавлением завершающего нуля.
lmx_ea_strnstr ; n ; Maximum number of input bytes searched for the substring. ; Максимальное число входных байтов для поиска подстроки.
lmx_ea_strnlen ; max_n ; Maximum number of bytes inspected while measuring string length. ; Максимальное число просматриваемых байтов при измерении длины строки.
lmx_ea_str.* ; s ; Zero-terminated source text to inspect, search or copy. ; Исходный текст с завершающим нулём для просмотра, поиска либо копирования.
lmx_ea_wcswidth ; text ; Wide-character text whose terminal display width is measured. ; Текст из широких символов, ширина отображения которого измеряется.
lmx_ea_wcswidth ; count ; Maximum number of wide-character elements inspected. ; Максимальное число просматриваемых элементов широких символов.
''')


def document_rules(add):
    role_table(add, 'expat', 'xlsxio:expat', r'''
XML_ErrorString ; code ; Expat parse-error code whose explanatory text is requested. ; Код ошибки разбора Expat, для которого запрашивается поясняющий текст.
XML_ExternalEntityParserCreate ; context ; Entity-reference context supplied by the external-entity callback, including namespace and open-entity information. ; Контекст ссылки на сущность из обработчика внешней сущности, включая пространства имён и открытые сущности.
XML_.* ; encoding ; Explicit input character-encoding name, or null to use XML encoding detection where permitted. ; Явное имя кодирования входных символов либо ноль для определения кодирования XML там, где это разрешено.
XML_FreeContentModel ; model ; Element-content model allocated for an element-declaration callback to release. ; Модель содержимого элемента, выделенная для обработчика объявления элемента, для освобождения.
XML_GetBuffer(?:64)? ; len ; Minimum writable byte capacity requested for the next input chunk. ; Минимальная доступная для записи вместимость в байтах для следующего входного фрагмента.
XML_GetInputContext(?:64)? ; offset ; Receives the current parse position as a byte offset inside the returned context buffer. ; Принимает текущую позицию разбора как байтовое смещение внутри возвращённого буфера контекста.
XML_GetInputContext(?:64)? ; size ; Receives the total byte length of the available input-context buffer. ; Принимает полную длину доступного буфера входного контекста в байтах.
XML_GetParsingStatus ; status ; Receives the parser's active, suspended or finished state and final-buffer flag. ; Принимает активное, приостановленное либо завершённое состояние разборщика и признак последнего буфера.
XML_(?:Get|Set)Property.* ; property ; Parser-property identifier whose value type must match this accessor. ; Идентификатор свойства разборщика, тип значения которого должен соответствовать этой функции доступа.
XML_GetProperty.* ; value ; Receives the current value of the selected parser property. ; Принимает текущее значение выбранного свойства разборщика.
XML_SetProperty.* ; value ; New value assigned to the selected parser property. ; Новое значение выбранного свойства разборщика.
XML_MemFree|XML_MemRealloc ; ptr ; Existing allocation managed by this parser's memory functions. ; Существующее выделение, управляемое функциями памяти этого разборщика.
XML_MemMalloc|XML_MemRealloc ; size ; Requested allocation size in bytes. ; Требуемый размер выделения в байтах.
XML_Parse(?:64)? ; s ; Next encoded XML input chunk to feed to the parser. ; Очередной закодированный входной фрагмент XML для передачи разборщику.
XML_Parse(?:Buffer)?(?:64)? ; len ; Number of bytes supplied in the current input chunk. ; Число байтов текущего входного фрагмента.
XML_Parse(?:Buffer)?(?:64)? ; isFinal ; Nonzero marks this chunk as the final input, requiring a complete XML document. ; Ненулевое значение отмечает фрагмент как последний, требуя завершённого XML-документа.
XML_ParserCreateNS ; namespaceSeparator ; Character separating namespace URI from local name in expanded element and attribute names. ; Символ между URI пространства имён и локальным именем в раскрытых именах элементов и атрибутов.
XML_ParserCreate_MM ; namespaceSeparator ; Optional pointer to the namespace separator character, or null to disable namespace expansion. ; Необязательный указатель на символ разделителя пространства имён либо ноль для отключения раскрытия имён.
XML_ParserCreate_MM ; memsuite ; Allocation, reallocation and free callbacks used by the parser. ; Обработчики выделения, изменения размера и освобождения памяти, используемые разборщиком.
XML_SetAllocTrackerActivationThreshold ; activationThresholdBytes ; Allocated-memory threshold in bytes after which memory-amplification checks activate. ; Порог выделенной памяти в байтах, после которого включается проверка усиления расхода памяти.
XML_SetBillionLaughsAttackProtectionActivationThreshold ; activationThresholdBytes ; Processed-input byte threshold after which entity-expansion amplification checks activate. ; Порог обработанного входа в байтах, после которого включается проверка усиления при раскрытии сущностей.
XML_SetAllocTrackerMaximumAmplification ; maximumAmplificationFactor ; Maximum permitted ratio used by the parser's allocation-amplification protection. ; Максимальное разрешённое отношение, используемое защитой разборщика от усиления расхода памяти.
XML_SetBillionLaughsAttackProtectionMaximumAmplification ; maximumAmplificationFactor ; Maximum permitted amplification factor for entity-expanded input. ; Максимальный разрешённый коэффициент увеличения входа при раскрытии сущностей.
XML_SetBase ; base ; Base URI used to resolve relative external-entity system identifiers. ; Базовый URI для разрешения относительных системных идентификаторов внешних сущностей.
XML_SetExternalEntityRefHandlerArg ; arg ; Custom value passed in place of the parser pointer to external-entity callbacks. ; Пользовательское значение, передаваемое вместо указателя разборщика обработчикам внешних сущностей.
XML_SetHashSalt ; hash_salt ; Salt value randomizing the parser's internal hash tables. ; Значение соли для рандомизации внутренних хеш-таблиц разборщика.
XML_SetHashSalt16Bytes ; entropy ; Sixteen entropy bytes used to randomize the parser's hash state. ; Шестнадцать байтов энтропии для рандомизации хеш-состояния разборщика.
XML_SetParamEntityParsing ; parsing ; Policy selecting whether parameter entities are never parsed, parsed unless standalone, or always parsed. ; Политика разбора параметрических сущностей: никогда, кроме автономных документов либо всегда.
XML_SetReparseDeferralEnabled ; enabled ; True defers repeated parsing of unfinished large tokens until sufficient additional input arrives. ; Истина откладывает повторный разбор незавершённых крупных токенов до поступления достаточного дополнительного входа.
XML_SetReturnNSTriplet ; do_nst ; Nonzero includes the original namespace prefix in expanded name triplets. ; Ненулевое значение включает исходный префикс пространства имён в тройки раскрытых имён.
XML_SetUnknownEncodingHandler ; encodingHandlerData ; Application context passed to the unknown-encoding callback. ; Контекст приложения, передаваемый обработчику неизвестного кодирования.
XML_SetUserData ; userData ; Application context forwarded to parser event callbacks. ; Контекст приложения, передаваемый обработчикам событий разбора.
XML_StopParser ; resumable ; True suspends parsing for later resumption, while false aborts it permanently. ; Истина приостанавливает разбор с возможностью продолжения, ложь окончательно прерывает его.
XML_UseForeignDTD ; useDTD ; True requests external-DTD processing even when no external subset is declared in the document. ; Истина запрашивает обработку внешнего DTD даже без объявления внешней части в документе.
''')
    events = [
        ('AttlistDecl','attdecl','attribute-list declarations','объявлений списков атрибутов'),
        ('CharacterData','handler','character-data fragments','фрагментов символьных данных'),
        ('Comment','handler','XML comments','комментариев XML'),
        ('Default','handler','raw markup not handled by a more specific callback','исходной разметки, не обработанной более специальным обработчиком'),
        ('DefaultHandlerExpand','handler','otherwise unhandled text with internal-entity expansion','не обработанного другими обработчиками текста с раскрытием внутренних сущностей'),
        ('ElementDecl','eldecl','element-content model declarations','объявлений моделей содержимого элементов'),
        ('EndElement','handler','closing element tags','закрывающих тегов элементов'),
        ('EntityDecl','handler','entity declarations','объявлений сущностей'),
        ('ExternalEntityRef','handler','references requiring external-entity input','ссылок, требующих входа внешней сущности'),
        ('NotStandalone','handler','dependence on external declarations in a non-standalone document','зависимости от внешних объявлений в неавтономном документе'),
        ('NotationDecl','handler','notation declarations','объявлений нотаций'),
        ('ProcessingInstruction','handler','processing instructions and their target/data','инструкций обработки с их целью и данными'),
        ('SkippedEntity','handler','entity references skipped by the parser','ссылок на сущности, пропущенных разборщиком'),
        ('StartElement','handler','opening element tags and their attributes','открывающих тегов элементов и их атрибутов'),
        ('UnknownEncoding','handler','mapping an unrecognized encoding name to character-conversion information','сопоставления неизвестного имени кодирования сведениям о преобразовании символов'),
        ('UnparsedEntityDecl','handler','unparsed entity declarations','объявлений неразбираемых сущностей'),
        ('XmlDecl','xmldecl','XML declarations containing version, encoding and standalone information','объявлений XML с версией, кодированием и автономностью')]
    for suffix,arg,en,ru in events:
        symbol='XML_Set'+suffix+('' if suffix=='DefaultHandlerExpand' else 'Handler')
        add('expat-event-'+suffix,'xlsxio:expat',symbol,arg,'Callback for '+en+'.','Обработчик '+ru+'.')
    for kind,en,ru in [('CdataSection','CDATA sections','разделов CDATA'),('DoctypeDecl','document-type declarations','объявлений типа документа'),
                       ('Element','elements','элементов'),('NamespaceDecl','namespace declarations','объявлений пространств имён')]:
        for phase,arg,enphase,ruphase in [('Start','start','start','начала'),('End','end','end','окончания')]:
            add('expat-paired-'+kind+phase,'xlsxio:expat','XML_Set(?:'+phase+')?'+kind+'Handler',arg,
                'Callback invoked at the '+enphase+' of '+en+'.','Обработчик '+ruphase+' '+ru+'.')
    gltf_rules(add)
    tree_document_rules(add)


def gltf_rules(add):
    role_table(add, 'cgltf', 'documents:cgltf', r'''
cgltf_parse ; data ; Encoded glTF JSON or GLB file bytes to parse. ; Байты закодированного файла glTF JSON либо GLB для разбора.
cgltf_.* ; data ; Parsed glTF asset graph containing scenes, nodes, meshes, materials, accessors and buffers. ; Разобранный граф ресурса glTF со сценами, узлами, сетками, материалами, способами доступа и буферами.
cgltf_animation_(?:channel|sampler)_index ; animation ; Animation object whose channel or sampler array owns the selected object. ; Объект анимации, массив каналов либо интерполяторов которого содержит выбранный объект.
cgltf_.*_index ; object ; Object within the owning asset or animation array whose zero-based index is requested. ; Объект внутри массива ресурса либо анимации, индекс которого начиная с нуля запрашивается.
cgltf_accessor_(?:read.*|unpack.*) ; accessor ; Data accessor specifying buffer view, element/component types, stride, normalization and optional sparse overrides. ; Описание доступа к данным с видом буфера, типами элементов и компонентов, шагом, нормализацией и необязательными разреженными заменами.
cgltf_accessor_read.* ; index ; Zero-based element index within the accessor. ; Индекс элемента внутри описания доступа, начиная с нуля.
cgltf_accessor_read_float|cgltf_accessor_unpack_floats ; out ; Destination array receiving converted floating-point components. ; Выходной массив преобразованных компонентов с плавающей точкой.
cgltf_accessor_read_uint ; out ; Destination array receiving unsigned integer components. ; Выходной массив беззнаковых целочисленных компонентов.
cgltf_accessor_read_(?:float|uint) ; element_size ; Number of scalar component slots available for the returned element. ; Число доступных мест скалярных компонентов для возвращаемого элемента.
cgltf_accessor_unpack_floats ; float_count ; Capacity of the destination measured in floating-point scalar values. ; Вместимость цели, измеренная скалярными значениями с плавающей точкой.
cgltf_accessor_unpack_indices ; out_component_size ; Byte width of one index value in the destination representation. ; Ширина одного значения индекса в выходном представлении в байтах.
cgltf_accessor_unpack_indices ; index_count ; Maximum number of index values the destination can hold. ; Максимальное число значений индексов, помещающихся в цели.
cgltf_buffer_view_data ; view ; Buffer slice describing the parent buffer, byte offset, byte length and optional stride. ; Срез буфера с родительским буфером, смещением и длиной в байтах, необязательным шагом.
cgltf_calc_size|cgltf_num_components ; type ; Accessor element shape, such as scalar, vector or matrix. ; Форма элемента доступа, например скаляр, вектор либо матрица.
cgltf_calc_size|cgltf_component_size ; component_type ; Numeric representation of each scalar component, determining its byte width. ; Числовое представление каждого скалярного компонента, определяющее его ширину в байтах.
cgltf_copy_extras_json ; extras ; Metadata locating the object's application-specific extras JSON. ; Метаданные расположения пользовательского JSON extras объекта.
cgltf_find_accessor ; prim ; Mesh primitive whose named vertex attributes are searched. ; Примитив сетки, именованные атрибуты вершин которого просматриваются.
cgltf_find_accessor ; type ; Attribute semantic, such as position, normal, texture coordinate or colour. ; Смысл атрибута, например позиция, нормаль, текстурная координата либо цвет.
cgltf_find_accessor ; index ; Attribute-set number distinguishing repeated semantics such as multiple texture-coordinate sets. ; Номер набора атрибута, различающий повторяющиеся назначения, например несколько наборов текстурных координат.
cgltf_write ; options ; Options parameter retained by the writer interface and unused by the JSON-writing implementation. ; Параметр настроек, сохраняемый интерфейсом записи и не используемый реализацией записи JSON.
cgltf_.* ; options ; Asset-processing options selecting file type and custom memory/file callbacks. ; Настройки обработки ресурса с выбором типа файла и пользовательскими обработчиками памяти и файлов.
cgltf_load_buffer_base64 ; size ; Expected decoded buffer length in bytes. ; Ожидаемая длина декодированного буфера в байтах.
cgltf_load_buffer_base64 ; base64 ; Base64 payload text to decode into binary buffer data. ; Текст содержимого Base64 для декодирования в двоичные данные буфера.
cgltf_load_buffer_base64 ; out_data ; Receives the allocated decoded binary buffer. ; Принимает выделенный декодированный двоичный буфер.
cgltf_load_buffers ; gltf_path ; Asset file path used as the base for resolving external buffer URIs. ; Путь файла ресурса, используемый как база разрешения URI внешних буферов.
cgltf_node_transform_.* ; node ; Scene node containing a matrix or translation/rotation/scale and its parent relationship. ; Узел сцены с матрицей либо переносом, поворотом и масштабом, а также связью с родителем.
cgltf_node_transform_local ; out_matrix ; Destination for the node's 4×4 local transform in column-major order. ; Буфер локального преобразования узла 4×4 с хранением по столбцам.
cgltf_node_transform_world ; out_matrix ; Destination for the 4×4 world transform including parent transforms, in column-major order. ; Буфер мирового преобразования 4×4 с учётом родителей и хранением по столбцам.
cgltf_parse ; size ; Number of encoded asset bytes available in the input. ; Число доступных закодированных байтов ресурса во входе.
cgltf_parse(?:_file)? ; out_data ; Receives the allocated parsed glTF asset graph. ; Принимает выделенный разобранный граф ресурса glTF.
cgltf_write ; buffer ; Destination for serialized JSON, or null to request the required size only. ; Буфер для сериализованного JSON либо ноль для запроса только требуемого размера.
cgltf_write ; size ; Output-buffer capacity in bytes, including the terminating zero. ; Вместимость выходного буфера в байтах, включая завершающий ноль.
''')


def tree_document_rules(add):
    role_table(add, 'toml', 'documents:tomlc99', r'''
toml_.* ; arr ; Parsed TOML array retaining its elements and element-kind information. ; Разобранный массив TOML с элементами и сведениями об их виде.
toml_.* ; tab ; Parsed TOML table containing key/value entries, arrays and nested tables. ; Разобранная таблица TOML с парами ключ/значение, массивами и вложенными таблицами.
toml_.* ; idx ; Zero-based index of the requested array element. ; Индекс требуемого элемента массива, начиная с нуля.
toml_.* ; key ; Table-member key identifying the value to look up. ; Ключ поля таблицы, определяющий искомое значение.
toml_key_in ; keyidx ; Zero-based position of the table key to enumerate. ; Позиция перечисляемого ключа таблицы, начиная с нуля.
toml_parse(?:_file)? ; errbuf ; Destination for an explanatory parsing-error message. ; Буфер для поясняющего сообщения об ошибке разбора.
toml_parse(?:_file)? ; errbufsz ; Error-message buffer capacity in bytes. ; Вместимость буфера сообщения об ошибке в байтах.
toml_rto.* ; s ; Raw TOML value text to convert to the requested native value. ; Исходный текст значения TOML для преобразования в требуемое машинное значение.
toml_rtob ; ret ; Receives the parsed Boolean as zero or nonzero. ; Принимает разобранное логическое значение как ноль либо ненулевое значение.
toml_rtod(?:_ex)? ; ret ; Receives the parsed double-precision real number. ; Принимает разобранное вещественное число двойной точности.
toml_rtoi ; ret ; Receives the parsed signed 64-bit integer. ; Принимает разобранное знаковое 64-битное целое.
toml_rtos ; ret ; Receives an allocated decoded string, with escapes interpreted. ; Принимает выделенную декодированную строку с обработанным экранированием.
toml_rtots ; ret ; Receives the parsed date/time components and any time-zone offset. ; Принимает разобранные компоненты даты и времени и имеющееся смещение часового пояса.
toml_rtod_ex ; buf ; Caller-provided temporary text buffer used while converting the real literal. ; Предоставленный вызывающим кодом временный текстовый буфер преобразования вещественного литерала.
toml_set_memutil ; xxmalloc ; Custom allocation callback used for parsed TOML storage. ; Пользовательский обработчик выделения памяти разобранного TOML.
toml_set_memutil ; xxfree ; Custom deallocation callback matching the configured allocator. ; Пользовательский обработчик освобождения памяти, соответствующий настроенному выделителю.
toml_ucs_to_utf8 ; code ; Unicode code point to encode into UTF-8 bytes. ; Кодовая точка Unicode для кодирования в байты UTF-8.
toml_ucs_to_utf8 ; buf ; Destination for the UTF-8 byte sequence of one code point. ; Буфер для последовательности байтов UTF-8 одной кодовой точки.
toml_utf8_to_ucs ; orig ; Input UTF-8 sequence from which one code point is decoded. ; Входная последовательность UTF-8 для декодирования одной кодовой точки.
toml_utf8_to_ucs ; len ; Number of available input bytes. ; Число доступных входных байтов.
toml_utf8_to_ucs ; ret ; Receives the decoded Unicode code point. ; Принимает декодированную кодовую точку Unicode.
''')
    role_table(add, 'cjson', 'systems:cjson', r'''
cJSONUtils_AddPatchToArray ; operation ; JSON Patch operation name, such as add, remove or replace. ; Имя операции JSON Patch, например add, remove либо replace.
cJSONUtils_GetPointer(?:CaseSensitive)? ; pointer ; JSON Pointer path identifying the value inside the document. ; Путь JSON Pointer, определяющий значение внутри документа.
cJSON_Add.*ToObject ; name ; Object-member name assigned to the newly added JSON value. ; Имя поля объекта, назначаемое добавляемому значению JSON.
cJSON_(?:AddBoolToObject|CreateBool) ; boolean ; Boolean value represented by the created JSON node. ; Логическое значение, представляемое создаваемым узлом JSON.
cJSON_(?:AddNumberToObject|SetNumberHelper|CreateNumber) ; number|num ; Numeric value stored in the JSON number node. ; Числовое значение, сохраняемое в числовом узле JSON.
cJSON_(?:AddRawToObject|CreateRaw) ; raw ; Already serialized JSON fragment stored without parsing or escaping. ; Уже сериализованный фрагмент JSON, сохраняемый без разбора и экранирования.
cJSON_Compare ; case_sensitive ; Nonzero compares object-member names with case sensitivity. ; Ненулевое значение сравнивает имена полей объектов с учётом регистра.
cJSON_Create(?:Double|Float|Int)Array ; numbers ; Input numeric array copied into JSON number elements. ; Входной числовой массив для копирования в числовые элементы JSON.
cJSON_CreateStringArray ; strings ; Input string array copied into JSON string elements. ; Входной массив строк для копирования в строковые элементы JSON.
cJSON_Create(?:Double|Float|Int|String)Array ; count ; Number of input elements to include in the JSON array. ; Число входных элементов для включения в массив JSON.
cJSON_(?:DeleteItemFromArray|DetachItemFromArray|InsertItemInArray|ReplaceItemInArray|GetArrayItem) ; which|index ; Zero-based position of the JSON array element to access or modify. ; Позиция элемента массива JSON для доступа либо изменения, начиная с нуля.
cJSON_Duplicate ; recurse ; Nonzero recursively duplicates child nodes as well as the selected node. ; Ненулевое значение рекурсивно копирует дочерние узлы вместе с выбранным узлом.
cJSON_InitHooks ; hooks ; Allocation/free callback pair used for cJSON-owned memory. ; Пара обработчиков выделения и освобождения памяти cJSON.
cJSON_Minify ; json ; Mutable JSON text whose insignificant whitespace and supported comments are removed in place. ; Изменяемый текст JSON, из которого на месте удаляются незначащие пробелы и поддерживаемые комментарии.
cJSON_Parse.* ; value ; Input JSON text to parse into a tree of values. ; Входной текст JSON для разбора в дерево значений.
cJSON_ParseWithLength.* ; buffer_length ; Number of accessible bytes in the input JSON buffer. ; Число доступных байтов входного буфера JSON.
cJSON_ParseWith.*Opts ; return_parse_end ; Receives the position after the parsed value, or the error position on failure. ; Принимает позицию после разобранного значения либо позицию ошибки при неудаче.
cJSON_ParseWith.*Opts ; require_null_terminated ; Nonzero requires the parsed JSON value to be followed by the terminating zero. ; Ненулевое значение требует завершающего нуля после разобранного значения JSON.
cJSON_PrintBuffered ; prebuffer ; Initial output-buffer capacity estimate in bytes before automatic growth. ; Начальная оценка вместимости выходного буфера в байтах до автоматического расширения.
cJSON_PrintBuffered ; fmt ; Nonzero requests formatted output with indentation and whitespace. ; Ненулевое значение запрашивает форматированный вывод с отступами и пробелами.
cJSON_PrintPreallocated ; buffer ; Caller-provided destination for the serialized JSON text. ; Предоставленный вызывающим кодом буфер для сериализованного текста JSON.
cJSON_PrintPreallocated ; length ; Capacity of the caller-provided output buffer in bytes. ; Вместимость предоставленного выходного буфера в байтах.
cJSON_PrintPreallocated ; format ; Nonzero requests indented, human-readable output. ; Ненулевое значение запрашивает читаемый вывод с отступами.
cJSON_SetValuestring ; valuestring ; Replacement string value copied into the existing JSON string node. ; Новое строковое значение для копирования в существующий строковый узел JSON.
cJSON_free ; object ; Memory allocated with cJSON's configured allocator to release. ; Память настроенного выделителя cJSON для освобождения.
cJSON_malloc ; size ; Number of bytes requested from cJSON's configured allocator. ; Число байтов, запрашиваемых у настроенного выделителя cJSON.
''')
    role_table(add, 'ezxml', 'documents:ezxml', r'''
ezxml_.* ; xml ; XML node retaining its tag, attributes, text and parent/child/sibling relationships. ; Узел XML с тегом, атрибутами, текстом и связями родителя, потомков и соседей.
ezxml_add_child|ezxml_child|ezxml_new ; name ; Element tag name to create or look up. ; Имя тега элемента для создания либо поиска.
ezxml_add_child|ezxml_insert ; off ; Byte offset within the parent's text at which the child element is inserted. ; Байтовое смещение в тексте родителя, в котором вставляется дочерний элемент.
ezxml_attr ; attr ; Attribute name whose value is requested. ; Имя атрибута, значение которого запрашивается.
ezxml_idx ; idx ; Zero-based occurrence index among sibling elements with the same name. ; Индекс вхождения среди соседних элементов одного имени, начиная с нуля.
ezxml_insert ; dest ; Parent node under which the existing XML node is inserted. ; Родительский узел, под который вставляется существующий узел XML.
ezxml_parse_fd ; fd ; Open native file descriptor containing the XML input. ; Открытый системный файловый дескриптор с входом XML.
ezxml_parse_file ; file ; Filesystem path of the XML document to read. ; Путь файла XML-документа для чтения.
ezxml_parse_str ; s ; Mutable XML input buffer used by the parser and resulting node strings. ; Изменяемый входной буфер XML, используемый разборщиком и строками полученных узлов.
ezxml_parse_str ; len ; Number of XML input bytes in the supplied buffer. ; Число входных байтов XML в переданном буфере.
ezxml_pi ; target ; Processing-instruction target name whose instructions are requested. ; Имя цели инструкции обработки, инструкции которой запрашиваются.
ezxml_set_attr ; name ; Name of the attribute to set or remove. ; Имя устанавливаемого либо удаляемого атрибута.
ezxml_set_attr ; value ; Attribute text value, or null to remove the attribute. ; Текстовое значение атрибута либо ноль для его удаления.
ezxml_set_flag ; flag ; Node bookkeeping flags controlling ownership of name and text storage. ; Учётные флаги узла, управляющие владением памятью имени и текста.
ezxml_set_txt ; txt ; Character content assigned to the element. ; Символьное содержимое, назначаемое элементу.
''')
    role_table(add, 'gumbo', 'documents:gumbo', r'''
gumbo_parse_with_options|gumbo_destroy_output ; options ; HTML parser options, including matching allocation callbacks for creation and destruction. ; Настройки разборщика HTML, включая согласованные обработчики памяти для создания и уничтожения.
gumbo_get_attribute ; attrs ; Attribute-pointer vector of the HTML element being inspected. ; Вектор указателей атрибутов просматриваемого элемента HTML.
gumbo_get_attribute ; name ; HTML attribute name to look up. ; Имя искомого атрибута HTML.
gumbo_normalize_svg_tagname ; tagname ; Original bounded SVG tag-name text to normalize to its canonical capitalization. ; Исходный ограниченный текст имени тега SVG для приведения к каноническому регистру.
gumbo_normalized_tagname ; tag ; Recognized HTML tag enumeration whose canonical name is requested. ; Перечисление распознанного тега HTML, каноническое имя которого запрашивается.
gumbo_parse(?:_with_options)? ; buffer ; Input HTML text to parse into the document tree. ; Входной текст HTML для разбора в дерево документа.
gumbo_string_equals(?:_ignore_case)? ; str1|str2 ; One of the two bounded string pieces compared for equality. ; Один из двух ограниченных строковых фрагментов, сравниваемых на равенство.
gumbo_tagn?_enum ; tagname ; Tag-name text to map to a recognized HTML tag enumeration. ; Текст имени тега для сопоставления перечислению распознанного тега HTML.
gumbo_tagn_enum ; length ; Tag-name length in bytes. ; Длина имени тега в байтах.
gumbo_tag_from_original_text ; text ; In/out source span narrowed from the original markup to its tag name. ; Входной и выходной диапазон источника, сужаемый от исходной разметки до имени тега.
gumbo_vector_index_of ; vector ; Pointer vector in which the element address is sought. ; Вектор указателей, в котором ищется адрес элемента.
gumbo_vector_index_of ; element ; Element address searched for by pointer identity. ; Адрес элемента для поиска по равенству указателей.
''')
    role_table(add, 'yxml', 'documents:yxml', r'''
yxml_.* ; x ; Streaming XML parser state containing current element, attribute, text and nesting information. ; Состояние потокового разборщика XML с текущими элементом, атрибутом, текстом и сведениями о вложенности.
yxml_init ; stack ; Caller-provided scratch storage for nested element and attribute names. ; Предоставленная вызывающим кодом рабочая память для имён вложенных элементов и атрибутов.
yxml_parse ; ch ; Next input byte supplied to the streaming XML parser. ; Очередной входной байт, передаваемый потоковому разборщику XML.
yxml_symlen ; s ; Name string stored in the parser's stack whose length is requested. ; Строка имени в стеке разборщика, длина которой запрашивается.
''')
    role_table(add, 'md4c', 'documents:md4c', r'''
md_html ; input ; Markdown source text to render as HTML. ; Исходный текст Markdown для преобразования в HTML.
md_html ; process_output ; Callback consuming each generated HTML text fragment. ; Обработчик получения каждого созданного текстового фрагмента HTML.
md_html ; parser_flags ; Markdown dialect and parsing-extension option mask. ; Маска настроек диалекта Markdown и расширений разбора.
md_html ; renderer_flags ; HTML rendering options controlling output formatting and entity handling. ; Настройки преобразования в HTML, управляющие форматированием вывода и обработкой сущностей.
md_parse ; text ; Markdown source text parsed into block and span events. ; Исходный текст Markdown для разбора в события блоков и фрагментов.
md_parse ; size ; Number of source character units supplied to the Markdown parser. ; Число исходных кодовых единиц, переданных разборщику Markdown.
md_parse ; parser ; Parser configuration containing dialect flags and block, span, text and diagnostic callbacks. ; Настройки разборщика с флагами диалекта и обработчиками блоков, фрагментов, текста и диагностики.
''')
    role_table(add, 'fastobj', 'documents:fast_obj', r'''
fast_obj_destroy ; mesh ; Loaded OBJ mesh owning vertex, normal, texture-coordinate, face and material arrays. ; Загруженная сетка OBJ, владеющая массивами вершин, нормалей, текстурных координат, граней и материалов.
fast_obj_read_with_callbacks ; callbacks ; Custom file-operation callbacks for opening, reading, obtaining the size and closing OBJ-related input. ; Пользовательские обработчики открытия, чтения, определения размера и закрытия входных файлов OBJ.
''')
    role_table(add, 'jsmn', 'systems:jsmn', r'''
jsmn_parse ; js ; JSON source bytes whose token boundaries are extracted. ; Исходные байты JSON для извлечения границ токенов.
jsmn_parse ; len ; Number of accessible bytes in the JSON source. ; Число доступных байтов исходного JSON.
''')


def small_bundle_rules(add):
    role_table(add, 'cutenet', 'bundles_extra:cute_net', r'''
cn_client_.* ; client ; Client connection state holding its UDP transport, authentication token and packet queues. ; Состояние клиентского соединения с транспортом UDP, токеном авторизации и очередями пакетов.
cn_server_.* ; server ; Server state holding the listening socket, connected-client slots and packet queues. ; Состояние сервера с принимающим сокетом, записями подключённых клиентов и очередями пакетов.
cn_client_connect ; connect_token ; Encoded connection token containing the authorized server endpoints, expiry and cryptographic connection data. ; Закодированный токен подключения с разрешёнными адресами серверов, сроком действия и криптографическими данными соединения.
cn_(?:client|server)_update ; dt ; Elapsed time in seconds since the previous update, used to advance retries, timeouts and simulated delivery. ; Время в секундах после предыдущего обновления для отсчёта повторных отправок, тайм-аутов и имитируемой доставки.
cn_(?:client|server)_update ; current_time ; Current Unix timestamp in seconds, used to check connection-token expiry. ; Текущая метка времени Unix в секундах для проверки срока действия токена подключения.
cn_(?:client|server)_enable_network_simulator ; latency ; Base simulated packet-delivery delay in seconds. ; Базовая имитируемая задержка доставки пакета в секундах.
cn_(?:client|server)_enable_network_simulator ; jitter ; Range of additional nonnegative random delivery delay in seconds. ; Диапазон дополнительной неотрицательной случайной задержки доставки в секундах.
cn_(?:client|server)_enable_network_simulator ; drop_chance ; Probability from zero to one of discarding a simulated outgoing packet. ; Вероятность от нуля до единицы отбросить имитируемый исходящий пакет.
cn_(?:client|server)_enable_network_simulator ; duplicate_chance ; Probability from zero to one of retaining a delivered packet for a simulated duplicate delivery. ; Вероятность от нуля до единицы сохранить доставленный пакет для имитации повторной доставки.
cn_client_pop_packet ; packet ; Receives a received packet buffer, to be released with cn_client_free_packet after use. ; Принимает буфер полученного пакета, который после использования освобождается через cn_client_free_packet.
cn_client_pop_packet ; size ; Receives the received packet payload size in bytes. ; Принимает размер содержимого полученного пакета в байтах.
cn_client_pop_packet ; was_sent_reliably ; Optional output indicating whether the packet used reliable, ordered delivery. ; Необязательный выходной признак использования надёжной упорядоченной доставки пакета.
cn_client_free_packet ; packet ; Received packet buffer previously returned by cn_client_pop_packet, now ready to release. ; Освобождаемый буфер полученного пакета, ранее возвращённый cn_client_pop_packet.
cn_(?:client|server)_send ; packet ; Application payload bytes to queue for transmission to the peer. ; Байты содержимого приложения для постановки в очередь передачи другой стороне.
cn_(?:client|server)_send ; size ; Number of application payload bytes to transmit. ; Число передаваемых байтов содержимого приложения.
cn_(?:client|server)_send ; send_reliably ; True requests acknowledged, retried and ordered delivery; false requests ordinary unreliable delivery. ; Истина запрашивает доставку с подтверждением, повторными отправками и сохранением порядка; ложь — обычную ненадёжную доставку.
cn_client_state_string ; state ; Client connection or error state whose readable name is requested. ; Состояние соединения либо ошибки клиента, для которого запрашивается читаемое имя.
cn_crypto_random_bytes ; data ; Destination buffer for cryptographically generated random bytes. ; Целевой буфер для криптографически сгенерированных случайных байтов.
cn_crypto_sign_keygen ; public_key ; Receives the public verification key of the generated signing-key pair. ; Принимает открытый ключ проверки созданной пары ключей подписи.
cn_crypto_sign_keygen ; secret_key ; Receives the secret signing key of the generated key pair. ; Принимает секретный ключ подписи созданной пары ключей.
cn_endpoint_equals ; a|b ; One of the two network endpoints, including IP address and port, being compared. ; Один из двух сравниваемых сетевых адресов, включающих IP-адрес и порт.
cn_endpoint_init ; endpoint ; Destination endpoint structure receiving the parsed IP address and port. ; Целевая структура сетевого адреса для разобранных IP-адреса и порта.
cn_endpoint_init ; address_and_port_string ; Text representation of the IP address and port to parse. ; Текстовое представление IP-адреса и порта для разбора.
cn_endpoint_to_string ; endpoint ; Network endpoint whose IP address and port are formatted as text. ; Сетевой адрес, IP-адрес и порт которого преобразуются в текст.
cn_endpoint_to_string ; buffer ; Destination buffer for the formatted address and port. ; Целевой буфер для текстового представления адреса и порта.
cn_error_failure ; details ; Human-readable explanation attached to the failure result. ; Читаемое пояснение, добавляемое к результату ошибки.
cn_is_error ; result ; Operation result inspected for its success or failure status. ; Результат операции, проверяемый на успех либо ошибку.
cn_server_create ; config ; Server configuration containing application identity, signing keys, capacity, timeouts and allocator settings. ; Настройки сервера с идентификатором приложения, ключами подписи, вместимостью, тайм-аутами и настройками выделителя памяти.
cn_server_.* ; client_index ; Index of the connected-client slot addressed by this operation. ; Индекс записи подключённого клиента, к которому относится операция.
cn_server_disconnect_client ; notify_client ; True requests sending a disconnect notification to the client. ; Истина запрашивает отправку клиенту уведомления об отключении.
cn_server_free_packet ; data ; Received event payload buffer to release after the application finishes using it. ; Буфер содержимого полученного события для освобождения после использования приложением.
cn_server_pop_event ; event ; Receives the next connection, disconnection or packet event, including its client and event-specific data. ; Принимает очередное событие подключения, отключения либо пакета с клиентом и соответствующими событию данными.
cn_server_set_public_ip ; address_and_port ; Public address and port advertised for clients to reach this server. ; Общедоступные адрес и порт, сообщаемые клиентам для подключения к серверу.
cn_server_start ; address_and_port ; Local address and port on which the server binds its UDP socket. ; Локальные адрес и порт, на которых сервер открывает свой сокет UDP.
''')
    role_table(add, 'cutesync', 'bundles_extra:cute_sync', r'''
cute_atomic_ptr_.* ; atomic ; Address of the shared pointer storage accessed atomically. ; Адрес общей ячейки указателя, доступ к которой выполняется атомарно.
cute_atomic_.* ; atomic ; Shared integer storage accessed atomically. ; Общая целочисленная ячейка, доступ к которой выполняется атомарно.
cute_atomic_(?:ptr_)?cas ; expected ; Expected old value that must match before the replacement is stored. ; Ожидаемое прежнее значение, которое должно совпасть перед записью замены.
cute_atomic_(?:ptr_)?(?:cas|set) ; value ; Replacement value to store atomically. ; Новое значение для атомарной записи.
cute_atomic_add ; addend ; Signed increment added atomically to the shared integer. ; Знаковое приращение, атомарно добавляемое к общему целому числу.
cute_cv_.* ; cv ; Condition variable on which threads wait or are awakened when shared state changes. ; Условная переменная для ожидания потоков и их пробуждения при изменении общего состояния.
cute_cv_wait ; mutex ; Held mutex released while waiting and reacquired before the wait returns. ; Захваченный мьютекс, освобождаемый на время ожидания и повторно захватываемый перед возвратом.
cute_(?:lock|trylock|unlock|mutex_destroy) ; mutex ; Mutual-exclusion lock protecting access to shared state. ; Мьютекс, защищающий доступ к общему состоянию.
cute_(?:read|write|rw)_.* ; rw ; Reader-writer lock allowing concurrent readers or a single exclusive writer. ; Блокировка чтения и записи, допускающая нескольких читателей либо одного исключительного писателя.
cute_semaphore_create ; initial_count ; Initial number of available semaphore permits. ; Начальное число доступных разрешений семафора.
cute_semaphore_.* ; semaphore ; Counting semaphore whose permits synchronize access or notify waiting threads. ; Счётный семафор, разрешения которого синхронизируют доступ либо уведомляют ожидающие потоки.
cute_thread_create ; func ; Entry function executed by the new thread with the supplied user context. ; Начальная функция нового потока, выполняемая с переданным пользовательским контекстом.
cute_thread_create ; name ; Diagnostic name assigned to the new thread where supported. ; Диагностическое имя нового потока на поддерживаемых платформах.
cute_thread_create ; udata ; Application context passed to the thread entry function. ; Контекст приложения, передаваемый начальной функции потока.
cute_thread_(?:detach|get_id|wait) ; thread ; Thread handle identifying the running or completed worker whose state is inspected or joined. ; Дескриптор выполняющегося либо завершённого потока для проверки состояния или ожидания завершения.
cute_threadpool_.* ; pool ; Worker pool holding queued tasks and the threads that execute them. ; Пул рабочих потоков с очередью заданий и потоками, выполняющими эти задания.
cute_threadpool_add_task ; func ; Work function invoked by a pool worker with the supplied task parameter. ; Рабочая функция, вызываемая потоком пула с переданным параметром задания.
cute_threadpool_add_task ; param ; Application data passed to the queued task function when it runs. ; Данные приложения, передаваемые функции поставленного в очередь задания при запуске.
cute_threadpool_create ; thread_count ; Number of worker threads to create in the pool. ; Число рабочих потоков, создаваемых в пуле.
cute_threadpool_create ; mem_ctx ; Application allocator context used for the pool's dynamic storage; null selects no custom context. ; Контекст выделителя приложения для динамической памяти пула; ноль означает отсутствие пользовательского контекста.
''')
    role_table(add, 'spritebatch', 'bundles_extra:cute_spritebatch', r'''
spritebatch_.* ; sb ; Sprite batcher state retaining queued sprites, image-cache entries and generated texture atlases. ; Состояние пакетной отрисовки с очередью спрайтов, записями кеша изображений и созданными атласами текстур.
spritebatch_(?:fetch|prefetch|invalidate) ; image_id ; Application-defined image identifier used to find its cached pixels, texture and atlas placement. ; Идентификатор изображения приложения для поиска кешированных пикселей, текстуры и размещения в атласе.
spritebatch_(?:fetch|prefetch) ; w ; Source image width in pixels. ; Ширина исходного изображения в пикселях.
spritebatch_(?:fetch|prefetch) ; h ; Source image height in pixels. ; Высота исходного изображения в пикселях.
spritebatch_init ; config ; Batcher configuration with texture limits, cache policy and rendering/resource callbacks. ; Настройки пакетной отрисовки с ограничениями текстур, политикой кеша и обработчиками отрисовки и ресурсов.
spritebatch_init ; udata ; Application context passed to the configured batcher callbacks. ; Контекст приложения, передаваемый настроенным обработчикам пакетной отрисовки.
spritebatch_push ; sprite ; Sprite instance containing its image identifier, placement, transform and sorting information. ; Экземпляр спрайта с идентификатором изображения, положением, преобразованием и данными сортировки.
spritebatch_register_premade_atlas ; texture_id ; Application texture handle identifying the already-created atlas. ; Дескриптор текстуры приложения, обозначающий уже созданный атлас.
spritebatch_register_premade_atlas ; w ; Full atlas texture width in pixels. ; Полная ширина текстуры атласа в пикселях.
spritebatch_register_premade_atlas ; h ; Full atlas texture height in pixels. ; Полная высота текстуры атласа в пикселях.
spritebatch_register_premade_atlas ; sprite_count ; Number of sprite descriptors in the supplied atlas array. ; Число описателей спрайтов в переданном массиве атласа.
spritebatch_register_premade_atlas ; sprites ; Array mapping image identifiers to sprite sizes and texture-coordinate bounds in the existing atlas. ; Массив соответствий идентификаторов изображений размерам спрайтов и границам текстурных координат в существующем атласе.
spritebatch_reset_function_ptrs ; batch_callback ; Callback submitting a sorted batch of sprites for rendering. ; Обработчик передачи отсортированного набора спрайтов на отрисовку.
spritebatch_reset_function_ptrs ; get_pixels_callback ; Callback retrieving source pixels for an image identifier. ; Обработчик получения исходных пикселей по идентификатору изображения.
spritebatch_reset_function_ptrs ; generate_texture_callback ; Callback creating an application texture from supplied pixels. ; Обработчик создания текстуры приложения из переданных пикселей.
spritebatch_reset_function_ptrs ; delete_texture_callback ; Callback releasing an application texture handle. ; Обработчик освобождения дескриптора текстуры приложения.
spritebatch_reset_function_ptrs ; sprites_sorter_callback ; Callback ordering queued sprites before batch submission. ; Обработчик упорядочивания спрайтов очереди перед отправкой набора на отрисовку.
spritebatch_set_default_config ; config ; Destination configuration initialized with default batching and atlas settings. ; Целевая конфигурация для начальных настроек пакетной отрисовки и атласов.
''')
    role_table(add, 'cutepng', 'bundles_extra:cute_png', r'''
cp_default_save_atlas ; out_path_image ; Output path for the PNG atlas image. ; Выходной путь PNG-изображения атласа.
cp_default_save_atlas ; out_path_atlas_txt ; Output path for the text file describing atlas image placements. ; Выходной путь текстового файла с размещением изображений в атласе.
cp_default_save_atlas ; atlas ; Completed atlas pixel image to write. ; Готовое пиксельное изображение атласа для записи.
cp_default_save_atlas ; imgs ; Atlas placement records describing each packed source image. ; Записи размещения в атласе, описывающие каждое упакованное исходное изображение.
cp_default_save_atlas ; img_count ; Number of image placement records to write. ; Число записываемых записей размещения изображений.
cp_default_save_atlas ; names ; Image-name array corresponding by index to the atlas placement records. ; Массив имён изображений, по индексам соответствующий записям размещения в атласе.
cp_depallete_indexed_image|cp_free_indexed_png ; img ; Indexed image containing its dimensions, palette and per-pixel palette indices. ; Индексированное изображение с размерами, палитрой и индексами палитры для пикселей.
cp_(?:flip_image_horizontal|flip_image_vertical|free_png|premultiply|save_png|save_png_to_memory) ; img ; Image dimensions and RGBA pixel storage used by the operation. ; Размеры изображения и память пикселей RGBA, используемые операцией.
cp_inflate ; in ; Input DEFLATE-compressed bytes to decompress. ; Входные байты, сжатые DEFLATE, для распаковки.
cp_inflate ; in_bytes ; Number of compressed input bytes available. ; Число доступных сжатых входных байтов.
cp_inflate ; out_bytes ; Capacity of the decompressed output buffer in bytes. ; Вместимость буфера распакованного вывода в байтах.
cp_load_blank ; w ; Width of the new blank image in pixels. ; Ширина нового пустого изображения в пикселях.
cp_load_blank ; h ; Height of the new blank image in pixels. ; Высота нового пустого изображения в пикселях.
cp_load_(?:indexed_)?png_(?:mem|wh) ; png_data ; Encoded PNG bytes to decode from memory. ; Закодированные байты PNG для декодирования из памяти.
cp_load_(?:indexed_)?png_(?:mem|wh) ; png_length ; Number of encoded PNG bytes available in memory. ; Число доступных в памяти закодированных байтов PNG.
cp_load_png_wh ; w ; Receives the PNG image width in pixels. ; Принимает ширину изображения PNG в пикселях.
cp_load_png_wh ; h ; Receives the PNG image height in pixels. ; Принимает высоту изображения PNG в пикселях.
cp_make_atlas ; atlasWidth ; Requested atlas width in pixels. ; Запрошенная ширина атласа в пикселях.
cp_make_atlas ; atlasHeight ; Requested atlas height in pixels. ; Запрошенная высота атласа в пикселях.
cp_make_atlas ; pngs ; Array of source pixel images to pack into the atlas. ; Массив исходных пиксельных изображений для упаковки в атлас.
cp_make_atlas ; png_count ; Number of source images to pack. ; Число исходных изображений для упаковки.
cp_make_atlas ; imgs_out ; Destination array receiving each image's placement and texture-coordinate bounds in the atlas. ; Целевой массив для положения и границ текстурных координат каждого изображения в атласе.
''')
    role_table(add, 'cutetiled', 'bundles_extra:cute_tiled', r'''
cute_tiled_free_external_tileset ; tileset ; Parsed external tileset with tile definitions, image information and properties to release. ; Разобранный внешний набор тайлов с определениями тайлов, сведениями об изображении и свойствами для освобождения.
cute_tiled_(?:free_map|reverse_layers) ; map ; Parsed tile map containing map dimensions, tile sets, layers and object/property data. ; Разобранная карта с размерами, наборами тайлов, слоями и данными объектов и свойств.
cute_tiled_(?:get_flags|unset_flags) ; tile_data_gid ; Packed global tile identifier containing the tile number and flip bits. ; Упакованный глобальный идентификатор тайла с номером тайла и битами отражения.
cute_tiled_get_flags ; flip_horizontal ; Receives whether the tile is reflected horizontally. ; Принимает признак горизонтального отражения тайла.
cute_tiled_get_flags ; flip_vertical ; Receives whether the tile is reflected vertically. ; Принимает признак вертикального отражения тайла.
cute_tiled_get_flags ; flip_diagonal ; Receives whether the tile has the diagonal-flip flag. ; Принимает признак диагонального отражения тайла.
cute_tiled_load_.* ; mem_ctx ; Application context forwarded to the tile loader's allocation callbacks. ; Контекст приложения, передаваемый обработчикам выделения памяти загрузчика тайлов.
cute_tiled_load_.*_from_memory ; memory ; JSON bytes of the tile map or external tileset to parse. ; Байты JSON карты либо внешнего набора тайлов для разбора.
cute_tiled_load_.*_from_memory ; size_in_bytes ; Number of available JSON input bytes. ; Число доступных входных байтов JSON.
''')
    role_table(add, 'cuteaseprite', 'bundles_extra:cute_aseprite', r'''
cute_aseprite_free ; aseprite ; Loaded Aseprite document owning frames, layers, cels and animation metadata. ; Загруженный документ Aseprite, владеющий кадрами, слоями, ячейками изображения и метаданными анимации.
cute_aseprite_load_.* ; mem_ctx ; Application context forwarded to the Aseprite loader's allocation callbacks. ; Контекст приложения, передаваемый обработчикам выделения памяти загрузчика Aseprite.
cute_aseprite_load_from_memory ; memory ; Encoded Aseprite file bytes to parse from memory. ; Закодированные байты файла Aseprite для разбора из памяти.
cute_aseprite_load_from_memory ; size ; Number of encoded Aseprite input bytes. ; Число входных закодированных байтов Aseprite.
''')


def small_utility_rules(add):
    role_table(add, 'pdfio', 'pdf_extra:pdfio', r'''
pdfio(?:ArrayCreate|DictCreate|File.*) ; pdf ; Open PDF document holding its object table, pages, metadata and file state. ; Открытый документ PDF с таблицей объектов, страницами, метаданными и состоянием файла.
pdfioArrayGetSize ; a ; PDF array whose number of stored values is requested. ; Массив PDF, для которого запрашивается число сохранённых значений.
pdfioDictGetNumPairs ; dict ; PDF dictionary whose number of name-value pairs is requested. ; Словарь PDF, для которого запрашивается число пар имени и значения.
pdfioContent.* ; st ; Writable PDF content stream receiving drawing or text operators and their operands. ; Записываемый поток содержимого PDF для операторов рисования либо текста и их операндов.
pdfioFileOpen ; password_data ; Application context passed to the password callback when opening an encrypted PDF. ; Контекст приложения, передаваемый обработчику пароля при открытии зашифрованного PDF.
pdfioImageGet(?:Height|Width) ; obj ; PDF image object containing its pixel dimensions and encoded image stream. ; Объект изображения PDF с размерами в пикселях и закодированным потоком изображения.
pdfioObj.* ; obj ; Indirect PDF object carrying its object number, generation and stored value or stream. ; Косвенный объект PDF с номером объекта, поколением и сохранённым значением либо потоком.
pdfioStreamClose ; st ; Open PDF object stream whose read or write resources are finalized and released. ; Открытый поток объекта PDF для завершения чтения либо записи и освобождения ресурсов.
ttf.* ; font ; Loaded font object retaining its naming tables, glyph coverage, style and metric information. ; Загруженный объект шрифта с таблицами имён, покрытием глифов, стилем и сведениями о метриках.
''')
    role_table(add, 'libxls', 'knowledge_extra:libxls', r'''
(?:codepage_decode|unicode_decode|transcode_utf16_to_utf8) ; s ; Encoded source string bytes to convert to the requested output encoding. ; Закодированные байты исходной строки для преобразования в запрошенную выходную кодировку.
(?:codepage_decode|unicode_decode|transcode_utf16_to_utf8|get_string) ; len ; Number of accessible source bytes, including any string header consumed by get_string. ; Число доступных исходных байтов, включая заголовок строки, если его читает get_string.
get_string ; s ; BIFF string record beginning with its encoded length and format fields. ; Запись строки BIFF, начинающаяся с закодированных полей длины и формата.
get_string ; is2 ; Nonzero selects a two-byte string-length field; zero selects a one-byte length field. ; Ненулевое значение выбирает двухбайтовое поле длины строки, ноль — однобайтовое.
.* ; pWB ; Workbook state holding BIFF version, text encodings, shared strings, sheets and formatting tables. ; Состояние книги с версией BIFF, кодировками текста, общими строками, листами и таблицами форматирования.
xls ; debug ; Diagnostic verbosity level assigned to the library's debug output. ; Уровень подробности диагностического вывода библиотеки.
xls_(?:cell|row|close_WS|parseWorkSheet) ; pWS ; Worksheet state containing row, column and cell records linked to its workbook. ; Состояние листа с записями строк, столбцов и ячеек, связанными с книгой.
xls_(?:cell|row) ; cellRow ; Zero-based worksheet row index. ; Индекс строки листа, начиная с нуля.
xls_cell ; cellCol ; Zero-based worksheet column index. ; Индекс столбца листа, начиная с нуля.
xls_close_summaryInfo ; pSI ; Loaded document summary properties, including author, title and related metadata, to release. ; Загруженные сводные свойства документа, включая автора, заголовок и связанные метаданные, для освобождения.
xls_getColor ; color ; Workbook palette color index to resolve. ; Индекс цвета палитры книги для определения цвета.
xls_getColor ; def ; Default palette index used when the requested index is outside the ordinary palette. ; Индекс палитры по умолчанию, используемый при выходе запрошенного индекса за обычную палитру.
xls_getError ; code ; Library error code whose readable explanation is requested. ; Код ошибки библиотеки, для которого запрашивается читаемое пояснение.
xls_getWorkSheet ; num ; Zero-based index of the worksheet to open within the workbook. ; Индекс открываемого листа в книге, начиная с нуля.
xls_getfcell ; cell ; Parsed cell record carrying the cell kind, numeric value and formatting index. ; Разобранная запись ячейки с видом ячейки, числовым значением и индексом форматирования.
xls_getfcell ; label ; Encoded BIFF label payload or shared-string index used for string-valued cell records. ; Закодированное содержимое метки BIFF либо индекс общей строки для записей строковых ячеек.
xls_open(?:_file)? ; file ; Path of the binary XLS workbook to open. ; Путь двоичной книги XLS для открытия.
xls_open(?:_buffer)? ; charset ; Requested output character encoding for decoded workbook strings, normally UTF-8. ; Запрошенная выходная кодировка декодированных строк книги, обычно UTF-8.
xls_open_buffer ; data ; In-memory bytes of the binary XLS workbook to open. ; Байты двоичной книги XLS в памяти для открытия.
xls_open_(?:buffer|file) ; outError ; Optional destination for the workbook-opening error code. ; Необязательное место записи кода ошибки открытия книги.
xls_set_formula_hander ; handler ; Application callback receiving formula records during worksheet parsing. ; Обработчик приложения, получающий записи формул при разборе листа.
xls_showBOF ; bof ; BIFF record header whose identifier and payload size are printed. ; Заголовок записи BIFF, идентификатор и размер содержимого которого выводятся.
xls_showCell ; cell ; Parsed cell record whose coordinates, value and format information are printed. ; Разобранная запись ячейки, координаты, значение и сведения о формате которой выводятся.
xls_showColinfo ; col ; Column-format record whose span, width and formatting information are printed. ; Запись формата столбцов, диапазон, ширина и сведения о форматировании которой выводятся.
xls_showFont ; font ; Workbook font record whose name and appearance attributes are printed. ; Запись шрифта книги, имя и атрибуты начертания которой выводятся.
xls_showFormat ; format ; Number-format record whose identifier and format string are printed. ; Запись числового формата, идентификатор и строка формата которой выводятся.
xls_showROW ; row ; Worksheet row record whose bounds and row attributes are printed. ; Запись строки листа, границы и атрибуты которой выводятся.
xls_showXF ; xf ; BIFF extended-format record containing font, number-format and cell-style attributes to print. ; Запись расширенного формата BIFF с атрибутами шрифта, числового формата и стиля ячейки для вывода.
''')
    small_spatial_text_rules(add)
    small_storage_rules(add)
    small_misc_rules(add)


def small_spatial_text_rules(add):
    for suffix, en, ru in [
        ('gbs', 'GPS fault-detection estimates for latitude, longitude and altitude, plus satellite error information',
         'оценки обнаружения сбоев GPS для широты, долготы и высоты, а также сведения об ошибках спутников'),
        ('gga', 'UTC time, position, fix quality, satellite count, dilution of precision and altitude',
         'время UTC, положение, качество фиксации, число спутников, снижение точности и высоту'),
        ('gll', 'latitude, longitude, UTC time and validity/mode indicators',
         'широту, долготу, время UTC и признаки достоверности и режима'),
        ('gsa', 'fix mode, active satellite identifiers and geometric dilution-of-precision values',
         'режим фиксации, идентификаторы активных спутников и значения геометрического снижения точности'),
        ('gst', 'pseudorange noise and position-error ellipse statistics',
         'статистику шума псевдодальности и эллипса ошибки положения'),
        ('gsv', 'visible satellite identifiers, elevation, azimuth and signal-to-noise values',
         'идентификаторы видимых спутников, высоту над горизонтом, азимут и отношения сигнала к шуму'),
        ('rmc', 'UTC date/time, validity, position, ground speed, course and magnetic variation',
         'дату и время UTC, достоверность, положение, путевую скорость, курс и магнитное склонение'),
        ('vtg', 'true/magnetic ground course, ground speeds and positioning mode',
         'истинный и магнитный путевой курс, путевые скорости и режим определения положения'),
        ('zda', 'UTC time, calendar date and local time-zone offsets',
         'время UTC, календарную дату и смещения местного часового пояса')]:
        add('minmea-frame-' + suffix, 'geospatial:minmea', 'minmea_parse_' + suffix, 'frame',
            'Destination record receiving ' + en + '.', 'Целевая запись, принимающая ' + ru + '.')
    role_table(add, 'minmea', 'geospatial:minmea', r'''
minmea_.* ; sentence ; NMEA sentence text containing the talker, sentence type, comma-delimited fields and optional checksum. ; Текст предложения NMEA с отправителем, типом предложения, полями через запятую и необязательной контрольной суммой.
minmea_(?:check|sentence_id) ; strict ; True requires a checksum; false permits a sentence without one while still checking any checksum present. ; Истина требует контрольную сумму; ложь допускает её отсутствие, сохраняя проверку присутствующей суммы.
minmea_getdatetime ; tm ; Receives the UTC calendar date and time as a C calendar-time structure. ; Принимает календарные дату и время UTC в структуре календарного времени C.
minmea_gettime ; ts ; Receives the Unix time in seconds and nanoseconds derived from the GPS date and time. ; Принимает время Unix в секундах и наносекундах, полученное из даты и времени GPS.
minmea_get(?:datetime|time) ; date ; GPS UTC calendar date supplying day, month and two-digit year. ; Календарная дата GPS в UTC с днём, месяцем и двузначным годом.
minmea_get(?:datetime|time) ; time_ ; GPS UTC time supplying hours, minutes, seconds and fractional seconds. ; Время GPS в UTC с часами, минутами, секундами и долями секунды.
minmea_isfield ; c ; Input character checked for membership in the NMEA data-field character set. ; Входной символ, проверяемый на принадлежность допустимым символам поля данных NMEA.
minmea_parse_.* ; frame ; Destination record receiving the decoded fields of this NMEA sentence type. ; Целевая запись для декодированных полей данного типа предложения NMEA.
minmea_(?:rescale|tofloat) ; f ; Fixed-point value represented by an integer numerator and its scale divisor. ; Число с фиксированной точкой, представленное целым числителем и делителем масштаба.
minmea_tocoord ; f ; NMEA latitude or longitude in degrees-and-minutes fixed-point form, to convert to decimal degrees. ; Широта либо долгота NMEA в градусах и минутах с фиксированной точкой для преобразования в десятичные градусы.
minmea_rescale ; new_scale ; New divisor used to express the same fixed-point value, with truncation toward zero. ; Новый делитель для представления того же числа с фиксированной точкой с усечением к нулю.
minmea_scan ; format ; Field-decoding pattern selecting characters, numbers, strings, date/time fields and optional fields. ; Шаблон декодирования полей, выбирающий символы, числа, строки, поля даты и времени и необязательные поля.
minmea_sentence ; id ; NMEA sentence-kind enumeration whose textual identifier is requested. ; Перечисление вида предложения NMEA, для которого запрашивается текстовый идентификатор.
minmea_talker_id ; talker ; Three-byte destination for the two-character talker identifier and terminating zero. ; Трёхбайтовый целевой буфер для двухсимвольного идентификатора отправителя и завершающего нуля.
''')
    role_table(add, 'rtree', 'geospatial:rtree', r'''
rtree_.* ; tr ; Spatial index holding bounding rectangles and their associated application item pointers. ; Пространственный индекс с ограничивающими прямоугольниками и связанными указателями на объекты приложения.
rtree_rect ; min ; Receives the minimum coordinate on each axis of the tree's overall bounding rectangle. ; Принимает минимальную координату по каждой оси общей ограничивающей области дерева.
rtree_rect ; max ; Receives the maximum coordinate on each axis of the tree's overall bounding rectangle. ; Принимает максимальную координату по каждой оси общей ограничивающей области дерева.
rtree_(?:insert|delete(?:_with_comparator)?|search) ; min ; Minimum coordinate on each axis of the item or search rectangle. ; Минимальная координата по каждой оси прямоугольника объекта либо поиска.
rtree_(?:insert|delete(?:_with_comparator)?|search) ; max ; Maximum coordinate on each axis of the item or search rectangle. ; Максимальная координата по каждой оси прямоугольника объекта либо поиска.
rtree_insert ; data ; Application item pointer associated with the inserted bounding rectangle. ; Указатель объекта приложения, связываемый со вставляемым ограничивающим прямоугольником.
rtree_delete(?:_with_comparator)? ; data ; Application item used to identify the entry to remove, by pointer identity or the supplied comparator. ; Объект приложения для определения удаляемой записи по равенству указателя либо переданному сравнению.
rtree_delete_with_comparator ; compare ; Callback comparing a candidate stored item with the requested deletion item. ; Обработчик сравнения сохранённого кандидата с запрошенным для удаления объектом.
rtree_(?:scan|search) ; iter ; Callback receiving each selected rectangle and item; false stops iteration. ; Обработчик получения каждого выбранного прямоугольника и объекта; ложь прекращает обход.
rtree_(?:scan|search|delete_with_comparator) ; udata ; Application context passed to the iteration or comparison callback. ; Контекст приложения, передаваемый обработчику обхода либо сравнения.
rtree_set_udata ; udata ; Application context retained for the tree's item-clone and item-free callbacks. ; Контекст приложения, сохраняемый для обработчиков копирования и освобождения объектов дерева.
rtree_new_with_allocator ; malloc ; Allocation callback creating dynamic storage for the tree and its nodes. ; Обработчик выделения динамической памяти для дерева и его узлов.
rtree_new_with_allocator ; free ; Deallocation callback paired with the tree's allocation callback. ; Обработчик освобождения памяти, согласованный с обработчиком выделения памяти дерева.
rtree_set_item_callbacks ; clone ; Callback copying an item into tree-owned storage and reporting whether the copy succeeded. ; Обработчик копирования объекта в принадлежащее дереву хранилище с сообщением об успехе копирования.
rtree_set_item_callbacks ; free ; Callback releasing an item when the tree no longer retains it. ; Обработчик освобождения объекта, когда дерево перестаёт его хранить.
''')
    role_table(add, 'utf8', 'text_paths:utf8', r'''
utf8n?cat ; dst ; Writable zero-terminated UTF-8 destination string with capacity for the appended bytes. ; Изменяемая строка UTF-8 с завершающим нулём и местом для добавляемых байтов.
utf8n?cat ; src ; Zero-terminated UTF-8 source string whose bytes are appended. ; Исходная строка UTF-8 с завершающим нулём, байты которой добавляются.
utf8(?:catcodepoint|chr|codepointsize|islower|isupper|rchr) ; chr ; Unicode code point to encode, locate or inspect. ; Кодовая точка Unicode для кодирования, поиска либо проверки.
utf8catcodepoint ; n ; Number of writable bytes remaining for the encoded code point. ; Число оставшихся доступных для записи байтов для кодирования кодовой точки.
utf8r?codepoint ; str ; Position in a UTF-8 string from which the current code point is decoded before moving to the next or previous one. ; Позиция строки UTF-8 для декодирования текущей кодовой точки перед переходом к следующей либо предыдущей.
utf8r?codepoint ; out_codepoint ; Receives the decoded Unicode code point. ; Принимает декодированную кодовую точку Unicode.
utf8n?dup_ex ; alloc_func_ptr ; Optional allocation callback used to obtain storage for the duplicated UTF-8 string. ; Необязательный обработчик выделения памяти для копии строки UTF-8.
utf8lwr ; str ; Mutable UTF-8 string whose supported letters are converted to lowercase in place. ; Изменяемая строка UTF-8, поддерживаемые буквы которой переводятся в нижний регистр на месте.
utf8upr ; str ; Mutable UTF-8 string whose supported letters are converted to uppercase in place. ; Изменяемая строка UTF-8, поддерживаемые буквы которой переводятся в верхний регистр на месте.
utf8(?:lwr|upr)codepoint ; cp ; Unicode code point mapped to the corresponding supported lowercase or uppercase form. ; Кодовая точка Unicode для сопоставления поддерживаемой форме нижнего либо верхнего регистра.
utf8makevalid ; replacement ; One-byte replacement code point used to overwrite invalid UTF-8 input sequences. ; Однобайтовая кодовая точка замены для недопустимых входных последовательностей UTF-8.
utf8ncat ; n ; Maximum number of source bytes to append, excluding the added terminating zero. ; Максимальное число добавляемых исходных байтов без добавляемого завершающего нуля.
utf8ncpy ; n ; Destination copy limit in bytes; copying is shortened to preserve a complete UTF-8 sequence and termination. ; Предел копирования в байтах; копирование сокращается для сохранения целой последовательности UTF-8 и завершающего нуля.
utf8n(?:casecmp|cmp|dup(?:_ex)?|len|size_lazy|valid) ; n ; Maximum number of source bytes examined or copied; this is not a code-point count. ; Максимальное число просматриваемых либо копируемых исходных байтов; это не число кодовых точек.
''')


def small_storage_rules(add):
    role_table(add, 'microtar', 'systems:microtar', r'''
mtar_.* ; tar ; TAR archive stream state retaining I/O callbacks, current position and entry-data progress. ; Состояние потока архива TAR с обработчиками ввода-вывода, текущей позицией и ходом обработки данных записи.
mtar_find ; name ; Archive entry name to locate. ; Имя записи архива для поиска.
mtar_(?:find|read_header) ; h ; Receives the located or current entry's name, type, permissions and data size. ; Принимает имя, тип, права доступа и размер данных найденной либо текущей записи.
mtar_open ; mode ; File-open mode selecting archive reading, writing or appending. ; Режим открытия файла, выбирающий чтение, запись либо дополнение архива.
mtar_read_data ; ptr ; Destination for bytes read from the current archive entry. ; Целевой буфер для байтов текущей записи архива.
mtar_read_data ; size ; Number of current-entry data bytes requested for reading. ; Число байтов данных текущей записи, запрашиваемых для чтения.
mtar_seek ; pos ; Absolute byte offset in the underlying archive stream. ; Абсолютное байтовое смещение в исходном потоке архива.
mtar_strerror ; err ; Microtar error code whose readable message is requested. ; Код ошибки Microtar, для которого запрашивается читаемое сообщение.
mtar_write_data ; data ; Entry payload bytes to append to the archive. ; Байты содержимого записи для добавления в архив.
mtar_write_data ; size ; Number of entry payload bytes to write. ; Число записываемых байтов содержимого записи.
mtar_write_(?:dir|file)_header ; name ; Path name stored for the new directory or file entry. ; Имя пути, сохраняемое для новой записи каталога либо файла.
mtar_write_file_header ; size ; File payload size in bytes declared by the archive entry header. ; Размер содержимого файла в байтах, объявляемый заголовком записи архива.
mtar_write_header ; h ; Entry metadata to encode, including name, type, permissions and payload size. ; Метаданные записи для кодирования, включая имя, тип, права доступа и размер содержимого.
''')
    role_table(add, 'ryu', 'core_helpers:ryu', r'''
(?:d2(?:exp|fixed|s)|f2s).* ; d|f ; Binary floating-point value to format as decimal text. ; Двоичное число с плавающей точкой для представления десятичным текстом.
d2(?:exp|fixed).* ; precision ; Number of digits after the decimal point in the requested decimal representation. ; Число цифр после десятичной точки в запрошенном десятичном представлении.
.*_buffered_n ; result ; Destination for the decimal characters; this variant returns their count and does not append a terminating zero. ; Целевой буфер десятичных символов; этот вариант возвращает их число и не добавляет завершающий ноль.
.*_buffered ; result ; Destination for the decimal text including its terminating zero. ; Целевой буфер десятичного текста вместе с завершающим нулём.
''')
    role_table(add, 'tlsf', 'core_helpers:tlsf', r'''
tlsf_.* ; tlsf ; Allocator control object holding the free-list indexes and registered memory pools. ; Управляющий объект выделителя со списками свободных блоков и зарегистрированными областями памяти.
tlsf_add_pool ; mem ; Aligned backing storage to register as an additional allocation pool. ; Выровненная память для регистрации дополнительной области выделения.
tlsf_create ; mem ; Caller-provided storage for the allocator's control structure. ; Предоставленная вызывающим кодом память для управляющей структуры выделителя.
tlsf_create_with_pool ; mem ; Caller-provided storage containing both allocator control data and its initial pool. ; Предоставленная вызывающим кодом память для управляющих данных выделителя и его начальной области.
tlsf_block_size ; ptr ; Allocated block whose internal usable block size is requested. ; Выделенный блок, для которого запрашивается внутренний размер блока.
tlsf_free ; ptr ; Allocated block to return to this allocator. ; Выделенный блок для возврата данному выделителю.
tlsf_realloc ; ptr ; Existing allocated block to resize, or null to request a new allocation. ; Существующий выделенный блок для изменения размера либо ноль для нового выделения.
tlsf_realloc ; size ; Requested new payload size in bytes; zero releases a non-null block. ; Запрошенный новый размер содержимого в байтах; ноль освобождает ненулевой блок.
tlsf_memalign ; align ; Required power-of-two byte alignment of the returned allocation. ; Требуемое выравнивание возвращаемого блока в байтах, равное степени двойки.
tlsf_(?:check_pool|remove_pool|walk_pool) ; pool ; Registered memory-pool region whose blocks are checked, removed or visited. ; Зарегистрированная область памяти, блоки которой проверяются, удаляются либо обходятся.
tlsf_walk_pool ; walker ; Callback receiving each pool block's address, size and allocation status. ; Обработчик получения адреса, размера и состояния выделения каждого блока области.
tlsf_walk_pool ; user ; Application context forwarded to the block-walking callback. ; Контекст приложения, передаваемый обработчику обхода блоков.
''')
    role_table(add, 'inih', 'text_hash_extra:inih', r'''
ini_parse.* ; handler ; Callback consuming each parsed section, property name and value; zero reports a processing error. ; Обработчик получения разобранных раздела, имени свойства и значения; ноль сообщает об ошибке обработки.
ini_parse.* ; user ; Application context passed to the property handler. ; Контекст приложения, передаваемый обработчику свойств.
ini_parse_stream ; reader ; Callback reading the next text line from the supplied input stream. ; Обработчик чтения очередной текстовой строки из переданного входного потока.
ini_parse_stream ; stream ; Application input-stream context passed to the custom line reader. ; Контекст входного потока приложения, передаваемый пользовательскому обработчику чтения строк.
ini_parse_string_length ; length ; Number of available INI input bytes in the supplied string. ; Число доступных входных байтов INI в переданной строке.
''')
    role_table(add, 'tinydir', 'systems:tinydir', r'''
tinydir_(?:open|open_sorted) ; dir ; Destination directory iterator initialized with the opened path and entry state. ; Целевой итератор каталога, инициализируемый открытым путём и состоянием записей.
tinydir_(?:close|next|open_subdir_n|readfile(?:_n)?) ; dir ; Open directory iterator holding its path, current entry and optional sorted entry array. ; Открытый итератор каталога с путём, текущей записью и необязательным отсортированным массивом записей.
tinydir_(?:file_open|readfile(?:_n)?) ; file ; Destination file record receiving its name, path, extension and file/directory attributes. ; Целевая запись файла для имени, пути, расширения и атрибутов файла либо каталога.
tinydir_(?:open_subdir_n|readfile_n) ; i ; Zero-based index in the directory's preloaded sorted entry array. ; Индекс в предварительно загруженном отсортированном массиве записей каталога, начиная с нуля.
''')


def small_misc_rules(add):
    role_table(add, 'jogif', 'media:jo_gif', r'''
jo_gif_(?:frame|end) ; gif ; GIF output state holding the file, shared palette and animation dimensions. ; Состояние вывода GIF с файлом, общей палитрой и размерами анимации.
jo_gif_frame ; rgba ; Frame pixel array in interleaved red, green, blue and alpha byte order. ; Массив пикселей кадра с чередующимися байтами красного, зелёного, синего и альфа-канала.
jo_gif_frame ; delayCsec ; Display delay for this frame in hundredths of a second. ; Задержка показа этого кадра в сотых долях секунды.
jo_gif_frame ; localPalette ; True generates a palette specific to this frame without replacing palettes used by later frames. ; Истина создаёт палитру для данного кадра без замены палитр последующих кадров.
jo_gif_start ; width ; Width in pixels shared by all animation frames. ; Общая для всех кадров анимации ширина в пикселях.
jo_gif_start ; height ; Height in pixels shared by all animation frames. ; Общая для всех кадров анимации высота в пикселях.
jo_gif_start ; repeat ; Animation repeat count; zero requests indefinite looping. ; Число повторов анимации; ноль запрашивает бесконечное повторение.
jo_gif_start ; palSize ; Palette size parameter encoded as a power of two minus one, such as 255 for 256 colors. ; Параметр размера палитры в виде степени двойки минус один, например 255 для 256 цветов.
''')
    role_table(add, 'libtess', 'text_hash_extra:libtess2', r'''
tess.* ; tess ; Tessellator state holding input contours, generated vertices/elements, options and operation status. ; Состояние тесселятора с входными контурами, созданными вершинами и элементами, настройками и статусом операции.
''')
    role_table(add, 'tinycthread', 'systems:tinycthread', r'''
(?:cnd_timedwait|mtx_timedlock) ; ts ; Absolute UTC deadline expressed in seconds and nanoseconds for the timed wait. ; Абсолютный срок ожидания по UTC, выраженный в секундах и наносекундах.
mtx_timedlock ; mtx ; Mutex to acquire before the specified absolute deadline. ; Мьютекс для захвата до указанного абсолютного срока.
thrd_detach ; thr ; Thread identifier whose resources are to be released automatically when it terminates. ; Идентификатор потока, ресурсы которого должны автоматически освобождаться при его завершении.
thrd_equal ; thr0|thr1 ; One of the two thread identifiers compared for referring to the same thread. ; Один из двух идентификаторов потоков, сравниваемых на принадлежность одному потоку.
''')
    role_table(add, 'tinyregex', 'extras:tiny_regex_c', r'''
re_compile|re_match ; pattern ; Regular-expression source text to compile or match against the input. ; Исходный текст регулярного выражения для компиляции либо сопоставления с входом.
re_matchp ; pattern ; Previously compiled regular-expression instruction array to execute. ; Ранее скомпилированный массив инструкций регулярного выражения для выполнения.
re_matchp? ; matchlength ; Receives the length in bytes of the matched input substring. ; Принимает длину совпавшей входной подстроки в байтах.
''')
    role_table(add, 'libunibreak', 'text_hash_extra:libunibreak', r'''
ub_bsearch ; ch ; Unicode code point whose property range is sought. ; Кодовая точка Unicode, для которой ищется диапазон свойств.
ub_bsearch ; ptr ; Sorted table of property records beginning with inclusive start and end code points. ; Отсортированная таблица записей свойств, начинающихся с включительных начальной и конечной кодовых точек.
ub_bsearch ; count ; Number of range records in the property table. ; Число записей диапазонов в таблице свойств.
ub_bsearch ; size ; Stride in bytes from one property record to the next. ; Шаг в байтах от одной записи свойств к следующей.
''')
    role_table(add, 'whereami', 'extras:whereami', r'''
wai_get(?:Executable|Module)Path ; capacity ; Capacity in bytes of the caller-provided path buffer. ; Вместимость предоставленного вызывающим кодом буфера пути в байтах.
wai_get(?:Executable|Module)Path ; dirname_length ; Optional output receiving the directory-prefix length within the returned path. ; Необязательный выход для длины префикса каталога в возвращённом пути.
''')
    role_table(add, 'jompeg', 'media:jo_mpeg', r'''
jo_write_mpeg ; rgbx ; Input frame pixels stored as four bytes per pixel with red, green and blue followed by an unused byte. ; Пиксели входного кадра по четыре байта на пиксель: красный, зелёный и синий, затем неиспользуемый байт.
jo_write_mpeg ; width ; Input frame width in pixels. ; Ширина входного кадра в пикселях.
jo_write_mpeg ; height ; Input frame height in pixels. ; Высота входного кадра в пикселях.
jo_write_mpeg ; fps ; Requested MPEG video frame rate in frames per second. ; Запрошенная частота кадров видео MPEG в кадрах в секунду.
''')
    role_table(add, 'divsufsort', 'text_hash_extra:libdivsufsort', r'''
sa_(?:search|simplesearch)(?:64)? ; left ; Optional output receiving the left boundary of the matching suffix-array interval, or the insertion position when no suffix matches. ; Необязательный выход для левой границы диапазона совпадений в суффиксном массиве либо позиции вставки при отсутствии совпадений.
''')
    role_table(add, 'jomp1', 'media:jo_mp1', r'''
jo_read_mp1 ; hz ; Receives the decoded audio sample rate in samples per second per channel. ; Принимает частоту дискретизации декодированного звука в отсчётах в секунду на канал.
jo_read_mp1 ; channels ; Receives the number of channels in the decoded audio. ; Принимает число каналов декодированного звука.
''')
    role_table(add, 'matio', 'knowledge_extra:matio', r'''
Mat_VarReadNextPredicate ; pred ; Optional callback selecting variables by name and user context; a zero result skips the variable, while null accepts all. ; Необязательный обработчик отбора переменных по имени и пользовательскому контексту; нулевой результат пропускает переменную, а нулевой указатель принимает все.
''')


def recover_wrapped_pcre_names(records, evidence):
    """Match three public definitions after unrelated multiline macro bodies.

    The ordinary scanner deliberately rejects a declaration if the preceding
    macro text is not a C statement boundary. Here the explicit public export
    marker is the boundary, and the complete ordered type vector still gates
    every recovered name. No partial or ordinal-only association is admitted.
    """
    files = {'pcre2_substitute': 'pcre2_substitute.c',
             'pcre2_serialize_encode': 'pcre2_serialize.c',
             'pcre2_jit_compile': 'pcre2_jit_compile.c'}
    result = {}
    for row in records.values():
        if row['component'] != 'knowledge_extra:pcre2':
            continue
        match = re.fullmatch(r'(pcre2_\w+)_(8|16|32)', row['symbol'])
        if not match or match[1] not in files:
            continue
        base, width = match.groups()
        mapping = pcre_substitutions(evidence, width, base)
        if not mapping:
            continue
        substitutions, macro_proof = mapping
        path = 'third_party/lmx_c99_compact/vendor/pcre2/src/' + files[base]
        evidence.verify(path)
        data = (evidence.project / path).read_bytes()
        pattern = rb'(?m)^PCRE2_EXP_DEFN[^\n]*\n' + base.encode() + rb'\('
        candidates = []
        comparable = [{**a, 'c_type': _substitute(a['c_type'], substitutions)} for a in row['arguments']]
        for marker in re.finditer(pattern, data):
            for declaration in _declarations(_source_data(data[marker.start():]), [base]):
                if declaration['body'] is None:
                    continue
                shapes = _same_signature(declaration['parts'], comparable, substitutions)
                if shapes and all(name for name, _ in shapes):
                    line = data[:marker.start()].count(b'\n') + declaration['line']
                    candidates.append({'names': [name for name, _ in shapes],
                        'source': evidence.source(path, line, 'verified_named_definition'),
                        'related_sources': [macro_proof]})
                break
        if candidates and len({tuple(c['names']) for c in candidates}) == 1:
            result[row['id']] = candidates[0]
    return result


def collect(project, records, revision, *, recover_names=True):
    selected = {key: row for key, row in records.items() if row['component'] in COMPONENTS}
    data = {'format': 'lmx.inferred-argument-roles.v1', 'rules': build_rules()}
    proposal, report, remaining, recovery = collect_inferred_meanings(
        project, selected, revision, data, recover_names=recover_names)
    if recover_names and any(r['component'] == 'knowledge_extra:pcre2' for r in remaining):
        evidence = Evidence(project, revision)
        extra = recover_wrapped_pcre_names(selected, evidence)
        rules = compile_rules(data)
        unresolved = []
        for gap in remaining:
            row, named = selected[gap['id']], extra.get(gap['id'])
            arg_index = next(i for i, a in enumerate(row['arguments']) if a['c_name'] == gap['c_name'])
            arg = row['arguments'][arg_index]
            if not named:
                unresolved.append(gap)
                continue
            name = named['names'][arg_index]
            meaning = rule_meaning(row, arg, name, rules)
            source = evidence.declaration(row) if meaning else None
            if not meaning or not source:
                unresolved.append(gap)
                continue
            meaning.update({'meaning_kind': 'inferred_definition_role', 'inference_name': name,
                            'source': {**source, 'inference_rule': meaning['inference_rule'], 'inference_name': name},
                            'related_sources': [named['source'], *named['related_sources']]})
            proposal.setdefault(row['id'], {})[arg['c_name']] = meaning
        recovery.update(extra)
        report['export_boundary_definition_methods'] = len(extra)
        report['source_files'] += len(evidence.cache)
        remaining = unresolved
        report.update({'methods': len(proposal), 'arguments': sum(map(len, proposal.values())),
            'by_component': dict(sorted(Counter(selected[k]['component'] for k, v in proposal.items() for _ in v).items())),
            'by_rule': dict(sorted(Counter(x['inference_rule'] for v in proposal.values() for x in v.values()).items())),
            'by_meaning_kind': dict(sorted(Counter(x['meaning_kind'] for v in proposal.values() for x in v.values()).items())),
            'remaining': len(remaining)})
    return proposal, report, remaining, recovery


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--component', action='append')
    parser.add_argument('--skip-definition-recovery', action='store_true')
    args = parser.parse_args()
    project = args.project_root.resolve()
    bindings = project / 'docs/core_catalog/bindings'
    inputs = [bindings / 'help/index.json.gz', bindings / 'argument_help_sources.json.gz',
              bindings / 'method_help_sources.json', Path(__file__).resolve()]
    records = enrich_argument_meanings(read_json(inputs[0])['entries'], read_json(inputs[1]))
    if args.component:
        if not set(args.component) <= COMPONENTS:
            parser.error('Requested component is outside this collector scope')
        records = {key: row for key, row in records.items() if row['component'] in args.component}
    revision = read_json(inputs[2])['source_revision']
    proposal, report, remaining, recovered = collect(project, records, revision,
                                                    recover_names=not args.skip_definition_recovery)
    report['input_sha256'] = {str(path.relative_to(project)): hashlib.sha256(path.read_bytes()).hexdigest()
                              for path in inputs}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, value in [('proposal.json', proposal), ('report.json', report),
                            ('remaining.json', remaining), ('definition-names.json', recovered)]:
        (args.output_dir / filename).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
