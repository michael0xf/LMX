"""Pinned informational contents of native contexts and configuration values.

These descriptions state what an API object contains. They do not invent its
input/output direction, allocation state, ownership, or per-call purpose.
More specific parameter/operation documentation always takes priority.
"""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
import json
from pathlib import Path

from argument_documentation import _pinned_files, _verified_source, apply_argument_documentation
from argument_help import enrich_argument_meanings, load_argument_help
from argument_object_semantics import CONTRACTS as ORIGINAL_CONTRACTS, native_object_type

# Numeric scalar representations and bare strings are deliberately excluded:
# they need the operation's operand/text role rather than another TYPE label.
REUSED = {
    'mpd_context_t', 'mpd_spec_t', 'dom_node', 'dom_node_internal', 'dom_document', 'dom_element',
    'bson_t', '_bson_t', 'bson_iter_t', 'nk_context',
    'sqlite3', 'sqlite3_stmt', 'sqlite3_value', 'sqlite3_context',
    'ma_device', 'ma_context', 'ma_allocation_callbacks', 'ma_engine',
}
CONTRACTS = [(component, tuple(t for t in types if t in REUSED), path, marker, en, ru)
             for component, types, path, marker, en, ru in ORIGINAL_CONTRACTS
             if any(t in REUSED for t in types)]
MA = 'vendor/miniaudio/miniaudio.h'


def ma(types, marker, en, ru):
    CONTRACTS.append(('media:miniaudio', tuple(types.split()), MA, marker, en, ru))


ma('ma_decoder', 'struct ma_decoder\n{',
   'Audio decoding state: audio decoding backend and read/seek callbacks, current PCM-frame position, requested output sample format, channels and sample rate, conversion state and buffered input.',
   'Состояние декодирования звука: источник аудиоданных, декодер и обработчики чтения/позиционирования, текущая позиция в PCM-кадрах, выходные формат сэмплов, число каналов и частота, состояние преобразования и входной кэш.')
ma('ma_decoder_config', '} ma_decoder_config;',
   'Audio decoder settings: requested output sample format, channel count and sample rate, channel mapping/mixing, dithering, resampling, allocation callbacks and optional custom decoding backends. Unknown format or zero channels/rate retains the stream\'s corresponding property.',
   'Настройки аудиодекодера: выходной формат сэмплов, число каналов и частота, карта и смешивание каналов, dithering, передискретизация, выделение памяти и пользовательские декодеры. Неизвестный формат или нулевые число каналов/частота сохраняют соответствующее свойство исходного потока.')
ma('ma_encoder_config', '} ma_encoder_config;',
   'Audio encoding settings: output container/encoding format, PCM sample representation, channel count and sample rate, plus allocation callbacks.',
   'Настройки кодирования звука: выходной формат записи, представление PCM-сэмплов, число каналов, частота дискретизации и обработчики выделения памяти.')
ma('ma_device_config', 'struct ma_device_config\n{',
   'Playback/capture device settings: device kind and IDs, sample formats, channel maps/counts, sample rate, buffer periods, data/notification callbacks and backend-specific options.',
   'Настройки устройства воспроизведения/захвата: вид и идентификаторы устройства, форматы сэмплов, карты и число каналов, частота, периоды буферизации, обработчики данных/уведомлений и параметры бэкенда.')
ma('ma_engine_config', '} ma_engine_config;',
   'Audio-engine settings: resource manager and playback device/context, listener count, mixer channels and sample rate, update periods, gain smoothing, callbacks and memory allocation.',
   'Настройки аудиодвижка: менеджер ресурсов и устройство/контекст воспроизведения, число слушателей, каналы микшера и частота, периоды обновления, сглаживание усиления, обработчики и выделение памяти.')
ma('ma_sound_config', '} ma_sound_config;',
   'Sound settings: file or existing audio source, initial graph attachment and bus, input/output channels, sound flags, volume smoothing, initial seek position, playback/loop ranges and end callback.',
   'Настройки звука: файл или существующий аудиоисточник, начальное подключение к графу и шина, входные/выходные каналы, флаги, сглаживание громкости, начальная позиция, границы воспроизведения/цикла и обработчик окончания.')
ma('ma_resource_manager', 'struct ma_resource_manager\n{',
   'Audio resource manager state: decoded/encoded data nodes, asynchronous loading/decoding job queue and worker threads, virtual filesystem, log and shared decoding settings.',
   'Состояние менеджера аудиоресурсов: узлы декодированных/закодированных данных, очередь фоновой загрузки и декодирования с рабочими потоками, виртуальная файловая система, журнал и общие настройки декодирования.')
ma('ma_resource_manager_config', '} ma_resource_manager_config;',
   'Resource-loading settings: target decoded format/channels/rate, job-thread count and queue capacity, virtual filesystem, custom decoder backends, resampling, logging and allocation callbacks.',
   'Настройки загрузки ресурсов: целевые формат, каналы и частота декодирования, число рабочих потоков и вместимость очереди, виртуальная файловая система, пользовательские декодеры, передискретизация, журнал и выделение памяти.')
