"""Infer useful bilingual miniaudio argument roles from its pinned API/code.

These are authored explanations, not purported upstream parameter quotations.
The API/argument names select a reviewed semantic rule only after the complete
header declaration and native parameter vector have matched the retained row.
Implementation locations and structure declarations make the inference auditable.
No native call is admitted and no existing argument description is replaced.
"""
from __future__ import annotations

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
import gzip
import hashlib
import json
from pathlib import Path
import re

from argument_documentation import (_declarations, _pinned_files, _same_signature,
                                    _source_text, _verified_source)
from argument_help import enrich_argument_meanings, load_argument_help


HEADER = 'third_party/lmx_c99_compact/vendor/miniaudio/miniaudio.h'
REVIEWED_SHA256 = '6b376c7fbb1352ba1e0e432ab66069b335ea9405e45cb6c30b97ef0f3c9c3e0e'
COMPONENT = 'media:miniaudio'
NAMED = {}
OBJECTS = {}


def names(keys, en, ru):
    for key in keys.split():
        if key in NAMED:
            raise ValueError('Duplicate argument role: ' + key)
        NAMED[key] = (en, ru)


def objects(keys, en, ru):
    for key in keys.split():
        if key in OBJECTS:
            raise ValueError('Duplicate object role: ' + key)
        OBJECTS[key] = (en, ru)


# PCM frames contain one sample for each channel. Sample counts, byte counts,
# input/output capacities and absolute positions are intentionally separate.
names('channels channelCount',
      'Number of audio channels represented in each PCM frame.',
      'Число аудиоканалов в одном PCM-кадре.')
names('channelsIn', 'Number of channels in each input PCM frame.',
      'Число каналов в каждом входном PCM-кадре.')
names('channelsOut outputChannels', 'Number of channels in each output PCM frame.',
      'Число каналов в каждом выходном PCM-кадре.')
names('sampleRate', 'PCM sample rate: frames per second for each channel, in hertz.',
      'Частота дискретизации PCM: число кадров в секунду для каждого канала, в герцах.')
names('sampleRateIn', 'Input PCM sample rate, in hertz.', 'Частота дискретизации входного PCM, в герцах.')
names('sampleRateOut outputSampleRate', 'Output PCM sample rate, in hertz.',
      'Частота дискретизации выходного PCM, в герцах.')
names('format', 'PCM sample representation selected by ma_format, such as u8, s16, s24, s32 or f32.',
      'Представление PCM-отсчёта из ma_format: например u8, s16, s24, s32 или f32.')
names('formatIn', 'Representation of input PCM samples, selected by ma_format.',
      'Представление входных PCM-отсчётов из ma_format.')
names('formatOut outputFormat', 'Representation of output PCM samples, selected by ma_format.',
      'Представление выходных PCM-отсчётов из ma_format.')
names('sampleCount count',
      'Number of individual PCM samples to process; for interleaved audio this includes the samples of all channels.',
      'Число обрабатываемых отдельных PCM-отсчётов; для чередующихся каналов учитываются отсчёты всех каналов.')
names('ditherMode', 'Dithering mode used by PCM format conversion when quantization requires it.',
      'Режим добавления шума при преобразовании PCM-формата, если преобразование требует квантования.')
names('pHeapSizeInBytes', 'Receives the required size, in bytes, of working storage for the supplied configuration.',
      'Принимает требуемый размер рабочей памяти в байтах для переданной конфигурации.')
names('pHeap', 'Caller-supplied working storage; its byte capacity must cover the size obtained for this configuration by the corresponding get_heap_size operation.',
      'Рабочая память, предоставленная вызывающей стороной; её вместимость в байтах должна покрывать размер для этой конфигурации, полученный соответствующей операцией get_heap_size.')
names('pFramesIn', 'Input PCM-frame buffer in the format and channel layout selected for this processor.',
      'Буфер входных PCM-кадров в формате и расположении каналов, выбранных для этого обработчика.')
names('pFramesOut', 'Buffer receiving output PCM frames in the format and channel layout selected for this processor.',
      'Буфер для записи выходных PCM-кадров в формате и расположении каналов, выбранных для этого обработчика.')
names('pFrames', 'PCM-frame buffer whose samples are updated in place.',
      'Буфер PCM-кадров, отсчёты которого изменяются на месте.')
names('pSamples', 'PCM sample array whose amplitudes are changed in place.',
      'Массив PCM-отсчётов, амплитуды которых изменяются на месте.')
names('pSamplesIn', 'Source PCM sample array before applying the volume multiplier.',
      'Исходный массив PCM-отсчётов до применения множителя громкости.')
names('pSamplesOut', 'Destination PCM sample array after applying the volume multiplier.',
      'Целевой массив PCM-отсчётов после применения множителя громкости.')
names('pFramesRead', 'Receives the number of PCM frames actually read or generated.',
      'Принимает число фактически прочитанных или сформированных PCM-кадров.')
names('pFramesWritten', 'Receives the number of PCM frames actually written to the encoder.',
      'Принимает число PCM-кадров, фактически записанных кодировщиком.')
names('pFramesSeeked', 'Receives the number of PCM frames actually skipped by the seek operation.',
      'Принимает число PCM-кадров, фактически пропущенных операцией перемещения.')
names('frameIndex', 'Target read/playback position, expressed as a PCM-frame index within the audio source.',
      'Целевая позиция чтения или воспроизведения, заданная индексом PCM-кадра в аудиоисточнике.')
names('pAvailableFrames', 'Receives the number of PCM frames currently available for reading.',
      'Принимает число PCM-кадров, доступных сейчас для чтения.')
names('pFormat', 'Receives the PCM sample representation of the audio stream being processed.',
      'Принимает представление PCM-отсчётов обрабатываемого аудиопотока.')
names('pChannels', 'Receives the number of channels in the audio stream being processed.',
      'Принимает число каналов обрабатываемого аудиопотока.')
names('pSampleRate', 'Receives the PCM sample rate of the audio stream being processed, in hertz.',
      'Принимает частоту дискретизации PCM обрабатываемого аудиопотока, в герцах.')
names('channelMapCap channelMapCapOut', 'Capacity of the destination channel-map array, measured in ma_channel entries.',
      'Вместимость целевого массива расположения каналов, измеренная в элементах ma_channel.')
names('channel channelPosition', 'Logical speaker/channel position, identified by a ma_channel value.',
      'Логическая позиция громкоговорителя или канала, заданная значением ma_channel.')
names('channelIndex', 'Zero-based index of the audio channel.', 'Индекс аудиоканала, начиная с нуля.')
names('pChannelIndex', 'Receives the zero-based channel index matching the requested channel position.',
      'Принимает индекс канала, начиная с нуля, соответствующего заданной позиции.')
names('standardChannelMap', 'Standard channel-order convention used to construct a channel map.',
      'Стандартный порядок каналов, по которому строится карта их расположения.')
names('pChannelMapIn', 'Input channel order: one ma_channel position for each input channel.',
      'Порядок входных каналов: одна позиция ma_channel для каждого канала.')
names('pChannelMapOut', 'Output channel order: one ma_channel position for each output channel.',
      'Порядок выходных каналов: одна позиция ma_channel для каждого канала.')
names('pChannelMapA pChannelMapB', 'One of the two channel-position arrays being compared, with one entry per channel.',
      'Один из двух сравниваемых массивов позиций каналов, по одному элементу на канал.')
names('mixingMode', 'Rule for distributing or combining samples when converting between channel layouts.',
      'Правило распределения или объединения отсчётов при преобразовании расположения каналов.')
names('inputFrameCount', 'Number of input PCM frames for estimating the corresponding output-frame count.',
      'Число входных PCM-кадров для оценки соответствующего числа выходных кадров.')
names('outputFrameCount', 'Required number of output PCM frames for estimating the necessary input-frame count.',
      'Требуемое число выходных PCM-кадров для оценки необходимого числа входных кадров.')
names('pOutputFrameCount', 'Receives the expected number of output PCM frames for the specified input count.',
      'Принимает ожидаемое число выходных PCM-кадров для указанного числа входных кадров.')
names('pInputFrameCount', 'Receives the input PCM-frame count required to produce the requested output count.',
      'Принимает число входных PCM-кадров, необходимое для получения запрошенного числа выходных кадров.')
names('ratioInOut', 'Resampling ratio of input sample rate to output sample rate.',
      'Отношение входной частоты дискретизации к выходной для передискретизации.')
names('ratio', 'Resampling ratio of input sample rate to output sample rate.',
      'Отношение входной частоты дискретизации к выходной для передискретизации.')
names('algorithm', 'Resampling algorithm selected by ma_resample_algorithm.',
      'Алгоритм передискретизации, заданный значением ma_resample_algorithm.')