ma('ma_resource_manager_data_buffer', 'struct ma_resource_manager_data_buffer\n{',
   'Buffered audio resource state: shared data node, decoding/buffer connector, loading result, seek target, loop flag and ordering of asynchronous jobs.',
   'Состояние буферизованного аудиоресурса: общий узел данных, связь с декодером/буфером, результат загрузки, целевая позиция, флаг повторения и порядок фоновых задач.')
ma('ma_resource_manager_data_stream', 'struct ma_resource_manager_data_stream\n{',
   'Streaming audio resource state: decoder, current and absolute PCM cursors, total length, two decoded pages with their valid frame counts, loading/seek status and loop flag.',
   'Состояние потокового аудиоресурса: декодер, текущая и абсолютная PCM-позиции, общая длина, две страницы декодированных данных с числом готовых кадров, состояние загрузки/позиционирования и повторения.')
ma('ma_resource_manager_data_source', 'struct ma_resource_manager_data_source\n{',
   'Resource-manager audio source backed by either an in-memory buffer or a stream, with initialization flags and asynchronous-job ordering state.',
   'Аудиоисточник менеджера ресурсов на основе буфера памяти либо потока; хранит флаги инициализации и состояние порядка фоновых задач.')
ma('ma_node_config', '} ma_node_config;',
   'Audio graph-node settings: processing callback table, initial started/stopped state, input/output bus counts and per-bus channel counts.',
   'Настройки узла аудиографа: таблица обработчиков, начальное состояние запуска/остановки, число входных и выходных шин и число каналов каждой шины.')
ma('ma_node ma_node_base', 'struct ma_node_base\n{',
   'Audio graph node carrying its processing interface, input/output buses and connections, timing/state controls and cached audio used while traversing the graph.',
   'Узел аудиографа с интерфейсом обработки, входными/выходными шинами и связями, состоянием времени и запуска, а также аудиокэшем для обхода графа.')
ma('ma_node_graph', 'struct ma_node_graph\n{',
   'Audio-processing graph with an endpoint, channel configuration and graph-time state; connected nodes are mixed and processed when frames are read from the graph.',
   'Граф обработки звука с выходным узлом, настройкой каналов и собственным временем; при чтении кадров связанные узлы обрабатываются и микшируются.')
ma('ma_data_source ma_data_source_base', '} ma_data_source_base;',
   'Audio source interface/state exposing frame reads, seeking, data format, cursor and length, with range/loop limits and optional chaining to another source.',
   'Интерфейс и состояние аудиоисточника: чтение кадров, позиционирование, формат, текущая позиция и длина, границы диапазона/цикла и возможность перехода к следующему источнику.')
ma('ma_data_source_config', '} ma_data_source_config;',
   'Audio-source interface settings: callback table implementing reads/seeks/format queries and source capability flags.',
   'Настройки интерфейса аудиоисточника: таблица обработчиков чтения, позиционирования и запроса формата, а также флаги возможностей источника.')
ma('ma_rb', '} ma_rb;',
   'Byte-oriented ring buffer state: backing storage, buffer/subbuffer capacities and strides, read/write offsets and storage ownership.',
   'Состояние кольцевого буфера байтов: память, вместимость и шаги буфера/подбуферов, позиции чтения и записи и признак владения памятью.')
ma('ma_pcm_rb', '} ma_pcm_rb;',
   'PCM ring buffer combining circular storage and read/write positions with sample format, channel count and sample rate; capacities and offsets can be expressed in PCM frames.',
   'Кольцевой PCM-буфер: циклическая память и позиции чтения/записи вместе с форматом сэмплов, числом каналов и частотой; вместимость и смещения могут задаваться в PCM-кадрах.')
ma('ma_resampler_config', 'struct ma_resampler_config\n{',
   'Resampling settings: PCM format and channels, input/output sample rates, linear or custom backend and linear-filter order.',
   'Настройки передискретизации: формат PCM и каналы, входная и выходная частоты, линейный либо пользовательский бэкенд и порядок фильтра линейного алгоритма.')
ma('ma_resampler', '} ma_resampler;',
   'Resampler state carrying the active backend, sample format and channels, input/output rates, algorithm history and allocated processing storage.',
   'Состояние передискретизатора: используемый бэкенд, формат сэмплов и каналы, входная/выходная частоты, история алгоритма и память обработки.')
ma('ma_linear_resampler_config', '} ma_linear_resampler_config;',
   'Linear resampling settings: PCM format, channels, input/output rates and optional low-pass-filter order and Nyquist factor.',
   'Настройки линейной передискретизации: формат PCM, каналы, входная/выходная частоты, порядок необязательного ФНЧ и коэффициент относительно частоты Найквиста.')
ma('ma_linear_resampler', '} ma_linear_resampler;',
   'Linear resampler working state: rate conversion ratio, sample interpolation history, per-channel cached samples and optional low-pass filtering.',
   'Рабочее состояние линейного передискретизатора: отношение частот, история интерполяции, кэш сэмплов каналов и необязательная низкочастотная фильтрация.')
ma('ma_channel_converter_config', '} ma_channel_converter_config;',
   'Channel conversion settings: sample format, input/output channel counts and maps, mixing mode, optional per-channel weights and low-frequency-effect channel generation.',
   'Настройки преобразования каналов: формат сэмплов, числа и карты входных/выходных каналов, режим смешивания, необязательные веса каналов и создание канала низкочастотных эффектов.')
ma('ma_channel_converter', '} ma_channel_converter;',
   'Channel remapping/mixing state: source and destination channel layouts, shuffle table or mixing weights and selected conversion path.',
   'Состояние перестановки и смешивания каналов: исходная и целевая раскладки, таблица перестановки либо веса смешивания и выбранный способ преобразования.')
ma('ma_data_converter_config', '} ma_data_converter_config;',
   'PCM conversion settings for source/destination sample formats, channel counts/maps and sample rates, including dithering, mixing weights, resampling and whether the rate can change dynamically.',
   'Настройки преобразования PCM: исходные/целевые форматы сэмплов, числа и карты каналов и частоты, dithering, веса смешивания, передискретизация и возможность динамического изменения частоты.')
ma('ma_data_converter', '} ma_data_converter;',
   'Combined PCM converter state: sample-format conversion, channel mixing and resampling configuration, active processing path and conversion caches.',
   'Состояние общего преобразователя PCM: параметры смены формата сэмплов, смешивания каналов и передискретизации, активный путь обработки и кэш.')
ma('ma_spatializer_config', '} ma_spatializer_config;',
   'Spatial-audio settings: channel layouts, attenuation model, coordinate convention, gain/distance limits, rolloff, sound cone, Doppler factor and gain-smoothing duration.',
   'Настройки пространственного звука: раскладки каналов, модель затухания, система координат, границы усиления/расстояния, спад, конус излучения, коэффициент Доплера и длительность сглаживания усиления.')
ma('ma_spatializer', '} ma_spatializer;',
   'Spatial sound-processing state: source position, direction and velocity, attenuation/cone settings and the channel gains used to place the sound relative to a listener.',
   'Состояние пространственной обработки звука: положение, направление и скорость источника, затухание и конус излучения, усиления каналов для размещения звука относительно слушателя.')
ma('ma_spatializer_listener_config', '} ma_spatializer_listener_config;',
   'Listener settings: output channel layout, coordinate handedness and up direction, listening cone and speed of sound used for Doppler calculations.',
   'Настройки слушателя: раскладка выходных каналов, ориентация системы координат и направление вверх, конус слышимости и скорость звука для расчёта эффекта Доплера.')
ma('ma_spatializer_listener', '} ma_spatializer_listener;',
   'Listener spatial state: position, viewing direction and velocity together with its output-channel, cone and coordinate settings.',
   'Пространственное состояние слушателя: положение, направление взгляда и скорость вместе с настройками выходных каналов, конуса и системы координат.')
ma('ma_biquad_config', '} ma_biquad_config;',
   'Second-order IIR filter settings: sample format and channels plus numerator coefficients b0,b1,b2 and denominator coefficients a0,a1,a2.',
   'Настройки IIR-фильтра второго порядка: формат сэмплов и каналы, коэффициенты числителя b0,b1,b2 и знаменателя a0,a1,a2.')
ma('ma_biquad', '} ma_biquad;',
   'Second-order IIR filter state containing normalized coefficients and per-channel delay/history samples used across successive PCM blocks.',
   'Состояние IIR-фильтра второго порядка: нормированные коэффициенты и поканальная история/задержки сэмплов, сохраняемые между PCM-блоками.')
ma('ma_lpf1_config ma_lpf2_config', '} ma_lpf1_config, ma_lpf2_config;',
   'Low-pass-filter settings: sample format, channels, sample rate, cutoff frequency and the Q parameter used by the second-order form.',
   'Настройки фильтра нижних частот: формат сэмплов, каналы, частота дискретизации, частота среза и добротность Q для формы второго порядка.')
ma('ma_delay_config', '} ma_delay_config;',
   'Delay/echo settings: channels, sample rate, delay in PCM frames, whether output starts delayed, dry/wet gains and feedback decay.',
   'Настройки задержки/эха: каналы, частота дискретизации, задержка в PCM-кадрах, задержка начала вывода, уровни исходного/обработанного сигнала и затухание обратной связи.')
ma('ma_delay', '} ma_delay;',
   'Delay-effect working state: configured delay/mix/feedback parameters and the circular sample history used to produce delayed audio.',
   'Рабочее состояние эффекта задержки: параметры задержки, смешивания и обратной связи и кольцевая история сэмплов для задержанного звука.')
ma('ma_gainer_config', '} ma_gainer_config;',
   'Gain-processing settings: channel count and the number of PCM frames over which gain changes are smoothed.',
   'Настройки усиления: число каналов и число PCM-кадров, на протяжении которых сглаживаются изменения усиления.')
ma('ma_gainer', '} ma_gainer;',
   'Per-channel gain state containing current/target gains and interpolation progress for smooth volume changes.',
   'Состояние усиления каналов: текущие и целевые коэффициенты и ход интерполяции для плавного изменения громкости.')
ma('ma_panner_config ma_panner', '} ma_panner_config;',
   'Stereo panning settings/state: sample format and channel count, balance-versus-pan mode and the left/right pan amount.',
   'Настройки/состояние стереопанорамы: формат сэмплов и число каналов, режим баланса либо панорамирования и величина смещения влево/вправо.')