# Gain, filtering and spatial geometry. No metre convention or [0, 1] gain
# restriction is invented: the API distinguishes gains from positions/angles.
names('volume newGain', 'Linear amplitude multiplier for the affected signal: 1 preserves its level and 0 gives a zero contribution.',
      'Линейный множитель амплитуды обрабатываемого сигнала: 1 сохраняет его уровень, 0 даёт нулевой вклад.')
names('gainDB', 'Filter gain in decibels.', 'Усиление фильтра в децибелах.')
names('gain', 'Gain in decibels to convert to a linear amplitude multiplier.',
      'Усиление в децибелах для преобразования в линейный множитель амплитуды.')
names('volumeBeg', 'Linear gain at the start of the fade; a negative value asks the fader to use its current gain.',
      'Линейное усиление в начале изменения громкости; отрицательное значение запрашивает текущее усиление фейдера.')
names('volumeEnd', 'Linear gain at the end of the fade.', 'Линейное усиление в конце изменения громкости.')
names('fadeLengthInFrames smoothTimeInFrames', 'Duration of the gain transition, measured in PCM frames.',
      'Длительность изменения усиления, измеренная в PCM-кадрах.')
names('fadeLengthInMilliseconds', 'Duration of the gain transition, in milliseconds.',
      'Длительность изменения усиления, в миллисекундах.')
names('pVolume', 'Receives the current linear master-volume multiplier.',
      'Принимает текущий линейный множитель общей громкости.')
names('pNewGains pChannelGains', 'Array of linear amplitude multipliers, one for each audio channel.',
      'Массив линейных множителей амплитуды, по одному для каждого аудиоканала.')
names('cutoffFrequency', 'Filter cutoff/characteristic frequency, in hertz.',
      'Частота среза или характерная частота фильтра, в герцах.')
names('frequency', 'Oscillator or filter characteristic frequency, in hertz.',
      'Частота генератора или характерная частота фильтра, в герцах.')
names('q', 'Filter Q (quality factor), controlling resonance or bandwidth for this filter design.',
      'Добротность Q фильтра, управляющая резонансом или шириной полосы для данного фильтра.')
names('order', 'Order of the filter, implemented by its cascade of filter sections.',
      'Порядок фильтра, реализуемый каскадом его секций.')
names('shelfSlope', 'Slope parameter of the shelving equalizer transition.',
      'Параметр крутизны перехода полочного эквалайзера.')
names('amplitude', 'Amplitude scale of the generated waveform or noise.',
      'Масштаб амплитуды генерируемого сигнала или шума.')
names('dutyCycle', 'Fraction of each pulse period spent in its high state.',
      'Доля периода импульса, в течение которой сохраняется высокий уровень.')
names('seed', 'Seed used to initialize or reset the noise generator sequence.',
      'Начальное значение для инициализации или сброса последовательности генератора шума.')
names('delayInFrames', 'Delay-line length, measured in PCM frames.',
      'Длина линии задержки, измеренная в PCM-кадрах.')
names('decay', 'Feedback/decay multiplier controlling how strongly delayed samples are fed back.',
      'Множитель обратной связи или затухания, определяющий вклад задержанных отсчётов при повторной подаче.')
names('listenerIndex', 'Zero-based index of the listener in the engine listener array.',
      'Индекс слушателя в массиве слушателей движка, начиная с нуля.')
names('pan', 'Stereo pan position: negative values favour the left channel and positive values the right.',
      'Положение стереопанорамы: отрицательные значения смещают звук влево, положительные — вправо.')
names('panMode mode', 'Panning rule selected by ma_pan_mode, such as balance or pan.',
      'Правило панорамирования из ma_pan_mode, например баланс или панорама.')
names('pitch', 'Playback pitch/rate multiplier; 1 keeps the original pitch.',
      'Множитель высоты и скорости воспроизведения; 1 сохраняет исходную высоту.')
names('attenuationModel', 'Distance-attenuation model used to calculate spatial gain.',
      'Модель ослабления с расстоянием, используемая для расчёта пространственной громкости.')
names('positioning', 'Whether the sound position is interpreted in absolute or listener-relative coordinates.',
      'Способ трактовки позиции звука: абсолютные координаты либо координаты относительно слушателя.')
names('rolloff', 'Strength of distance attenuation under the selected attenuation model.',
      'Интенсивность ослабления с расстоянием для выбранной модели.')
names('minGain', 'Lower bound for the spatial attenuation gain.',
      'Нижняя граница усиления при пространственном ослаблении.')
names('maxGain', 'Upper bound for the spatial attenuation gain.',
      'Верхняя граница усиления при пространственном ослаблении.')
names('minDistance', 'Reference/near distance used by the spatial attenuation calculation.',
      'Опорное или ближнее расстояние, используемое при расчёте пространственного ослабления.')
names('maxDistance', 'Far-distance limit used by the spatial attenuation calculation.',
      'Дальняя граница расстояния, используемая при расчёте пространственного ослабления.')
names('dopplerFactor', 'Strength of the Doppler pitch effect caused by source/listener relative velocity.',
      'Интенсивность доплеровского изменения высоты при относительном движении источника и слушателя.')
names('directionalAttenuationFactor', 'Strength of the directional attenuation applied by the spatializer.',
      'Интенсивность направленного ослабления, применяемого пространственным обработчиком.')
names('speedOfSound', 'Propagation speed used by the Doppler calculation, in the same distance/time convention as the spatial velocities.',
      'Скорость распространения для доплеровского расчёта, в тех же единицах расстояния и времени, что пространственные скорости.')
names('innerAngleInRadians', 'Full opening angle of the inner sound/listener cone, in radians.',
      'Полный угол раскрытия внутреннего конуса источника или слушателя, в радианах.')
names('outerAngleInRadians', 'Full opening angle of the outer sound/listener cone, in radians.',
      'Полный угол раскрытия внешнего конуса источника или слушателя, в радианах.')
names('outerGain', 'Gain applied outside the outer directional cone.',
      'Усиление за пределами внешнего конуса направленности.')
names('pInnerAngleInRadians', 'Receives the inner cone opening angle, in radians.',
      'Принимает угол раскрытия внутреннего конуса, в радианах.')
names('pOuterAngleInRadians', 'Receives the outer cone opening angle, in radians.',
      'Принимает угол раскрытия внешнего конуса, в радианах.')
names('pOuterGain', 'Receives the gain outside the outer cone.',
      'Принимает усиление за пределами внешнего конуса.')
names('pRelativePos', 'Receives the sound position relative to the listener.',
      'Принимает положение источника звука относительно слушателя.')
names('pRelativeDir', 'Receives the sound direction expressed relative to the listener.',
      'Принимает направление источника звука относительно слушателя.')

# Storage, scheduling and file access.
names('pageSizeInFrames', 'Number of PCM frames in the audio-buffer page.',
      'Число PCM-кадров в странице аудиобуфера.')
names('pInitialData', 'Initial PCM-frame contents copied into the newly allocated audio-buffer page; may be absent when the page has no initial payload.',
      'Начальные PCM-кадры, копируемые в новую страницу аудиобуфера; могут отсутствовать, если начальное содержимое не передаётся.')
names('pOptionalPreallocatedBuffer', 'Optional external storage for the ring buffer; NULL requests allocation by the initialization routine.',
      'Необязательная внешняя память кольцевого буфера; NULL запрашивает выделение памяти при инициализации.')
names('subbufferIndex', 'Zero-based index of the ring-buffer subbuffer.',
      'Индекс подбуфера кольцевого буфера, начиная с нуля.')
names('subbufferCount', 'Number of subbuffers in the ring-buffer allocation.',
      'Число подбуферов в памяти кольцевого буфера.')
names('pBuffer', 'Start of the acquired ring-buffer region from which a subbuffer address is calculated.',
      'Начало полученного участка кольцевого буфера, от которого вычисляется адрес подбуфера.')
names('offsetInFrames', 'Frame offset from the beginning of the addressed PCM region.',
      'Смещение в кадрах от начала адресуемого участка PCM.')
names('offsetInBytes', 'Byte offset from the beginning of the addressed buffer region.',
      'Смещение в байтах от начала адресуемого участка буфера.')
names('bufferSizeInFrames subbufferSizeInFrames', 'Buffer/subbuffer capacity measured in PCM frames.',
      'Вместимость буфера или подбуфера, измеренная в PCM-кадрах.')
names('bufferSizeInBytes subbufferSizeInBytes', 'Buffer/subbuffer capacity measured in bytes.',
      'Вместимость буфера или подбуфера, измеренная в байтах.')
names('subbufferStrideInFrames', 'Distance between consecutive subbuffers, measured in PCM frames.',
      'Расстояние между соседними подбуферами, измеренное в PCM-кадрах.')