ma('ma_fader_config', '} ma_fader_config;',
   'Volume-fade configuration identifying the PCM sample format, channel count and sample rate used to interpret frame and time durations.',
   'Настройки плавного изменения громкости: формат PCM, число каналов и частота дискретизации для интерпретации длительности в кадрах и времени.')
ma('ma_fader', '} ma_fader;',
   'Volume-fade state: starting/ending gains, total fade length and current frame position, with the PCM format/channel/rate configuration.',
   'Состояние плавного изменения громкости: начальное и конечное усиления, общая длительность и текущая позиция в кадрах, а также формат PCM, каналы и частота.')
ma('ma_waveform', '} ma_waveform;',
   'Periodic waveform generator configuration/state: sample format, channels and rate, waveform kind, amplitude, frequency and running phase/time.',
   'Настройки/состояние генератора периодического сигнала: формат сэмплов, каналы и частота дискретизации, вид волны, амплитуда, частота сигнала и текущая фаза/время.')
ma('ma_noise', '} ma_noise;',
   'Noise generator configuration/state: PCM format/channels, noise color/type, amplitude, random seed/state and whether channels duplicate the same samples.',
   'Настройки/состояние генератора шума: формат PCM и каналы, вид/цвет шума, амплитуда, начальное и текущее состояния случайного генератора и повторение одинаковых сэмплов по каналам.')


ma('ma_waveform_config', '} ma_waveform_config;',
   'Periodic waveform settings: PCM sample format, channels and sample rate, waveform kind, amplitude and frequency.',
   'Настройки периодического сигнала: формат PCM, каналы и частота дискретизации, вид волны, амплитуда и частота сигнала.')
ma('ma_noise_config', '} ma_noise_config;',
   'Noise settings: PCM format/channels, noise type, initial random seed, amplitude and whether output channels duplicate the same generated samples.',
   'Настройки шума: формат PCM и каналы, вид шума, начальное значение случайного генератора, амплитуда и повторение одинаковых сгенерированных сэмплов по выходным каналам.')
ma('ma_sound', 'struct ma_sound\n{',
   'Sound playback state linking an audio source to an engine graph node, with a seek target, end state/callback, processing cache and the engine-node controls for mixing and spatialization.',
   'Состояние воспроизведения звука: связь аудиоисточника с узлом графа движка, целевая позиция, состояние и обработчик окончания, кэш обработки и управление микшированием и пространственным положением через узел движка.')
ma('ma_sound_group', 'typedef ma_sound        ma_sound_group;',
   'Group node for routing and controlling multiple sounds together. It carries the shared mixing/spatialization controls of a sound node but receives its audio from connected child nodes.',
   'Узел группы для общей маршрутизации и управления несколькими звуками. Содержит общие параметры микширования и пространственной обработки звукового узла, а звук получает от подключённых дочерних узлов.')


NK = 'vendor/nuklear/nuklear.h'


def nk(native, marker, en, ru):
    CONTRACTS.append(('graphics:nuklear', tuple(native.split()), NK, marker, en, ru))


nk('nk_color', 'struct nk_color {nk_byte r,g,b,a;};',
   'Display color with red, green, blue and opacity components stored as bytes (0–255).',
   'Цвет отображения: красная, зелёная, синяя компоненты и непрозрачность, представленные байтами (0–255).')
nk('nk_colorf', 'struct nk_colorf {float r,g,b,a;};',
   'Display color with floating-point red, green, blue and opacity components.',
   'Цвет отображения: красная, зелёная, синяя компоненты и непрозрачность с плавающей точкой.')
nk('nk_rect', 'struct nk_rect {float x,y,w,h;};',
   'Rectangular layout/drawing region described by its x/y origin and width/height.',
   'Прямоугольная область компоновки или рисования: начальная точка x/y и ширина/высота.')
nk('nk_image', 'struct nk_image {nk_handle handle; nk_ushort w, h; nk_ushort region[4];};',
   'Image descriptor carrying a backend texture handle, texture dimensions and the subimage region to use.',
   'Описание изображения: идентификатор текстуры бэкенда, её размеры и используемая подобласть.')
nk('nk_str', 'struct nk_str {',
   'Editable text storage backed by an nk_buffer, with a separately tracked length in Unicode code points rather than bytes.',
   'Редактируемый текст в nk_buffer с отдельно хранимой длиной в кодовых точках Unicode, а не в байтах.')
nk('nk_text_edit', 'struct nk_text_edit {',
   'Text-editing state containing the text, cursor and selection range, clipboard/filter callbacks, scroll position, editing mode and undo/redo history.',
   'Состояние редактирования текста: текст, курсор и диапазон выделения, обработчики буфера обмена и фильтра, прокрутка, режим и история отмены/повтора.')
nk('nk_buffer', 'struct nk_buffer {',
   'GUI memory buffer state: current storage and size, allocation callbacks and growth policy, front/back reset markers and allocation/usage counters.',
   'Состояние буфера памяти интерфейса: память и размер, обработчики и политика роста, отметки сброса с начала/конца и счётчики выделения/использования.')