names('subbufferStrideInBytes', 'Distance between consecutive subbuffers, measured in bytes.',
      'Расстояние между соседними подбуферами, измеренное в байтах.')
names('pFile', 'Receives the file handle opened through the selected virtual filesystem.',
      'Принимает дескриптор файла, открытого через выбранную виртуальную файловую систему.')
names('file', 'Open virtual-filesystem file handle on which the file operation acts.',
      'Дескриптор открытого файла виртуальной файловой системы, к которому применяется операция.')
names('openMode', 'File access mode flags, such as read or write, for the virtual-filesystem open operation.',
      'Флаги доступа к файлу, например чтение или запись, для открытия в виртуальной файловой системе.')
names('offset', 'Signed byte displacement for file seeking, relative to origin.',
      'Знаковое смещение в байтах при перемещении по файлу, относительно origin.')
names('origin', 'Reference point for the file seek: beginning, current position or end.',
      'Точка отсчёта для перемещения по файлу: начало, текущая позиция или конец.')
names('pBytesRead', 'Receives the number of bytes actually read from the file.',
      'Принимает число байтов, фактически прочитанных из файла.')
names('pBytesWritten', 'Receives the number of bytes actually written to the file.',
      'Принимает число байтов, фактически записанных в файл.')
names('ppData', 'Receives the allocated buffer containing the file contents.',
      'Принимает адрес выделенного буфера с содержимым файла.')
names('pSize', 'Receives the size in bytes of the returned file-content buffer.',
      'Принимает размер в байтах возвращённого буфера с содержимым файла.')
names('dataSize', 'Size in bytes of the encoded audio data supplied from memory.',
      'Размер в байтах закодированных аудиоданных, переданных из памяти.')
names('sz', 'Requested memory-block size, in bytes.', 'Запрошенный размер блока памяти, в байтах.')
names('alignment', 'Required alignment of the allocated memory address, in bytes.',
      'Требуемое выравнивание адреса выделяемой памяти, в байтах.')
names('capacity', 'Maximum number of slots or queued jobs accommodated by this allocation.',
      'Максимальное число слотов или заданий очереди, размещаемых в этой памяти.')
names('slot', 'Slot handle returned by the slot allocator and now being released.',
      'Дескриптор слота, полученный от распределителя слотов и теперь освобождаемый.')
names('pSlot', 'Receives the handle of the newly allocated slot.',
      'Принимает дескриптор вновь выделенного слота.')
names('initialValue', 'Initial semaphore count, representing the initially available permits.',
      'Начальное значение счётчика семафора, задающее число первоначально доступных разрешений.')
names('pUserData', 'Application-defined context forwarded to the callbacks registered by this operation.',
      'Контекст приложения, передаваемый обработчикам, регистрируемым этой операцией.')
names('onRead', 'Callback that supplies encoded input bytes to the decoder.',
      'Обработчик, предоставляющий декодеру входные закодированные байты.')
names('onWrite', 'Callback that writes encoded output bytes produced by the encoder.',
      'Обработчик записи закодированных выходных байтов, сформированных кодировщиком.')
names('onSeek', 'Callback that changes the byte position of the decoder/encoder backing stream.',
      'Обработчик изменения позиции в байтах в потоке, используемом декодером или кодировщиком.')
names('onGetNext', 'Callback that selects the next data source in a playback chain.',
      'Обработчик выбора следующего источника данных в цепочке воспроизведения.')
names('onLog', 'Application callback receiving diagnostic log messages.',
      'Обработчик приложения, принимающий диагностические сообщения журнала.')
names('pMessage', 'Text of the diagnostic message, or a printf-style format string for the formatted logging variants.',
      'Текст диагностического сообщения либо строка формата printf для форматирующих вариантов записи в журнал.')
names('level logLevel', 'Diagnostic severity/category selected by the miniaudio log-level constants.',
      'Уровень или категория диагностики, заданные константами уровней журнала miniaudio.')
names('args', 'Initialized C va_list containing the values consumed by the diagnostic format string.',
      'Инициализированный C va_list со значениями, используемыми строкой формата диагностического сообщения.')
names('varargs', 'Additional typed values consumed by the diagnostic format string; the adapter carries them in one ordinary array argument.',
      'Дополнительные типизированные значения для строки формата диагностического сообщения; адаптер передаёт их одним обычным аргументом-массивом.')
names('backend', 'Audio backend selected by ma_backend, such as WASAPI, ALSA or Core Audio.',
      'Аудиобэкенд из ma_backend, например WASAPI, ALSA или Core Audio.')
names('pBackend', 'Receives the audio-backend identifier matching the supplied name.',
      'Принимает идентификатор аудиобэкенда, соответствующего переданному имени.')
names('pBackendName', 'Name of the audio backend to resolve to a ma_backend identifier.',
      'Имя аудиобэкенда для преобразования в идентификатор ma_backend.')
names('deviceType', 'Device role: playback, capture, duplex or loopback, selected by ma_device_type.',
      'Назначение устройства из ma_device_type: воспроизведение, захват, дуплекс или петля обратного захвата.')
names('pMajor', 'Receives the major version number of miniaudio.', 'Принимает старший номер версии miniaudio.')
names('pMinor', 'Receives the minor version number of miniaudio.', 'Принимает младший номер версии miniaudio.')
names('pRevision', 'Receives the revision/patch number of miniaudio.', 'Принимает номер исправления версии miniaudio.')
names('code result', 'miniaudio result/error code to convert to its diagnostic description.',
      'Код результата или ошибки miniaudio, преобразуемый в диагностическое описание.')
names('frameCountIn', 'Number of input PCM frames available for conversion.',
      'Число входных PCM-кадров, доступных для преобразования.')
names('frameCountOut', 'Maximum number of PCM frames that fit in the conversion output buffer.',
      'Максимальное число PCM-кадров, помещающихся в выходном буфере преобразования.')
names('pFrameCount', 'On entry, requested number of mapped PCM frames; on return, the number available in the returned contiguous region.',
      'На входе — запрошенное число отображённых PCM-кадров; на выходе — число кадров в возвращённом непрерывном участке.')
names('ppFramesOut', 'Receives the address of the mapped contiguous PCM frames at the current source cursor.',
      'Принимает адрес отображённого непрерывного участка PCM-кадров у текущей позиции источника.')
names('ppPCMFramesOut', 'Receives the allocated PCM-frame buffer containing the decoded audio.',
      'Принимает адрес выделенного буфера PCM-кадров с декодированным звуком.')
names('pSizeInFrames', 'On entry, requested ring-buffer region size in PCM frames; on return, the size actually acquired.',
      'На входе — запрошенный размер участка кольцевого буфера в PCM-кадрах; на выходе — фактически полученный размер.')
names('pSizeInBytes', 'On entry, requested ring-buffer region size in bytes; on return, the size actually acquired.',
      'На входе — запрошенный размер участка кольцевого буфера в байтах; на выходе — фактически полученный размер.')
names('pBufferOut', 'Destination character buffer for the textual channel-map description.',
      'Целевой символьный буфер для текстового описания карты каналов.')
names('bufferCap', 'Capacity in bytes of the destination string buffer, including space for the terminating zero.',
      'Вместимость целевого строкового буфера в байтах, включая место для завершающего нуля.')
names('outputBusIndex', 'Zero-based index of the output bus on the specified node.',
      'Индекс выходной шины указанного узла, начиная с нуля.')
names('inputBusIndex', 'Zero-based index of the input bus on the specified node.',
      'Индекс входной шины указанного узла, начиная с нуля.')
names('otherNodeInputBusIndex', 'Zero-based input-bus index on the destination node to which the source output bus is connected.',
      'Индекс входной шины узла-получателя, к которой подключается выходная шина источника, начиная с нуля.')
names('nodeInputBusIndex', 'Input-bus index on the target node to which playback is attached.',
      'Индекс входной шины целевого узла, к которому подключается воспроизведение.')
names('state', 'Node playback state, selected by ma_node_state, such as started or stopped.',
      'Состояние воспроизведения узла из ma_node_state, например запущен или остановлен.')
names('localTime', 'Local node time measured in PCM frames.', 'Локальное время узла, измеренное в PCM-кадрах.')
names('absoluteGlobalTimeInFrames stopAbsoluteGlobalTimeInFrames',
      'Absolute time on the engine/node-graph timeline, measured in PCM frames, at which the scheduled change occurs.',
      'Абсолютное время на шкале движка или аудиографа в PCM-кадрах, в которое происходит запланированное изменение.')
names('absoluteGlobalTimeInMilliseconds stopAbsoluteGlobalTimeInMilliseconds',
      'Absolute time on the engine timeline, in milliseconds, at which the scheduled change occurs.',
      'Абсолютное время на шкале движка в миллисекундах, в которое происходит запланированное изменение.')
names('globalTimeBeg', 'Beginning of the global frame-time interval for which node state is queried.',
      'Начало интервала глобального времени в кадрах, для которого запрашивается состояние узла.')
names('globalTimeEnd', 'End of the global frame-time interval for which node state is queried.',
      'Конец интервала глобального времени в кадрах, для которого запрашивается состояние узла.')
names('secondCount', 'Relative amount of audio to skip, measured in seconds.',
      'Относительная величина пропуска аудиоданных, измеренная в секундах.')
names('pSecondsSeeked', 'Receives the amount of audio actually skipped, in seconds.',
      'Принимает фактическую длительность пропущенного звука, в секундах.')
names('seekPointInSeconds', 'Absolute target playback position from the start of the source, in seconds.',
      'Абсолютная целевая позиция воспроизведения от начала источника, в секундах.')
names('bufferSizeInMilliseconds', 'Requested audio-buffer duration, in milliseconds, to convert to a frame capacity.',
      'Запрошенная длительность аудиобуфера в миллисекундах для преобразования во вместимость в кадрах.')
names('lengthInFrames', 'Length of the fade transition, measured in PCM frames.',
      'Длина изменения громкости, измеренная в PCM-кадрах.')
names('startOffsetInFrames', 'Signed frame offset positioning the beginning of the fade relative to the fader timeline.',
      'Знаковое смещение в кадрах, задающее начало изменения громкости относительно шкалы времени фейдера.')
names('rangeBegInFrames', 'Beginning of the playable source range, in PCM frames.',
      'Начало воспроизводимого диапазона источника, в PCM-кадрах.')
names('rangeEndInFrames', 'End of the playable source range, in PCM frames; the all-ones sentinel means no explicit end limit.',
      'Конец воспроизводимого диапазона источника в PCM-кадрах; значение со всеми единичными битами означает отсутствие явной конечной границы.')
names('loopBegInFrames', 'Beginning of the loop, measured in PCM frames within the playable source range.',
      'Начало повтора, измеренное в PCM-кадрах внутри воспроизводимого диапазона источника.')
names('loopEndInFrames', 'End of the loop within the playable source range, in PCM frames; the all-ones sentinel uses the available end.',
      'Конец повтора внутри воспроизводимого диапазона источника в PCM-кадрах; значение со всеми единичными битами использует доступный конец.')
names('pLoopBegInFrames', 'Receives the beginning of the loop range in PCM frames.',
      'Принимает начало диапазона повтора в PCM-кадрах.')
names('pLoopEndInFrames', 'Receives the end of the loop range in PCM frames, including the unspecified-end sentinel when applicable.',
      'Принимает конец диапазона повтора в PCM-кадрах, включая специальное значение незаданного конца, если оно используется.')
names('pRangeBegInFrames', 'Receives the beginning of the playable range in PCM frames.',
      'Принимает начало воспроизводимого диапазона в PCM-кадрах.')
names('pRangeEndInFrames', 'Receives the end of the playable range in PCM frames, including the unspecified-end sentinel when applicable.',
      'Принимает конец воспроизводимого диапазона в PCM-кадрах, включая специальное значение незаданного конца, если оно используется.')
names('captureFormat', 'PCM sample format of the capture side of the duplex buffer.',
      'PCM-формат отсчётов стороны захвата дуплексного буфера.')
names('captureChannels', 'Number of capture-side channels in each duplex-buffer PCM frame.',
      'Число каналов захвата в одном PCM-кадре дуплексного буфера.')
names('captureInternalSampleRate', 'Capture device internal PCM sample rate, in hertz.',
      'Внутренняя частота дискретизации устройства захвата, в герцах.')
names('captureInternalPeriodSizeInFrames', 'Capture device internal period size, measured in PCM frames.',
      'Размер внутреннего периода устройства захвата, измеренный в PCM-кадрах.')
names('pInA', 'First input frame: one floating-point sample per channel, weighted by 1 - factor.',
      'Первый входной кадр: один вещественный отсчёт на канал, с весом 1 - factor.')
names('pInB', 'Second input frame: one floating-point sample per channel, weighted by factor.',
      'Второй входной кадр: один вещественный отсчёт на канал, с весом factor.')
names('preferredFormat', 'Preferred decoded PCM sample format requested from the decoding backend.',
      'Предпочтительный формат декодированных PCM-отсчётов, запрашиваемый у бэкенда декодирования.')
names('seekPointCount', 'Number of seek-table points requested when the decoding backend builds a seek index.',
      'Запрошенное число точек таблицы перемещения при построении индекса бэкендом декодирования.')
names('encodingFormat', 'Encoded output file/container format selected by ma_encoding_format.',
      'Выходной формат кодирования файла или контейнера из ma_encoding_format.')


# Informational contents of concrete objects that the earlier prepared-content
# batch did not cover. Qualifiers/pointer depth remain in the C contract.
objects('ma_data_source_node',
        'Audio-graph source node with no input buses and one output bus, holding its base-node state and the attached PCM data source.',
        'Узел-источник аудиографа без входных шин и с одной выходной шиной; содержит состояние базового узла и связанный источник PCM-данных.')
objects('ma_data_source_node_config',
        'Source-node configuration: base node settings and the data source supplying its PCM frames.',
        'Конфигурация узла-источника: настройки базового узла и источник его PCM-кадров.')
objects('ma_node',
        'Audio-graph node carrying input/output buses and connections, playback state and local frame time.',
        'Узел аудиографа с входными и выходными шинами и их соединениями, состоянием воспроизведения и локальным временем в кадрах.')
objects('ma_node_graph_config',
        'Audio-graph settings: channel count, preferred processing block size in frames and premixing stack capacity in bytes.',
        'Настройки аудиографа: число каналов, предпочтительный размер блока обработки в кадрах и вместимость стека предварительного смешивания в байтах.')
objects('ma_splitter_node',
        'Audio-graph splitter that copies the stream of its input bus to its output buses.',
        'Узел-разветвитель аудиографа, копирующий поток входной шины в выходные шины.')
objects('ma_splitter_node_config',
        'Splitter settings: base-node configuration, channel count and number of output buses.',
        'Настройки разветвителя: конфигурация базового узла, число каналов и число выходных шин.')
objects('ma_audio_buffer_ref',
        'Reference-backed PCM data source holding sample format, channels/rate, current frame cursor, frame length and the referenced audio storage.',
        'PCM-источник на основе ссылки на память: формат отсчётов, число каналов и частота, текущая позиция в кадрах, длина и адрес аудиоданных.')
objects('ma_audio_buffer',
        'PCM audio buffer containing its data-source view, allocation callbacks and a flag indicating whether it owns the sample storage.',
        'PCM-аудиобуфер с представлением источника данных, обработчиками выделения памяти и признаком владения памятью отсчётов.')
objects('ma_audio_buffer_config',
        'PCM-buffer configuration: sample format, channels/rate, frame length, initial data and allocation callbacks.',
        'Конфигурация PCM-буфера: формат отсчётов, число каналов и частота, длина в кадрах, начальные данные и обработчики выделения памяти.')
objects('ma_paged_audio_buffer_data',
        'Paged PCM storage holding its sample format, channel count and linked-list head/tail for audio pages.',
        'Страничное PCM-хранилище с форматом отсчётов, числом каналов и началом и концом связного списка аудиостраниц.')
objects('ma_paged_audio_buffer',
        'Paged audio data-source cursor: shared page storage, current page and relative/absolute positions in frames.',
        'Позиция чтения страничного аудиоисточника: общее хранилище страниц, текущая страница и относительная и абсолютная позиции в кадрах.')
objects('ma_paged_audio_buffer_config',
        'Configuration selecting the paged PCM storage from which the data source will read.',
        'Конфигурация, выбирающая страничное PCM-хранилище, из которого будет читать источник данных.')
objects('ma_paged_audio_buffer_page',
        'One linked audio page containing its PCM-frame payload, frame count and link to the next page.',
        'Одна связанная аудиостраница: PCM-кадры, их число и ссылка на следующую страницу.')
objects('ma_duplex_rb',
        'PCM ring-buffer state used to bridge capture and playback in a duplex stream.',
        'Состояние кольцевого PCM-буфера, связывающего захват и воспроизведение дуплексного потока.')
objects('ma_encoder',
        'Audio encoder state: output encoding/PCM configuration, write/seek callbacks, user context and encoder/VFS stream state.',
        'Состояние аудиокодировщика: настройки выходного кодирования и PCM, обработчики записи и перемещения, контекст приложения и состояние кодировщика или VFS-потока.')