nk('nk_command_buffer', 'struct nk_command_buffer {',
   'Drawing-command stream with its backing buffer, clipping rectangle and enable flag, user data and first/last command offsets.',
   'Поток команд рисования: основной буфер, прямоугольник и флаг отсечения, пользовательские данные и смещения первых/последних команд.')
nk('nk_draw_list', 'struct nk_draw_list {',
   'Converted drawing state containing command, vertex and index buffers, geometry/path counts, clipping, vertex-conversion settings and line/shape antialiasing modes.',
   'Состояние преобразованного рисования: буферы команд, вершин и индексов, счётчики геометрии и контуров, отсечение, настройки вершин и сглаживания линий/фигур.')
nk('nk_draw_command', 'struct nk_draw_command {',
   'One draw batch: number of index elements to render, screen clipping rectangle and texture handle, with optional application user data.',
   'Одна порция рисования: число выводимых индексных элементов, экранный прямоугольник отсечения и идентификатор текстуры, а также необязательные данные приложения.')
nk('nk_input', 'struct nk_input {',
   'Current GUI input snapshot: keyboard key states/click counts and text, plus mouse button states, position, movement, scrolling and grab state.',
   'Текущее состояние ввода интерфейса: клавиши, счётчики нажатий и текст, кнопки мыши, положение, перемещение, прокрутка и захват.')
nk('nk_font_atlas', 'struct nk_font_atlas {',
   'Font-baking atlas state: generated pixel texture and dimensions, glyph/font tables and configurations, built-in cursor images and permanent/temporary allocators.',
   'Состояние атласа растеризованных шрифтов: текстура пикселей и размеры, таблицы глифов/шрифтов и настройки, изображения курсоров и постоянный/временный аллокаторы.')
nk('nk_font_config', 'struct nk_font_config {',
   'Font rasterization settings: TTF source, pixel height, Unicode ranges and fallback glyph, oversampling, spacing, pixel alignment, merging and coordinate convention.',
   'Настройки растеризации шрифта: источник TTF, высота в пикселях, диапазоны Unicode и запасной глиф, передискретизация, интервалы, выравнивание по пикселям, объединение и система координат.')
nk('nk_font', 'struct nk_font {',
   'Baked font descriptor combining the user-facing font callbacks, metrics, glyph table, fallback glyph, scale and atlas texture/configuration.',
   'Описание растеризованного шрифта: обработчики интерфейса шрифта, метрики, таблица и запасной глиф, масштаб, текстура атласа и настройки.')
nk('nk_user_font', 'struct nk_user_font {',
   'Application font interface: font height and text-width callback with user data, plus glyph-query callback and atlas texture when vertex output is enabled.',
   'Интерфейс шрифта приложения: высота, обработчик измерения текста и пользовательские данные; при вершинном выводе также обработчик запроса глифа и текстура атласа.')
nk('nk_style_button', 'struct nk_style_button {',
   'Button appearance settings for normal, hovered and active states: backgrounds/text colors, border and rounding, alignment/padding, disabled factor and optional draw callbacks.',
   'Оформление кнопки в обычном, наведённом и активном состояниях: фоны и цвета текста, граница и скругление, выравнивание и отступы, коэффициент отключённого состояния и обработчики рисования.')
nk('nk_allocator', 'struct nk_allocator {',
   'Memory-allocation interface consisting of allocation/free callbacks and the application user data passed to them.',
   'Интерфейс выделения памяти: обработчики выделения/освобождения и передаваемые им пользовательские данные приложения.')
nk('nk_convert_config', 'struct nk_convert_config {',
   'Drawing conversion settings: global opacity, line/shape antialiasing, tessellation segment counts, white-pixel texture, output vertex layout, size and alignment.',
   'Настройки преобразования рисования: общая непрозрачность, сглаживание линий/фигур, число сегментов аппроксимации, текстура белого пикселя, раскладка, размер и выравнивание выходной вершины.')


def mongo(native, path, marker, en, ru):
    CONTRACTS.append(('databases:mongo_c_driver', tuple(native.split()),
                      'vendor/mongo_c_driver/src/'+path, marker, en, ru))


mongo('bson_error_t _bson_error_t','libbson/src/bson/error.h','typedef struct _bson_error_t {',
      'Error information containing a domain/category code, error code within that domain and a fixed-size human-readable message.',
      'Сведения об ошибке: код области/категории, код внутри неё и текст сообщения в буфере фиксированного размера.')
mongo('bson_value_t _bson_value_t','libbson/src/bson/bson-types.h','typedef struct _bson_value_t {',
      'One BSON value represented by a type tag and its matching payload, such as a number, UTF-8 text, binary data, document/array, ObjectId or timestamp.',
      'Одно значение BSON: тег типа и соответствующее содержимое, например число, текст UTF-8, двоичные данные, документ/массив, ObjectId или временная метка.')
mongo('bson_array_builder_t _bson_array_builder_t','libbson/src/bson/bson.c','struct _bson_array_builder_t {',
      'Incrementally constructed BSON array: accumulated BSON elements and the next numeric key index generated when another element is appended.',
      'Постепенно собираемый массив BSON: накопленные элементы и следующий числовой индекс ключа, используемый при добавлении элемента.')
mongo('mongoc_uri_t _mongoc_uri_t','libmongoc/src/mongoc/mongoc-uri.c','struct _mongoc_uri_t {',
      'Parsed MongoDB connection settings: server/SRV hosts, database and authentication credentials, canonical options, compression choices and read/write concern defaults.',
      'Разобранные настройки подключения MongoDB: серверы/SRV, база и данные аутентификации, приведённые параметры, сжатие и значения read/write concern по умолчанию.')
mongo('mongoc_client_t _mongoc_client_t','libmongoc/src/mongoc/mongoc-client-private.h','struct _mongoc_client_t {',
      'MongoDB client connection state: URI, cluster/topology and stream setup, read/write defaults, server API settings and active logical sessions.',
      'Состояние клиентского подключения MongoDB: URI, кластер/топология и создание потоков, настройки чтения/записи, серверного API и активные логические сессии.')
mongo('mongoc_collection_t _mongoc_collection_t','libmongoc/src/mongoc/mongoc-collection-private.h','struct _mongoc_collection_t {',
      'Collection access descriptor binding a client to database/collection names and namespace, with the collection read preferences and read/write concerns.',
      'Описание доступа к коллекции: клиент, имена базы и коллекции и пространство имён, предпочтения чтения и требования read/write concern коллекции.')
mongo('mongoc_database_t _mongoc_database_t','libmongoc/src/mongoc/mongoc-database-private.h','struct _mongoc_database_t {',
      'Database access descriptor containing its name, owning client, read preferences and read/write concern defaults.',
      'Описание доступа к базе данных: её имя, клиент, предпочтения чтения и требования read/write concern по умолчанию.')
mongo('mongoc_read_prefs_t _mongoc_read_prefs_t','libmongoc/src/mongoc/mongoc-read-prefs-private.h','struct _mongoc_read_prefs_t {',
      'Read-server selection preferences: primary/secondary mode, tag sets, maximum permitted staleness and hedged-read options.',
      'Предпочтения выбора сервера чтения: режим primary/secondary, наборы тегов, допустимая давность данных и параметры параллельного пробного чтения.')
mongo('mongoc_write_concern_t _mongoc_write_concern_t','libmongoc/src/mongoc/mongoc-write-concern-private.h','struct _mongoc_write_concern_t {',
      'Write-acknowledgment policy: required acknowledgment count or tag, journal requirement and wait timeout, with its cached BSON representation.',
      'Требования к подтверждению записи: число подтверждений либо тег, требование журналирования и время ожидания, а также кэшированное представление BSON.')
mongo('mongoc_read_concern_t _mongoc_read_concern_t','libmongoc/src/mongoc/mongoc-read-concern-private.h','struct _mongoc_read_concern_t {',
      'Read-consistency policy containing the requested read-concern level and its compiled BSON command representation.',
      'Требования к согласованности чтения: запрошенный уровень read concern и подготовленное представление для команды BSON.')
mongo('mongoc_cursor_t _mongoc_cursor_t','libmongoc/src/mongoc/mongoc-cursor-private.h','struct _mongoc_cursor_t {',
      'Query-result traversal state: client/server and namespace, cursor ID, current document and batch position, query options, session/consistency settings and recorded errors.',
      'Состояние обхода результата запроса: клиент/сервер и пространство имён, идентификатор курсора, текущий документ и позиция порции, параметры запроса, сессии/согласованности и сведения об ошибках.')
mongo('mongoc_bulk_operation_t _mongoc_bulk_operation_t','libmongoc/src/mongoc/mongoc-bulk-operation-private.h','struct _mongoc_bulk_operation_t {',
      'Pending or executed batch of write commands with database/collection, client and optional session, ordering/validation flags, write concern, command list and accumulated results.',
      'Подготавливаемая либо выполненная группа команд записи: база/коллекция, клиент и необязательная сессия, флаги порядка/проверки, write concern, список команд и накопленные результаты.')
mongo('mongoc_client_session_t _mongoc_client_session_t','libmongoc/src/mongoc/mongoc-client-session-private.h','struct _mongoc_client_session_t {',
      'Logical database session state: owning client and server session, transaction/options, cluster and operation times, selected server, recovery token and snapshot timestamp.',
      'Состояние логической сессии базы: клиент и серверная сессия, транзакция и параметры, время кластера и операций, выбранный сервер, токен восстановления и время снимка.')


EXTRA_EVIDENCE = {}


def liquid(types, path, marker, api_macro, en, ru):
    names=tuple(types.split())
    CONTRACTS.append(('acoustic:liquid_dsp', names, 'vendor/liquid_dsp/src/'+path, marker, en, ru))
    for name in names:
        EXTRA_EVIDENCE[('acoustic:liquid_dsp', name)]=('vendor/liquid_dsp/include/liquid.h',api_macro)


liquid('agc_rrrf agc_crcf','agc/src/agc.proto.c','struct AGC(_s) {','#define LIQUID_AGC_DEFINE_API(',
       'Automatic gain-control state: current gain and output scaling, loop bandwidth, filtered signal-energy estimate, lock flag and squelch threshold/timer.',
       'Состояние автоматической регулировки усиления: текущее усиление и масштаб выхода, полоса петли, сглаженная оценка энергии сигнала, фиксация усиления и порог/таймер шумоподавления.')