objects('ma_pulsewave',
        'Pulse-wave generator holding oscillator state and its sample format, channels/rate, duty cycle, amplitude and frequency settings.',
        'Генератор импульсной волны с состоянием генерации и настройками формата, числа каналов, частоты дискретизации, доли высокого уровня, амплитуды и частоты сигнала.')
objects('ma_pulsewave_config',
        'Pulse-wave settings: sample format, channels/rate, duty cycle, amplitude and frequency.',
        'Настройки импульсной волны: формат, число каналов, частота дискретизации, доля высокого уровня, амплитуда и частота сигнала.')
objects('ma_engine_node',
        'Engine audio node combining graph state with fading, resampling, spatialization, panning, gain/pitch state and listener selection.',
        'Аудиоузел движка, объединяющий состояние графа с изменением громкости, передискретизацией, пространственной обработкой, панорамой, усилением, высотой и выбором слушателя.')
objects('ma_engine_node_config',
        'Engine-node settings: engine/type, input/output channels and sample rate, gain smoothing, mono expansion, pitch/spatialization options, listener and resampling.',
        'Настройки узла движка: движок и вид узла, входные и выходные каналы, частота дискретизации, сглаживание усиления, расширение моно, высота, пространственная обработка, слушатель и передискретизация.')
objects('ma_resource_manager_data_source_config',
        'Resource-source configuration: file path, initialization/completion notifications, initial frame position, playable and looping ranges, loading flags and loop mode.',
        'Конфигурация источника ресурсов: путь к файлу, уведомления об инициализации и завершении, начальная позиция в кадрах, диапазоны воспроизведения и повтора, флаги загрузки и режим повтора.')
objects('ma_resource_manager_pipeline_notifications',
        'Notification/fence settings for the resource pipeline initialization and completion stages.',
        'Настройки уведомлений и счётчиков ожидания для стадий инициализации и завершения обработки ресурса.')
objects('ma_sound_group_config',
        'Sound-group configuration, sharing the sound configuration layout: graph attachment, flags, channel/spatialization choices and resource/playback settings.',
        'Конфигурация группы звуков с тем же составом полей, что у звука: подключение к графу, флаги, параметры каналов и пространственной обработки, настройки ресурсов и воспроизведения.')
objects('ma_vfs',
        'Virtual-filesystem interface supplying open, close, read, write, seek, tell and file-information callbacks.',
        'Интерфейс виртуальной файловой системы с обработчиками открытия, закрытия, чтения, записи, перемещения, получения позиции и сведений о файле.')
objects('ma_default_vfs',
        'Default virtual-filesystem instance containing its file-operation callback table and allocation callbacks.',
        'Экземпляр стандартной виртуальной файловой системы с таблицей файловых операций и обработчиками выделения памяти.')
objects('ma_file_info', 'Receives file metadata, including its size in bytes.',
        'Принимает сведения о файле, включая размер в байтах.')
objects('ma_log', 'Log dispatcher containing registered callbacks, callback count, allocation callbacks and synchronization state.',
        'Диспетчер журнала с зарегистрированными обработчиками, их числом, обработчиками выделения памяти и состоянием синхронизации.')
objects('ma_job', 'Queued work item containing its job code/link and the payload required by that job, such as resource loading or a device callback.',
        'Задание очереди с кодом и связью задания и данными для его выполнения, например загрузки ресурса или обработчика устройства.')
objects('ma_job_queue', 'Work queue containing flags/capacity, head/tail positions, job slots, allocation state and synchronization.',
        'Очередь заданий с флагами и вместимостью, позициями начала и конца, слотами заданий, состоянием памяти и синхронизацией.')
objects('ma_job_queue_config', 'Work-queue configuration: queue flags and maximum job capacity.',
        'Конфигурация очереди заданий: флаги очереди и максимальное число заданий.')
objects('ma_device_job_thread', 'Device worker state containing the worker thread, its job queue and whether a thread was created.',
        'Состояние рабочего потока устройства: поток, его очередь заданий и признак создания потока.')
objects('ma_device_job_thread_config', 'Device-worker configuration: whether to create a thread, job-queue capacity and queue flags.',
        'Конфигурация рабочего потока устройства: необходимость создания потока, вместимость и флаги очереди заданий.')
objects('ma_slot_allocator', 'Slot allocator state containing occupancy groups, slot storage, current count, capacity and backing heap.',
        'Состояние распределителя слотов: группы занятости, память слотов, текущее число, вместимость и рабочая память.')
objects('ma_slot_allocator_config', 'Slot-allocator configuration specifying the maximum number of slots.',
        'Конфигурация распределителя слотов, задающая максимальное число слотов.')
objects('ma_fence', 'Completion fence containing an outstanding-work counter and a wait/signal event.',
        'Счётчик ожидания завершения работ с числом незавершённых работ и событием ожидания и уведомления.')
objects('ma_async_notification', 'Asynchronous completion notification interface whose signal callback is invoked when completion is reported.',
        'Интерфейс асинхронного уведомления, обработчик сигнала которого вызывается при сообщении о завершении.')
objects('ma_async_notification_event', 'Asynchronous notification backed by an event that can signal and wake a waiting thread.',
        'Асинхронное уведомление на основе события для подачи сигнала и пробуждения ожидающего потока.')
objects('ma_async_notification_poll', 'Asynchronous notification holding a signalled flag that callers can poll.',
        'Асинхронное уведомление с признаком получения сигнала, который может опрашивать вызывающая сторона.')
objects('ma_event', 'Synchronization event used to signal or wait for completion/wakeup.',
        'Событие синхронизации для подачи сигнала или ожидания завершения либо пробуждения.')
objects('ma_mutex', 'Mutual-exclusion lock protecting access to shared state.',
        'Блокировка взаимного исключения для защиты общего состояния.')
objects('ma_semaphore', 'Counting semaphore used to release or wait for available permits.',
        'Счётный семафор для выдачи или ожидания доступных разрешений.')
objects('ma_spinlock', 'Atomic spin-lock state protecting a short shared critical section.',
        'Атомарное состояние спин-блокировки для защиты короткого общего критического участка.')
objects('ma_device_id', 'Backend-specific audio-device identifier, interpreted according to the selected backend.',
        'Идентификатор аудиоустройства конкретного бэкенда, трактуемый в соответствии с выбранным бэкендом.')
objects('ma_device_descriptor', 'Device stream descriptor carrying device ID, sharing mode, PCM format/channels/rate, channel map and period/buffer settings.',
        'Описание потока устройства: идентификатор, режим совместного использования, PCM-формат, каналы и частота, карта каналов и настройки периодов и буферов.')

FILTERS = {
    'lpf': ('low-pass', 'низких частот'),
    'hpf': ('high-pass', 'высоких частот'),
    'bpf': ('band-pass', 'полосовой'),
    'notch': ('notch', 'режекторный'),
    'peak': ('peaking equalizer', 'пиковый эквалайзер'),
    'loshelf': ('low-shelf equalizer', 'низкочастотный полочный эквалайзер'),
    'hishelf': ('high-shelf equalizer', 'высокочастотный полочный эквалайзер'),
    'biquad': ('biquad', 'биквадратный'),
    'delay': ('delay/echo', 'задержки или эха'),
}


def object_role(typ):
    base = re.sub(r'\b(?:const|volatile)\b|\*', '', typ).strip()
    if base in OBJECTS:
        return (*OBJECTS[base], base)
    match = re.fullmatch(r'ma_(lpf|hpf|bpf|notch|peak|loshelf|hishelf|biquad|delay)([12]?)(_node)?(_config)?', base)
    if not match:
        return None
    family, order, node, config = match.groups()
    en_name, ru_name = FILTERS[family]
    if config:
        if node:
            en = f'Audio-graph node settings combining base-node/bus configuration with the {en_name} filter settings.'
            ru = f'Настройки узла аудиографа: конфигурация базового узла и шин вместе с настройками фильтра «{ru_name}».'
        else:
            if family in ('lpf', 'hpf') and order == '1':
                # The shared config has q, but the first-order coefficient
                # calculation does not use it (unlike the second-order form).
                extra_en, extra_ru = 'cutoff frequency', 'частота среза'
            elif family in ('lpf', 'hpf', 'bpf'):
                extra_en, extra_ru = (('center frequency and ' if family == 'bpf' else 'cutoff frequency and ') + ('Q' if order else 'filter order'),
                                     ('центральная частота и ' if family == 'bpf' else 'частота среза и ') + ('добротность Q' if order else 'порядок фильтра'))
            elif family == 'notch':
                extra_en, extra_ru = 'notch frequency and Q', 'частота подавления и добротность Q'
            elif family == 'peak':
                extra_en, extra_ru = 'center frequency, gain in decibels and Q', 'центральная частота, усиление в децибелах и добротность Q'
            elif family in ('loshelf', 'hishelf'):
                extra_en, extra_ru = 'shelf frequency, gain in decibels and shelf slope', 'частота полки, усиление в децибелах и крутизна перехода'
            else:
                return None
            en = f'{en_name.capitalize()} filter settings: PCM format, channels, sample rate, {extra_en}.'
            ru = f'Настройки фильтра «{ru_name}»: PCM-формат, число каналов, частота дискретизации, {extra_ru}.'
    elif node:
        en = f'Audio-graph node combining bus/connection state with the {en_name} filter state.'
        ru = f'Узел аудиографа, объединяющий состояние шин и соединений с состоянием фильтра «{ru_name}».'
    else:
        en = f'{en_name.capitalize()} filter state holding its configured coefficients and per-channel processing history; cascaded forms also hold their filter sections.'
        ru = f'Состояние фильтра «{ru_name}» с настроенными коэффициентами и историей обработки каждого канала; каскадные формы также содержат секции фильтра.'
    return en, ru, base