liquid('firfilt_rrrf firfilt_crcf firfilt_cccf','filter/src/firfilt.proto.c','struct FIRFILT(_s) {','#define LIQUID_FIRFILT_DEFINE_API(',
       'Finite-impulse-response filter state containing tap coefficients, filter length, buffered input history, dot-product engine and output scale.',
       'Состояние КИХ-фильтра: коэффициенты, длина фильтра, история входных отсчётов, вычислитель скалярного произведения и масштаб выхода.')
liquid('iirfilt_rrrf iirfilt_crcf iirfilt_cccf','filter/src/iirfilt.proto.c','struct IIRFILT(_s) {','#define LIQUID_IIRFILT_DEFINE_API(',
       'Infinite-impulse-response filter state: feed-forward/feedback coefficients and lengths, delay history, direct or second-order-section structure and output scaling.',
       'Состояние БИХ-фильтра: коэффициенты и длины прямой/обратной связи, история задержек, прямая структура либо секции второго порядка и масштаб выхода.')
liquid('resamp_rrrf resamp_crcf resamp_cccf','filter/src/resamp.proto.c','struct RESAMP(_s) {','#define LIQUID_RESAMP_DEFINE_API(',
       'Arbitrary-rate resampler state: output/input rate, fractional timing phase, interpolation filterbank/history, current filter indices and filter design parameters.',
       'Состояние передискретизатора с произвольным отношением частот: отношение выхода к входу, дробная временная фаза, банк интерполяционных фильтров и история, текущие индексы и параметры фильтра.')
liquid('rresamp_rrrf rresamp_crcf rresamp_cccf','filter/src/rresamp.proto.c','struct RRESAMP(_s) {','#define LIQUID_RRESAMP_DEFINE_API(',
       'Rational resampler state: integer interpolation/decimation factors P/Q, filter semi-length, execution block length and polyphase interpolation filterbank.',
       'Состояние рационального передискретизатора: целые коэффициенты интерполяции/децимации P/Q, полудлина фильтра, длина блока обработки и полифазный банк интерполяции.')
liquid('symsync_rrrf symsync_crcf','filter/src/symsync.proto.c','struct SYMSYNC(_s)\n{','#define LIQUID_SYMSYNC_DEFINE_API(',
       'Symbol-timing recovery state: input/output samples per symbol, accumulated phase and rate, timing-error loop filter, lock state and matched/derivative polyphase filters.',
       'Состояние восстановления символьной синхронизации: входные/выходные отсчёты на символ, накопленные фаза и скорость, фильтр петли временной ошибки, фиксация и согласованный/производный полифазные фильтры.')
liquid('symtrack_rrrf symtrack_cccf','framing/src/symtrack.proto.c','struct SYMTRACK(_s) {','#define LIQUID_SYMTRACK_DEFINE_API(',
       'Received-symbol tracking chain: gain control, symbol timing recovery, adaptive equalizer, carrier phase/frequency loop, demodulator and recovered-symbol counters.',
       'Цепочка слежения за принимаемыми символами: регулировка усиления, временная синхронизация, адаптивный эквалайзер, петля фазы/частоты несущей, демодулятор и счётчики восстановленных символов.')
liquid('qdetector_cccf','framing/src/qdetector.proto.c','struct QDETECTOR(_s) {','#define LIQUID_QDETECTOR_DEFINE_API(',
       'Known-sequence detector state: time/frequency-domain template and FFT buffers, detection threshold and carrier search range, peak correlation and estimated timing, gain, frequency and phase offsets.',
       'Состояние детектора известной последовательности: шаблон во временной/частотной области и буферы FFT, порог и диапазон поиска несущей, пик корреляции и оценки временного сдвига, усиления, частоты и фазы.')
liquid('qdsync_cccf','framing/src/qdsync.proto.c','struct QDSYNC(_s) {','#define LIQUID_QDSYNC_DEFINE_API(',
       'Sequence-based frame synchronization state: preamble detector, carrier mixer, matched filter/decimator and timing index, output-symbol buffer/counters and application callback/context.',
       'Состояние кадровой синхронизации по последовательности: детектор преамбулы, смеситель несущей, согласованный фильтр/дециматор и временной индекс, буфер и счётчики символов, обработчик и контекст приложения.')
liquid('spgramf spgramcf','fft/src/spgram.proto.c','struct SPGRAM(_s) {','#define LIQUID_SPGRAM_DEFINE_API(',
       'Power-spectrum estimator state: FFT and window settings, sample/transform buffers, spectrum averaging or accumulation, power-density estimates and sample/transform counters.',
       'Состояние оценивания спектра мощности: настройки FFT и окна, буферы отсчётов/преобразований, усреднение либо накопление спектра, оценки спектральной плотности и счётчики отсчётов/преобразований.')