def meaning(en, ru, rule, object_type=None):
    return {'description': en, 'description_ru': ru, 'inference_rule': rule,
            **({'object_type': object_type} if object_type else {})}


def infer_role(symbol, argument, arguments):
    """Reviewed role selection; collect() proves the complete native contract."""
    name, typ = argument['c_name'], argument['c_type']
    by = {a['c_name']: a for a in arguments}
    if not symbol.startswith('ma_'):
        return None
    if name == 'pDataSourceNode' and symbol == 'ma_data_source_node_uninit':
        return meaning('Audio-graph source node reading PCM frames from its attached data source. Its base-node state is torn down; the attached data source is not uninitialized by this function.',
                       'Узел аудиографа, читающий PCM-кадры из связанного источника данных. Завершается работа базового узла; связанный источник данных эта функция не завершает.',
                       'data_source_node_teardown', 'ma_data_source_node')
    if name == 'code' and symbol == 'ma_job_init':
        return meaning('Job operation code that identifies the kind of work carried by the new job.',
                       'Код операции задания, определяющий вид работы в создаваемом задании.', 'job_operation_code')
    if name == 'pFrameCountOut' and symbol in ('ma_decode_file', 'ma_decode_from_vfs', 'ma_decode_memory'):
        return meaning('Receives the total number of PCM frames in the returned decoded-audio buffer.',
                       'Принимает полное число PCM-кадров в возвращённом буфере декодированного звука.', 'decoded_buffer_length')
    if name == 'pFormat' and symbol.startswith('ma_log_post'):
        return meaning('printf-style diagnostic format string describing how the following values are formatted.',
                       'Строка формата диагностического сообщения в стиле printf, определяющая формат следующих значений.', 'log_format')
    if name == 'q' and symbol in ('ma_loshelf_node_config_init', 'ma_hishelf_node_config_init'):
        return meaning('Shelving-filter slope passed to the underlying shelfSlope parameter; this node wrapper names it q.',
                       'Крутизна полочного фильтра, передаваемая нижележащему параметру shelfSlope; обёртка узла называет её q.', 'shelf_wrapper_slope')
    if name == 'frequency':
        if 'wave' in symbol:
            en, ru = 'Frequency of the generated periodic waveform, in hertz.', 'Частота генерируемого периодического сигнала, в герцах.'
        elif 'shelf' in symbol:
            en, ru = 'Characteristic transition frequency of the shelving equalizer, in hertz.', 'Характерная частота перехода полочного эквалайзера, в герцах.'
        else:
            en, ru = 'Center frequency of the notch or peaking equalizer, in hertz.', 'Центральная частота режекторного фильтра или пикового эквалайзера, в герцах.'
        return meaning(en, ru, 'oscillator_or_filter_frequency')
    if name == 'cutoffFrequency' and '_bpf' in symbol:
        return meaning('Center frequency of the band-pass filter, in hertz.',
                       'Центральная частота полосового фильтра, в герцах.', 'bandpass_frequency')
    if name == 'type':
        choices = {
            'ma_engine_node_type': ('Kind of engine node: a sound source or a sound-group mixing node.', 'Вид узла движка: источник звука либо узел смешивания группы звуков.'),
            'ma_waveform_type': ('Generated waveform shape, such as sine, square, triangle or sawtooth.', 'Форма генерируемой волны, например синус, меандр, треугольная или пилообразная.'),
            'ma_noise_type': ('Noise spectrum type, such as white, pink or Brownian noise.', 'Вид спектра шума, например белый, розовый или броуновский шум.'),
        }
        if typ in choices:
            return meaning(*choices[typ], 'generator_or_node_kind')
    if name == 'flags':
        if symbol == 'ma_engine_node_config_init':
            return meaning('MA_SOUND_FLAG_NO_PITCH and MA_SOUND_FLAG_NO_SPATIALIZATION bits used to configure pitch and spatialization bypass.',
                           'Биты MA_SOUND_FLAG_NO_PITCH и MA_SOUND_FLAG_NO_SPATIALIZATION для настройки отключения изменения высоты и пространственной обработки.', 'engine_node_flags')
        if symbol == 'ma_job_queue_config_init':
            return meaning('Job-queue flags, including MA_JOB_QUEUE_FLAG_NON_BLOCKING to avoid waiting when no job is available.',
                           'Флаги очереди заданий, включая MA_JOB_QUEUE_FLAG_NON_BLOCKING для отказа от ожидания при отсутствии задания.', 'job_queue_flags')
        if symbol.startswith('ma_resource_manager_'):
            return meaning('MA_RESOURCE_MANAGER_DATA_SOURCE_FLAG_* options controlling resource loading, decoding, streaming and asynchronous initialization.',
                           'Параметры MA_RESOURCE_MANAGER_DATA_SOURCE_FLAG_*, управляющие загрузкой ресурса, декодированием, потоковым чтением и асинхронной инициализацией.', 'resource_loading_flags')
        if symbol.startswith('ma_sound'):
            return meaning('MA_SOUND_FLAG_* options selecting sound/group loading, graph attachment, pitch and spatialization behavior.',
                           'Параметры MA_SOUND_FLAG_*, задающие загрузку звука или группы, подключение к графу, изменение высоты и пространственную обработку.', 'sound_flags')
    if name == 'p':
        if symbol in ('ma_free', 'ma_aligned_free', 'ma_realloc'):
            return meaning('Existing allocation to release or resize, using the matching allocation-callback family; NULL is handled by that memory operation.',
                           'Существующий выделенный блок для освобождения или изменения размера через соответствующее семейство обработчиков памяти; NULL обрабатывается правилами этой операции.', 'allocation_address')
        if 'offset_pcm_frames' in symbol:
            return meaning('Base PCM data address from which the frame offset is calculated.',
                           'Базовый адрес PCM-данных, от которого вычисляется смещение в кадрах.', 'pcm_base_address')
        if symbol == 'ma_silence_pcm_frames':
            return meaning('PCM-frame destination to fill with the silence representation of the selected sample format.',
                           'Целевой буфер PCM-кадров для заполнения представлением тишины выбранного формата отсчётов.', 'silence_destination')
    if name == 'ppBufferOut':
        action_en, action_ru = ('reading', 'чтения') if '_read' in symbol else ('writing', 'записи')
        return meaning(f'Receives the start address of the ring-buffer region acquired for {action_en}.',
                       f'Принимает начальный адрес участка кольцевого буфера, полученного для {action_ru}.', 'ring_region_address')
    if name == 'globalTime':
        unit_en, unit_ru = ('milliseconds', 'миллисекундах') if '_in_milliseconds' in symbol else ('PCM frames', 'PCM-кадрах')
        return meaning(f'Position on the global engine/node-graph timeline, measured in {unit_en}.',
                       f'Позиция на глобальной шкале времени движка или аудиографа, измеренная в {unit_ru}.', 'global_audio_time')
    if name in ('enabled', 'isEnabled'):
        en, ru = ('Whether spatial processing is enabled for this sound/group.', 'Включена ли пространственная обработка этого звука или группы.') if 'spatialization' in symbol else ('Whether this listener is enabled for spatial calculations.', 'Включён ли этот слушатель в пространственные расчёты.')
        return meaning(en, ru, 'feature_enable_flag')
    if name in ('pInterleavedPCMFrames', 'ppDeinterleavedPCMFrames'):
        output = (name == 'pInterleavedPCMFrames') == (symbol == 'ma_interleave_pcm_frames')
        layout_en, layout_ru = ('one buffer with samples interleaved by channel', 'один буфер с чередующимися каналами') if name == 'pInterleavedPCMFrames' else ('array of one separate PCM buffer per channel', 'массив отдельных PCM-буферов, по одному на канал')
        return meaning(('Destination: ' if output else 'Source: ') + layout_en + '.',
                       ('Результат: ' if output else 'Источник: ') + layout_ru + '.', 'interleaving_layout')
    if re.fullmatch(r'[ab][012]', name):
        kind_en, kind_ru = ('numerator/feed-forward', 'числителя или прямой связи') if name[0] == 'b' else ('denominator/feedback', 'знаменателя или обратной связи')
        return meaning(f'Coefficient {name} of the biquad transfer-function {kind_en} polynomial; coefficients are normalized by a0.',
                       f'Коэффициент {name} полинома {kind_ru} передаточной функции биквадратного фильтра; коэффициенты нормируются на a0.', 'biquad_coefficient')
    if name == 'callback':
        if symbol.startswith('ma_log_'):
            return meaning('Log callback descriptor containing the message-handler function and its user context.',
                           'Описание обработчика журнала: функция приёма сообщений и её пользовательский контекст.', 'log_callback_descriptor')
        if symbol == 'ma_sound_set_end_callback':
            return meaning('Application callback notified when the sound reaches the end of its source.',
                           'Обработчик приложения, уведомляемый при достижении звуком конца источника.', 'sound_end_callback')
    if name in ('isLooping', 'loop'):
        return meaning('Whether playback/reading should wrap to the loop beginning when the end is reached.',
                       'Нужно ли при достижении конца возвращаться к началу диапазона повтора при воспроизведении или чтении.', 'loop_mode')
    if name == 'frameCount':
        if '_unmap' in symbol:
            en, ru = 'Number of mapped PCM frames consumed before advancing the source cursor.', 'Число использованных отображённых PCM-кадров, на которое продвигается позиция источника.'
        elif '_read_' in symbol:
            en, ru = 'Maximum number of PCM frames requested from the source; each frame contains one sample per channel.', 'Максимальное запрошенное число PCM-кадров источника; один кадр содержит по одному отсчёту каждого канала.'
        elif '_write_' in symbol:
            en, ru = 'Number of input PCM frames supplied for writing.', 'Число входных PCM-кадров, переданных для записи.'
        else:
            en, ru = 'Number of PCM frames to process or advance; each frame contains one sample per channel.', 'Число PCM-кадров для обработки или продвижения; один кадр содержит по одному отсчёту каждого канала.'
        return meaning(en, ru, 'pcm_frame_count')
    if name == 'factor':
        if symbol == 'ma_blend_f32':
            return meaning('Interpolation weight for blending the two input sample arrays: (1 - factor) * A + factor * B.',
                           'Вес интерполяции двух входных массивов отсчётов: (1 - factor) * A + factor * B.', 'blend_weight')
        if symbol == 'ma_volume_linear_to_db':
            return meaning('Linear amplitude multiplier to convert to a level in decibels.',
                           'Линейный множитель амплитуды, переводимый в уровень в децибелах.', 'linear_gain_conversion')
        return meaning(*NAMED['volume'], 'linear_gain')
    if name == 'value':
        option = symbol.rsplit('_', 1)[-1]
        choices = {
            'wet': ('Gain of the delayed (wet) signal in the output mix.', 'Усиление задержанного сигнала при формировании выходной смеси.'),
            'dry': ('Gain of the original (dry) signal in the output mix.', 'Усиление исходного сигнала без задержки при формировании выходной смеси.'),
            'decay': NAMED['decay'],
        }
        if option in choices:
            return meaning(*choices[option], 'delay_mix_setting')
    if name in ('x', 'y', 'z', 'absolutePosX', 'absolutePosY', 'absolutePosZ'):
        axis = name[-1].upper()
        subject = ('velocity', 'скорости') if 'velocity' in symbol else ('direction', 'направления') if 'direction' in symbol else ('up vector', 'вектора «вверх»') if 'world_up' in symbol else ('position', 'положения') if 'position' in symbol else ('vector', 'вектора')
        return meaning(f'{axis} component of the {subject[0]} in the spatial coordinate system.',
                       f'Компонента {axis} {subject[1]} в пространственной системе координат.', 'spatial_vector_component')
    if name in ('pCursor', 'pLength'):
        unit_en, unit_ru = ('seconds', 'секундах') if '_in_seconds' in symbol else ('bytes', 'байтах') if symbol == 'ma_vfs_tell' else ('PCM frames', 'PCM-кадрах')
        what_en, what_ru = ('current position', 'текущую позицию') if name == 'pCursor' else ('total length', 'полную длину')
        return meaning(f'Receives the {what_en}, measured in {unit_en}.', f'Принимает {what_ru}, измеренную в {unit_ru}.', 'position_or_length_unit')
    if name in ('pFrameCountIn', 'pFrameCountOut'):
        if name.endswith('In'):
            return meaning('On entry, available input PCM frames; on return, the number of input frames consumed.',
                           'На входе — доступное число входных PCM-кадров; на выходе — число использованных входных кадров.', 'converter_inout_count')
        return meaning('On entry, output PCM-frame capacity; on return, the number of output frames produced.',
                       'На входе — вместимость выходного буфера в PCM-кадрах; на выходе — число сформированных кадров.', 'converter_inout_count')
    if name in ('pOut', 'pIn'):
        output = name == 'pOut'
        if 'channel_map' in symbol:
            en, ru = ('Destination array of channel positions.', 'Целевой массив позиций каналов.') if output else ('Source array of channel positions.', 'Исходный массив позиций каналов.')
        else:
            match = re.fullmatch(r'ma_pcm_(u8|s16|s24|s32|f32)_to_(u8|s16|s24|s32|f32)', symbol)
            fmt = match[2 if output else 1] if match else ('formatOut' if output and 'formatOut' in by else 'formatIn' if not output and 'formatIn' in by else 'the selected format')
            if output:
                en, ru = f'Destination PCM sample buffer in {fmt} representation.', f'Целевой буфер PCM-отсчётов в представлении {fmt if match or fmt != "the selected format" else "выбранного формата"}.'
            else:
                en, ru = f'Source PCM sample buffer in {fmt} representation.', f'Исходный буфер PCM-отсчётов в представлении {fmt if match or fmt != "the selected format" else "выбранного формата"}.'
        return meaning(en, ru, 'conversion_buffer')
    if name in ('pDst', 'pSrc', 'dst', 'src'):
        output = name in ('pDst', 'dst')
        if symbol.startswith('ma_vfs_'):
            en, ru = ('Buffer receiving bytes read from the file.', 'Буфер для байтов, прочитанных из файла.') if output else ('Buffer containing bytes to write to the file.', 'Буфер с байтами для записи в файл.')
        elif symbol == 'ma_mix_pcm_frames_f32' and output:
            en, ru = 'PCM destination whose existing samples are combined with the scaled source samples.', 'Целевой PCM-буфер, к существующим отсчётам которого добавляются масштабированные исходные отсчёты.'
        elif 'clip' in symbol and not output:
            en, ru = 'Source samples to scale/clip; the exact C type gives the accumulator representation, which can be wider than the destination PCM type.', 'Исходные отсчёты для масштабирования или ограничения; точный C-тип задаёт представление накопителя, которое может быть шире целевого PCM-типа.'
        else:
            en, ru = ('Destination PCM sample/frame buffer.', 'Целевой буфер PCM-отсчётов или кадров.') if output else ('Source PCM sample/frame buffer.', 'Исходный буфер PCM-отсчётов или кадров.')
        return meaning(en, ru, 'copy_or_mix_buffer')
    if name == 'pData' and 'void' in typ:
        encoded = 'encoded' in symbol or 'decode' in symbol
        return meaning('Encoded audio bytes supplied from memory.' if encoded else 'PCM sample storage backing the audio buffer or registered decoded resource.',
                       'Закодированные аудиобайты, переданные из памяти.' if encoded else 'Память PCM-отсчётов, используемая аудиобуфером или зарегистрированным декодированным ресурсом.', 'audio_payload')
    if name in ('pFilePath', 'pName'):
        wide = 'wchar_t' in typ
        kind_en, kind_ru = ('Resource name/path used as the resource-manager lookup key', 'Имя или путь ресурса, используемые как ключ поиска менеджера ресурсов') if name == 'pName' else ('Path of the file to open', 'Путь к открываемому файлу')
        return meaning(kind_en + (' in wchar_t characters.' if wide else ' as a UTF-8 string.'),
                       kind_ru + (' в символах wchar_t.' if wide else ' в виде строки UTF-8.'), 'file_or_resource_name')
    if name == 'pChannelMap':
        output = 'const' not in typ and ('_get_' in symbol or 'channel_map_init' in symbol)
        en, ru = ('Receives the logical speaker position for each audio channel.', 'Принимает логическую позицию громкоговорителя для каждого аудиоканала.') if output else ('Logical speaker positions in channel order, one ma_channel entry per channel.', 'Логические позиции громкоговорителей в порядке каналов, по одному элементу ma_channel на канал.')
        return meaning(en, ru, 'channel_positions')
    if name in ('sizeInBytes', 'sizeInFrames'):
        unit_en, unit_ru = ('bytes', 'байтах') if name.endswith('Bytes') else ('PCM frames', 'PCM-кадрах')
        if '_commit_' in symbol:
            en, ru = f'Amount of the acquired ring-buffer region to commit, in {unit_en}.', f'Размер использованного участка кольцевого буфера для подтверждения, в {unit_ru}.'
        else:
            en, ru = f'Length of the supplied data or requested transfer, measured in {unit_en}.', f'Длина переданных данных или запрошенной передачи, измеренная в {unit_ru}.'
        return meaning(en, ru, 'buffer_or_transfer_length')
    obj = object_role(typ)
    if obj:
        en, ru, base = obj
        if name.startswith('pp'):
            en = 'Receives the address of the resulting object. ' + en
            ru = 'Принимает адрес полученного объекта. ' + ru
        if re.match(re.escape(base) + r'_init(?:_|$)', symbol):
            en = 'Storage to initialize. ' + en
            ru = 'Память для инициализируемого объекта. ' + ru
        return meaning(en, ru, 'prepared_object_contents', base)
    if name in NAMED:
        return meaning(*NAMED[name], 'named_api_quantity')
    return None


def tokens(value):
    return re.findall(r'[A-Za-z_]\w*|\d+|[^\s]', value)


def matched_declaration(declaration, row, source):
    shapes = _same_signature(declaration['parts'], row['arguments'])
    if shapes is None:
        return False
    names_match = all(shape[0] == arg['c_name'] or arg['c_type'] == '...'
                      for shape, arg in zip(shapes, row['arguments']))
    start = source[3][declaration['line'] - 1]
    end = declaration['body'] if declaration['body'] is not None else source[2].find(';', declaration['end'])
    signature = source[1][start:end].strip()
    return names_match and tokens(signature) == tokens(row['signature'])


def type_line(source, name):
    # The line locates a retained typedef/record, including typedef aliases.
    text = source[2]
    name = {'ma_vfs': 'ma_vfs_callbacks', 'ma_node': 'ma_node_base',
            'ma_async_notification': 'ma_async_notification_callbacks',
            'ma_sound_group_config': 'ma_sound_config'}.get(name, name)
    match = re.search(r'(?m)^(?:typedef\s+)?(?:struct|union)\s+' + re.escape(name) + r'\s*\{', text)
    if match:
        return bisect_right(source[3], match.start())
    match = re.search(r'}\s*[^;{}]*\b' + re.escape(name) + r'\b[^;{}]*;', text)
    if match:
        pos, depth = match.start() - 1, 1
        while pos >= 0 and depth:
            depth += (text[pos] == '}') - (text[pos] == '{')
            pos -= 1
        start = text.rfind('typedef', 0, pos + 1)
        if start >= 0:
            return bisect_right(source[3], start)
    match = re.search(r'(?m)^typedef[^;{}\n]*\b' + re.escape(name) + r'\b[^;{}\n]*;', text)
    return bisect_right(source[3], match.start()) if match else None