liquid('fdelay_rrrf fdelay_crcf','filter/src/fdelay.proto.c','struct FDELAY(_s) {','#define LIQUID_FDELAY_DEFINE_API(',
       'Fractional-delay state: maximum/current delay, integer-delay history window, fractional-delay polyphase filterbank and selected history/filter indices.',
       'Состояние дробной задержки: максимальная и текущая задержки, окно истории для целой задержки, полифазный банк дробной задержки и выбранные индексы истории/фильтра.')
liquid('freqdem','modem/src/freqdem.proto.c','struct FREQDEM(_s) {','#define LIQUID_FREQDEM_DEFINE_API(',
       'Frequency-demodulation state: modulation index and phase-to-message scaling, plus the previous complex received sample used to measure phase change.',
       'Состояние частотной демодуляции: индекс модуляции и масштаб преобразования фазы в сообщение, а также предыдущий комплексный отсчёт для измерения изменения фазы.')
liquid('freqmod','modem/src/freqmod.proto.c','struct FREQMOD(_s) {','#define LIQUID_FREQMOD_DEFINE_API(',
       'Frequency-modulation state: modulation factor, phase increment scaling, accumulated oscillator phase and sine/cosine lookup table.',
       'Состояние частотной модуляции: коэффициент модуляции, масштаб приращения фазы, накопленная фаза генератора и таблица синусов/косинусов.')
liquid('nco_crcf','nco/src/nco.proto.c','struct NCO(_s) {','#define LIQUID_NCO_DEFINE_API(',
       'Numerically controlled oscillator state: current phase and frequency increment, selected oscillator/table algorithm and phase-locked-loop correction gains.',
       'Состояние численно управляемого генератора: текущая фаза и приращение частоты, выбранный алгоритм/таблицы генерации и коэффициенты коррекции фазовой петли.')
liquid('synth_crcf','nco/src/synth.proto.c','struct SYNTH(_s) {','#define LIQUID_SYNTH_DEFINE_API(',
       'Waveform-synthesis oscillator state: phase and frequency, synthesis lookup table/index, interpolation samples and phase/frequency tracking gains.',
       'Состояние генератора синтезируемого сигнала: фаза и частота, таблица и индекс синтеза, отсчёты интерполяции и коэффициенты слежения за фазой/частотой.')
liquid('bsequence','sequence/src/bsequence.c','struct bsequence_s {','typedef struct bsequence_s * bsequence;',
       'Packed binary sequence state: stored bit blocks, logical bit count, final-block mask and allocated block count.',
       'Состояние упакованной битовой последовательности: блоки битов, логическое число битов, маска последнего блока и число выделенных блоков.')


def collect_prepared_contents(project_root, records, source_revision):
    project = Path(project_root).resolve()
    pinned = _pinned_files(project, source_revision)
    facts = {}
    for component, types, relative, marker, en, ru in CONTRACTS:
        path = project/'third_party/lmx_c99_compact'/relative
        text = path.read_text(errors='replace')
        if text.count(marker) != 1:
            raise ValueError('Prepared object marker changed/ambiguous: '+relative+': '+marker)
        line = text.count('\n', 0, text.index(marker))+1
        source = _verified_source(project, path, pinned, source_revision,
                                  'reviewed_prepared_object_contents', line)
        for native in types:
            key = (component, native)
            if key in facts:
                raise ValueError('Conflicting prepared object content: '+str(key))
            facts[key] = {'description':en, 'description_ru':ru, 'source':source,
                          'meaning_kind':'prepared_object_content'}
            if key in EXTRA_EVIDENCE:
                extra_path,extra_marker=EXTRA_EVIDENCE[key]
                extra_file=project/'third_party/lmx_c99_compact'/extra_path
                extra_text=extra_file.read_text()
                if extra_text.count(extra_marker)!=1:
                    raise ValueError('Prepared object public type evidence changed: '+extra_path)
                extra_line=extra_text[:extra_text.index(extra_marker)].count('\n')+1
                facts[key]['related_sources']=[_verified_source(project,extra_file,pinned,source_revision,
                    'reviewed_public_object_type_declaration',extra_line)]
    result = {}
    for record in records.values() if isinstance(records, dict) else records:
        for argument in record.get('arguments', []):
            if argument.get('description'):
                continue
            native = native_object_type(argument.get('c_type',''))
            meaning = facts.get((record['component'], native))
            if meaning:
                result.setdefault(record['id'], {})[argument['c_name']] = meaning
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root',type=Path,default=Path(__file__).resolve().parents[3])
    parser.add_argument('--preceding',type=Path,action='append',default=[])
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args();root=args.project_root.resolve()
    records=json.loads(gzip.decompress((root/'docs/core_catalog/bindings/help/index.json.gz').read_bytes()))['entries']
    records=enrich_argument_meanings(records,load_argument_help(root/'docs/core_catalog'))
    for path in args.preceding:
        apply_argument_documentation(records,json.loads(path.read_text()))
    revision=json.loads((root/'docs/core_catalog/bindings/method_help_sources.json').read_text())['source_revision']
    proposal=collect_prepared_contents(root,records,revision)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(proposal,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    counts=Counter(records[eid]['component'] for eid,arguments in proposal.items() for name in arguments)
    print(json.dumps({'arguments':sum(counts.values()),'methods':len(proposal),'components':dict(counts)}))


if __name__=='__main__':
    main()