def collect_miniaudio_roles(project_root, records, source_revision):
    root = Path(project_root).resolve()
    path = root / HEADER
    if hashlib.sha256(path.read_bytes()).hexdigest() != REVIEWED_SHA256:
        raise ValueError('Reviewed miniaudio header changed; re-review inference rules: ' + str(path))
    pinned = _pinned_files(root, source_revision)
    proof = _verified_source(root, path, pinned, source_revision, 'inferred_miniaudio_api_role')
    proof['revision'] = source_revision
    rows = records.values() if isinstance(records, dict) else records
    selected = {row['id']: row for row in rows if row['component'] == COMPONENT
                and any(not a.get('description') for a in row['arguments'])}
    targets = {row['symbol'] for row in selected.values()}
    source = _source_text(path)
    # A diagnostic attribute follows some public prototypes. Mask only that
    # annotation for declaration discovery, preserving byte offsets; compare
    # the complete original annotated signature in matched_declaration().
    masked = re.sub(r'\bMA_ATTRIBUTE_FORMAT\s*\(\s*\d+\s*,\s*\d+\s*\)',
                    lambda match: ' ' * len(match.group()), source[2])
    source = (*source[:2], masked, *source[3:])
    declarations = defaultdict(list)
    for declaration in _declarations(source, targets):
        declarations[declaration['symbol']].append(declaration)
    result, rejected = {}, []
    for row in selected.values():
        candidates = declarations[row['symbol']]
        exact = [d for d in candidates if matched_declaration(d, row, source)]
        if not exact:
            rejected.append({'id': row['id'], 'symbol': row['symbol'], 'reason': 'declaration/signature mismatch'})
            continue
        declaration = exact[0]
        implementations = [d for d in candidates if d['body'] is not None
                           and _same_signature(d['parts'], row['arguments']) is not None]
        for argument in row['arguments']:
            if argument.get('description'):
                continue
            role = infer_role(row['symbol'], argument, row['arguments'])
            if role is None:
                continue
            source_proof = {**proof, 'line': declaration['line'], 'inference_rule': role['inference_rule']}
            related = [{**proof, 'role': 'implementation_support_for_inference', 'line': d['line']}
                       for d in implementations]
            if role.get('object_type') and (line := type_line(source, role['object_type'])):
                related.append({**proof, 'role': 'object_contents_support_for_inference', 'line': line})
            kind = ('prepared_object_content' if role['inference_rule'] == 'prepared_object_contents'
                    else 'reviewed_operation_role' if role['inference_rule'] == 'data_source_node_teardown'
                    else 'inferred_miniaudio_api_role')
            if kind != 'inferred_miniaudio_api_role':
                source_proof['role'] = 'reviewed_miniaudio_' + role['inference_rule']
            result.setdefault(row['id'], {})[argument['c_name']] = {
                'description': role['description'], 'description_ru': role['description_ru'],
                'meaning_kind': kind, 'source': source_proof,
                'related_sources': related,
            }
    return result, rejected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--report', type=Path)
    args = parser.parse_args()
    root = args.project_root.resolve()
    catalog = root / 'docs/core_catalog'
    records = json.loads(gzip.decompress((catalog / 'bindings/help/index.json.gz').read_bytes()))['entries']
    records = enrich_argument_meanings(records, load_argument_help(catalog))
    revision = json.loads((catalog / 'bindings/method_help_sources.json').read_text())['source_revision']
    proposal, rejected = collect_miniaudio_roles(root, records, revision)
    gaps = [{'id': row['id'], 'symbol': row['symbol'], 'name': arg['c_name'], 'c_type': arg['c_type']}
            for row in records.values() if row['component'] == COMPONENT
            for arg in row['arguments'] if not arg.get('description')]
    remaining = [g for g in gaps if g['name'] not in proposal.get(g['id'], {})]
    report = {'format': 'lmx.miniaudio-argument-inference.v1', 'source_revision': revision,
              'header_sha256': REVIEWED_SHA256, 'gaps_before': len(gaps),
              'proposed': sum(map(len, proposal.values())), 'methods': len(proposal),
              'gaps_after': len(remaining), 'unresolved': remaining, 'rejected_contracts': rejected,
              'rules': dict(Counter(v['source']['inference_rule'] for a in proposal.values() for v in a.values())),
              'meaning_kinds': dict(Counter(v['meaning_kind'] for a in proposal.values() for v in a.values())),
              'implementation_supported': sum(any(s['role'] == 'implementation_support_for_inference'
                  for s in v['related_sources']) for a in proposal.values() for v in a.values()),
              'scope': 'Authored API/implementation inferences; no upstream-quotation or runtime claim.'}
    example_id = 'capi_ca824ca2262fddea'
    if example_id in proposal:
        report['requested_example'] = {
            'id': example_id, 'symbol': 'ma_data_source_node_uninit', 'parameter': 'pDataSourceNode',
            'before': next(a['description'] for a in records[example_id]['arguments'] if a['c_name'] == 'pDataSourceNode'),
            'after': proposal[example_id]['pDataSourceNode'],
            'help_line': 5797,
        }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(proposal, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    report_path = args.report or args.output.with_name(args.output.stem + '-report.json')
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + '\n')
    print(json.dumps({k: report[k] for k in ('gaps_before', 'proposed', 'methods', 'gaps_after')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
