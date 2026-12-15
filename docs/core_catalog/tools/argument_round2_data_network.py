#!/usr/bin/env python3
"""Bilingual, source-checked argument roles for data and network libraries.

The rules describe particular API operations and data carried by their objects.
They are authored interpretations, not claimed upstream quotations.  No pointer
direction, ownership, unit or null convention is inferred from a pointer alone.
Every accepted row is checked against a pinned native declaration; anonymous
names may come only from an unambiguous, complete ordered C parameter match.
Existing descriptions are never proposed again, and no catalogue is modified.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

from argument_documentation import _declarations, _same_signature, _source_data
from argument_help import enrich_argument_meanings
from argument_inferred_semantics import (ANONYMOUS, Evidence, read_json,
                                         recover_definition_names, type_base)
from extract_inventory import (declarations as inventory_declarations, splice_source,
                               logical_preprocessor, clean_comments, TOKEN)


COMPONENTS = frozenset('''databases:mongo_c_driver base:sqlite3 scientific_formats:hdf5
control_extra:lwip databases:hiredis network_extra:libevent scientific_formats:libxml2
systems:libssh2 postgresql:postgresql-libpq network_extra:mdns scientific_formats:netcdf
base:curl network_extra:cares control_extra:libcanard netsurf_extra:libdom netsurf_extra:libcss
storage_extra:qcbor systems:enet storage_extra:tinycbor http_parser:llhttp platform_extra:apr
storage_extra:littlefs systems:dyad storage_extra:heatshrink platform_extra:apr_util
sqlite_vec:sqlite_vec netsurf_extra:libsvgtiny storage_extra:flashdb storage_extra:spiffs
netsurf_extra:libnsbmp netsurf_extra:libparserutils'''.split())
RULES = []
RULE_CACHE = {}


def rule(component, symbol, name, en, ru, *, c_type=None, base_type=None, evidence=None):
    """Register a narrowly scoped interpretation; all selectors are full matches."""
    item = {'component': component, 'symbol': symbol, 'name': name,
            'en': en, 'ru': ru, 'id': f'data-network-{len(RULES) + 1:04d}'}
    if c_type is not None:
        item['c_type'] = c_type
    if base_type is not None:
        item['base_type'] = base_type
    if evidence is not None:
        item['evidence'] = evidence
    item['_rx'] = {key: re.compile(item[key]) for key in ('component', 'symbol', 'name', 'c_type', 'base_type') if key in item}
    RULES.append(item)
    RULE_CACHE.clear()


def mapping(component, symbol, descriptions):
    for name, (en, ru) in descriptions.items():
        rule(component, symbol, name, en, ru)


def object_role(component, base, en, ru, symbol=r'.*'):
    # A pointer-to-pointer is usually a result/registration slot, not the
    # object instance itself. Keep it available to an operation-specific rule.
    rule(component, symbol, r'.*', en, ru, base_type=base,
         c_type=r'[^*()]*(?:\*[^*()]*)?')


# Cyphal/CAN: the header defines both the transport contents and their units.
C = 'control_extra:libcanard'
mapping(C, r'canard_.*', {
    'self': ('Local CAN transport instance: node ID, enabled interfaces, transmission queues, receive subscriptions and memory/callback configuration.', 'Локальный экземпляр транспорта CAN: ID узла, включённые интерфейсы, очереди передачи, подписки приёма и настройки памяти и обработчиков.'),
    'kind': ('Transfer kind and protocol generation: message, service request or response in the selected Cyphal/UAVCAN namespace.', 'Вид передачи и поколение протокола: сообщение, запрос или ответ сервиса в выбранном пространстве Cyphal/UAVCAN.'),
    'priority': ('Arbitration priority of the outgoing CAN transfer, represented by canard_prio_t.', 'Приоритет арбитража исходящей передачи CAN, заданный значением canard_prio_t.'),
    'deadline': ('Absolute transmission deadline on the monotonic microsecond clock; queued frames expire after it.', 'Абсолютный срок передачи по монотонным часам в микросекундах; после него кадры в очереди считаются просроченными.'),
    'timestamp': ('Reception time of the supplied CAN frame, on the monotonic microsecond clock.', 'Время приёма переданного кадра CAN по монотонным часам, в микросекундах.'),
    'transfer_id': ('Sequence identifier of this transfer, used to recognize its frames and reject duplicate transfers.', 'Порядковый идентификатор передачи, используемый для распознавания её кадров и отбрасывания повторных передач.'),
    'subject_id': ('Cyphal message subject identifier in the 13-bit or 16-bit namespace selected by this operation.', 'Идентификатор темы сообщения Cyphal в 13- или 16-битном пространстве, выбранном этой операцией.'),
    'service_id': ('Identifier of the Cyphal service whose request or response is transmitted or subscribed to.', 'Идентификатор сервиса Cyphal, запрос или ответ которого передаётся либо принимается по подписке.'),
    'data_type_id': ('Legacy UAVCAN v0/DroneCAN data-type identifier for the message or service.', 'Идентификатор типа данных сообщения или сервиса в старом протоколе UAVCAN v0/DroneCAN.'),
    'server_node_id': ('Destination node ID of the server receiving this service request.', 'ID узла сервера, которому адресован запрос сервиса.'),
    'client_node_id': ('Destination node ID of the client receiving this service response.', 'ID узла клиента, которому адресован ответ сервиса.'),
    'node_id': ('Node identifier to assign to the local CAN transport instance.', 'Идентификатор узла, назначаемый локальному экземпляру транспорта CAN.'),
    'payload': ('Chain of byte spans containing the serialized application payload to transmit.', 'Цепочка участков байтов с сериализованными прикладными данными для передачи.'),
    'user_context': ('Application context associated with the outgoing transfer and passed to the transport tx callback.', 'Контекст приложения, связанный с исходящей передачей и передаваемый обработчику tx транспорта.'),
    'iface_bitmap': ('Bit mask selecting CAN interfaces; it is restricted to the interfaces enabled on this transport instance.', 'Битовая маска выбираемых интерфейсов CAN, ограниченная интерфейсами, включёнными у экземпляра транспорта.'),
    'tx_ready_iface_bitmap': ('Bit mask of CAN interfaces currently ready to accept frames for transmission.', 'Битовая маска интерфейсов CAN, готовых сейчас принять кадры для отправки.'),
    'iface_index': ('Index of the CAN interface on which this frame was received.', 'Индекс интерфейса CAN, на котором принят кадр.'),
    'extended_can_id': ('Extended CAN arbitration identifier carried by the received frame.', 'Расширенный идентификатор арбитража CAN принятого кадра.'),
    'can_data': ('Byte span containing the received CAN frame payload.', 'Участок байтов с полезными данными принятого кадра CAN.'),
    'extent': ('Maximum received application payload size in bytes for this subscription; longer payloads are truncated according to the transport contract.', 'Максимальный размер принимаемых прикладных данных в байтах для подписки; более длинные данные усекаются согласно договору транспорта.'),
    'transfer_id_timeout': ('Transfer-ID expiration interval in microseconds, used by receive-session duplicate detection.', 'Интервал истечения transfer-ID в микросекундах, используемый для обнаружения повторов в сеансе приёма.'),
    'subscription': ('Receive subscription with its kind/port, size limit, callbacks and per-remote reassembly sessions.', 'Подписка приёма с видом и портом передачи, пределом размера, обработчиками и сеансами сборки для удалённых узлов.'),
    'port_id': ('Message subject or service identifier in the namespace selected by kind.', 'Идентификатор темы сообщения или сервиса в пространстве, выбранном параметром kind.'),
    'prng_seed': ('Seed for the transport pseudo-random state used by automatic node-ID selection; distinct nodes should use distinct seeds.', 'Начальное значение псевдослучайного состояния для автоматического выбора ID узла; разным узлам следует задавать разные значения.'),
    'filter_count': ('Number of CAN acceptance filters available to the transport for its subscriptions.', 'Число аппаратных фильтров приёма CAN, доступных транспорту для подписок.'),
    'tx_queue_capacity': ('Maximum queued transmission workload, measured in CAN frames across all interfaces.', 'Предельный объём очереди передачи, измеренный в кадрах CAN суммарно для всех интерфейсов.'),
    'memory': ('Memory-resource set supplying allocations for transport queues, receive sessions and payload storage.', 'Набор ресурсов памяти для очередей транспорта, сеансов приёма и хранения полезных данных.'),
    'crc_seed': ('Initial transfer-CRC value derived from the legacy data-type signature for UAVCAN v0/DroneCAN.', 'Начальное значение CRC передачи, полученное из сигнатуры типа данных UAVCAN v0/DroneCAN.'),
    'data_type_signature': ('64-bit legacy data-type signature from which the transfer-CRC seed is derived.', '64-битная сигнатура старого типа данных, из которой получается начальное значение CRC передачи.'),
    'obj': ('Reference-counted view of an outgoing CAN frame retained across the tx callback.', 'Представление исходящего кадра CAN со счётчиком ссылок, сохраняемое за пределами обработчика tx.'),
})
rule(C, r'canard_new', 'vtable', 'Transport callbacks implementing time, frame transmission and CAN acceptance-filter configuration.', 'Обработчики транспорта для получения времени, передачи кадров и настройки фильтров приёма CAN.')
rule(C, r'canard_.*subscribe.*', 'vtable', 'Receive-subscription callbacks invoked for received transfers and their associated payload handling.', 'Обработчики подписки, вызываемые при получении передач и обработке связанных с ними полезных данных.')

# CBOR numbers, strings and decoder result fields.  Map-label form does not
# change the role of the encoded/decoded payload value.
C = 'storage_extra:qcbor'
mapping(C, r'QCBORDecode_.*', {
    'pnValue': ('Receives the decoded signed integer value, after any conversion requested by this decoder operation.', 'Принимает декодированное знаковое целое после преобразования, запрошенного этой операцией декодера.'),
    'puValue': ('Receives the decoded unsigned integer value, after any conversion requested by this decoder operation.', 'Принимает декодированное беззнаковое целое после преобразования, запрошенного этой операцией декодера.'),
    'pdValue|pValue': ('Receives the decoded floating-point numeric value as a double.', 'Принимает декодированное числовое значение с плавающей точкой в формате double.'),
    'pnTime': ('Receives the epoch date value as a count of seconds since 1970-01-01 UTC.', 'Принимает дату эпохи как число секунд с 1970-01-01 UTC.'),
    'pnDays': ('Receives the epoch date as a count of days relative to 1970-01-01.', 'Принимает дату эпохи как число дней относительно 1970-01-01.'),
    'pbBool': ('Receives the decoded CBOR Boolean value.', 'Принимает декодированное логическое значение CBOR.'),
    'puSimpleValue': ('Receives the CBOR simple-value code.', 'Принимает код простого значения CBOR.'),
    'pbIsNegative|pbMantissaIsNegative': ('Receives whether the decoded arbitrary-precision integer or mantissa has negative sign.', 'Принимает признак отрицательного знака декодированного целого произвольной точности или мантиссы.'),
    'pbIsTag257': ('Receives whether the MIME message uses CBOR tag 257 rather than the text MIME tag.', 'Принимает признак использования тега CBOR 257 для MIME-сообщения вместо тега текстового MIME.'),
    'uLabel': ('Integer key selecting the CBOR map entry to decode.', 'Целочисленный ключ выбираемого элемента карты CBOR.'),
    'uType|uQcborType': ('Expected QCBOR item/container type used to validate the selected decoded item.', 'Ожидаемый тип элемента или контейнера QCBOR для проверки выбранного декодируемого элемента.'),
    'TagSpec': ('Accepted CBOR tag/type combinations for this tagged-string decoding operation.', 'Допустимые сочетания тега и типа CBOR для декодирования этой строки с тегом.'),
})
rule(C, r'QCBORDecode_.*DecimalFraction.*', 'pnExponent', 'Receives the base-10 exponent of the decoded decimal fraction.', 'Принимает десятичный показатель степени декодированной десятичной дроби.')
rule(C, r'QCBORDecode_.*BigFloat.*', 'pnExponent', 'Receives the base-2 exponent of the decoded bigfloat value.', 'Принимает двоичный показатель степени декодированного значения bigfloat.')
mapping(C, r'QCBOREncode_.*', {
    'dNum|fNum': ('Floating-point numeric value to encode as the CBOR item or map-entry value.', 'Число с плавающей точкой для кодирования как элемент CBOR или значение элемента карты.'),
    'nNum': ('Signed integer value to encode as the CBOR map-entry value.', 'Знаковое целое для кодирования как значение элемента карты CBOR.'),
    'uNum': ('Unsigned integer value to encode as the CBOR map-entry value.', 'Беззнаковое целое для кодирования как значение элемента карты CBOR.'),
    'nDate': ('Epoch date to encode, measured in seconds since 1970-01-01 UTC.', 'Дата эпохи для кодирования, измеренная в секундах с 1970-01-01 UTC.'),
    'nDays': ('Epoch date to encode, measured in days relative to 1970-01-01.', 'Дата эпохи для кодирования, измеренная в днях относительно 1970-01-01.'),
    'szString': ('NUL-terminated UTF-8 text to encode as the CBOR string value.', 'UTF-8-текст с завершающим NUL для кодирования как строковое значение CBOR.'),
    'uSimple': ('CBOR simple-value code to encode.', 'Код простого значения CBOR для кодирования.'),
    'uMajorType': ('CBOR major-type code selecting the byte/string or array/map encoding operation.', 'Код старшего типа CBOR, выбирающий кодирование байтов, строки, массива или карты.'),
    'uTag': ('CBOR semantic tag identifying the exponent/mantissa numeric representation.', 'Семантический тег CBOR, определяющий представление числа показателем степени и мантиссой.'),
    'bBigNumIsNegative': ('Sign flag for the arbitrary-precision mantissa being encoded.', 'Признак отрицательного знака кодируемой мантиссы произвольной точности.'),
    'nExponent': ('Exponent to encode together with the mantissa, interpreted according to the selected numeric CBOR tag.', 'Показатель степени для кодирования вместе с мантиссой, трактуемый согласно выбранному числовому тегу CBOR.'),
})
rule(C, r'QCBOR_Int64To(?:U?Int)\d+', 'src', 'Signed 64-bit integer whose range is checked before conversion to the destination integer type.', 'Знаковое 64-битное целое, диапазон которого проверяется перед преобразованием в целевой целочисленный тип.')
rule(C, r'QCBOR_Int64To(?:U?Int)\d+', 'dest', 'Receives the integer converted to the narrower or unsigned destination type when the range check succeeds.', 'Принимает целое после преобразования в более узкий или беззнаковый тип, если проверка диапазона успешна.')
C = 'storage_extra:tinycbor'
mapping(C, r'cbor_.*', {
    'fpType': ('CBOR floating-point width/type used to interpret and encode the supplied numeric bytes.', 'Ширина и тип числа CBOR с плавающей точкой для трактовки и кодирования переданных байтов.'),
    'tag': ('CBOR semantic tag number to emit before the tagged item.', 'Номер семантического тега CBOR, записываемого перед помеченным элементом.'),
    'absolute_value': ('Magnitude of the negative integer to encode; zero denotes the special magnitude 2^64.', 'Модуль кодируемого отрицательного целого; ноль обозначает специальный модуль 2^64.'),
    'raw': ('Already encoded CBOR bytes to append to the output stream.', 'Уже закодированные байты CBOR для добавления в выходной поток.'),
})
rule(C, r'cbor_encode_(?:boolean|double|float|float_as_half_float|int|uint|simple_value)', 'value', 'Scalar value to serialize as the CBOR type selected by this encoder operation.', 'Скалярное значение для сериализации в тип CBOR, выбранный этой операцией кодировщика.')
rule(C, r'cbor_encode_(?:half_float|floating_point)', 'value', 'Address of the floating-point representation to encode, with the width selected by this operation.', 'Адрес представления числа с плавающей точкой для кодирования с шириной, выбранной этой операцией.')
rule(C, r'cbor_encode_byte_string', 'string', 'Source bytes to encode as a CBOR byte string.', 'Исходные байты для кодирования в байтовую строку CBOR.')
rule(C, r'cbor_encode_(?:byte_string|text_string|raw)', 'length', 'Length in bytes of the supplied string or encoded data.', 'Длина переданной строки или закодированных данных в байтах.')
rule(C, r'cbor_encoder_create_array', 'length', 'Number of array items to encode, or the API indefinite-length marker.', 'Число элементов кодируемого массива либо маркер неопределённой длины API.')
rule(C, r'cbor_encoder_create_map', 'length', 'Number of key/value pairs to encode, or the API indefinite-length marker.', 'Число кодируемых пар ключ/значение либо маркер неопределённой длины API.')
rule(C, r'cbor_encoder_(?:init|get_buffer_size)', 'buffer', 'Start of the destination CBOR encoding buffer.', 'Начало целевого буфера кодирования CBOR.')
rule(C, r'cbor_encoder_init', 'size', 'Capacity of the destination encoding buffer in bytes.', 'Вместимость целевого буфера кодирования в байтах.')
rule(C, r'cbor_parser_init', 'buffer', 'Encoded CBOR byte stream to parse.', 'Закодированный поток байтов CBOR для разбора.')
rule(C, r'cbor_parser_init', 'size', 'Number of available encoded CBOR bytes.', 'Число доступных закодированных байтов CBOR.')
rule(C, r'cbor_value_copy_.*_string', 'buffer', 'Destination buffer receiving the decoded string contents.', 'Целевой буфер для записи содержимого декодированной строки.')
rule(C, r'cbor_value_copy_.*_string', 'buflen', 'On entry, destination capacity in bytes; receives the string length required or copied by the operation.', 'На входе — вместимость целевого буфера в байтах; принимает длину строки, требуемую или скопированную операцией.')
rule(C, r'cbor_value_dup_.*_string', 'buffer', 'Receives the newly allocated copy of the decoded string.', 'Принимает выделенную копию декодированной строки.')
rule(C, r'cbor_value_dup_.*_string', 'buflen', 'Receives the length of the duplicated string in bytes.', 'Принимает длину скопированной строки в байтах.')
rule(C, r'cbor_value_(?:calculate_string_length|get_string_length|get_string_chunk_size)', 'length|len', 'Receives the decoded string or current string-chunk length in bytes.', 'Принимает длину декодированной строки или её текущей части в байтах.')
rule(C, r'cbor_value_get_array_length', 'length', 'Receives the number of items in the CBOR array.', 'Принимает число элементов массива CBOR.')
rule(C, r'cbor_value_get_map_length', 'length', 'Receives the number of key/value pairs in the CBOR map.', 'Принимает число пар ключ/значение в карте CBOR.')
rule(C, r'cbor_value_get_.*_string_chunk', 'bufferptr', 'Receives the address of the current decoded string chunk within the encoded input.', 'Принимает адрес текущей части декодируемой строки во входных закодированных данных.')
rule(C, r'cbor_value_get_.*_string_chunk', 'len', 'Receives the size of the current string chunk in bytes.', 'Принимает размер текущей части строки в байтах.')
rule(C, r'cbor_value_get_boolean', 'result', 'Receives the decoded Boolean value.', 'Принимает декодированное логическое значение.')
rule(C, r'cbor_value_get_tag', 'result', 'Receives the current CBOR semantic tag number.', 'Принимает номер текущего семантического тега CBOR.')
rule(C, r'cbor_value_text_string_equals', 'result', 'Receives whether the decoded text string equals the comparison string.', 'Принимает признак равенства декодированной текстовой строки и строки сравнения.')
rule(C, r'cbor_.*', 'token', 'Application context passed to the custom CBOR reader, writer or presentation callback selected by this operation.', 'Контекст приложения, передаваемый пользовательскому обработчику чтения, записи или вывода CBOR этой операции.')
rule(C, r'cbor_encoder_init_writer', 'writer', 'Callback that receives encoded CBOR bytes for a custom output destination.', 'Обработчик, получающий закодированные байты CBOR для пользовательского места вывода.')
rule(C, r'cbor_parser_init_reader', 'ops', 'Custom input-operation table used by the CBOR parser to obtain encoded bytes.', 'Таблица пользовательских операций ввода, из которой разборщик CBOR получает закодированные байты.')
rule(C, r'cbor_value_to_pretty_stream', 'streamFunction', 'Output callback receiving fragments of the human-readable CBOR representation.', 'Обработчик вывода фрагментов читаемого текстового представления CBOR.')
rule(C, r'cbor_value_to_pretty.*', 'flags', 'Formatting options for the human-readable CBOR rendering.', 'Параметры форматирования читаемого текстового представления CBOR.')
rule(C, r'cbor_value_validate', 'flags', 'CBOR validation checks and restrictions to apply to the encoded item.', 'Проверки и ограничения CBOR, применяемые к закодированному элементу.')

# Small storage and stream components.
C = 'storage_extra:heatshrink'
object_role(C, 'heatshrink_decoder', 'Decompression state: sliding-window history, buffered compressed input and current decoding position.', 'Состояние распаковки: история скользящего окна, буфер сжатого ввода и текущая позиция декодирования.')
object_role(C, 'heatshrink_encoder', 'Compression state: sliding-window history, pending input and current match/bit-output state.', 'Состояние сжатия: история скользящего окна, ожидающий ввод и состояние поиска совпадений и выдачи битов.')
mapping(C, r'heatshrink_.*', {
    'window_sz2|expansion_buffer_sz2': ('Base-2 logarithm of the sliding-window buffer size in bytes.', 'Двоичный логарифм размера буфера скользящего окна в байтах.'),
    'lookahead_sz2': ('Base-2 logarithm of the lookahead match length used by the compression format.', 'Двоичный логарифм длины упреждающего поиска совпадений в формате сжатия.'),
    'input_buffer_size': ('Capacity of the compressed-input buffer in bytes.', 'Вместимость буфера сжатого ввода в байтах.'),
    'in_buf': ('Bytes supplied to the compressor or decompressor as the next input chunk.', 'Байты очередной входной части для компрессора или декомпрессора.'),
    'size': ('Number of input bytes offered in this sink call.', 'Число входных байтов, предложенных этим вызовом sink.'),
    'input_size': ('Receives the number of input bytes actually consumed.', 'Принимает число фактически принятых входных байтов.'),
    'out_buf': ('Destination buffer for the next produced compressed or decompressed bytes.', 'Целевой буфер для очередных произведённых сжатых или распакованных байтов.'),
    'output_size': ('Receives the number of bytes actually written to the destination buffer.', 'Принимает число байтов, фактически записанных в целевой буфер.'),
})
C = 'systems:dyad'
object_role(C, 'dyad_Stream', 'Network stream state containing its socket, connection state, input/output buffers and registered event listeners.', 'Состояние сетевого потока: сокет, состояние соединения, буферы ввода и вывода и зарегистрированные обработчики событий.')
mapping(C, r'dyad_.*', {
    'event': ('DYAD_EVENT_* event kind whose listener registration is added or removed.', 'Вид события DYAD_EVENT_*, регистрация обработчика которого добавляется или удаляется.'),
    'callback': ('Listener function invoked with the selected stream event.', 'Функция-обработчик выбранного события потока.'),
    'udata': ('Application data stored with this listener and exposed in its dyad event.', 'Данные приложения, сохраняемые вместе с обработчиком и передаваемые в его событии dyad.'),
    'fmt': ('Printf-style format used to construct text queued for network transmission.', 'Формат в стиле printf для формирования текста, помещаемого в очередь сетевой передачи.'),
    'backlog': ('Maximum pending-connection backlog requested for the listening socket.', 'Запрошенная максимальная длина очереди ожидающих соединений слушающего сокета.'),
    'data': ('Source bytes queued for transmission through the stream.', 'Исходные байты, помещаемые в очередь передачи потока.'),
    'size': ('Number of source bytes queued for transmission.', 'Число исходных байтов, помещаемых в очередь передачи.'),
    'opt': ('Whether to enable TCP_NODELAY and disable Nagle buffering for this stream.', 'Признак включения TCP_NODELAY и отключения буферизации Нейгла для этого потока.'),
    'func': ('Handler invoked when dyad reports a fatal panic condition.', 'Обработчик, вызываемый при фатальной ошибке panic в dyad.'),
})
rule(C, 'dyad_setTickInterval', 'seconds', 'Interval in seconds between periodic tick events.', 'Интервал между периодическими событиями tick в секундах.')
rule(C, 'dyad_setTimeout', 'seconds', 'Stream inactivity timeout in seconds.', 'Тайм-аут бездействия потока в секундах.')
rule(C, 'dyad_setUpdateTimeout', 'seconds', 'Maximum wait duration in seconds used by the update event loop.', 'Максимальная длительность ожидания в цикле update, в секундах.')
C = 'http_parser:llhttp'
object_role(C, 'llhttp_t|llhttp__internal_t', 'HTTP parser state containing the current message kind, parsing position, status/method fields, error and user callback data.', 'Состояние разборщика HTTP: вид текущего сообщения, позиция разбора, поля статуса и метода, ошибка и данные пользовательских обработчиков.')
object_role(C, 'llhttp_settings_t', 'Callback table for HTTP message boundaries, URLs, headers, body chunks and completion.', 'Таблица обработчиков границ HTTP-сообщения, URL, заголовков, частей тела и завершения.')
mapping(C, r'llhttp_.*', {
    'type': ('Whether the parser processes HTTP requests, responses, or detects either message kind.', 'Режим разбора HTTP-запросов, ответов или автоматического распознавания обоих видов сообщений.'),
    'reason': ('Diagnostic text associated with the parser error or user-requested pause.', 'Диагностический текст ошибки разборщика или запрошенной пользователем остановки.'),
    'data': ('Next chunk of raw HTTP message bytes to parse.', 'Очередная часть сырых байтов HTTP-сообщения для разбора.'),
    'len': ('Length of the supplied HTTP input chunk in bytes.', 'Длина переданной части HTTP-ввода в байтах.'),
    'method': ('HTTP method enumeration whose textual name is requested.', 'Значение перечисления HTTP-методов, текстовое имя которого запрашивается.'),
    'status': ('HTTP status-code enumeration whose textual name is requested.', 'Значение кода состояния HTTP, текстовое имя которого запрашивается.'),
    'err': ('Parser error enumeration whose diagnostic name is requested.', 'Значение перечисления ошибок разборщика, диагностическое имя которого запрашивается.'),
})

# CSS/DOM: keep stored nodes/attributes distinct from output slots.
C = 'netsurf_extra:libcss'
mapping(C, r'css_.*', {
    'unit_ctx': ('Environment used to resolve CSS units, including viewport dimensions and font-size context.', 'Окружение для разрешения единиц CSS, включая размеры области просмотра и контекст размеров шрифта.'),
    'font_face': ('Parsed @font-face descriptor carrying family, style, weight and font source information.', 'Разобранное описание @font-face с семейством, стилем, насыщенностью и источниками шрифта.'),
    'src': ('One @font-face source entry, containing a local font name or URL and its format information.', 'Один источник @font-face с именем локального шрифта или URL и сведениями о формате.'),
    'font_family': ('Receives the declared @font-face family name.', 'Принимает объявленное имя семейства @font-face.'),
    'location': ('Receives the font source location, interpreted as a URL or local font name according to its source type.', 'Принимает место источника шрифта: URL или локальное имя шрифта согласно типу источника.'),
    'allowed': ('Receives whether quirks-mode parsing is allowed for this stylesheet.', 'Принимает признак разрешённого для таблицы стилей разбора в режиме совместимости quirks.'),
})
mapping(C, r'css_computed_.*', {
    'url': ('Receives the image URL stored in the computed CSS property.', 'Принимает URL изображения, сохранённый в вычисленном свойстве CSS.'),
    'urls': ('Receives the cursor-image URL list from the computed CSS cursor property.', 'Принимает список URL изображений курсора из вычисленного свойства CSS cursor.'),
    'names': ('Receives the ordered font-family names from the computed CSS font-family property.', 'Принимает упорядоченные имена семейств шрифтов из вычисленного CSS-свойства font-family.'),
    'counters': ('Receives the counter names and numeric adjustments/resets of the computed CSS counter property.', 'Принимает имена счётчиков и числовые значения их изменения или сброса из вычисленного свойства CSS.'),
    'quotes': ('Receives the opening/closing quote-string pairs from the computed CSS quotes property.', 'Принимает пары открывающих и закрывающих строк кавычек из вычисленного CSS-свойства quotes.'),
    'content': ('Receives the computed generated-content item list, such as strings, images and counters.', 'Принимает список элементов вычисленного генерируемого содержимого: строк, изображений и счётчиков.'),
    'rect': ('Receives the clipping rectangle sides, units and automatic-side flags.', 'Принимает стороны прямоугольника отсечения, их единицы и признаки автоматических значений.'),
    'root': ('Whether the queried element is the document root, affecting computed display fix-up.', 'Признак корневого элемента документа, влияющий на уточнение вычисленного display.'),
})
for operation, en_op, ru_op in [('add','addition','сложения'), ('subtract','subtraction','вычитания'), ('multiply','multiplication','умножения'), ('divide','division','деления')]:
    rule(C, 'css_'+operation+'_fixed', 'x', f'Left fixed-point operand of the {en_op}.', f'Левый операнд с фиксированной точкой для {ru_op}.')
    rule(C, 'css_'+operation+'_fixed', 'y', f'Right fixed-point operand of the {en_op}.', f'Правый операнд с фиксированной точкой для {ru_op}.')
rule(C, r'css_(?:int|float)_to_fixed', 'a', 'Numeric value to convert into the CSS fixed-point representation.', 'Числовое значение для преобразования в представление CSS с фиксированной точкой.')
C = 'netsurf_extra:libdom'
object_role(C, r'(?:struct )?dom_(?:html_.*_element|html_element)', 'DOM HTML element carrying its attributes and position in the document tree.', 'HTML-элемент DOM с его атрибутами и положением в дереве документа.')
object_role(C, r'(?:struct )?dom_attr', 'DOM attribute node carrying its name, namespace, value and association with an owner element.', 'Узел атрибута DOM с именем, пространством имён, значением и связью с элементом-владельцем.')
object_role(C, r'(?:struct )?dom_characterdata', 'DOM character-data node whose text content is read or edited by this operation.', 'Узел символьных данных DOM, текст которого читается или изменяется этой операцией.')
object_role(C, r'(?:struct )?dom_document_type', 'Document-type node carrying the document type name, public/system identifiers, entities and notations.', 'Узел типа документа с именем типа, публичным и системным идентификаторами, сущностями и нотациями.')
object_role(C, r'(?:struct )?dom_text', 'DOM text node containing character data and linked to adjacent nodes in the document tree.', 'Текстовый узел DOM с символьными данными и связями с соседними узлами дерева документа.')
object_role(C, r'(?:struct )?dom_event_target', 'DOM event target on which listeners are registered or an event is dispatched.', 'Цель событий DOM, на которой регистрируются обработчики или распространяется событие.')
object_role(C, r'(?:struct )?dom_event_listener', 'Listener object containing the callback and its associated data for DOM event delivery.', 'Объект обработчика с функцией и связанными данными для доставки события DOM.')
object_role(C, r'(?:struct )?dom_html_options_collection', 'Live collection of option elements belonging to an HTML select element.', 'Актуальная коллекция элементов option, принадлежащих HTML-элементу select.')
object_role(C, r'(?:struct )?dom_hubbub_parser', 'Incremental HTML parser building a DOM tree from incoming document bytes.', 'Пошаговый разборщик HTML, строящий дерево DOM из поступающих байтов документа.')
mapping(C, r'dom_.*', {
    'capture': ('Whether this listener is registered for the capturing phase of DOM event propagation.', 'Признак регистрации обработчика на фазе захвата при распространении события DOM.'),
    'is_id': ('Whether this attribute should be treated as an ID attribute for element lookup.', 'Признак трактовки атрибута как ID для поиска элемента.'),
    'deep': ('Whether the clone/import also includes descendant nodes, rather than only the selected node.', 'Признак включения дочерних узлов в клонируемое или импортируемое поддерево.'),
    'classes': ('Receives the element class-name list used for CSS class matching.', 'Принимает список имён классов элемента для сопоставления классов CSS.'),
})
rule(C, r'dom_(?:characterdata_.*|text_split_text)', 'offset', 'Position within the DOM character data at which the text operation begins.', 'Позиция в символьных данных DOM, с которой начинается текстовая операция.')
rule(C, r'dom_characterdata_.*', 'count', 'Number of characters requested from the selected offset for extraction, deletion or replacement.', 'Число символов от выбранной позиции для извлечения, удаления или замены.')
rule(C, r'dom_(?:node_(?:has_.*|is_.*)|element_has_attribute.*|attr_is_id)', 'result', 'Receives the truth value of the DOM predicate named by this operation.', 'Принимает результат логической проверки DOM, указанной именем этой операции.', c_type=r'bool \*')
rule(C, 'dom_element_has_class', 'name', 'CSS class name whose presence is tested on the element.', 'Имя класса CSS, наличие которого проверяется у элемента.')
rule(C, 'dom_element_has_class', 'match', 'Receives whether the element has the requested CSS class.', 'Принимает признак наличия у элемента запрошенного класса CSS.')
rule(C, 'dom_tokenlist_contains', 'contains', 'Receives whether the token list contains the requested token.', 'Принимает признак наличия запрошенного токена в списке.')
rule(C, 'dom_node_compare_document_position', 'result', 'Receives the bit mask describing the two nodes relative order and containment in the document tree.', 'Принимает битовую маску взаимного порядка двух узлов и их вложенности в дереве документа.')
rule(C, r'dom_document_create_.*', 'result', 'Receives the new DOM node of the kind requested by this creation operation.', 'Принимает новый узел DOM того вида, который создаёт эта операция.')
rule(C, r'dom_element_get_attribute_node.*', 'result', 'Receives the attribute node found by the requested name and namespace.', 'Принимает узел атрибута, найденный по запрошенному имени и пространству имён.')
rule(C, 'dom_element_remove_attribute_node', 'result', 'Receives the attribute node removed from the element.', 'Принимает узел атрибута, удалённый из элемента.')
rule(C, r'dom_element_set_attribute_node.*', 'result', 'Receives the old attribute node replaced by the supplied attribute, if one existed.', 'Принимает прежний узел атрибута, заменённый переданным атрибутом, если он существовал.')
rule(C, 'dom_node_set_user_data', 'data', 'Application data associated with this DOM node under the supplied key.', 'Данные приложения, связываемые с этим узлом DOM по переданному ключу.')
rule(C, 'dom_node_set_user_data', 'handler', 'Callback notified when operations on the node affect its associated application data.', 'Обработчик уведомлений об операциях с узлом, затрагивающих связанные данные приложения.')
rule(C, 'dom_node_set_user_data', 'result', 'Receives the application-data value previously associated with this node and key.', 'Принимает значение данных приложения, ранее связанное с этим узлом и ключом.')
rule(C, 'dom_event_target_dispatch_event', 'success', 'Receives whether event dispatch completed without cancellation by preventDefault.', 'Принимает признак завершения распространения события без отмены через preventDefault.')
rule(C, 'dom_text_split_text', 'result', 'Receives the new text node containing the suffix after the split offset.', 'Принимает новый текстовый узел с частью после позиции разделения.')
rule(C, 'dom_text_replace_whole_text', 'result', 'Receives the text node resulting from replacement of the adjacent text run.', 'Принимает текстовый узел, полученный после замены группы смежных текстовых узлов.')
rule(C, r'dom_html_.*insert_(?:row|cell)', 'row_out|cell|new_row', 'Receives the table row or cell inserted by this operation.', 'Принимает строку или ячейку таблицы, вставленную этой операцией.')
rule(C, 'dom_html_select_element_remove', 'index', 'Index of the option to remove from the select element.', 'Индекс удаляемого элемента option в select.')
rule(C, 'dom_html_table_element_delete_row', 'index', 'Index of the table row to delete; the API special last-row index is also accepted.', 'Индекс удаляемой строки таблицы; допускается специальный индекс последней строки из API.')
rule(C, 'dom_hubbub_parser_insert_chunk', 'data', 'HTML source bytes inserted into the current parser input.', 'Байты исходного HTML, вставляемые в текущий ввод разборщика.')
rule(C, 'dom_hubbub_parser_insert_chunk', 'length', 'Length of the inserted HTML input chunk in bytes.', 'Длина вставляемой части HTML-ввода в байтах.')
rule(C, 'dom_hubbub_fragment_parser_create', 'fragment', 'Receives the document fragment built by the fragment parser.', 'Принимает фрагмент документа, создаваемый разборщиком фрагментов.')
rule(C, 'dom_implementation_create_document', 'daf', 'Callback that retrieves the default action for an event on the document.', 'Обработчик получения действия по умолчанию для события документа.')
rule(C, 'dom_implementation_create_document', 'daf_ctx', 'Application context passed to the default-event-action lookup callback.', 'Контекст приложения для обработчика поиска действия события по умолчанию.')

# PostgreSQL/libpq: connection parameters, parameterized SQL and result cells.
C = 'postgresql:postgresql-libpq'
mapping(C, r'(?:PQ|lo_|pg_).*', {
    'field_num': ('Zero-based column index in the query result.', 'Индекс столбца результата запроса, начиная с нуля.'),
    'tup_num': ('Zero-based row index in the query result.', 'Индекс строки результата запроса, начиная с нуля.'),
    'param_num': ('Zero-based parameter index in the prepared-statement description.', 'Индекс параметра в описании подготовленного SQL-оператора, начиная с нуля.'),
    'field_name': ('Result-column name whose index is requested.', 'Имя столбца результата, индекс которого запрашивается.'),
    'query|command': ('SQL command text sent to PostgreSQL for preparation or execution.', 'Текст SQL-команды, передаваемый PostgreSQL для подготовки или выполнения.'),
    'stmt|stmtName': ('Server-side prepared-statement name; the empty name selects the unnamed statement.', 'Имя подготовленного оператора на сервере; пустое имя выбирает безымянный оператор.'),
    'portal': ('Server portal name identifying an active query execution/cursor.', 'Имя серверного портала, обозначающего выполнение запроса или курсор.'),
    'nParams': ('Number of SQL parameters described by the accompanying parameter arrays.', 'Число SQL-параметров, описанных сопровождающими массивами параметров.'),
    'paramTypes': ('Array of PostgreSQL type OIDs for the SQL parameters; an unspecified type lets the server infer it.', 'Массив OID типов PostgreSQL для SQL-параметров; неуказанный тип определяется сервером.'),
    'paramValues': ('Array of parameter-value pointers; a NULL element represents SQL NULL, and each value follows its corresponding text/binary format.', 'Массив адресов значений параметров; элемент NULL означает SQL NULL, остальные значения имеют соответствующий текстовый или двоичный формат.'),
    'paramLengths': ('Byte lengths of binary SQL parameter values; text-format parameters use their terminated strings.', 'Длины двоичных значений SQL-параметров в байтах; текстовые параметры используют строки с завершающим нулём.'),
    'paramFormats': ('Per-parameter format codes: 0 for text and 1 for binary.', 'Коды формата каждого параметра: 0 — текстовый, 1 — двоичный.'),
    'resultFormat': ('Requested result-field format: 0 for text or 1 for binary.', 'Запрошенный формат полей результата: 0 — текстовый, 1 — двоичный.'),
    'conninfo': ('Connection specification containing PostgreSQL connection keywords or a connection URI.', 'Спецификация соединения с параметрами подключения PostgreSQL или URI соединения.'),
    'keywords': ('NULL-terminated array of PostgreSQL connection-option names.', 'Массив имён параметров подключения PostgreSQL с завершающим NULL.'),
    'values': ('Connection-option values parallel to the keywords array.', 'Значения параметров подключения, соответствующие массиву keywords.'),
    'expand_dbname': ('Whether the first dbname value may itself expand into a connection string or URI.', 'Признак разрешения развёртывания первого значения dbname как строки или URI подключения.'),
    'pghost': ('PostgreSQL server host name, address or Unix-domain socket directory.', 'Имя или адрес сервера PostgreSQL либо каталог сокета Unix.'),
    'pgport': ('Server port number expressed as text.', 'Номер порта сервера, заданный текстом.'),
    'pgoptions': ('Server command-line options supplied when opening the PostgreSQL session.', 'Параметры командной строки сервера, передаваемые при открытии сеанса PostgreSQL.'),
    'pgtty': ('Legacy tty connection parameter retained for API compatibility.', 'Устаревший параметр подключения tty, сохранённый для совместимости API.'),
    'dbName': ('Name of the PostgreSQL database to connect to.', 'Имя базы PostgreSQL для подключения.'),
    'login|user': ('PostgreSQL role/user name used for authentication or password processing.', 'Имя роли или пользователя PostgreSQL для аутентификации либо обработки пароля.'),
    'pwd': ('Password used to authenticate the PostgreSQL connection.', 'Пароль для аутентификации соединения PostgreSQL.'),
    'algorithm': ('Password encryption algorithm requested for the PostgreSQL role.', 'Запрошенный алгоритм шифрования пароля роли PostgreSQL.'),
    'verbosity': ('Detail level used when formatting PostgreSQL error messages.', 'Уровень подробности форматирования сообщений об ошибках PostgreSQL.'),
    'show_context': ('Policy controlling inclusion of PostgreSQL error-context details.', 'Правило включения контекста в сообщение об ошибке PostgreSQL.'),
    'fieldcode': ('PG_DIAG_* code selecting a particular server error-diagnostic field.', 'Код PG_DIAG_*, выбирающий поле серверной диагностики ошибки.'),
    'paramName': ('Server run-time parameter name whose reported value is requested.', 'Имя серверного параметра времени выполнения, сообщённое значение которого запрашивается.'),
    'status': ('Query execution status code represented by ExecStatusType.', 'Код состояния выполнения запроса из ExecStatusType.'),
    'connOptions': ('Parsed connection-option array being released.', 'Освобождаемый массив разобранных параметров подключения.'),
    'nBytes': ('Number of bytes to allocate with the lifetime of the result object.', 'Число байтов для выделения со временем жизни объекта результата.'),
    'numAttributes': ('Number of column descriptors supplied for the result.', 'Число переданных описаний столбцов результата.'),
    'attDescs': ('Result-column descriptors carrying names, table/type identifiers, sizes and formats.', 'Описания столбцов результата с именами, идентификаторами таблиц и типов, размерами и форматами.'),
    'chunkSize': ('Maximum number of result rows returned together in each chunk.', 'Максимальное число строк результата, выдаваемых вместе одной порцией.'),
    'lobjId': ('OID identifying the PostgreSQL large object.', 'OID, идентифицирующий большой объект PostgreSQL.'),
})
mapping(C, r'PQ(?:exec.*|send.*|prepare|close.*|describe.*)', {})
rule(C, r'PQ(?:instanceData|resultInstanceData|setInstanceData|resultSetInstanceData|registerEventProc)', 'proc', 'Registered libpq event callback identifying the application-specific event state.', 'Зарегистрированный обработчик событий libpq, идентифицирующий прикладное состояние событий.')
rule(C, r'PQ(?:setInstanceData|resultSetInstanceData)', 'data', 'Application state associated with this connection/result and the specified event callback.', 'Прикладное состояние, связываемое с этим соединением или результатом и указанным обработчиком событий.')
rule(C, 'PQregisterEventProc', 'name', 'Diagnostic name of the registered libpq event handler.', 'Диагностическое имя регистрируемого обработчика событий libpq.')
rule(C, 'PQregisterEventProc', 'passThrough', 'Application context passed to the registered libpq event handler.', 'Контекст приложения, передаваемый зарегистрированному обработчику событий libpq.')
rule(C, r'PQsetNotice(?:Processor|Receiver)', 'proc', 'Application callback receiving PostgreSQL notices as text or a structured result.', 'Обработчик приложения, получающий уведомления PostgreSQL текстом или структурированным результатом.')
rule(C, r'PQsetNotice(?:Processor|Receiver)', 'arg', 'Application context passed to the notice callback.', 'Контекст приложения, передаваемый обработчику уведомлений.')
rule(C, 'PQsetnonblocking', 'arg', 'Whether to place the libpq connection in nonblocking mode.', 'Признак перевода соединения libpq в неблокирующий режим.')
rule(C, r'PQ(?:copyResult|setTraceFlags)', 'flags', 'Bit mask selecting which result contents to copy or which protocol trace details to include, as specified by this operation.', 'Битовая маска выбора копируемого содержимого результата либо деталей трассировки протокола согласно этой операции.')
rule(C, r'PQ(?:mblen.*|dsplen)', 's', 'Start of the encoded character whose byte length or display width is requested.', 'Начало закодированного символа, длина в байтах или ширина отображения которого запрашивается.')
rule(C, r'(?:PQ(?:mblen.*|dsplen)|pg_encoding_to_char|pg_valid_server_encoding_id)', 'encoding', 'PostgreSQL character-encoding identifier used to interpret the text.', 'Идентификатор кодировки PostgreSQL для трактовки текста.')
rule(C, 'PQsetClientEncoding', 'encoding', 'Name of the character encoding to use between the client and server.', 'Имя кодировки обмена текстом между клиентом и сервером.')
rule(C, 'pg_char_to_encoding', 'name', 'Character-encoding name to resolve to a PostgreSQL encoding identifier.', 'Имя кодировки для преобразования в идентификатор кодировки PostgreSQL.')
rule(C, r'PQescape(?:String.*|Bytea.*)', 'from', 'Source text or binary bytea contents to escape for an SQL representation.', 'Исходный текст или двоичное содержимое bytea для экранирования в SQL-представление.')
rule(C, r'PQescapeString.*', 'to', 'Destination buffer receiving the SQL-escaped text.', 'Целевой буфер для SQL-экранированного текста.')
rule(C, r'PQescape.*', 'length|len', 'Length in bytes of the source text or binary value to escape.', 'Длина исходного текста или двоичного значения для экранирования в байтах.')
rule(C, r'PQescapeBytea.*', 'to_length', 'Receives the length of the escaped bytea representation, including its terminator.', 'Принимает длину экранированного представления bytea, включая завершающий ноль.')
rule(C, 'PQunescapeBytea', 'strtext', 'SQL bytea text representation to decode into raw bytes.', 'Текстовое SQL-представление bytea для декодирования в исходные байты.')
rule(C, 'PQunescapeBytea', 'retbuflen', 'Receives the number of decoded binary bytes.', 'Принимает число декодированных двоичных байтов.')
rule(C, 'PQescapeStringConn', 'error', 'Receives whether escaping encountered invalid input for the connection encoding.', 'Принимает признак некорректного ввода для кодировки соединения при экранировании.')
rule(C, 'PQgetCopyData', 'buffer', 'Receives the next COPY data block returned by PostgreSQL.', 'Принимает очередной блок данных COPY от PostgreSQL.')
rule(C, 'PQgetCopyData', 'async', 'Whether to return immediately when no COPY data block is available.', 'Признак немедленного возврата, если блок данных COPY пока недоступен.')
rule(C, r'PQget(?:line|lineAsync)', 'buffer', 'Destination buffer for text received from a COPY stream.', 'Целевой буфер для текста, полученного из потока COPY.')
rule(C, r'PQget(?:line|lineAsync)', 'length|bufsize', 'Capacity of the COPY input destination buffer in bytes.', 'Вместимость целевого буфера приёма COPY в байтах.')
rule(C, r'PQput(?:CopyData|nbytes)', 'buffer', 'Source bytes to send in the COPY stream.', 'Исходные байты для отправки в потоке COPY.')
rule(C, 'PQputCopyEnd', 'errormsg', 'Error message to report when aborting COPY; absence indicates normal completion.', 'Сообщение об ошибке при прерывании COPY; отсутствие сообщения означает нормальное завершение.')
rule(C, 'PQsetvalue', 'value', 'New contents of the selected result cell; NULL denotes SQL NULL.', 'Новое содержимое выбранной ячейки результата; NULL означает SQL NULL.')
rule(C, 'PQsetvalue', 'len', 'Length in bytes of the supplied result-cell contents.', 'Длина переданного содержимого ячейки результата в байтах.')
rule(C, r'lo_.*', 'fd', 'Open PostgreSQL large-object descriptor within the connection.', 'Дескриптор открытого большого объекта PostgreSQL в рамках соединения.')
rule(C, r'lo_(?:open|creat)', 'mode', 'Large-object access flags selecting read and/or write access.', 'Флаги доступа к большому объекту, выбирающие чтение и/или запись.')
rule(C, 'lo_read', 'buf', 'Destination for bytes read from the large object.', 'Место записи байтов, прочитанных из большого объекта.')
rule(C, 'lo_write', 'buf', 'Source bytes to write to the large object.', 'Исходные байты для записи в большой объект.')
rule(C, r'lo_(?:read|write)', 'len', 'Maximum number of bytes to transfer in this large-object read/write operation.', 'Максимальное число байтов для передачи при чтении или записи большого объекта.')
rule(C, r'lo_truncate(?:64)?', 'len', 'New large-object length in bytes.', 'Новая длина большого объекта в байтах.')
rule(C, r'lo_lseek(?:64)?', 'offset', 'Byte displacement for repositioning the large-object cursor.', 'Смещение в байтах для перемещения курсора большого объекта.')
rule(C, r'lo_lseek(?:64)?', 'whence', 'Reference point for the byte displacement: beginning, current position or end.', 'Точка отсчёта смещения: начало, текущая позиция или конец.')
rule(C, r'PQ(?:freemem)', 'ptr', 'Memory returned by libpq that is now being released.', 'Память, ранее возвращённая libpq и теперь освобождаемая.')
mapping(C, 'PQsocketPoll', {
    'sock': ('Connection socket whose readiness is checked.', 'Сокет соединения, готовность которого проверяется.'),
    'forRead': ('Whether to wait for readable socket data.', 'Признак ожидания готовности сокета к чтению.'),
    'forWrite': ('Whether to wait for socket write readiness.', 'Признак ожидания готовности сокета к записи.'),
    'end_time': ('Absolute timeout in the microsecond time representation returned by PQgetCurrentTimeUSec.', 'Абсолютный срок ожидания в микросекундном представлении времени, возвращаемом PQgetCurrentTimeUSec.'),
})

# HDF5 asynchronous and connector/driver APIs retain the same data model as
# their synchronous operations; a HDF5 path is not a host filesystem path.
C = 'scientific_formats:hdf5'
mapping(C, r'H5.*', {
    'attr_name|old_attr_name': ('Name of the HDF5 attribute on the selected object.', 'Имя атрибута HDF5 у выбранного объекта.'),
    'new_attr_name': ('New name to assign to the HDF5 attribute.', 'Новое имя атрибута HDF5.'),
    'obj_name|group_name': ('Object/group path within the HDF5 file, resolved from the supplied location.', 'Путь объекта или группы внутри файла HDF5, разрешаемый от переданного местоположения.'),
    'idx_type': ('HDF5 index used for selection, such as name order or creation order.', 'Индекс HDF5 для выбора, например по имени или по порядку создания.'),
    'order': ('Traversal order for the selected HDF5 index or event request list.', 'Порядок обхода выбранного индекса HDF5 или списка запросов событий.'),
    'n': ('Position of the requested entry within the selected HDF5 index and traversal order.', 'Позиция запрошенного элемента в выбранном индексе HDF5 и порядке обхода.'),
    'exists': ('Receives whether the requested HDF5 link or attribute exists.', 'Принимает признак существования запрошенной ссылки или атрибута HDF5.'),
    'mem_space_id|mem_space_ids|mem_spaces': ('Memory dataspace selection, or one selection per transferred dataset/region, describing how elements are laid out in application memory.', 'Выборка пространства данных в памяти либо по одной выборке на набор данных или область; описывает расположение элементов в памяти приложения.'),
    'file_space_id|file_space_ids|file_spaces': ('File dataspace selection, or one selection per transferred dataset/region, identifying the stored elements involved.', 'Выборка пространства данных файла либо по одной выборке на набор данных или область; определяет участвующие сохранённые элементы.'),
    'element_sizes': ('Per-selection element sizes in bytes, used to translate dataspace selections into byte transfers.', 'Размеры элементов каждой выборки в байтах для преобразования выборок пространства данных в передачу байтов.'),
    'offsets': ('Per-selection base byte addresses in the file.', 'Базовые байтовые адреса каждой выборки в файле.'),
    'addrs': ('File byte address for each vector transfer entry.', 'Байтовый адрес в файле для каждого элемента векторной передачи.'),
    'sizes': ('Byte length of each vector transfer entry.', 'Длина каждого элемента векторной передачи в байтах.'),
    'ginfo': ('Receives HDF5 group information, including link count and storage/index details.', 'Принимает сведения о группе HDF5, включая число ссылок и характеристики хранения и индексов.'),
    'oinfo': ('Receives the requested HDF5 object metadata fields.', 'Принимает запрошенные поля метаданных объекта HDF5.'),
    'fields': ('Bit mask selecting which HDF5 object metadata fields to retrieve.', 'Битовая маска полей метаданных объекта HDF5, которые следует получить.'),
    'ref_ptr': ('HDF5 object, region or attribute reference identifying the target to open.', 'Ссылка HDF5 на объект, область или атрибут, определяющая открываемую цель.'),
    'src_id': ('Source HDF5 datatype identifier for the conversion.', 'Идентификатор исходного типа данных HDF5 для преобразования.'),
    'dst_id': ('Destination HDF5 datatype identifier for the conversion.', 'Идентификатор целевого типа данных HDF5 для преобразования.'),
    'src_loc_id|cur_loc_id': ('HDF5 location from which the source object/link name is resolved.', 'Местоположение HDF5, от которого разрешается имя исходного объекта или ссылки.'),
    'dst_loc_id|new_loc_id': ('HDF5 location under which the destination object/link name is resolved.', 'Местоположение HDF5, относительно которого разрешается имя целевого объекта или ссылки.'),
    'src_name|cur_name': ('Source object/link path relative to its HDF5 location.', 'Путь исходного объекта или ссылки относительно его местоположения HDF5.'),
    'dst_name': ('Destination object path relative to the destination HDF5 location.', 'Путь целевого объекта относительно целевого местоположения HDF5.'),
    'link_target': ('HDF5 path stored as the target of the new soft link.', 'Путь HDF5, сохраняемый как цель новой мягкой ссылки.'),
    'link_name': ('Name/path under which the new HDF5 link is created.', 'Имя или путь, по которому создаётся новая ссылка HDF5.'),
    'ocpypl_id': ('Object-copy property list selecting how HDF5 metadata and references are copied.', 'Список свойств копирования объекта, определяющий перенос метаданных и ссылок HDF5.'),
    'obj_id': ('Identifier of the HDF5 object whose attributes or links are examined.', 'Идентификатор объекта HDF5, атрибуты или ссылки которого исследуются.'),
    'file_id|fid': ('Identifier of the open HDF5 file whose format or driver state is accessed.', 'Идентификатор открытого файла HDF5, формат или состояние драйвера которого используется.'),
    'did': ('Dataset identifier whose chunk indexing strategy is queried.', 'Идентификатор набора данных, способ индексации блоков которого запрашивается.'),
    'access_plist|fapl': ('File-access property list selecting the driver and file-opening behaviour.', 'Список свойств доступа к файлу, выбирающий драйвер и режим открытия.'),
})
rule(C, 'H5Dget_chunk_index_type', 'idx_type', 'Receives the chunk-index representation used by the dataset.', 'Принимает представление индекса блоков, используемое набором данных.')
rule(C, r'H5(?:D|FD|VLdataset).*(?:read|write).*', 'count', 'Number of datasets, regions or vector entries described by the parallel transfer arrays.', 'Число наборов данных, областей или элементов вектора, описанных параллельными массивами передачи.')
rule(C, r'H5(?:A|D|FD|VLattr|VLdataset|VLblob).*read.*|H5VLblob_get', 'buf|bufs', 'Destination memory receiving the selected HDF5 data; multi-transfer forms provide one destination per entry.', 'Целевая память для выбранных данных HDF5; формы с несколькими передачами задают отдельное место для каждого элемента.')
rule(C, r'H5(?:A|D|FD|VLattr|VLdataset|VLblob).*write.*|H5VLblob_put', 'buf|bufs', 'Source memory containing the HDF5 data to store; multi-transfer forms provide one source per entry.', 'Исходная память с данными HDF5 для сохранения; формы с несколькими передачами задают отдельный источник для каждого элемента.')
rule(C, r'H5Dset_extent_async', 'size', 'New extent of every dataset dimension, expressed as element counts.', 'Новая протяжённость каждого измерения набора данных в элементах.')
rule(C, r'H5(?:Arename|Arename_by_name).*', 'old_name', 'Current name of the HDF5 attribute being renamed.', 'Текущее имя переименовываемого атрибута HDF5.')
rule(C, r'H5(?:Arename|Arename_by_name).*', 'new_name', 'Replacement name for the HDF5 attribute.', 'Новое имя атрибута HDF5.')
rule(C, r'H5Lcreate_hard_async', 'new_name', 'Name/path of the new hard link at the destination HDF5 location.', 'Имя или путь новой жёсткой ссылки в целевом местоположении HDF5.')
rule(C, r'H5(?:A|D|G|L|M|O|T|VLattr|VLdataset|VLgroup|VLlink|VLobject|VLdatatype).*', 'name', 'HDF5 object, attribute or link name/path selected within the supplied HDF5 location.', 'Имя или путь объекта, атрибута либо ссылки HDF5 в переданном местоположении HDF5.')
rule(C, r'H5F(?:D)?(?:open|delete|create).*|H5VLfile_(?:open|create)', 'name', 'Name of the HDF5 file passed to the selected file driver or connector.', 'Имя файла HDF5, передаваемое выбранному драйверу или коннектору файлов.')
mapping(C, r'H5FD.*', {
    'type|types': ('HDF5 memory-allocation category, or one category per vector entry, selecting the file address space used by the driver.', 'Категория выделения памяти HDF5 либо по одной категории на элемент вектора, выбирающая адресное пространство файла у драйвера.'),
    'addr': ('Byte address in the driver file address space.', 'Байтовый адрес в адресном пространстве файла драйвера.'),
    'size': ('Length of the file region or transfer in bytes.', 'Длина области файла или передачи в байтах.'),
    'closing': ('Whether the flush/truncation is performed as part of closing the file.', 'Признак выполнения сброса или усечения при закрытии файла.'),
    'eoa': ('New end-of-address allocation marker for the selected file memory category.', 'Новый маркер конца выделенного адресного пространства для выбранной категории памяти файла.'),
    'maxaddr': ('Largest file address the driver may use.', 'Наибольший адрес файла, который может использовать драйвер.'),
    'rw': ('Whether to request an exclusive write lock rather than a shared read lock.', 'Признак запроса исключительной блокировки для записи вместо совместной блокировки для чтения.'),
    'driver_name': ('Registered virtual-file-driver name to look up.', 'Имя зарегистрированного виртуального файлового драйвера для поиска.'),
    'driver_value': ('Registered numeric virtual-file-driver class identifier to look up.', 'Зарегистрированный числовой идентификатор класса виртуального файлового драйвера для поиска.'),
    'driver_id': ('HDF5 identifier of the virtual file driver being unregistered.', 'Идентификатор HDF5 виртуального файлового драйвера, регистрация которого удаляется.'),
    'cls': ('Virtual-file-driver class descriptor with its capability flags and file-operation callbacks.', 'Описание класса виртуального файлового драйвера с флагами возможностей и обработчиками файловых операций.'),
    'op_code': ('Driver control-operation code determining the input and output contract.', 'Код управляющей операции драйвера, определяющий договор входных и выходных данных.'),
    'input': ('Control-operation input data interpreted by the driver according to op_code.', 'Входные данные управляющей операции, трактуемые драйвером согласно op_code.'),
    'output': ('Receives control-operation output according to the selected driver and op_code.', 'Принимает выходные данные управляющей операции согласно выбранному драйверу и op_code.'),
    'file_handle': ('Receives the underlying driver-specific file handle.', 'Принимает лежащий в основе файловый дескриптор конкретного драйвера.'),
})
rule(C, 'H5FDquery', 'flags', 'Receives the capability flags supported by the virtual file driver.', 'Принимает флаги возможностей виртуального файлового драйвера.')
rule(C, 'H5FDctl', 'flags', 'Control-operation dispatch flags for the virtual file driver.', 'Флаги передачи управляющей операции виртуальному файловому драйверу.')
rule(C, r'H5(?:F|FD|VLfile).*(?:open|create).*', 'flags', 'HDF5 file-opening/creation flags, such as access mode, truncation or exclusive creation.', 'Флаги открытия или создания файла HDF5: режим доступа, усечение или исключительное создание.')
rule(C, 'H5Fflush_async', 'scope', 'Whether to flush the selected file only or the associated global file hierarchy.', 'Область сброса: только выбранный файл либо связанная глобальная иерархия файлов.')
mapping(C, r'H5ES.*', {
    'requests': ('Receives the asynchronous request tokens stored in the event set.', 'Принимает токены асинхронных запросов, хранящихся в наборе событий.'),
    'request': ('Asynchronous connector request token to insert into the event set.', 'Токен асинхронного запроса коннектора для вставки в набор событий.'),
    'connector_ids': ('Receives the VOL connector identifier corresponding to each returned request.', 'Принимает идентификатор VOL-коннектора для каждого возвращённого запроса.'),
    'array_len': ('Capacity of the caller-provided request and connector-ID arrays.', 'Вместимость предоставленных массивов запросов и ID коннекторов.'),
    'count': ('Receives the number of request entries returned.', 'Принимает число возвращённых записей запросов.'),
})
rule(C, 'H5Epush2', 'err_stack', 'Error-stack identifier to which the new HDF5 error record is added.', 'Идентификатор стека ошибок, в который добавляется новая запись ошибки HDF5.')
rule(C, 'H5Literate_async', 'group_id', 'Group identifier whose links are traversed.', 'Идентификатор группы, ссылки которой обходятся.')
rule(C, 'H5Literate_async', 'idx_p', 'Starting link-index position, updated with the continuation position after iteration.', 'Начальная позиция индекса ссылок, обновляемая позицией продолжения после обхода.')
rule(C, 'H5Literate_async', 'op', 'Callback invoked for each visited HDF5 link.', 'Обработчик, вызываемый для каждой посещённой ссылки HDF5.')
rule(C, 'H5Literate_async', 'op_data', 'Application context passed to the link-iteration callback.', 'Контекст приложения, передаваемый обработчику обхода ссылок.')
rule(C, 'H5Lunpack_elink_val', 'obj_path', 'Receives the object path stored inside the external HDF5 link.', 'Принимает путь объекта, сохранённый во внешней ссылке HDF5.')
rule(C, r'H5M(?:get|put)_async', 'key', 'Map key encoded according to the supplied HDF5 key datatype.', 'Ключ карты в представлении, заданном переданным типом данных ключа HDF5.')
rule(C, 'H5Mget_async', 'value', 'Destination for the map value found for the supplied key.', 'Место записи значения карты, найденного по переданному ключу.')
rule(C, 'H5Mput_async', 'value', 'Map value to associate with the supplied key.', 'Значение карты, связываемое с переданным ключом.')
rule(C, 'H5Pget_vlen_mem_manager', 'free_func', 'Receives the callback configured to release variable-length data storage.', 'Принимает обработчик, настроенный для освобождения памяти данных переменной длины.')
rule(C, 'H5Pget_vlen_mem_manager', 'free_info', 'Receives the application context associated with the variable-length-data free callback.', 'Принимает контекст приложения, связанный с обработчиком освобождения данных переменной длины.')
rule(C, r'H5TSmutex_.*', 'acquired', 'Receives whether the HDF5 global mutex was acquired.', 'Принимает признак захвата глобального мьютекса HDF5.')
rule(C, 'H5TSmutex_acquire', 'lock_count', 'Recursive lock count to restore while acquiring the global HDF5 mutex.', 'Число рекурсивных захватов, восстанавливаемое при захвате глобального мьютекса HDF5.')
rule(C, 'H5TSmutex_release', 'lock_count', 'Receives the recursive lock count released from the global HDF5 mutex.', 'Принимает число рекурсивных захватов, снятых с глобального мьютекса HDF5.')
rule(C, 'H5TSmutex_get_attempt_count', 'count', 'Receives the number of mutex-acquisition attempts.', 'Принимает число попыток захвата мьютекса.')
rule(C, r'H5VLattr_.*', 'attr', 'Connector-specific attribute object used for reading, writing or closing that HDF5 attribute.', 'Объект атрибута конкретного коннектора для чтения, записи или закрытия этого атрибута HDF5.')
rule(C, r'H5VLblob_.*', 'ctx', 'Connector-defined context for the binary-blob storage operation.', 'Контекст конкретного коннектора для операции хранения двоичного блока.')
rule(C, r'H5VLblob_.*', 'size', 'Size of the binary-blob transfer in bytes.', 'Размер передачи двоичного блока в байтах.')
rule(C, r'H5VLblob_(?:get|specific|optional)', 'blob_id', 'Connector-specific identifier of the stored binary blob.', 'Идентификатор сохранённого двоичного блока в формате коннектора.')
rule(C, 'H5VLblob_put', 'blob_id', 'Receives the connector-specific identifier assigned to the stored binary blob.', 'Принимает идентификатор, присвоенный коннектором сохранённому двоичному блоку.')

# DNS resolver contracts and POSIX-style networking adapters.
C = 'network_extra:cares'
mapping(C, r'ares_.*', {
    'abuf': ('Complete encoded DNS reply packet used to resolve labels and compression references.', 'Полный закодированный пакет DNS-ответа для разрешения меток и ссылок сжатия имён.'),
    'alen': ('Length of the encoded DNS reply packet in bytes.', 'Длина закодированного пакета DNS-ответа в байтах.'),
    'qbuf': ('Encoded DNS query packet to transmit.', 'Закодированный пакет DNS-запроса для передачи.'),
    'qlen': ('Length of the encoded DNS query packet in bytes.', 'Длина закодированного пакета DNS-запроса в байтах.'),
    'name': ('DNS name whose records or host addresses are requested.', 'DNS-имя, записи или адреса узла которого запрашиваются.'),
    'node': ('Host name or address text to resolve.', 'Имя узла или текстовый адрес для разрешения.'),
    'service': ('Service name or numeric port text used with the resolved address.', 'Имя сервиса или текстовый номер порта для разрешаемого адреса.'),
    'dnsclass': ('DNS question class, such as the Internet class IN.', 'Класс DNS-вопроса, например Internet IN.'),
    'type': ('DNS resource-record type requested by the question.', 'Тип ресурсной записи DNS, запрошенный вопросом.'),
    'id': ('Transaction identifier written into the DNS query header.', 'Идентификатор транзакции, записываемый в заголовок DNS-запроса.'),
    'rd': ('Whether to set the DNS recursion-desired flag.', 'Признак установки флага запроса рекурсии DNS.'),
    'max_udp_size': ('Maximum UDP DNS payload size advertised by the query.', 'Максимальный размер полезных данных DNS по UDP, объявляемый запросом.'),
    'family|af': ('Address family selecting IPv4 or IPv6 interpretation.', 'Семейство адресов, выбирающее трактовку IPv4 или IPv6.'),
    'encoded': ('Start of the DNS-encoded name or string inside the source packet.', 'Начало имени или строки в кодировании DNS внутри исходного пакета.'),
    'enclen': ('Receives the number of source-packet bytes consumed by the encoded name/string.', 'Принимает число байтов исходного пакета, занятых закодированным именем или строкой.'),
    's': ('Receives the allocated decoded DNS name or string.', 'Принимает выделенную декодированную строку или DNS-имя.'),
    'callback': ('Resolver callback invoked when the requested asynchronous operation completes or changes state.', 'Обработчик резолвера, вызываемый при завершении запрошенной асинхронной операции или изменении её состояния.'),
    'arg': ('Application context passed to the corresponding resolver callback.', 'Контекст приложения, передаваемый соответствующему обработчику резолвера.'),
    'local_dev_name': ('Local network-device name to bind outgoing DNS queries to.', 'Имя локального сетевого устройства для привязки исходящих DNS-запросов.'),
    'local_ip': ('Local IPv4 address used as the source of DNS queries.', 'Локальный IPv4-адрес источника DNS-запросов.'),
    'local_ip6': ('Local IPv6 address bytes used as the source of DNS queries.', 'Байты локального IPv6-адреса источника DNS-запросов.'),
    'sortstr': ('Address sort-list specification controlling the ordering of returned addresses.', 'Спецификация сортировки адресов, управляющая порядком возвращаемых адресов.'),
    'read_fd': ('Resolver socket reported ready for reading.', 'Сокет резолвера, сообщённый как готовый к чтению.'),
    'write_fd': ('Resolver socket reported ready for writing.', 'Сокет резолвера, сообщённый как готовый к записи.'),
    'socks': ('Array receiving the resolver sockets currently involved in pending queries.', 'Массив для сокетов резолвера, участвующих в ожидающих запросах.'),
    'code': ('c-ares error/status code whose description is requested.', 'Код ошибки или состояния c-ares, описание которого запрашивается.'),
    'version': ('Receives the numeric c-ares version identifier.', 'Принимает числовой идентификатор версии c-ares.'),
    'funcs': ('Custom socket-operation table used for DNS network I/O.', 'Пользовательская таблица операций сокетов для сетевого ввода-вывода DNS.'),
    'connectivity_manager': ('Android ConnectivityManager object used to obtain DNS/network configuration.', 'Объект Android ConnectivityManager для получения настроек DNS и сети.'),
    'jvm': ('Java VM through which Android/JNI DNS configuration is accessed.', 'Java VM для доступа к настройкам DNS через Android/JNI.'),
})
rule(C, r'ares_(?:create_query|mkquery)', 'buf', 'Receives the allocated encoded DNS query packet.', 'Принимает выделенный закодированный пакет DNS-запроса.')
rule(C, r'ares_parse_.*_reply(?:_ext)?', 'host|[a-z0-9]+_out', 'Receives the parsed DNS record list or host-address result of this reply type.', 'Принимает список разобранных DNS-записей или результат адресов узла для данного типа ответа.')
rule(C, r'ares_parse_(?:a|aaaa)_reply', 'addrttls', 'Array receiving resolved IP addresses with their DNS time-to-live values.', 'Массив для разрешённых IP-адресов вместе со значениями времени жизни DNS.')
rule(C, r'ares_(?:gethostbyaddr|parse_ptr_reply)', 'addr', 'Binary IP address whose reverse DNS/host information is requested.', 'Двоичный IP-адрес, для которого запрашиваются обратные DNS-сведения об узле.')
rule(C, 'ares_gethostbyname_file', 'host', 'Receives host/address information resolved from the local hosts file.', 'Принимает сведения об узле и адресах из локального файла hosts.')
rule(C, r'ares_get_servers.*', 'servers', 'Receives the configured DNS server-address list, including ports where requested.', 'Принимает список настроенных DNS-серверов, включая порты, если они запрошены.')
rule(C, r'ares_set_servers.*', 'servers', 'DNS server addresses, and optional ports, to install in the resolver configuration.', 'Адреса DNS-серверов и при необходимости порты для установки в настройки резолвера.')
rule(C, r'ares_(?:init_options|destroy_options|save_options)', 'options', 'Resolver options containing timeouts, retries, server/search-domain settings and callback configuration.', 'Настройки резолвера: тайм-ауты, повторы, серверы, домены поиска и обработчики.')
rule(C, 'ares_init_options', 'optmask', 'Mask identifying which fields of the supplied resolver options are valid.', 'Маска полей переданных настроек резолвера, содержащих действующие значения.')
rule(C, 'ares_save_options', 'optmask', 'Receives the mask of option fields populated by the resolver.', 'Принимает маску полей настроек, заполненных резолвером.')
rule(C, 'ares_fds', 'read_fds|write_fds', 'Receives the resolver sockets to monitor for the selected read/write readiness.', 'Принимает сокеты резолвера для наблюдения за выбранной готовностью чтения или записи.')
rule(C, 'ares_process', 'read_fds|write_fds', 'Socket readiness set returned by the event loop for pending DNS work.', 'Набор готовых сокетов, возвращённый циклом событий для ожидающей работы DNS.')
rule(C, 'ares_timeout', 'maxtv', 'Caller-imposed maximum wait interval used to cap the next resolver timeout.', 'Предельный интервал ожидания вызывающей стороны, ограничивающий следующий тайм-аут резолвера.')
rule(C, 'ares_timeout', 'tv', 'Destination timeval for the computed next resolver wait interval.', 'Место записи timeval с вычисленным интервалом ожидания резолвера.')
rule(C, 'ares_getnameinfo', 'sa', 'Socket address whose host and service names are requested.', 'Адрес сокета, для которого запрашиваются имена узла и сервиса.')
rule(C, 'ares_getnameinfo', 'flags', 'Name-information lookup flags controlling numeric names and required host/service resolution.', 'Флаги получения имён, управляющие числовыми формами и обязательным разрешением узла или сервиса.')
rule(C, 'ares_getaddrinfo', 'hints', 'Constraints on address resolution, including address family, socket type and protocol.', 'Ограничения разрешения адресов: семейство адресов, тип сокета и протокол.')
rule(C, r'ares_library_init.*', 'flags', 'Library-initialization flags selecting platform networking setup.', 'Флаги инициализации библиотеки для настройки сетевой поддержки платформы.')
rule(C, 'ares_library_init_mem', 'amalloc', 'Allocator callback used for c-ares-owned memory blocks.', 'Обработчик выделения блоков памяти c-ares.')
rule(C, 'ares_library_init_mem', 'afree', 'Callback used to release c-ares memory blocks.', 'Обработчик освобождения блоков памяти c-ares.')
rule(C, 'ares_library_init_mem', 'arealloc', 'Callback used to resize c-ares memory blocks.', 'Обработчик изменения размера блоков памяти c-ares.')
rule(C, 'ares_free_data', 'dataptr', 'c-ares result data being released.', 'Освобождаемые данные результата c-ares.')
rule(C, 'ares_free_hostent', 'host', 'Host-address result structure being released.', 'Освобождаемая структура результата адресов узла.')
rule(C, 'ares_freeaddrinfo', 'ai', 'Resolved address-information list being released.', 'Освобождаемый список разрешённых адресов.')
rule(C, 'ares_free_string', 'str', 'String allocated by c-ares and now being released.', 'Строка, выделенная c-ares и теперь освобождаемая.')

NET = r'control_extra:lwip|databases:hiredis|network_extra:libevent|network_extra:cares|systems:enet'
PREFIX = r'(?:lwip_|win32_|evutil_|ares_|enet_socket_)'
rule(NET, PREFIX+r'(?:accept|bind|connect|close|destroy|get_address|get_option|getpeername|getsockname|getsockopt|setsockopt|set_option|listen|recv.*|receive|send.*|shutdown|read|write|readv|writev|fcntl|ioctl|wait|socket_geterror)', 's|sock|socket|sockfd|fd', 'Socket descriptor on which the network operation is performed.', 'Дескриптор сокета, над которым выполняется сетевая операция.')
rule(NET, PREFIX+r'(?:recv|recvfrom|read|receive)', 'mem|buf|buffers', 'Destination memory for bytes received from the socket; vector forms contain the destination segments.', 'Целевая память для байтов, принимаемых из сокета; векторная форма содержит целевые участки.')
rule(NET, PREFIX+r'(?:send|sendto|write)', 'dataptr|buf|buffers', 'Source bytes to transmit through the socket; vector forms contain the source segments.', 'Исходные байты для передачи через сокет; векторная форма содержит исходные участки.')
rule(NET, PREFIX+r'(?:read|recv|recvfrom)', 'len', 'Maximum number of received bytes to store in the destination buffer.', 'Максимальное число принимаемых байтов для записи в целевой буфер.')
rule(NET, PREFIX+r'(?:send|sendto|write)', 'size|len', 'Number of source bytes to transmit.', 'Число исходных байтов для передачи.')
rule(NET, PREFIX+r'(?:recv.*|send.*)', 'flags', 'Socket message flags controlling this receive/send operation, such as peeking or nonblocking handling where supported.', 'Флаги сообщения сокета для этой операции приёма или отправки, например просмотра без извлечения или неблокирующей обработки, если они поддержаны.')
rule(NET, PREFIX+r'bind', 'name|addr|address', 'Local socket address to bind.', 'Локальный адрес для привязки сокета.')
rule(NET, PREFIX+r'connect', 'name|addr|address', 'Remote socket address to connect to.', 'Удалённый адрес для соединения.')
rule(NET, PREFIX+r'(?:sendto|send)', 'to|address', 'Destination address for the outgoing datagram.', 'Адрес назначения исходящей датаграммы.')
rule(NET, PREFIX+r'(?:accept|recvfrom|receive|getpeername|get_address|getsockname)', 'name|addr|address|from', 'Receives the peer, sender or local socket address queried by this operation.', 'Принимает адрес собеседника, отправителя или локальный адрес сокета, запрошенный этой операцией.')
rule(NET, PREFIX+r'(?:getsockopt|setsockopt)', 'level', 'Protocol layer at which the socket option is interpreted.', 'Уровень протокола, на котором трактуется параметр сокета.')
rule(NET, PREFIX+r'(?:getsockopt|setsockopt|get_option|set_option)', 'optname|option', 'Identifier of the socket option being queried or configured.', 'Идентификатор запрашиваемого или настраиваемого параметра сокета.')
rule(NET, PREFIX+r'(?:getsockopt|get_option)', 'optval|value', 'Destination receiving the selected socket-option value.', 'Место записи значения выбранного параметра сокета.')
rule(NET, PREFIX+r'(?:setsockopt|set_option)', 'optval|value', 'New value for the selected socket option.', 'Новое значение выбранного параметра сокета.')
rule(NET, PREFIX+r'getsockopt', 'optlen', 'On entry, capacity of option storage in bytes; receives the returned option length.', 'На входе — вместимость памяти параметра в байтах; принимает длину возвращённого значения.')
rule(NET, PREFIX+r'setsockopt', 'optlen', 'Size of the supplied socket-option value in bytes.', 'Размер переданного значения параметра сокета в байтах.')
rule(NET, PREFIX+r'(?:socket|create)', 'domain|af', 'Address family for the new socket, such as IPv4 or IPv6.', 'Семейство адресов нового сокета, например IPv4 или IPv6.')
rule(NET, PREFIX+r'(?:socket|create)', 'type', 'Socket communication type, such as stream or datagram.', 'Тип обмена сокета, например потоковый или датаграммный.')
rule(NET, PREFIX+r'socket', 'protocol', 'Protocol number selecting the transport within the chosen socket family/type.', 'Номер протокола, выбирающий транспорт в выбранном семействе и типе сокета.')
rule(NET, PREFIX+r'listen', 'backlog', 'Requested limit for pending connections on the listening socket.', 'Запрошенный предел ожидающих соединений слушающего сокета.')
rule(NET, PREFIX+r'shutdown', 'how', 'Which communication direction to disable: receiving, sending or both.', 'Отключаемое направление обмена: приём, передача или оба.')
rule(NET, PREFIX+r'poll', 'fds', 'Socket descriptor array with requested events and returned readiness flags.', 'Массив дескрипторов сокетов с запрошенными событиями и возвращаемыми флагами готовности.')
rule(NET, PREFIX+r'poll', 'timeout', 'Maximum polling wait in milliseconds, using the platform negative value for an indefinite wait.', 'Предельное ожидание опроса в миллисекундах; отрицательное значение платформы задаёт бесконечное ожидание.')
rule(NET, PREFIX+r'getaddrinfo', 'nodename|node', 'Host name or textual address to resolve.', 'Имя узла или текстовый адрес для разрешения.')
rule(NET, PREFIX+r'getaddrinfo', 'servname|service', 'Service name or numeric port text to combine with the resolved address.', 'Имя сервиса или текстовый номер порта для сочетания с разрешённым адресом.')
rule(NET, PREFIX+r'getaddrinfo', 'hints|hints_in', 'Constraints on returned addresses: family, socket type, protocol and lookup flags.', 'Ограничения возвращаемых адресов: семейство, тип сокета, протокол и флаги поиска.')
rule(NET, PREFIX+r'getaddrinfo', 'res', 'Receives the linked list of matching socket addresses and protocol information.', 'Принимает связанный список подходящих адресов сокетов и сведений о протоколе.')
rule(NET, PREFIX+r'freeaddrinfo', 'ai|res', 'Resolved socket-address list to release.', 'Освобождаемый список разрешённых адресов сокетов.')
rule(NET, PREFIX+r'inet_(?:ntop|pton|pton_scope)', 'af', 'Address family determining the IPv4 or IPv6 representation.', 'Семейство адресов, определяющее представление IPv4 или IPv6.')
rule(NET, PREFIX+r'inet_ntop', 'src', 'Binary network address to format as text.', 'Двоичный сетевой адрес для текстового форматирования.')
rule(NET, PREFIX+r'inet_ntop', 'dst', 'Destination buffer for the textual network address.', 'Целевой буфер для текстового сетевого адреса.')
rule(NET, PREFIX+r'inet_ntop', 'len|size', 'Capacity of the destination address-text buffer in bytes.', 'Вместимость целевого буфера текстового адреса в байтах.')
rule(NET, PREFIX+r'inet_(?:pton|pton_scope)', 'src', 'Textual IPv4/IPv6 address to parse.', 'Текстовый адрес IPv4/IPv6 для разбора.')
rule(NET, PREFIX+r'inet_(?:pton|pton_scope)', 'dst', 'Destination for the parsed binary IP address.', 'Место записи разобранного двоичного IP-адреса.')

C = 'network_extra:mdns'
mapping(C, r'mdns_.*', {
    'sock': ('UDP socket used for multicast DNS queries, responses or packet reception.', 'Сокет UDP для запросов, ответов или приёма пакетов multicast DNS.'),
    'query_id': ('DNS query transaction identifier used in outgoing packets or to select matching replies.', 'Идентификатор транзакции DNS-запроса в исходящих пакетах или для выбора соответствующих ответов.'),
    'record_type': ('DNS resource-record type of the question or answer.', 'Тип ресурсной записи DNS в вопросе или ответе.'),
    'rclass': ('DNS record class and any mDNS class flag bits used by the packet.', 'Класс записи DNS и используемые пакетом флаговые биты класса mDNS.'),
    'ttl': ('Record time to live in seconds; a goodbye record uses an expired lifetime.', 'Время жизни записи в секундах; запись goodbye задаёт истёкшее время жизни.'),
    'string_table': ('DNS name-compression table recording prior label offsets within the packet.', 'Таблица сжатия DNS-имён с позициями ранее записанных меток внутри пакета.'),
    'name': ('DNS service/host name to encode in the question or record.', 'DNS-имя сервиса или узла для кодирования в вопросе или записи.'),
    'answer': ('Primary DNS answer record, carrying its name, type and type-specific record data.', 'Основная запись DNS-ответа с именем, типом и данными соответствующего типа.'),
    'authority': ('Array of DNS records included in the authority section.', 'Массив DNS-записей раздела authority.'),
    'additional': ('Array of supplemental DNS records included in the additional section.', 'Массив дополнительных DNS-записей раздела additional.'),
    'record': ('DNS resource record with its name, type, class, lifetime and typed record payload.', 'Ресурсная запись DNS с именем, типом, классом, временем жизни и полезными данными соответствующего типа.'),
    'record_count': ('Number of resource-record descriptors in the supplied array.', 'Число описаний ресурсных записей в переданном массиве.'),
    'callback': ('Callback invoked for DNS questions/resource records found in received packets.', 'Обработчик вопросов и ресурсных записей DNS, найденных в принятых пакетах.'),
    'address': ('Destination socket address for the unicast DNS packet.', 'Адрес сокета назначения для одноадресного DNS-пакета.'),
    'saddr': ('Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS.', 'Локальный адрес сокета IPv4/IPv6, выбирающий интерфейс и адрес multicast DNS.'),
    'strbuffer': ('Destination scratch buffer for an expanded DNS name from the record.', 'Целевой рабочий буфер для развёрнутого DNS-имени из записи.'),
    'rawdata': ('Raw DNS packet bytes containing the encoded label sequence.', 'Исходные байты DNS-пакета с закодированной последовательностью меток.'),
    'buffer_lhs|buffer_rhs': ('One of the DNS packets containing the encoded name being compared.', 'Один из DNS-пакетов с закодированным сравниваемым именем.'),
    'size_lhs|size_rhs': ('Available byte size of the corresponding DNS packet.', 'Доступный размер соответствующего DNS-пакета в байтах.'),
    'ofs_lhs|ofs_rhs': ('Position of the corresponding encoded DNS name, advanced while comparing its labels.', 'Позиция соответствующего закодированного DNS-имени, продвигаемая при сравнении его меток.'),
    'ref_offset': ('Packet-relative byte offset of the DNS name reused by a compression reference.', 'Байтовое смещение DNS-имени от начала пакета, используемого ссылкой сжатия.'),
    'first_length': ('Length in bytes of the first name component used in the compression-table lookup.', 'Длина в байтах первого компонента имени для поиска в таблице сжатия.'),
    'total_length': ('Total byte length of the name considered for compression-table reuse.', 'Полная длина имени в байтах для поиска возможности повторного использования в таблице сжатия.'),
})
rule(C, 'mdns_record_parse_txt', 'records', 'Destination array receiving the parsed TXT key/value fields.', 'Целевой массив для разобранных полей ключ/значение TXT.')
rule(C, 'mdns_record_parse_txt', 'capacity', 'Capacity of the destination TXT-field array, measured in record entries.', 'Вместимость целевого массива полей TXT в записях.')
rule(C, 'mdns_string_table_find', 'capacity', 'Byte bound of the encoded DNS packet examined while looking for an existing name-compression suffix.', 'Байтовая граница закодированного DNS-пакета, просматриваемого при поиске уже сохранённого суффикса сжатия имени.')
rule(C, r'mdns_record_parse_(?:a|aaaa)', 'addr', 'Receives the IPv4/IPv6 address decoded from the DNS record.', 'Принимает адрес IPv4/IPv6, декодированный из DNS-записи.')
rule(C, 'mdns_records_parse', 'records', 'Number of DNS records to parse in the current packet section.', 'Число DNS-записей для разбора в текущем разделе пакета.')
rule(C, 'mdns_records_parse', 'type', 'DNS packet section whose entries are being parsed: question, answer, authority or additional.', 'Разбираемый раздел DNS-пакета: question, answer, authority или additional.')
rule(C, 'mdns_records_parse', 'from', 'Sender socket address supplied to callbacks for this received DNS packet.', 'Адрес сокета отправителя, передаваемый обработчикам принятого DNS-пакета.')
rule(C, 'mdns_records_parse', 'addrlen', 'Size of the sender socket-address structure in bytes.', 'Размер структуры адреса сокета отправителя в байтах.')
rule(C, r'mdns_(?:answer_add_txt_record|answer_get_record_count)', 'records', 'Source array of DNS resource-record descriptors.', 'Исходный массив описаний ресурсных записей DNS.')
rule(C, r'mdns_(?:.*send|.*recv|.*listen|.*multicast.*|query_answer_unicast|answer_add_.*|string_make|record_parse_.*|string_extract|records_parse|string_skip|string_table_find)', 'buffer', 'DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet.', 'Буфер DNS-пакета этой операции: закодированный ввод для разбора или отправки либо рабочая память для приёма или построения пакета.')
rule(C, r'mdns_.*', 'capacity', 'Available destination/work-buffer capacity in bytes.', 'Доступная вместимость целевого или рабочего буфера в байтах.')
rule(C, r'mdns_.*', 'size', 'Available length of the encoded DNS packet in bytes.', 'Доступная длина закодированного DNS-пакета в байтах.')
rule(C, r'mdns_record_parse_.*', 'length', 'Byte length of the record data at the supplied packet offset.', 'Длина данных записи в байтах по переданному смещению в пакете.')
rule(C, r'mdns_(?:query_send|string_make|string_find)', 'length', 'Length of the supplied DNS name/text in bytes.', 'Длина переданного DNS-имени или текста в байтах.')
rule(C, r'mdns_(?:record_parse_.*|records_parse|string_extract|string_skip|string_find|get_next_substring|string_table_add)', 'offset', 'Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed.', 'Байтовая позиция в переданном пакете или имени; форма с указателем продвигается по мере чтения закодированного содержимого.')
rule(C, r'mdns_(?:answer_add_.*|string_make(?:_ref)?)', 'data', 'Current destination cursor within the DNS packet where the next encoded field is written.', 'Текущая позиция записи в DNS-пакете для следующего закодированного поля.')
rule(C, 'mdns_multiquery_send', 'query', 'Array of DNS questions, each giving a record type and name.', 'Массив DNS-вопросов с типом записи и именем в каждом элементе.')
rule(C, 'mdns_multiquery_send', 'count', 'Number of DNS questions in the query array.', 'Число DNS-вопросов в массиве запросов.')
rule(C, 'mdns_query_send', 'type', 'DNS resource-record type to request.', 'Запрашиваемый тип ресурсной записи DNS.')
rule(C, r'mdns_hton[sl]', 'data', 'Destination address for the integer encoded in network byte order.', 'Целевой адрес для целого числа в сетевом порядке байтов.')
rule(C, r'mdns_hton[sl]', 'val', 'Host-order integer to store in network byte order.', 'Целое в порядке байтов узла для записи в сетевом порядке байтов.')
rule(C, r'mdns_ntoh[sl]', 'data', 'Source address of an integer encoded in network byte order.', 'Исходный адрес целого числа в сетевом порядке байтов.')
rule(C, 'mdns_is_string_ref', 'val', 'DNS label-leading byte tested for the compressed-name reference marker.', 'Начальный байт DNS-метки для проверки признака ссылки сжатого имени.')
rule(C, 'mdns_string_find', 'c', 'Character to find in the supplied DNS-name text.', 'Искомый символ в переданном тексте DNS-имени.')

C = 'storage_extra:littlefs'
mapping(C, r'lfs_.*', {
    'config|cfg': ('Filesystem/block-device configuration with read/program/erase/sync callbacks, geometry and cache settings.', 'Настройки файловой системы и блочного устройства: обработчики чтения, записи, стирания и синхронизации, геометрия и кэши.'),
    'flags': ('File-open mode flags selecting read/write access and creation, truncation or append behaviour.', 'Флаги открытия файла для доступа на чтение или запись, создания, усечения либо добавления.'),
    'info': ('Receives file or directory-entry metadata: name, kind and file size.', 'Принимает метаданные файла или элемента каталога: имя, вид и размер файла.'),
    'fsinfo': ('Receives filesystem format/version and block geometry information.', 'Принимает сведения о формате, версии и геометрии блоков файловой системы.'),
    'type': ('Application-defined attribute type identifier attached to the file/directory.', 'Определяемый приложением идентификатор типа атрибута файла или каталога.'),
    'oldpath': ('Existing filesystem path to rename.', 'Существующий путь файловой системы для переименования.'),
    'newpath': ('Destination filesystem path after the rename.', 'Целевой путь файловой системы после переименования.'),
    'alignment': ('Alignment boundary used to round the integer up or down.', 'Граница выравнивания для округления целого вверх или вниз.'),
    'block_count': ('New total number of filesystem blocks exposed by the underlying device.', 'Новое общее число блоков файловой системы на устройстве.'),
    'crc': ('Current CRC accumulator to update with the supplied bytes.', 'Текущий накопитель CRC для обновления переданными байтами.'),
})
rule(C, 'lfs_file_opencfg', 'config', 'Per-file configuration containing its cache buffer and custom attributes.', 'Индивидуальные настройки файла с буфером кэша и пользовательскими атрибутами.')
rule(C, r'lfs_(?:file_read|getattr)', 'buffer', 'Destination for bytes read from the file or its attribute.', 'Место записи байтов, прочитанных из файла или его атрибута.')
rule(C, r'lfs_(?:file_write|setattr|crc)', 'buffer', 'Source bytes to write or include in the checksum.', 'Исходные байты для записи либо включения в контрольную сумму.')
rule(C, r'lfs_(?:file_read|file_write|getattr|setattr|crc)', 'size', 'Number of bytes to transfer, or destination capacity for a read.', 'Число передаваемых байтов либо вместимость назначения при чтении.')
rule(C, 'lfs_file_truncate', 'size', 'New file length in bytes.', 'Новая длина файла в байтах.')
rule(C, 'lfs_file_seek', 'off', 'Byte displacement relative to the origin selected by whence.', 'Смещение в байтах относительно точки отсчёта whence.')
rule(C, 'lfs_file_seek', 'whence', 'Seek origin: beginning of file, current position or end.', 'Точка отсчёта перемещения: начало файла, текущая позиция или конец.')
rule(C, 'lfs_dir_seek', 'off', 'Directory position previously obtained from the directory cursor.', 'Позиция каталога, ранее полученная от курсора каталога.')
rule(C, 'lfs_fs_traverse', 'cb', 'Callback invoked for each allocated filesystem block.', 'Обработчик, вызываемый для каждого занятого блока файловой системы.')
rule(C, 'lfs_fs_traverse', 'data', 'Application context passed to the allocated-block traversal callback.', 'Контекст приложения для обработчика обхода занятых блоков.')
rule(C, r'lfs_(?:min|max|scmp)', 'a|b', 'One of the two integer values being compared.', 'Одно из двух сравниваемых целочисленных значений.')
rule(C, r'lfs_(?:aligndown|alignup|ctz|npw2|popc)', 'a', 'Integer whose alignment, power-of-two bound or bit properties are computed by this operation.', 'Целое, для которого эта операция вычисляет выравнивание, границу степени двойки или свойства битов.')
rule(C, r'lfs_(?:from|to)(?:le|be)32', 'a', '32-bit value converted between host order and the specified little/big-endian representation.', '32-битное значение для преобразования между порядком узла и указанным little/big-endian представлением.')
rule(C, 'lfs_malloc', 'size', 'Requested allocation size in bytes.', 'Запрошенный размер выделения памяти в байтах.')
rule(C, 'lfs_free', 'p', 'Allocated memory block to release.', 'Выделенный блок памяти для освобождения.')

C = 'systems:enet'
object_role(C, 'ENetPeer', 'Remote peer state: connection identifiers, reliable/unreliable channel sequences, packet queues and traffic statistics.', 'Состояние удалённого участника: идентификаторы соединения, последовательности надёжных и ненадёжных каналов, очереди пакетов и статистика обмена.')
object_role(C, 'ENetHost', 'Local ENet host containing its socket, peers, event queues and bandwidth/compression settings.', 'Локальный узел ENet с сокетом, участниками, очередями событий и настройками пропускной способности и сжатия.')
object_role(C, 'ENetChannel', 'Peer channel state with sequencing and pending reliable/unreliable incoming commands.', 'Состояние канала участника с нумерацией и ожидающими надёжными и ненадёжными входящими командами.')
object_role(C, 'ENetProtocol', 'Wire-protocol command header and command-specific fields being queued or acknowledged.', 'Заголовок команды сетевого протокола и её поля для постановки в очередь или подтверждения.')
object_role(C, 'ENetIncomingCommand', 'Queued received command with its packet and fragment/reassembly state.', 'Полученная команда в очереди с пакетом и состоянием фрагментов и сборки.')
object_role(C, 'ENetOutgoingCommand', 'Queued outgoing command with packet offsets, sequence numbers and retransmission state.', 'Исходящая команда в очереди со смещениями пакета, номерами последовательности и состоянием повторной передачи.')
mapping(C, r'enet_.*', {
    'bufferCount': ('Number of byte-buffer segments in the supplied buffer array.', 'Число участков байтов в переданном массиве буферов.'),
    'fragmentCount': ('Number of fragments belonging to the incoming command/packet.', 'Число фрагментов входящей команды или пакета.'),
    'commandNumber': ('ENet wire-protocol command code whose encoded size is requested.', 'Код команды сетевого протокола ENet, размер кодирования которой запрашивается.'),
    'rtt': ('Measured round-trip time used to update the peer packet-throttle decision.', 'Измеренное время кругового обмена для обновления решения об ограничении пакетов участника.'),
    'newTimeBase': ('New millisecond time value used as the ENet time origin.', 'Новое значение времени в миллисекундах, используемое как начало отсчёта ENet.'),
    'sentTime': ('Transmission timestamp from the received command, echoed in its acknowledgement.', 'Время передачи из полученной команды, возвращаемое в подтверждении.'),
})
rule(C, 'enet_peer_queue_incoming_command', 'data', 'Received packet payload bytes to associate with the queued command.', 'Принятые байты полезных данных пакета для связывания с командой в очереди.')
rule(C, 'enet_peer_queue_incoming_command', 'flags', 'Packet flags describing the reliability/fragment handling of the received data.', 'Флаги пакета, описывающие надёжность и обработку фрагментов принятых данных.')
rule(C, 'enet_peer_queue_outgoing_command', 'packet', 'Packet containing the payload referenced by this outgoing command.', 'Пакет с полезными данными, на которые ссылается исходящая команда.')
rule(C, 'enet_peer_queue_outgoing_command', 'offset', 'Byte offset of this command fragment within the packet payload.', 'Байтовое смещение фрагмента команды в полезных данных пакета.')
rule(C, 'enet_peer_queue_outgoing_command', 'length', 'Number of packet payload bytes assigned to this command fragment.', 'Число байтов полезных данных пакета в этом фрагменте команды.')
rule(C, 'enet_crc32', 'buffers', 'Byte-buffer segments whose concatenation is checksummed.', 'Участки байтов, последовательность которых включается в контрольную сумму.')
rule(C, r'enet_range_coder_.*', 'context', 'Range-coder compression model and working state.', 'Модель сжатия и рабочее состояние диапазонного кодировщика.')
rule(C, r'enet_range_coder_(?:decompress|compress)', 'inData', 'Source encoded/input bytes for this range-coder operation.', 'Исходные закодированные или входные байты для операции диапазонного кодировщика.')
rule(C, r'enet_range_coder_(?:decompress|compress)', 'inLimit', 'Maximum number of input bytes to consume.', 'Максимальное число потребляемых входных байтов.')
rule(C, r'enet_range_coder_(?:decompress|compress)', 'outData', 'Destination for the produced compressed or decompressed bytes.', 'Место записи произведённых сжатых или распакованных байтов.')
rule(C, r'enet_range_coder_(?:decompress|compress)', 'outLimit', 'Destination buffer capacity in bytes.', 'Вместимость целевого буфера в байтах.')
rule(C, r'enet_list_.*', 'list', 'Intrusive linked-list head whose membership is inspected or reset.', 'Головной узел интрузивного связанного списка, состав которого исследуется или сбрасывается.')
rule(C, r'enet_list_(?:insert|move|remove)', 'position', 'List iterator identifying the insertion position or the node to remove.', 'Итератор списка, определяющий место вставки либо удаляемый узел.')
rule(C, 'enet_list_insert', 'data', 'Intrusive list node to insert at the selected position.', 'Интрузивный узел списка для вставки в выбранную позицию.')
rule(C, 'enet_list_move', 'dataFirst|dataLast', 'First or last node delimiting the list range to move.', 'Первый или последний узел, ограничивающий перемещаемый участок списка.')
rule(C, 'enet_socket_wait', 'condition', 'Requested socket-readiness bits, updated with the readiness conditions that occurred.', 'Запрошенные биты готовности сокета, обновляемые фактически наступившими состояниями готовности.')
rule(C, r'enet_socket(?:_wait|set_select)', 'timeout', 'Maximum socket-readiness wait in milliseconds.', 'Максимальное ожидание готовности сокета в миллисекундах.')
rule(C, 'enet_socketset_select', 'maxSocket', 'Highest socket descriptor considered by the readiness scan.', 'Наибольший дескриптор сокета, учитываемый при проверке готовности.')
rule(C, 'enet_socketset_select', 'readSet|writeSet', 'Socket set to monitor for read/write readiness, updated to the ready subset.', 'Набор сокетов для наблюдения за готовностью чтения или записи, обновляемый готовым подмножеством.')
rule(C, 'enet_malloc', 'size', 'Requested memory allocation size in bytes.', 'Запрошенный размер выделяемой памяти в байтах.')
rule(C, 'enet_free', 'memory', 'Memory allocated by ENet to release.', 'Выделенная ENet память для освобождения.')

C = 'databases:hiredis'
mapping(C, r'redis.*', {
    'argc': ('Number of arguments in the Redis command vector, including the command name.', 'Число элементов вектора Redis-команды, включая имя команды.'),
    'argv': ('Redis command argument byte strings in protocol order, beginning with the command name.', 'Байтовые строки аргументов Redis-команды в порядке протокола, начиная с имени команды.'),
    'target': ('Receives the newly formatted Redis protocol command buffer.', 'Принимает сформированный буфер команды протокола Redis.'),
    'source_addr': ('Local source address to bind before connecting to Redis.', 'Локальный адрес источника для привязки перед соединением с Redis.'),
    'addr': ('Redis server host/address to connect to.', 'Узел или адрес сервера Redis для соединения.'),
    'fd': ('Socket descriptor used by the Redis connection or event adapter.', 'Дескриптор сокета соединения Redis или адаптера событий.'),
    'tv': ('Timeout interval represented as seconds plus microseconds for the Redis connection/event timer.', 'Интервал тайм-аута соединения Redis или таймера событий, представленный секундами и микросекундами.'),
    'options': ('Redis connection options: endpoint, connection flags, timeout and callback-related settings.', 'Параметры соединения Redis: адрес, флаги подключения, тайм-аут и настройки обработчиков.'),
    'interval': ('TCP keepalive probe interval in seconds.', 'Интервал контрольных сообщений TCP keepalive в секундах.'),
    'server_name': ('TLS server name used for certificate validation and server-name indication.', 'Имя сервера TLS для проверки сертификата и передачи server-name indication.'),
    'cacert_filename': ('Certificate-authority certificate file used to verify the Redis TLS peer.', 'Файл сертификатов удостоверяющих центров для проверки собеседника Redis TLS.'),
    'capath': ('Directory containing trusted certificate-authority certificates.', 'Каталог доверенных сертификатов удостоверяющих центров.'),
    'cert_filename': ('Client certificate file used for Redis TLS authentication.', 'Файл сертификата клиента для аутентификации Redis TLS.'),
    'private_key_filename': ('Private-key file corresponding to the client TLS certificate.', 'Файл закрытого ключа, соответствующего TLS-сертификату клиента.'),
    'redis_ssl_ctx': ('Redis TLS configuration context with certificate trust, client credentials and server-name settings.', 'Контекст настроек Redis TLS с доверием сертификатам, учётными данными клиента и именем сервера.'),
    'ssl': ('OpenSSL session object used to secure this Redis connection.', 'Объект сеанса OpenSSL для защиты этого соединения Redis.'),
    'done': ('Receives whether all pending Redis output has been written.', 'Принимает признак записи всех ожидающих исходящих данных Redis.'),
    'completed': ('Receives whether the asynchronous socket connection has completed.', 'Принимает признак завершения асинхронного соединения сокета.'),
})
rule(C, r'redisCreateSSLContext.*', 'options', 'TLS options containing CA trust, client certificate/key and server-name settings.', 'Настройки TLS с доверием удостоверяющим центрам, сертификатом и ключом клиента и именем сервера.')
rule(C, r'redisCreateSSLContext.*', 'error', 'Receives the reason TLS-context creation failed.', 'Принимает причину ошибки создания TLS-контекста.')
rule(C, 'redisSSLContextGetError', 'error', 'Redis TLS-context error code whose description is requested.', 'Код ошибки TLS-контекста Redis, описание которого запрашивается.')
rule(C, r'redis(?:AsyncFormattedCommand|AppendFormattedCommand)', 'cmd', 'Already RESP-formatted command bytes to queue or send.', 'Уже сформированные в RESP байты команды для очереди или отправки.')
rule(C, r'redis(?:AsyncFormattedCommand|AppendFormattedCommand)', 'len', 'Length of the RESP-formatted command in bytes.', 'Длина команды в формате RESP в байтах.')
rule(C, 'redisFreeCommand', 'cmd', 'Command buffer previously allocated by the Redis formatter.', 'Буфер команды, ранее выделенный форматировщиком Redis.')
rule(C, r'redis(?:GetReply|GetReplyFromReader|ReaderGetReply)', 'reply', 'Receives the parsed Redis RESP reply object.', 'Принимает разобранный объект ответа Redis RESP.')
rule(C, 'freeReplyObject', 'reply', 'Redis RESP reply tree, including nested arrays and string values, to release.', 'Дерево ответа Redis RESP, включая вложенные массивы и строковые значения, для освобождения.')
rule(C, r'redis(?:v)?AsyncCommand.*|redisAsyncFormattedCommand', 'fn', 'Completion callback invoked with the Redis reply for this command.', 'Обработчик завершения, вызываемый с ответом Redis на эту команду.')
rule(C, r'redisAsyncSetConnectCallback.*', 'fn', 'Callback notified when the asynchronous Redis connection succeeds or fails.', 'Обработчик уведомления об успехе или ошибке асинхронного подключения Redis.')
rule(C, 'redisAsyncSetDisconnectCallback', 'fn', 'Callback notified when the asynchronous Redis connection disconnects.', 'Обработчик уведомления об отключении асинхронного соединения Redis.')
rule(C, r'redis(?:Async)?SetPushCallback', 'fn', 'Handler for unsolicited RESP3 push messages from Redis.', 'Обработчик незапрошенных push-сообщений RESP3 от Redis.')
rule(C, 'redisReaderCreateWithFunctions', 'fn', 'Reply-object constructor/destructor callbacks used by the RESP parser.', 'Обработчики создания и уничтожения объектов ответа для разборщика RESP.')
rule(C, 'redisReaderFeed', 'buf', 'Next block of RESP wire bytes to feed to the reply parser.', 'Очередной блок сетевых байтов RESP для разборщика ответов.')
rule(C, 'redisReaderFeed', 'len', 'Number of RESP bytes supplied to the reply parser.', 'Число байтов RESP, переданных разборщику ответов.')
rule(C, 'redisNetRead', 'buf', 'Destination for raw bytes read from the Redis socket.', 'Место записи сырых байтов, прочитанных из сокета Redis.')
rule(C, 'redisNetRead', 'bufcap', 'Capacity of the socket-read destination buffer in bytes.', 'Вместимость целевого буфера чтения сокета в байтах.')
rule(C, r'redis(?:Context)?SetTcpUserTimeout', 'timeout', 'TCP user timeout in milliseconds for unacknowledged or unsent connection data.', 'TCP user timeout в миллисекундах для неподтверждённых или неотправленных данных соединения.')
rule(C, r'redisContextConnect.*', 'timeout', 'Maximum connection-establishment wait as a timeval interval.', 'Максимальное ожидание установления соединения как интервал timeval.')
rule(C, 'redisPollTick', 'timeout', 'Maximum event-poll wait in seconds.', 'Максимальное ожидание опроса событий в секундах.')
rule(C, r'redis(?:Ae|Libev|Libevent|Libhv|Libsdevent|Libuv|MacOS|Module)Attach', 'loop|base|event|runLoop|module_ctx', 'Host event-loop instance to which the asynchronous Redis connection is attached.', 'Экземпляр внешнего цикла событий, к которому подключается асинхронное соединение Redis.')
rule(C, 'redisLibevAttach', 'ac', 'Asynchronous Redis connection to register with the libev loop passed through EV_P_.', 'Асинхронное соединение Redis для регистрации в цикле libev, переданном через EV_P_.')
rule(C, r'redis(?:Ae|Libev|Libevent|Libhv|Libsdevent|Libuv|Module).*', 'mask|events|event|revents', 'Readiness/event bit mask reported by the host event loop for the Redis socket.', 'Битовая маска готовности или событий сокета Redis, сообщённая внешним циклом событий.')
rule(C, r'redis(?:Ae|Libev|Libevent|Libhv|Libsdevent|Libuv|Module).*', 'watcher|timer|handle|io|s|el|ctx', 'Event-loop watcher, timer or dispatch context associated with the Redis connection.', 'Наблюдатель, таймер или контекст диспетчеризации внешнего цикла событий, связанный с соединением Redis.')
rule(C, r'redis(?:Ivykis.*Event|LibeventHandler|Poll.*)|redis_source_.*', 'arg|data|source|user_data', 'Redis event-adapter state used to find the connection and its read/write/timer registrations.', 'Состояние адаптера событий Redis для доступа к соединению и его регистрациям чтения, записи и таймеров.')
rule(C, r'redis(?:Libevent|Libsdevent)Destroy', 'e', 'Event-adapter object containing the Redis connection and its registered event sources.', 'Объект адаптера событий с соединением Redis и зарегистрированными источниками событий.')
rule(C, 'redisLibsdeventTimeoutHandler', 'usec', 'Timer expiration timestamp in microseconds supplied by sd-event.', 'Метка срабатывания таймера в микросекундах, переданная sd-event.')
rule(C, 'redisLibeventUpdate', 'flag', 'Libevent read/write event flag whose registration is changed.', 'Флаг события чтения или записи libevent, регистрация которого изменяется.')
rule(C, 'redisLibeventUpdate', 'isRemove', 'Whether to remove the selected event registration instead of adding it.', 'Признак удаления выбранной регистрации события вместо её добавления.')
rule(C, 'redis_source_prepare', 'timeout_', 'Receives the GLib polling timeout required by the Redis event source.', 'Принимает тайм-аут опроса GLib, требуемый источником событий Redis.')
rule(C, 'redis_source_dispatch', 'callback', 'GLib source callback passed through the event dispatch interface.', 'Обработчик источника GLib, переданный интерфейсом диспетчеризации событий.')
rule(C, 'freeRedisRunLoop', 'redisRunLoop', 'macOS run-loop adapter for a Redis asynchronous connection to release.', 'Адаптер цикла macOS для асинхронного соединения Redis, подлежащий освобождению.')
rule(C, 'hiredisSetAllocators', 'ha', 'Allocation function table used for hiredis memory management.', 'Таблица функций выделения памяти для управления памятью hiredis.')
mapping(C, r'(?:hi_|sds_)(?:malloc|calloc|realloc|free)', {
    'size': ('Requested byte size of each allocated block or element.', 'Запрошенный размер блока или элемента в байтах.'),
    'nmemb': ('Number of zero-initialized elements to allocate.', 'Число выделяемых элементов с нулевой инициализацией.'),
    'ptr': ('Existing allocation to resize or release.', 'Существующий выделенный блок для изменения размера или освобождения.'),
})
mapping(C, r'dict.*', {
    'ht': ('Hash dictionary containing its key/value entries and hash/equality/ownership callbacks.', 'Хеш-словарь с парами ключ/значение и обработчиками хеширования, сравнения и управления памятью.'),
    'key': ('Dictionary key to insert, locate, replace or remove.', 'Ключ словаря для вставки, поиска, замены или удаления.'),
    'val': ('Value to associate with the dictionary key.', 'Значение для связывания с ключом словаря.'),
    'type': ('Dictionary operation table defining hashing, key comparison and key/value lifetime handling.', 'Таблица операций словаря для хеширования, сравнения ключей и управления временем жизни ключей и значений.'),
    'privDataPtr': ('Application context passed to dictionary operation callbacks.', 'Контекст приложения, передаваемый обработчикам операций словаря.'),
    'iter': ('Hash-table iterator retaining the current bucket and entry position.', 'Итератор хеш-таблицы, сохраняющий текущую корзину и позицию элемента.'),
    'size': ('Requested hash-table bucket capacity.', 'Запрошенная вместимость корзин хеш-таблицы.'),
    'buf': ('Key bytes whose hash is computed.', 'Байты ключа для вычисления хеша.'),
    'len': ('Number of key bytes included in the hash.', 'Число байтов ключа, включаемых в хеш.'),
})
mapping(C, r'ffc_.*', {
    'start': ('First character of the numeric text range to parse.', 'Первый символ диапазона числового текста для разбора.'),
    'end': ('One-past-end boundary of the numeric text range to parse.', 'Граница сразу после последнего символа диапазона числового текста для разбора.'),
    's': ('Source numeric text to parse.', 'Исходный числовой текст для разбора.'),
    'len': ('Length of the source numeric text in bytes.', 'Длина исходного числового текста в байтах.'),
    'out': ('Receives the parsed numeric value in the requested destination representation.', 'Принимает разобранное число в запрошенном целевом представлении.'),
    'base': ('Radix used for integer conversion.', 'Основание системы счисления для преобразования целого.'),
    'options': ('Numeric parsing options selecting permitted formats and conversion behaviour.', 'Параметры разбора чисел, выбирающие допустимые форматы и поведение преобразования.'),
    'outcome': ('Receives conversion status bits: success, invalid input or numeric out-of-range.', 'Принимает биты состояния преобразования: успех, некорректный ввод или выход числа за диапазон.'),
})
mapping(C, r'sds.*', {
    'argc': ('Number of strings to join or argument slots produced by splitting, according to this operation.', 'Число объединяемых строк либо число аргументов, полученных разбиением, согласно этой операции.'),
    'argv': ('Array of strings to join into one SDS string.', 'Массив строк для объединения в одну строку SDS.'),
    'sep': ('Separator text inserted between strings or used to split the source text.', 'Текст разделителя для вставки между строками или разбиения исходного текста.'),
    't|init': ('Source text/bytes used to initialize, append to or replace the SDS contents.', 'Исходный текст или байты для инициализации, добавления либо замены содержимого SDS.'),
    'len': ('Byte length of the source text or requested resulting string size.', 'Длина исходного текста в байтах либо запрошенный размер результирующей строки.'),
    'count': ('Number of strings in the split result, read for freeing or returned by splitting.', 'Число строк результата разбиения: читается при освобождении либо выдаётся при разбиении.'),
    'line': ('Command-like text to tokenize into an argument vector, honoring quotes and escapes.', 'Текст команды для разбиения на вектор аргументов с учётом кавычек и экранирования.'),
    'p': ('Source bytes to append using an escaped printable representation.', 'Исходные байты для добавления в экранированном печатном представлении.'),
    's': ('Source text to split into substrings.', 'Исходный текст для разбиения на подстроки.'),
    'cset': ('Set of characters to remove from both ends of the string.', 'Набор символов для удаления с обоих концов строки.'),
    'value': ('Signed integer value to render as decimal text.', 'Знаковое целое для представления десятичным текстом.'),
    'incr|inc': ('Increase applied to the stored string length after writing bytes directly.', 'Изменение сохранённой длины строки после прямой записи байтов.'),
    'addlen': ('Additional byte capacity to reserve beyond the current string length.', 'Дополнительная вместимость в байтах сверх текущей длины строки.'),
    'newlen': ('New stored length or allocation capacity, selected by the SDS metadata operation.', 'Новая сохраняемая длина либо вместимость выделенной памяти согласно операции метаданных SDS.'),
    'start|end': ('Inclusive start/end index of the retained substring; negative indices count from the end.', 'Включительный начальный или конечный индекс сохраняемой подстроки; отрицательные индексы отсчитываются от конца.'),
    'from|to': ('Parallel source/replacement character table for in-place character mapping.', 'Соответствующие таблицы исходных и заменяющих символов для замены на месте.'),
    'setlen': ('Number of character mappings in the parallel from/to tables.', 'Число соответствий символов в параллельных таблицах from/to.'),
})
rule(C, r'c99_v?snprintf', 'size', 'Capacity of the formatted-output buffer in bytes, including terminator space.', 'Вместимость буфера форматированного вывода в байтах, включая место для завершающего нуля.')

C = 'base:sqlite3'
rule(C, r'sqlite3_bind_(?:blob.*|double|int.*|null|pointer|text.*|value|zeroblob.*|parameter_name)', 'i|arg2', 'One-based SQL parameter index in the prepared statement.', 'Индекс SQL-параметра подготовленного оператора, начиная с единицы.')
rule(C, r'sqlite3_bind_(?:blob.*|text.*)', 'zData', 'Text or binary value to bind to the selected SQL parameter.', 'Текстовое или двоичное значение для связывания с выбранным SQL-параметром.')
rule(C, r'sqlite3_bind_(?:blob.*|text.*|zeroblob.*)', 'n|nData', 'Byte length of the value or zero-filled blob being bound; text APIs also define a negative-length terminated-string convention where supported.', 'Длина связываемого значения или заполненного нулями blob в байтах; текстовые API также задают соглашение об отрицательной длине для строки с завершающим нулём там, где оно поддержано.')
rule(C, r'sqlite3_bind_(?:double|int|int64)', 'rValue|iValue|arg3', 'Numeric value to bind to the selected SQL parameter.', 'Числовое значение для связывания с выбранным SQL-параметром.')
rule(C, r'sqlite3_(?:bind_text64|result_text64)', 'encoding', 'SQLite text encoding code specifying UTF-8 or the selected UTF-16 byte order.', 'Код текстовой кодировки SQLite: UTF-8 или выбранный порядок байтов UTF-16.')
rule(C, 'sqlite3_bind_parameter_index', 'zName', 'Named SQL parameter, including its name prefix, whose binding index is requested.', 'Именованный SQL-параметр с префиксом имени, индекс связывания которого запрашивается.')
rule(C, r'sqlite3_(?:bind|result)_pointer', 'pPtr', 'Application pointer stored as a typed SQL pointer value.', 'Указатель приложения, сохраняемый как типизированное значение SQL pointer.')
rule(C, r'sqlite3_(?:bind_pointer|result_pointer|value_pointer)', 'zPTtype|zPType', 'Type-name string used to tag or validate the application pointer value.', 'Строковое имя типа для маркировки или проверки значения указателя приложения.')
rule(C, r'sqlite3_(?:bind|result)_pointer', 'xDestructor', 'Destructor invoked when SQLite no longer needs the associated application pointer.', 'Деструктор, вызываемый, когда SQLite больше не нужен связанный указатель приложения.')
rule(C, r'sqlite3_result_(?:blob.*|text.*|error(?:16)?)', 'z', 'Text, binary data or error text supplied as the SQL function result selected by this operation.', 'Текст, двоичные данные или текст ошибки для результата SQL-функции, заданного этой операцией.')
rule(C, r'sqlite3_result_(?:blob.*|text.*|error(?:16)?|zeroblob.*)', 'n', 'Byte length of the supplied result or zero-filled blob; terminated-text variants also support the documented negative-length convention.', 'Длина переданного результата или заполненного нулями blob в байтах; строковые варианты также поддерживают документированное соглашение об отрицательной длине.')
rule(C, r'sqlite3_result_(?:double|int|int64)', 'rVal|iVal|arg2', 'Numeric value returned by the SQL function.', 'Числовое значение, возвращаемое SQL-функцией.')
rule(C, 'sqlite3_result_error_code', 'errCode', 'SQLite error code to report for this SQL function evaluation.', 'Код ошибки SQLite для сообщения о результате вычисления SQL-функции.')
rule(C, 'sqlite3_result_subtype', 'eSubtype', 'Application-defined subtype tag attached to the SQL result value.', 'Определённая приложением метка подтипа, присоединяемая к значению результата SQL.')
rule(C, 'sqlite3_result_str', 'eOwn', 'Ownership mode controlling how the supplied SQLite string result is retained or consumed.', 'Режим владения, управляющий сохранением или потреблением переданного строкового результата SQLite.')
mapping(C, r'sqlite3_create_(?:function.*|window_function)', {
    'pApp': ('Application context associated with the registered SQL function and accessible to its callbacks.', 'Контекст приложения, связанный с зарегистрированной SQL-функцией и доступный её обработчикам.'),
    'xFunc': ('Callback evaluating one call of the scalar SQL function.', 'Обработчик вычисления одного вызова скалярной SQL-функции.'),
    'xStep': ('Callback adding the current input row to the aggregate/window state.', 'Обработчик добавления текущей входной строки в состояние агрегатной или оконной функции.'),
    'xFinal': ('Callback producing the aggregate final result and completing its state.', 'Обработчик формирования окончательного результата агрегата и завершения его состояния.'),
    'xValue': ('Callback returning the current window-aggregate result without finalizing its state.', 'Обработчик выдачи текущего результата оконного агрегата без завершения его состояния.'),
    'xInverse': ('Callback removing a departing row from the current window aggregate.', 'Обработчик удаления выходящей строки из текущего оконного агрегата.'),
})
rule(C, r'sqlite3_create_collation.*', 'zName', 'Name under which the text collation is registered in SQLite.', 'Имя, под которым порядок сравнения текста регистрируется в SQLite.')
rule(C, r'sqlite3_create_collation.*', 'xCompare', 'Comparator callback ordering two encoded text values for the registered collation.', 'Обработчик сравнения двух закодированных текстовых значений для зарегистрированного порядка сопоставления.')
rule(C, r'sqlite3_create_collation.*', 'pArg', 'Application context passed to the collation comparator.', 'Контекст приложения для обработчика сравнения текста.')
rule(C, r'sqlite3_collation_needed.*', 'pCollNeededArg', 'Application context passed when SQLite requests an unavailable collation.', 'Контекст приложения, передаваемый при запросе SQLite отсутствующего порядка сравнения.')
rule(C, r'sqlite3_collation_needed.*', 'xCollNeeded|xCollNeeded16', 'Callback asked to register a missing text collation in the requested encoding.', 'Обработчик запроса регистрации отсутствующего порядка сравнения текста в требуемой кодировке.')
rule(C, r'sqlite3(?:changeset|changegroup|session|rebaser).*', 'xInput|xInputA|xInputB', 'Input callback supplying the next bytes of a changeset/patchset stream.', 'Обработчик ввода, предоставляющий очередные байты потока changeset или patchset.')
rule(C, r'sqlite3(?:changeset|changegroup|session|rebaser).*', 'xOutput', 'Output callback consuming the produced changeset/patchset bytes.', 'Обработчик вывода, принимающий сформированные байты changeset или patchset.')
rule(C, 'sqlite3changeset_concat_strm', 'pInA|pInB', 'Application input-stream context passed to the corresponding xInputA/xInputB callback.', 'Контекст входного потока приложения для соответствующего обработчика xInputA или xInputB.')
rule(C, r'sqlite3(?:changeset_apply.*|session_table_filter)', 'xFilter', 'Callback deciding whether the current table/change is included in changeset processing.', 'Обработчик выбора, включается ли текущая таблица или изменение в обработку changeset.')
rule(C, r'sqlite3changeset_apply.*', 'xConflict', 'Callback resolving a conflict between an incoming change and the target database.', 'Обработчик разрешения конфликта между входящим изменением и целевой базой.')
rule(C, r'sqlite3changeset_apply.*', 'ppRebase', 'Receives rebase information generated while applying the changeset.', 'Принимает сведения для перебазирования, сформированные при применении changeset.')
rule(C, r'sqlite3changeset_apply.*', 'pnRebase', 'Receives the byte length of the generated rebase information.', 'Принимает длину сформированных сведений для перебазирования в байтах.')
rule(C, r'sqlite3changeset_(?:apply|start).*', 'flags', 'Changeset-processing mode flags defined for this apply/start operation.', 'Флаги режима обработки changeset, определённые для этой операции apply или start.')
mapping(C, r'sqlite3changegroup_change_.*', {
    'bNew': ('Whether this column value belongs to the new row image rather than the old row image.', 'Признак принадлежности значения столбца новому образу строки, а не прежнему.'),
    'iCol': ('Zero-based column index in the change record.', 'Индекс столбца записи изменения, начиная с нуля.'),
    'pVal|fVal|iVal': ('Column value to store in the selected old/new row image.', 'Значение столбца для сохранения в выбранном старом или новом образе строки.'),
    'nVal': ('Byte length of the supplied text/blob column value.', 'Длина переданного текстового или двоичного значения столбца в байтах.'),
    'eOp': ('SQLite change operation code identifying insertion, update or deletion.', 'Код операции изменения SQLite: вставка, обновление или удаление.'),
    'zTab': ('Table name to which the change record applies.', 'Имя таблицы, к которой относится запись изменения.'),
    'bIndirect': ('Whether to mark this change as indirect.', 'Признак маркировки этого изменения как косвенного.'),
    'bDiscard': ('Whether to discard the change being finished instead of adding it to the group.', 'Признак отбрасывания завершаемого изменения вместо добавления в группу.'),
    'pzErr': ('Receives a diagnostic error-message string for the change-building operation.', 'Принимает строку диагностики ошибки операции построения изменения.'),
})
rule(C, 'sqlite3changegroup_add', 'pData', 'Encoded changeset bytes to merge into the change group.', 'Закодированные байты changeset для объединения в группу изменений.')
rule(C, 'sqlite3changegroup_add', 'nData', 'Length of the supplied changeset in bytes.', 'Длина переданного changeset в байтах.')
rule(C, 'sqlite3changegroup_schema', 'zDb', 'Database schema name whose table definitions are used by the change group.', 'Имя схемы базы, определения таблиц которой используются группой изменений.')
mapping(C, r'sqlite3rebaser_.*', {
    'p|pRebaser': ('Changeset rebaser containing conflict-resolution information used to transform later changesets.', 'Объект перебазирования changeset со сведениями разрешения конфликтов для преобразования последующих изменений.'),
    'ppNew': ('Receives the newly created changeset rebaser.', 'Принимает созданный объект перебазирования changeset.'),
    'pRebase': ('Rebase data previously produced by changeset application.', 'Данные перебазирования, ранее созданные при применении changeset.'),
    'nRebase': ('Byte length of the supplied rebase data.', 'Длина переданных данных перебазирования в байтах.'),
    'pIn': ('Encoded input changeset to rebase.', 'Закодированный входной changeset для перебазирования.'),
    'nIn': ('Input changeset length in bytes.', 'Длина входного changeset в байтах.'),
    'ppOut': ('Receives the transformed changeset buffer.', 'Принимает буфер преобразованного changeset.'),
    'pnOut': ('Receives the transformed changeset length in bytes.', 'Принимает длину преобразованного changeset в байтах.'),
})
mapping(C, r'sqlite3session_.*', {
    'bEnable': ('Whether the session records subsequent database changes.', 'Признак записи последующих изменений базы этим сеансом.'),
    'bIndirect': ('Whether subsequently recorded changes are marked indirect.', 'Признак маркировки последующих записанных изменений как косвенных.'),
    'zFromDb': ('Attached source database schema to compare with the session database.', 'Схема подключённой исходной базы для сравнения с базой сеанса.'),
    'zTbl': ('Name of the table whose differences are recorded.', 'Имя таблицы, различия которой записываются.'),
    'pzErrMsg': ('Receives a diagnostic error message for the schema/table comparison.', 'Принимает диагностическое сообщение об ошибке сравнения схемы или таблицы.'),
})
mapping(C, r'sqlite3_.*', {
    'zDbName|zSchema': ('Attached database/schema name, such as main or temp.', 'Имя подключённой базы или схемы, например main или temp.'),
    'zTable': ('SQL table name containing the target data.', 'Имя SQL-таблицы с целевыми данными.'),
    'zColumn': ('SQL column name containing the target blob.', 'Имя SQL-столбца с целевым blob.'),
    'iRow|iRowid': ('Rowid identifying the target database row.', 'Rowid, идентифицирующий целевую строку базы.'),
    'sql|zSQL': ('SQL source text to inspect or declare as the virtual-table schema.', 'Исходный SQL-текст для проверки либо объявления схемы виртуальной таблицы.'),
    'zVfsName': ('Name of the SQLite virtual filesystem implementation to look up.', 'Имя реализации виртуальной файловой системы SQLite для поиска.'),
    'pVfs': ('Virtual-filesystem descriptor containing file and platform operation callbacks.', 'Описание виртуальной файловой системы с обработчиками файловых и платформенных операций.'),
    'makeDflt': ('Whether this VFS becomes the default for later database opens.', 'Признак использования этой VFS по умолчанию при последующих открытиях баз.'),
    'pIdxInfo': ('Virtual-table query-planning information: constraints, ordering and requested index usage.', 'Сведения планирования запроса виртуальной таблицы: ограничения, порядок и запрошенное использование индекса.'),
    'iCons': ('Index of the constraint in the virtual-table query-planning array.', 'Индекс ограничения в массиве планирования запроса виртуальной таблицы.'),
    'bHandle': ('Whether the virtual table will handle the selected IN constraint as a complete value set.', 'Признак обработки виртуальной таблицей выбранного ограничения IN как полного набора значений.'),
})
rule(C, 'sqlite3_db_name', 'N', 'Zero-based index of an attached database in the connection.', 'Индекс подключённой базы в соединении, начиная с нуля.')
rule(C, 'sqlite3_compileoption_get', 'N', 'Zero-based index of the SQLite compile-time option to retrieve.', 'Индекс параметра сборки SQLite для получения, начиная с нуля.')
rule(C, 'sqlite3_compileoption_used', 'zOptName', 'Compile-time option name whose presence is tested.', 'Имя параметра сборки, наличие которого проверяется.')
rule(C, r'sqlite3_(?:get|set)_auxdata', 'N', 'Zero-based SQL-function argument index whose auxiliary data is accessed.', 'Индекс аргумента SQL-функции, вспомогательные данные которого используются, начиная с нуля.')
rule(C, 'sqlite3_set_auxdata', 'pAux', 'Application-owned cached data associated with the selected SQL-function argument.', 'Кэшированные данные приложения, связываемые с выбранным аргументом SQL-функции.')
rule(C, 'sqlite3_set_auxdata', 'xDelete', 'Destructor for the cached SQL-function argument data.', 'Деструктор кэшированных данных аргумента SQL-функции.')
rule(C, 'sqlite3_blob_open', 'flags', 'Whether the incremental blob handle is opened for writing rather than read-only access.', 'Признак открытия дескриптора инкрементального blob для записи вместо доступа только на чтение.')
rule(C, 'sqlite3_blob_write', 'z', 'Source bytes to write into the open blob.', 'Исходные байты для записи в открытый blob.')
rule(C, 'sqlite3_blob_write', 'n', 'Number of bytes to write into the blob.', 'Число байтов для записи в blob.')
rule(C, r'sqlite3_(?:busy_timeout|sleep|setlk_timeout)', 'ms', 'Requested waiting/timeout duration in milliseconds.', 'Запрошенная длительность ожидания или тайм-аута в миллисекундах.')
rule(C, 'sqlite3_setlk_timeout', 'flags', 'Flags controlling the SQLite blocking-lock timeout configuration.', 'Флаги настройки тайм-аута блокирующих захватов SQLite.')
rule(C, 'sqlite3_backup_step', 'nPage', 'Maximum number of database pages to copy in this backup step; a negative value requests all remaining pages.', 'Максимальное число страниц базы для копирования за этот шаг резервирования; отрицательное значение запрашивает все оставшиеся страницы.')
rule(C, 'sqlite3_aggregate_context', 'nBytes', 'Requested size in bytes of the per-aggregate-function working state.', 'Запрошенный размер рабочего состояния агрегатной функции в байтах.')
rule(C, r'sqlite3_(?:hard_heap_limit64|soft_heap_limit64|soft_heap_limit)', 'N', 'Memory-allocation limit in bytes used by the selected hard/soft heap-limit operation.', 'Предел выделения памяти в байтах для выбранной операции жёсткого или мягкого ограничения кучи.')
rule(C, 'sqlite3_release_memory', 'n', 'Requested number of cached bytes to release.', 'Запрошенное число освобождаемых байтов кэша.')
rule(C, 'sqlite3_randomness', 'N', 'Number of pseudo-random bytes to write.', 'Число записываемых псевдослучайных байтов.')
rule(C, 'sqlite3_randomness', 'P', 'Destination for the generated pseudo-random bytes.', 'Место записи сформированных псевдослучайных байтов.')
rule(C, r'sqlite3_(?:free|msize|realloc|realloc64)', 'p|pOld', 'Existing SQLite allocation whose size is queried, changed or released.', 'Существующий блок памяти SQLite, размер которого запрашивается, изменяется либо который освобождается.')
rule(C, 'sqlite3_wal_autocheckpoint', 'N', 'WAL page-count threshold triggering automatic checkpoints.', 'Порог числа страниц WAL для автоматического запуска checkpoint.')
rule(C, r'sqlite3_(?:enable_load_extension|extended_result_codes)', 'onoff', 'Whether to enable the extension-loading or extended-result-code facility selected by this operation.', 'Признак включения загрузки расширений или расширенных кодов результата согласно выбранной операции.')
rule(C, 'sqlite3_enable_shared_cache', 'enable', 'Whether subsequent connections use SQLite shared-cache mode.', 'Признак использования общих кэшей SQLite последующими соединениями.')
rule(C, r'sqlite3_(?:memory_highwater|status.*|stmt_status)', 'resetFlag|resetFlg', 'Whether to reset the reported high-water mark/counter after reading it.', 'Признак сброса сообщённого максимума или счётчика после чтения.')
rule(C, r'sqlite3_status(?:64)?', 'pCurrent|pHighwater', 'Receives the current or peak value of the selected SQLite status metric.', 'Принимает текущее либо максимальное значение выбранной метрики состояния SQLite.')
rule(C, r'sqlite3_(?:status.*|stmt_status)', 'op', 'Status metric identifier selecting the counter or memory statistic to query.', 'Идентификатор метрики состояния, выбирающий счётчик или статистику памяти для запроса.')
rule(C, r'sqlite3_(?:db_config|config|test_control|vtab_config)|sqlite3(?:changegroup|session)_.*config', 'op|arg1', 'Configuration/control operation code determining the meaning of the accompanying option values.', 'Код настройки или управления, определяющий смысл сопровождающих значений параметров.')
rule(C, r'sqlite3_(?:file_control)|sqlite3(?:changegroup|session)_.*config', 'pArg', 'Operation-specific option/value storage interpreted according to the control opcode.', 'Память параметра или значения конкретной операции, трактуемая согласно коду управления.')
rule(C, 'sqlite3_file_control', 'op', 'VFS file-control opcode selecting the requested file operation.', 'Код управляющей операции VFS, выбирающий запрошенную операцию файла.')
rule(C, 'sqlite3_limit', 'id', 'SQLITE_LIMIT_* category whose per-connection resource limit is queried or changed.', 'Категория SQLITE_LIMIT_*, предел ресурса которой запрашивается или изменяется для соединения.')
rule(C, 'sqlite3_limit', 'newVal', 'New limit value; a negative value leaves the limit unchanged and only queries it.', 'Новое значение предела; отрицательное значение лишь запрашивает предел без изменения.')
rule(C, 'sqlite3_mutex_alloc', 'id', 'SQLite mutex kind or static-mutex identifier to obtain.', 'Вид мьютекса SQLite или идентификатор статического мьютекса для получения.')
rule(C, r'sqlite3_(?:errstr|log|set_errmsg)', 'rc|iErrCode|errcode', 'SQLite result/error code to describe or report.', 'Код результата или ошибки SQLite для описания или сообщения.')
rule(C, 'sqlite3_set_errmsg', 'zErrMsg', 'Diagnostic error message to associate with the connection.', 'Диагностическое сообщение об ошибке для связывания с соединением.')

C = 'scientific_formats:libxml2'
object_role(C, 'xmlDoc', 'XML/HTML document containing the tree, document metadata and namespace/DTD associations.', 'Документ XML/HTML с деревом, метаданными документа и связями пространств имён и DTD.')
object_role(C, 'xmlNode', 'XML/HTML tree node with its name, content, attributes, namespaces and parent/sibling links.', 'Узел дерева XML/HTML с именем, содержимым, атрибутами, пространствами имён и связями с родителем и соседями.')
object_role(C, 'xmlAttr', 'XML attribute node containing its name, namespace and value text.', 'Узел атрибута XML с именем, пространством имён и текстовым значением.')
object_role(C, 'xmlParserCtxt|htmlParserCtxt', 'Parser context tracking the input stream, current document/tree construction, parsing options and error state.', 'Контекст разборщика с входным потоком, построением текущего документа и дерева, настройками разбора и состоянием ошибки.')
object_role(C, 'xmlParserInput', 'Parser input stream with its byte buffer, current position, encoding and source location.', 'Входной поток разборщика с буфером байтов, текущей позицией, кодировкой и местом источника.')
object_role(C, 'xmlBuffer', 'Growable byte buffer with its contents, used length and allocation policy.', 'Расширяемый буфер байтов с содержимым, занятой длиной и правилом выделения памяти.')
object_role(C, 'xmlOutputBuffer', 'XML/HTML output sink combining a byte buffer, encoding conversion and write/close callbacks.', 'Приёмник вывода XML/HTML с буфером байтов, преобразованием кодировки и обработчиками записи и закрытия.')
object_role(C, 'xmlDOMWrapCtxt', 'DOM wrapper context used when cloning, removing or reconciling nodes across documents and namespaces.', 'Контекст DOM-обёртки для клонирования, удаления или согласования узлов между документами и пространствами имён.')
object_role(C, 'xmlRelaxNGValidCtxt', 'Relax NG validation state with the compiled schema, traversal state and error callbacks.', 'Состояние проверки Relax NG со скомпилированной схемой, состоянием обхода и обработчиками ошибок.')
object_role(C, 'xmlSchemaValidCtxt', 'XML Schema validation state containing the schema, validation options and diagnostics.', 'Состояние проверки XML Schema со схемой, настройками проверки и диагностикой.')
object_role(C, 'xmlSchemaParserCtxt', 'XML Schema parsing context used to build and check the schema components.', 'Контекст разбора XML Schema для построения и проверки компонентов схемы.')
object_role(C, 'xmlXPathContext', 'XPath evaluation environment containing the document/current node, namespaces, variables and function registry.', 'Окружение вычисления XPath с документом и текущим узлом, пространствами имён, переменными и реестром функций.')
object_role(C, 'xmlXPathParserContext', 'XPath expression parser/evaluator state, including the current expression position and error state.', 'Состояние разбора и вычисления XPath с текущей позицией выражения и состоянием ошибки.')
object_role(C, 'xmlValidCtxt', 'DTD validation context holding traversal state and validity diagnostics.', 'Контекст проверки DTD с состоянием обхода и диагностикой допустимости.')
object_role(C, 'xmlSaveCtxt', 'XML/HTML serialization context with output encoding, sink and formatting settings.', 'Контекст сериализации XML/HTML с выходной кодировкой, приёмником и настройками форматирования.')
object_role(C, 'xmlRegexp', 'Compiled XML regular expression whose automaton is being inspected or printed.', 'Скомпилированное регулярное выражение XML, автомат которого исследуется или выводится.')
object_role(C, 'xmlRMutex', 'Recursive mutex protecting shared libxml state.', 'Рекурсивный мьютекс для защиты общего состояния libxml.')
object_role(C, 'xmlSchemaFacet', 'XML Schema restriction facet containing its kind and constraint value.', 'Ограничение facet XML Schema с видом и значением условия.')
object_role(C, 'xmlSchemaType', 'XML Schema type declaration to which the restriction facet applies.', 'Объявление типа XML Schema, к которому относится ограничение facet.')
object_role(C, 'xmlNotation', 'DTD notation declaration identifying an external non-XML data format.', 'Объявление нотации DTD, обозначающее внешний формат данных вне XML.')
mapping(C, r'(?:xml|html).*', {
    'encoding': ('Character-encoding name used for serialization of the XML/HTML output.', 'Имя кодировки символов для сериализации XML/HTML-вывода.'),
    'format': ('Whether to enable formatted/indented document output.', 'Признак форматированного вывода документа с отступами.'),
    'scheme': ('Buffer growth/allocation strategy used by libxml.', 'Стратегия роста и выделения памяти буфера libxml.'),
    'file': ('Source filename attached to the memory/error diagnostic.', 'Имя исходного файла, присоединяемое к диагностике памяти или ошибки.'),
    'line': ('Source line number attached to the memory/error diagnostic.', 'Номер строки исходника, присоединяемый к диагностике памяти или ошибки.'),
    'msg': ('Printf-style diagnostic message for the parser warning/error.', 'Диагностическое сообщение в стиле printf для предупреждения или ошибки разборщика.'),
})
rule(C, 'xmlSprintfElementContent', 'buf|content|englob', 'Legacy element-content formatting slot; this deprecated vendored function is an empty compatibility stub and does not use it.', 'Прежнее поле форматирования модели содержимого элемента; эта устаревшая сохранённая функция является пустой заглушкой совместимости и не использует его.', evidence=[{'path': 'third_party/lmx_c99_compact/vendor/libxml2/valid.c', 'marker': 'xmlSprintfElementContent(char *buf ATTRIBUTE_UNUSED,'}])
rule(C, r'xml(?:EncodeSpecialChars|NodeListGetRawString)', 'doc', 'Document compatibility parameter; this implementation does not use it when processing the supplied text/node list.', 'Параметр документа для совместимости; эта реализация не использует его при обработке переданного текста или списка узлов.')
rule(C, 'xmlDOMWrapCloneNode', 'clonedNode', 'Receives the cloned node created for the destination document.', 'Принимает клонированный узел, созданный для целевого документа.')
rule(C, 'xmlDOMWrapCloneNode', 'deep', 'Whether to clone the descendants as well as the selected node.', 'Признак клонирования дочерних узлов вместе с выбранным узлом.')
rule(C, r'xmlDOMWrap.*', 'options', 'Flags controlling this DOM node/namespace reconciliation operation.', 'Флаги управления этой операцией согласования узлов или пространств имён DOM.')
rule(C, 'xmlGetNsListSafe', 'out', 'Receives the namespace declaration list in scope for the selected node.', 'Принимает список объявлений пространств имён, действующих для выбранного узла.')
rule(C, 'xmlSearchNs', 'nameSpace', 'Namespace prefix to resolve among declarations in scope.', 'Префикс пространства имён для поиска среди действующих объявлений.')
rule(C, 'xmlSearchNsByHref', 'href', 'Namespace URI to locate among declarations in scope.', 'URI пространства имён для поиска среди действующих объявлений.')
rule(C, 'xmlNodeListGetRawString', 'inLine', 'Whether to substitute entity references while assembling the attribute-value text.', 'Признак подстановки ссылок на сущности при сборке текста значения атрибута.')
rule(C, 'xmlHashDefaultDeallocator', 'entry', 'Hash-table payload allocation to release.', 'Выделенная память полезных данных элемента хеш-таблицы для освобождения.')
rule(C, 'xmlHashDefaultDeallocator', 'name', 'Hash-entry name supplied by the hash deallocator callback interface.', 'Имя элемента, переданное интерфейсом обработчика освобождения хеш-таблицы.')
rule(C, 'xmlAttrSerializeTxtContent', 'string', 'Attribute-value text to escape into the serialization buffer.', 'Текст значения атрибута для экранирования в буфере сериализации.')
rule(C, 'xmlCopyChar', 'out', 'Destination for the UTF-8 bytes encoding the supplied character.', 'Место записи байтов UTF-8 переданного символа.')
rule(C, 'xmlCopyChar', 'val', 'Unicode character value to encode.', 'Значение символа Unicode для кодирования.')
rule(C, 'xmlCopyChar', 'len', 'Legacy encoded-character length parameter for the character-copy API.', 'Устаревший параметр длины закодированного символа API копирования символа.')
rule(C, 'xmlParseCharData', 'cdata', 'Whether character parsing is in a CDATA-section context.', 'Признак разбора символов в контексте секции CDATA.')
rule(C, 'htmlParseEntityRef', 'str', 'Receives the parsed entity-reference name.', 'Принимает разобранное имя ссылки на сущность.')
rule(C, 'xmlStringCurrentChar', 'cur', 'Current byte position in the XML character string.', 'Текущая байтовая позиция в строке символов XML.')
rule(C, 'xmlStringCurrentChar', 'len', 'Receives the byte length of the character decoded at the current position.', 'Принимает длину в байтах символа, декодированного в текущей позиции.')
rule(C, r'xmlString(?:Len)?DecodeEntities', 'str', 'XML text containing entity references to decode.', 'XML-текст со ссылками на сущности для декодирования.')
rule(C, r'xmlString(?:Len)?DecodeEntities', 'what', 'Entity-substitution mode selecting which reference kinds are expanded.', 'Режим подстановки сущностей, выбирающий разворачиваемые виды ссылок.')
rule(C, r'xmlString(?:Len)?DecodeEntities', 'end|end2|end3', 'Terminating character at which entity-decoding stops.', 'Символ завершения, на котором останавливается декодирование сущностей.')
rule(C, 'xmlStringLenDecodeEntities', 'len', 'Length of the source XML text in bytes.', 'Длина исходного XML-текста в байтах.')
rule(C, 'xmlParserInputRead', 'len', 'Requested additional input size in bytes.', 'Запрошенный дополнительный размер ввода в байтах.')
rule(C, r'xmlSAX2.*', 'ctx', 'SAX callback context identifying the parser/document-construction state.', 'Контекст обработчика SAX, определяющий состояние разборщика и построения документа.')
rule(C, r'xmlParser(?:Validity)?(?:Error|Warning)', 'ctx', 'Parser/validation context associated with this diagnostic callback.', 'Контекст разбора или проверки, связанный с этим диагностическим обработчиком.')
rule(C, 'xmlSAX2EndElement', 'name', 'Qualified name of the element whose closing boundary was parsed.', 'Квалифицированное имя элемента, закрывающая граница которого разобрана.')
rule(C, 'xmlSAX2EndElementNs', 'localname', 'Local part of the name of the element being closed.', 'Локальная часть имени закрываемого элемента.')
rule(C, 'xmlSAX2EndElementNs', 'prefix', 'Namespace prefix of the element being closed.', 'Префикс пространства имён закрываемого элемента.')
rule(C, 'xmlSAX2EndElementNs', 'URI', 'Namespace URI of the element being closed.', 'URI пространства имён закрываемого элемента.')
rule(C, 'xmlSAX2IgnorableWhitespace', 'ch', 'Whitespace character bytes reported by the SAX parser.', 'Байты пробельных символов, сообщённые разборщиком SAX.')
rule(C, 'xmlSAX2IgnorableWhitespace', 'len', 'Length of the reported whitespace segment in bytes.', 'Длина сообщённого участка пробелов в байтах.')
rule(C, 'xmlSAX2SetDocumentLocator', 'loc', 'Locator callbacks providing document source positions to SAX handlers.', 'Обработчики определения позиции исходного документа для обработчиков SAX.')
rule(C, 'xmlRelaxNGValidatePushCData', 'data', 'Character data supplied to the incremental Relax NG validator.', 'Символьные данные для пошаговой проверки Relax NG.')
rule(C, 'xmlRelaxNGValidatePushCData', 'len', 'Length of the supplied character-data segment in bytes.', 'Длина переданного участка символьных данных в байтах.')
rule(C, 'xmlValidatePopElement', 'qname', 'Qualified name of the element whose validation scope is closing.', 'Квалифицированное имя элемента, область проверки которого закрывается.')
rule(C, 'xmlSchemaCheckFacet', 'name', 'Diagnostic name of the schema component being checked.', 'Диагностическое имя проверяемого компонента схемы.')
rule(C, 'xmlSchemaValidateFile', 'options', 'Parser options applied while reading the document for schema validation.', 'Настройки разбора документа при чтении для проверки по схеме.')
rule(C, 'xmlOutputBufferCreateFilename', 'URI', 'Destination URI or filename for serialized XML output.', 'URI или имя файла назначения сериализованного XML-вывода.')
rule(C, 'xmlOutputBufferCreateFilename', 'encoder', 'Character-encoding conversion handler for the serialized output.', 'Обработчик преобразования кодировки символов сериализованного вывода.')
rule(C, r'xml(?:NewTextWriter.*|OutputBufferCreateFilename)', 'compression', 'Requested output compression level for the selected serialization sink.', 'Запрошенный уровень сжатия вывода для выбранного приёмника сериализации.')
rule(C, 'xmlNewInputFromIO', 'ioRead', 'Callback supplying the next input bytes to the XML parser.', 'Обработчик предоставления очередных входных байтов разборщику XML.')
rule(C, 'xmlNewInputFromIO', 'ioClose', 'Callback closing the custom XML input source.', 'Обработчик закрытия пользовательского источника XML-ввода.')
rule(C, 'xmlNewInputFromIO', 'ioCtxt', 'Application input-source state passed to the read/close callbacks.', 'Состояние источника ввода приложения для обработчиков чтения и закрытия.')
rule(C, 'xmlNewInputFromIO', 'flags', 'Parser input flags controlling interpretation of the custom input source.', 'Флаги ввода разборщика, управляющие трактовкой пользовательского источника.')
rule(C, 'xmlSaveSetAttrEscape', 'escape', 'Callback used to escape attribute text while serializing XML.', 'Обработчик экранирования текста атрибутов при сериализации XML.')
rule(C, r'xml(?:Malloc.*Loc|ReallocLoc)', 'size', 'Requested allocation size in bytes, recorded with source diagnostics.', 'Запрошенный размер выделения памяти в байтах, записываемый с диагностикой места исходника.')
rule(C, 'xmlReallocLoc', 'ptr', 'Existing allocation to resize.', 'Существующий выделенный блок для изменения размера.')
rule(C, 'xmlMemDisplayLast', 'nbBytes', 'Amount of recent allocated memory to include in the diagnostic display.', 'Объём недавно выделенной памяти для включения в диагностический вывод.')
rule(C, 'xmlMemShow', 'nr', 'Maximum number of memory-allocation entries to display.', 'Максимальное число записей выделения памяти для вывода.')
rule(C, r'xml(?:LineNumbersDefault|ThrDefLineNumbersDefaultValue)', 'val|v', 'Whether line-number recording is enabled by default.', 'Признак включения записи номеров строк по умолчанию.')
rule(C, 'xmlXPatherror', 'no', 'XPath error code to report at the supplied source position.', 'Код ошибки XPath для сообщения в переданной позиции исходника.')
rule(C, 'xmlModuleOpen', 'options', 'Dynamic-module loading mode flags.', 'Флаги режима загрузки динамического модуля.')

C = 'databases:mongo_c_driver'
mapping(C, r'mongoc_.*', {
    'db|db_name|database': ('MongoDB database name used as the namespace of the operation.', 'Имя базы MongoDB, задающее пространство имён операции.'),
    'coll|collection': ('MongoDB collection name within the selected database.', 'Имя коллекции MongoDB в выбранной базе.'),
    'ns': ('MongoDB collection namespace, normally database.collection.', 'Пространство имён коллекции MongoDB, обычно database.collection.'),
    'server_id|serverid': ('Driver topology identifier of the MongoDB server selected for the operation.', 'Идентификатор сервера MongoDB в топологии драйвера, выбираемого для операции.'),
    'upsert': ('Whether an unmatched update/replacement creates a new document.', 'Признак создания нового документа, если обновление или замена не нашли совпадений.'),
    'ordered': ('Whether bulk writes execute in order and stop on the first error.', 'Признак выполнения массовых записей по порядку с остановкой при первой ошибке.'),
    'bypass|bypassdocumentvalidation': ('Whether to bypass server-side document validation for these writes.', 'Признак обхода серверной проверки документов при этих записях.'),
    'uri_string': ('MongoDB connection URI containing hosts, credentials and connection options.', 'URI подключения MongoDB с узлами, учётными данными и параметрами соединения.'),
    'appname': ('Application name reported to MongoDB in connection metadata.', 'Имя приложения, сообщаемое MongoDB в метаданных соединения.'),
    'keyaltname': ('Alternate name identifying an encryption key in the key-vault collection.', 'Альтернативное имя ключа шифрования в коллекции хранилища ключей.'),
    'keyaltnames': ('Alternate key names to associate with the new data-encryption key.', 'Альтернативные имена, связываемые с новым ключом шифрования данных.'),
    'kms_provider|provider': ('KMS provider identifier used to create or rewrap data-encryption keys.', 'Идентификатор провайдера KMS для создания или повторного обёртывания ключей шифрования данных.'),
    'algorithm': ('Client-side encryption algorithm selected for this value.', 'Алгоритм клиентского шифрования, выбранный для данного значения.'),
    'query_type': ('Queryable-encryption query kind for which the encrypted value is prepared.', 'Вид запроса Queryable Encryption, для которого подготавливается зашифрованное значение.'),
    'contention_factor': ('Contention factor controlling the number of encrypted index contention slots.', 'Коэффициент конкуренции, управляющий числом конкурирующих позиций зашифрованного индекса.'),
    'precision': ('Decimal precision setting used by encrypted numeric range indexing.', 'Настройка десятичной точности индексирования зашифрованных числовых диапазонов.'),
    'sparsity': ('Sparsity setting controlling the density of the encrypted range index.', 'Настройка разреженности, управляющая плотностью зашифрованного индекса диапазонов.'),
    'trim_factor': ('Range-index trim factor controlling omission of upper index levels.', 'Коэффициент усечения индекса диапазонов, управляющий пропуском его верхних уровней.'),
    'case_sensitive': ('Whether encrypted text matching distinguishes letter case.', 'Признак различения регистра при сопоставлении зашифрованного текста.'),
    'diacritic_sensitive': ('Whether encrypted text matching distinguishes diacritical marks.', 'Признак различения диакритических знаков при сопоставлении зашифрованного текста.'),
    'str_max_query_length': ('Maximum supported length of the text query used by this encrypted prefix/suffix/substring index.', 'Максимальная поддерживаемая длина текстового запроса для данного зашифрованного индекса префиксов, суффиксов или подстрок.'),
    'str_min_query_length': ('Minimum supported length of the text query used by this encrypted prefix/suffix/substring index.', 'Минимальная поддерживаемая длина текстового запроса для данного зашифрованного индекса префиксов, суффиксов или подстрок.'),
    'str_max_length': ('Maximum indexed source-text length for encrypted substring matching.', 'Максимальная длина индексируемого исходного текста для зашифрованного сопоставления подстрок.'),
    'timeoutms|max_await_time_ms|max_time_ms|max_commit_time_ms|wtimeout_msec|cache_expiration_ms': ('Time limit or expiration interval for the operation named by this API, in milliseconds.', 'Предел времени или интервал истечения для операции этого API, в миллисекундах.'),
    'timeout_msec': ('Maximum wait for this stream or GridFS I/O operation, in milliseconds.', 'Максимальное ожидание операции ввода-вывода потока или GridFS, в миллисекундах.'),
    'batch_size': ('Requested number of documents per cursor batch.', 'Запрошенное число документов в одной порции курсора.'),
    'limit': ('Maximum number of documents the cursor should return.', 'Максимальное число документов, выдаваемых курсором.'),
    'index_name': ('Name of the collection index to remove.', 'Имя удаляемого индекса коллекции.'),
    'new_db': ('Destination MongoDB database name for the renamed collection.', 'Имя целевой базы MongoDB для переименованной коллекции.'),
    'new_name': ('New collection name within the destination database.', 'Новое имя коллекции в целевой базе.'),
    'drop_target_before_rename': ('Whether to remove an existing destination collection before renaming.', 'Признак удаления существующей целевой коллекции перед переименованием.'),
    'max_pool_size': ('Maximum number of clients managed by the connection pool.', 'Максимальное число клиентов в пуле соединений.'),
    'for_writes': ('Whether server selection must choose a server suitable for writes.', 'Признак выбора сервера, подходящего для записи.'),
    'label': ('Server/driver error-label name whose presence is tested.', 'Имя метки ошибки сервера или драйвера, наличие которой проверяется.'),
    'log_domain': ('Subsystem/domain name attached to the log message.', 'Имя подсистемы или домена, присоединяемое к сообщению журнала.'),
    'log_level': ('Severity level assigned to the log message.', 'Уровень серьёзности сообщения журнала.'),
    'message': ('Human-readable text of the log entry.', 'Читаемый текст записи журнала.'),
    'access_token': ('OIDC bearer access token used for MongoDB authentication.', 'Токен доступа OIDC bearer для аутентификации MongoDB.'),
    'expires_in': ('Lifetime of the OIDC access token in seconds.', 'Время жизни токена доступа OIDC в секундах.'),
    'strict': ('Whether commands outside the selected stable server API are rejected.', 'Признак отклонения команд вне выбранного стабильного API сервера.'),
    'deprecation_errors': ('Whether use of deprecated server-API features should cause an error.', 'Признак выдачи ошибки при использовании устаревших возможностей API сервера.'),
    'causal_consistency': ('Whether the logical session enforces causal consistency.', 'Признак причинной согласованности логического сеанса.'),
    'snapshot': ('Whether the logical session uses snapshot reads.', 'Признак чтения снимка в логическом сеансе.'),
    'max_staleness_seconds': ('Maximum permitted staleness of secondary reads, in seconds.', 'Максимально допустимое отставание чтения со вторичных узлов, в секундах.'),
    'read_mode|mode': ('MongoDB read-preference mode selecting primary/secondary read routing.', 'Режим предпочтения чтения MongoDB для выбора основного или вторичных узлов.'),
    'tag': ('Write-concern tag identifying the required acknowledgement group.', 'Метка write concern, определяющая требуемую группу подтверждений.'),
})
rule(C, r'mongoc_stream_file_new_for_path', 'mode', 'Filesystem permission mode used when creating the local stream file.', 'Права файловой системы для создания локального файла потока.')
rule(C, r'mongoc_client_encryption_datakey_opts_set_keymaterial', 'data', 'Raw data-encryption key material to install in the key options.', 'Исходный материал ключа шифрования данных для установки в параметры ключа.')
rule(C, r'mongoc_client_encryption_datakey_opts_set_keymaterial', 'len', 'Size of the supplied key material in bytes.', 'Размер переданного материала ключа в байтах.')
rule(C, r'mongoc_.*set_key_expiration', 'expiration', 'Encryption-key cache expiration interval in milliseconds.', 'Интервал истечения кэша ключей шифрования в миллисекундах.')
rule(C, r'mongoc_auto_encryption_opts_set_bypass_auto_encryption', 'bypass_auto_encryption', 'Whether to disable automatic encryption while retaining the configured encryption facilities.', 'Признак отключения автоматического шифрования при сохранении настроенных средств шифрования.')
rule(C, r'mongoc_auto_encryption_opts_set_bypass_query_analysis', 'bypass_query_analysis', 'Whether to skip automatic query analysis for encryption.', 'Признак пропуска автоматического анализа запросов для шифрования.')
rule(C, 'mongoc_bulkwriteopts_set_verboseresults', 'verboseresults', 'Whether to request per-operation bulk-write results rather than only summary counts.', 'Признак запроса результатов каждой массовой операции вместо только итоговых счётчиков.')
rule(C, r'mongoc_(?:client|client_pool|handshake_data)_append.*|mongoc_handshake_data_append', 'name|driver_name', 'Driver/application metadata name included in the MongoDB handshake.', 'Имя драйвера или приложения в метаданных рукопожатия MongoDB.')
rule(C, r'mongoc_(?:client|client_pool|handshake_data)_append.*|mongoc_handshake_data_append', 'version|driver_version', 'Driver/application version string included in handshake metadata.', 'Строка версии драйвера или приложения в метаданных рукопожатия.')
rule(C, r'mongoc_(?:client|client_pool|handshake_data)_append.*|mongoc_handshake_data_append', 'platform', 'Platform/runtime metadata appended to the MongoDB handshake.', 'Метаданные платформы или среды выполнения, добавляемые в рукопожатие MongoDB.')
rule(C, r'mongoc_(?:client|client_pool)_set_error_api', 'version', 'MongoDB driver error-reporting API version to use.', 'Версия API сообщений об ошибках драйвера MongoDB.')
rule(C, r'mongoc_(?:client_get_database|database_create_collection|database_get_collection|client_encryption_create_encrypted_collection)', 'name', 'Name of the database or collection created/accessed by this operation.', 'Имя базы или коллекции, создаваемой или получаемой этой операцией.')
rule(C, 'mongoc_client_get_gridfs', 'prefix', 'GridFS collection-name prefix identifying the files and chunks collections.', 'Префикс имён коллекций GridFS для коллекций files и chunks.')
rule(C, r'mongoc_(?:client|client_pool)_set_apm_callbacks', 'context', 'Application context passed to command/server/topology monitoring callbacks.', 'Контекст приложения для обработчиков наблюдения за командами, серверами и топологией.')
rule(C, 'mongoc_client_session_with_transaction', 'cb', 'Application transaction body invoked with the active client session and retried according to the transaction helper contract.', 'Прикладное тело транзакции, вызываемое с активным сеансом клиента и повторяемое согласно договору помощника транзакций.')
rule(C, 'mongoc_client_session_with_transaction', 'ctx', 'Application context passed to the transaction body callback.', 'Контекст приложения для обработчика тела транзакции.')
rule(C, r'mongoc_.*kms_credential_provider_callback', 'fn', 'Callback supplying credentials for the configured KMS provider.', 'Обработчик предоставления учётных данных для настроенного провайдера KMS.')
rule(C, 'mongoc_client_set_stream_initiator', 'initiator', 'Callback that creates the transport stream for a MongoDB server connection.', 'Обработчик создания транспортного потока соединения с сервером MongoDB.')
rule(C, r'mongoc_oidc_callback_new.*', 'fn', 'Callback obtaining an OIDC access credential for MongoDB authentication.', 'Обработчик получения учётных данных доступа OIDC для аутентификации MongoDB.')
rule(C, r'mongoc_structured_log_opts_set_handler', 'log_func', 'Application callback receiving structured MongoDB driver log entries.', 'Обработчик приложения, получающий структурированные записи журнала драйвера MongoDB.')
object_role(C, 'mongoc_change_stream_t', 'Change-stream cursor state containing the server cursor, resume token and change-event/error state.', 'Состояние курсора потока изменений с серверным курсором, токеном возобновления и состоянием событий изменений и ошибок.')
object_role(C, 'mongoc_gridfs_file_list_t', 'GridFS file-query cursor used to iterate matching stored-file metadata.', 'Курсор запроса файлов GridFS для обхода метаданных подходящих сохранённых файлов.')
object_role(C, 'mongoc_gridfs_file_opt_t', 'GridFS file-creation metadata: file name, content type, aliases, metadata and chunk-size choice.', 'Метаданные создания файла GridFS: имя файла, тип содержимого, альтернативные имена, метаданные и размер блока.')
object_role(C, 'mongoc_index_model_t', 'Index model containing key fields and index options.', 'Модель индекса с полями ключа и параметрами индекса.')
object_role(C, 'mongoc_ssl_opt_t', 'TLS client settings for certificates, private keys, trust roots and validation policy.', 'Настройки TLS-клиента: сертификаты, закрытые ключи, корни доверия и правила проверки.')
object_role(C, 'mongoc_oidc_callback_t', 'OIDC callback registration with its token-acquisition function and application data.', 'Регистрация обработчика OIDC с функцией получения токена и данными приложения.')
object_role(C, 'mongoc_oidc_callback_params_t', 'OIDC callback request containing the requested username, timeout, API version and application data.', 'Запрос обработчика OIDC с именем пользователя, тайм-аутом, версией API и данными приложения.')
object_role(C, 'mongoc_oidc_credential_t', 'OIDC authentication credential containing the access token and optional expiration interval.', 'Учётные данные OIDC с токеном доступа и необязательным интервалом истечения.')
object_role(C, 'mongoc_optional_t', 'Optional Boolean value storing both the Boolean and whether it was explicitly set.', 'Необязательное логическое значение, хранящее само значение и признак явного задания.')
object_role(C, 'mongoc_structured_log_entry_t', 'Structured log entry containing the driver component, severity and message fields.', 'Структурированная запись журнала с компонентом драйвера, серьёзностью и полями сообщения.')
object_role(C, 'mongoc_bulkwriteexception_t', 'Bulk-write failure object containing the top-level error, reply, individual write errors and write-concern errors.', 'Объект ошибки массовой записи с общей ошибкой, ответом, ошибками отдельных записей и write concern.')
object_role(C, 'mcd_nsinfo_t', 'Bulk-write namespace table mapping database.collection names to the request namespace indexes.', 'Таблица пространств имён массовой записи, сопоставляющая имена database.collection индексам пространств имён запроса.')
rule(C, r'mcd_nsinfo_.*', 'ns', 'MongoDB database.collection namespace to add or look up in the bulk-write namespace table.', 'Пространство имён database.collection MongoDB для добавления или поиска в таблице массовой записи.')
mapping(C, r'mcd_rpc_.*', {
    'message_length': ('Total encoded MongoDB wire-message length in bytes, including its header.', 'Полная длина закодированного сетевого сообщения MongoDB в байтах, включая заголовок.'),
    'op_code|original_opcode': ('MongoDB wire-protocol opcode identifying this message or the original compressed message.', 'Код операции сетевого протокола MongoDB для этого сообщения или исходного сжатого сообщения.'),
    'request_id': ('Request identifier used to associate replies with this wire message.', 'Идентификатор запроса для связывания ответов с этим сетевым сообщением.'),
    'response_to': ('Request identifier of the message to which this reply responds.', 'Идентификатор запроса сообщения, на которое отвечает данный ответ.'),
    'compressed_message': ('Compressed payload bytes of the MongoDB OP_COMPRESSED message.', 'Сжатые байты полезных данных сообщения MongoDB OP_COMPRESSED.'),
    'compressor_id': ('Wire-protocol identifier of the compressor used for this message.', 'Идентификатор алгоритма сжатия сообщения в сетевом протоколе.'),
    'uncompressed_size': ('Byte size of the message payload before compression.', 'Размер полезных данных сообщения в байтах до сжатия.'),
    'full_collection_name': ('Full database.collection namespace carried by the wire operation.', 'Полное пространство имён database.collection, передаваемое сетевой операцией.'),
    'cursor_id|cursor_ids': ('Server cursor identifier or array of cursor identifiers carried by the wire operation.', 'Идентификатор серверного курсора либо массив таких идентификаторов в сетевой операции.'),
    'number_of_cursor_ids': ('Number of server cursor identifiers in the supplied array.', 'Число идентификаторов серверных курсоров в переданном массиве.'),
    'number_to_return': ('Requested maximum number of result documents in the wire reply.', 'Запрошенное максимальное число документов результата в сетевом ответе.'),
    'number_to_skip': ('Number of matching documents to skip before returning query results.', 'Число подходящих документов, пропускаемых перед выдачей результатов запроса.'),
    'number_returned': ('Number of result documents included in this wire reply.', 'Число документов результата в этом сетевом ответе.'),
    'starting_from': ('Starting result-document position represented by this reply batch.', 'Начальная позиция документа результата, представленная этой порцией ответа.'),
    'selector|query': ('Encoded BSON selection/query document for the wire operation.', 'Закодированный BSON-документ выбора или запроса для сетевой операции.'),
    'update': ('Encoded BSON update specification or replacement document.', 'Закодированное BSON-описание обновления либо заменяющий документ.'),
    'return_fields_selector': ('Encoded BSON projection specifying the fields to return.', 'Закодированная BSON-проекция, задающая возвращаемые поля.'),
    'documents|document_sequence': ('Consecutive encoded BSON documents carried in this wire-message section.', 'Последовательность закодированных BSON-документов в этом разделе сетевого сообщения.'),
    'body': ('Encoded BSON command/reply body of an OP_MSG section.', 'Закодированное BSON-тело команды или ответа раздела OP_MSG.'),
    'index': ('Zero-based index of the OP_MSG section being accessed.', 'Индекс используемого раздела OP_MSG, начиная с нуля.'),
    'identifier': ('Document-sequence identifier naming this OP_MSG payload section.', 'Идентификатор последовательности документов, именующий этот раздел полезных данных OP_MSG.'),
    'kind': ('OP_MSG section kind selecting a single BSON body or document sequence.', 'Вид раздела OP_MSG: одиночное BSON-тело либо последовательность документов.'),
    'section_count': ('Number of OP_MSG sections to allocate or expose.', 'Число разделов OP_MSG для выделения или предоставления.'),
    'checksum': ('Checksum value stored in the OP_MSG wire message.', 'Значение контрольной суммы, сохраняемое в сетевом сообщении OP_MSG.'),
    'flags|flag_bits|response_flags': ('Bit flags defined by this MongoDB wire opcode for query, write or reply handling.', 'Битовые флаги этого сетевого кода операции MongoDB для обработки запроса, записи или ответа.'),
    'length': ('Encoded wire-message or section length in bytes.', 'Длина закодированного сетевого сообщения или раздела в байтах.'),
    'data': ('Encoded MongoDB wire-message bytes parsed in place.', 'Закодированные байты сетевого сообщения MongoDB для разбора на месте.'),
    'data_end': ('Receives the byte position immediately following the parsed wire message.', 'Принимает байтовую позицию сразу после разобранного сетевого сообщения.'),
    'count': ('Receives the number of scatter/gather buffer entries for the wire message.', 'Принимает число элементов scatter/gather-буферов сетевого сообщения.'),
})

C = 'databases:mongo_c_driver'
mapping(C, r'bson_.*', {
    'subtype': ('BSON binary subtype identifying the representation of the binary payload.', 'Подтип двоичного значения BSON, определяющий представление полезных данных.'),
    'javascript': ('JavaScript source text stored as the BSON code value.', 'Исходный JavaScript-текст, сохраняемый как значение BSON code.'),
    'collection': ('Collection namespace stored in the legacy BSON DBPointer value.', 'Пространство имён коллекции, сохраняемое в устаревшем значении BSON DBPointer.'),
    'regex': ('Regular-expression pattern stored in the BSON regex value.', 'Шаблон регулярного выражения, сохраняемый как значение BSON regex.'),
    'dotkey': ('Dot-separated field path used to find a descendant BSON element.', 'Путь поля с разделителями-точками для поиска вложенного элемента BSON.'),
    'offset': ('Byte offset of the BSON element within the supplied serialized document.', 'Байтовое смещение элемента BSON внутри переданного сериализованного документа.'),
    'first_exclude': ('First field name to omit when copying the BSON document.', 'Первое имя поля, исключаемого при копировании BSON-документа.'),
    'allow_multiple': ('Compatibility option for accepting multiple JSON documents; the vendored JSON reader ignores this value.', 'Настройка совместимости для приёма нескольких документов JSON; сохранённая реализация JSON-ридера игнорирует это значение.'),
    'buf_size': ('Working input-buffer size for the JSON reader in bytes.', 'Размер рабочего входного буфера JSON-ридера в байтах.'),
    'is_outermost_array': ('Whether the outermost BSON container is rendered as a JSON array.', 'Признак представления внешнего контейнера BSON как JSON-массива.'),
    'mode': ('Extended JSON representation mode: canonical, relaxed or legacy.', 'Режим представления Extended JSON: канонический, упрощённый или устаревший.'),
    'max_len': ('Maximum serialized JSON length requested by the output options.', 'Максимальная длина сериализованного JSON, заданная настройками вывода.'),
    'realloc_func_ctx': ('Application context passed to the custom BSON buffer-reallocation callback.', 'Контекст приложения для пользовательского обработчика перевыделения BSON-буфера.'),
    'realloc_func': ('Callback that resizes the caller-managed BSON buffer.', 'Обработчик изменения размера BSON-буфера, управляемого вызывающей стороной.'),
    'reached_eof': ('Receives whether the BSON reader reached end of input.', 'Принимает признак достижения BSON-ридером конца ввода.'),
    'fd': ('File descriptor supplying JSON bytes to the reader.', 'Файловый дескриптор, предоставляющий байты JSON ридеру.'),
    'close_on_destroy': ('Whether destroying the reader also closes its file descriptor.', 'Признак закрытия файлового дескриптора при уничтожении ридера.'),
    'total_size': ('Total BSON buffer capacity to reserve, in bytes.', 'Полная вместимость BSON-буфера для резервирования, в байтах.'),
    'domain': ('Error domain identifying the subsystem that produced the BSON error.', 'Домен ошибки, определяющий подсистему возникновения ошибки BSON.'),
    'code': ('Error code within the selected BSON error domain.', 'Код ошибки внутри выбранного домена ошибок BSON.'),
    'flags': ('BSON validation rules selecting which structural/text constraints are checked.', 'Правила проверки BSON, выбирающие проверяемые ограничения структуры и текста.'),
    'byte_1': ('Second vector-binary header byte containing the padding-bit field.', 'Второй байт заголовка двоичного вектора с полем битов заполнения.'),
    'vector_offset_elements': ('Starting offset within the BSON vector, measured in logical elements.', 'Начальное смещение в векторе BSON, измеренное логическими элементами.'),
    'vector_offset_bytes': ('Starting offset within the packed-bit vector, measured in bytes.', 'Начальное смещение в упакованном битовом векторе, измеренное байтами.'),
    'values_out': ('Destination array receiving decoded vector elements.', 'Целевой массив для декодированных элементов вектора.'),
    'packed_values_out': ('Destination buffer receiving packed vector bits.', 'Целевой буфер для упакованных битов вектора.'),
    'unpacked_values_out': ('Destination Boolean array receiving one value per vector bit.', 'Целевой логический массив, получающий по одному значению на бит вектора.'),
    'values': ('Source element array to write into the BSON vector.', 'Исходный массив элементов для записи в вектор BSON.'),
    'packed_values': ('Source packed bits to write into the vector.', 'Исходные упакованные биты для записи в вектор.'),
    'unpacked_values': ('Source Boolean array to pack into vector bits.', 'Исходный логический массив для упаковки в биты вектора.'),
    'binary_data': ('Serialized BSON vector-binary data whose header and payload are exposed by the view.', 'Сериализованные двоичные данные вектора BSON, заголовок и полезные данные которых предоставляет представление.'),
})
rule(C, r'bson_array_builder_append_binary(?:_uninit)?', 'length', 'Length of the BSON binary payload in bytes.', 'Длина двоичных полезных данных BSON в байтах.')
rule(C, 'bson_array_builder_append_binary', 'binary', 'Source bytes to append as a BSON binary value.', 'Исходные байты для добавления как двоичного значения BSON.')
rule(C, 'bson_array_builder_append_binary_uninit', 'binary', 'Receives the uninitialized payload area of the new BSON binary value for direct filling.', 'Принимает неинициализированную область полезных данных нового двоичного значения BSON для прямого заполнения.')
rule(C, r'bson_array_builder_append_regex.*', 'options', 'Regular-expression option letters stored with the pattern.', 'Буквы параметров регулярного выражения, сохраняемые с шаблоном.')
rule(C, 'bson_iter_regex', 'options', 'Receives the option string associated with the BSON regular expression.', 'Принимает строку параметров регулярного выражения BSON.')
rule(C, 'bson_iter_overwrite_date_time', 'value', 'BSON datetime value in milliseconds since the Unix epoch.', 'Значение даты и времени BSON в миллисекундах с начала эпохи Unix.')
rule(C, r'bson_iter_overwrite_(?:bool|double|int32|int64)', 'value', 'Replacement scalar value for the BSON element at the iterator.', 'Новое скалярное значение элемента BSON в позиции итератора.')
rule(C, r'bson_.*timestamp', 'timestamp', 'Seconds component of the BSON logical timestamp.', 'Компонент секунд логической временной метки BSON.')
rule(C, r'bson_.*timestamp', 'increment', 'Increment/ordinal component paired with the timestamp seconds.', 'Компонент приращения или порядка, сопровождающий секунды временной метки.')
rule(C, r'bson_(?:new_from_json|init_from_json|json_data_reader_ingest)', 'data', 'UTF-8 JSON input bytes to parse into BSON.', 'Входные байты JSON в UTF-8 для разбора в BSON.')
rule(C, r'bson_(?:new_from_json|init_from_json|json_data_reader_ingest)', 'len', 'Length of the JSON input in bytes, with the API terminated-string convention where supported.', 'Длина JSON-ввода в байтах с соглашением API о строке с завершающим нулём, если оно поддержано.')
rule(C, r'bson_iter_init_from_data.*', 'data', 'Encoded BSON document bytes to traverse.', 'Байты закодированного BSON-документа для обхода.')
rule(C, r'bson_iter_init_from_data.*', 'length', 'Available length of the encoded BSON document in bytes.', 'Доступная длина закодированного BSON-документа в байтах.')
rule(C, r'bson_array_as_.*_json|bson_iter_(?:dup_utf8|utf8_unsafe)', 'length', 'Receives the resulting text/string length in bytes.', 'Принимает длину результирующего текста или строки в байтах.')
rule(C, r'bson_array_builder_append_(?:symbol|utf8)', 'length', 'Length of the source text in bytes, with the API NUL-terminated convention where supported.', 'Длина исходного текста в байтах с соглашением API о завершающем NUL, если оно поддержано.')
rule(C, 'bson_iter_visit_all', 'visitor', 'Per-BSON-type callback table used to visit document elements.', 'Таблица обработчиков по типам BSON для обхода элементов документа.')
rule(C, 'bson_iter_visit_all', 'data', 'Application context passed to the BSON visitor callbacks.', 'Контекст приложения для обработчиков обхода BSON.')
rule(C, 'bson_json_reader_new', 'data', 'Application input-source context passed to the JSON reader callbacks.', 'Контекст источника ввода приложения для обработчиков JSON-ридера.')
rule(C, 'bson_json_reader_new', 'cb', 'Read callback supplying JSON bytes from the custom source.', 'Обработчик чтения байтов JSON из пользовательского источника.')
rule(C, 'bson_json_reader_new', 'dcb', 'Callback releasing the custom JSON input-source context.', 'Обработчик освобождения пользовательского контекста источника JSON.')
rule(C, 'bson_reader_set_read_func', 'func', 'Callback reading encoded BSON bytes from the custom input source.', 'Обработчик чтения закодированных байтов BSON из пользовательского источника.')
rule(C, 'bson_reader_set_destroy_func', 'func', 'Callback releasing the custom BSON reader source state.', 'Обработчик освобождения состояния пользовательского источника BSON-ридера.')
rule(C, 'bson_mem_set_vtable', 'vtable', 'Memory-allocation callback table used by BSON allocations.', 'Таблица обработчиков выделения памяти BSON.')
rule(C, 'bson_gettimeofday', 'tv', 'Receives wall-clock time as seconds and microseconds.', 'Принимает время часов реального времени в секундах и микросекундах.')
rule(C, 'bson_iter_timeval', 'tv', 'Receives the BSON datetime converted into seconds and microseconds.', 'Принимает дату и время BSON, преобразованные в секунды и микросекунды.')
rule(C, 'bson_oid_init', 'context', 'ObjectID generation context supplying the timestamp/counter/random identity state.', 'Контекст создания ObjectID с состоянием временной метки, счётчика и случайной идентификационной части.')
rule(C, 'bson_oid_init_from_data', 'data', 'Twelve raw bytes of the ObjectID value.', 'Двенадцать исходных байтов значения ObjectID.')
rule(C, 'bson_oid_to_string', 'str', 'Destination for the 24 hexadecimal ObjectID characters plus the terminating NUL.', 'Место записи 24 шестнадцатеричных символов ObjectID и завершающего NUL.')
rule(C, 'bson_oid_is_valid', 'length', 'Length in bytes of the candidate hexadecimal ObjectID text.', 'Длина проверяемого шестнадцатеричного текста ObjectID в байтах.')
rule(C, 'bson_decimal128_from_string_w_len', 'len', 'Length in bytes of the decimal text to parse as Decimal128.', 'Длина десятичного текста в байтах для разбора в Decimal128.')
rule(C, r'(?:bson|mongoc)_check_version', 'required_major|required_minor|required_micro', 'Required version component used to test library compatibility.', 'Требуемый компонент версии для проверки совместимости библиотеки.')
rule(C, r'bson_v?snprintf|bson_strncpy', 'size', 'Destination text-buffer capacity in bytes, including terminator space.', 'Вместимость целевого текстового буфера в байтах, включая место для завершающего нуля.')
rule(C, 'bson_strndup', 'n_bytes', 'Maximum number of source string bytes to duplicate.', 'Максимальное число байтов исходной строки для копирования.')
rule(C, 'bson_strnlen', 's', 'String whose bounded byte length is measured.', 'Строка, ограниченная длина которой измеряется в байтах.')
rule(C, 'bson_strnlen', 'maxlen', 'Maximum number of string bytes to examine.', 'Максимальное число исследуемых байтов строки.')
rule(C, 'bson_strcasecmp', 's1|s2', 'One of the strings compared without ASCII case distinctions.', 'Одна из строк, сравниваемых без различия регистра ASCII.')
rule(C, 'bson_strfreev', 'strv', 'NULL-terminated string-pointer array whose strings and storage are released.', 'Массив указателей на строки с завершающим NULL, строки и память которого освобождаются.')
rule(C, 'bson_strerror_r', 'err_code', 'System error number to describe.', 'Номер системной ошибки для описания.')
rule(C, 'bson_strerror_r', 'buf', 'Destination buffer for the system error description.', 'Целевой буфер для описания системной ошибки.')
rule(C, 'bson_ascii_strtoll', 'base', 'Radix for parsing the ASCII integer text.', 'Основание системы счисления для разбора ASCII-текста целого.')
rule(C, 'bson_ascii_strtoll', 'endptr', 'Receives the position immediately after the parsed integer text.', 'Принимает позицию сразу после разобранного текста целого.')
rule(C, 'bson_is_power_of_two', 'v', 'Unsigned integer tested for being a power of two.', 'Беззнаковое целое для проверки на степень двойки.')
rule(C, 'bson_isspace', 'c', 'Character code tested for ASCII whitespace.', 'Код символа для проверки на пробел ASCII.')
rule(C, 'bson_utf8_from_unichar', 'unichar', 'Unicode scalar value to encode as UTF-8.', 'Скалярное значение Unicode для кодирования в UTF-8.')
rule(C, 'bson_utf8_from_unichar', 'utf8', 'Destination for the encoded UTF-8 character bytes.', 'Место записи байтов символа в UTF-8.')
rule(C, 'bson_utf8_from_unichar', 'len', 'Receives the number of UTF-8 bytes written.', 'Принимает число записанных байтов UTF-8.')
rule(C, 'bson_vector_binary_view_impl_as_const', 'view', 'Writable vector-binary view to expose as a read-only view of the same header and data.', 'Изменяемое представление двоичного вектора для получения представления тех же заголовка и данных только для чтения.')
object_role(C, 'bson_json_opts_t', 'Extended JSON rendering options: representation mode, output limit and outermost-array setting.', 'Настройки вывода Extended JSON: режим представления, предел вывода и признак внешнего массива.')
object_role(C, 'bcon_append_ctx_t', 'BCON construction context tracking the nesting stack while appending BSON documents and arrays.', 'Контекст построения BCON со стеком вложенности при добавлении документов и массивов BSON.')
object_role(C, 'bcon_extract_ctx_t', 'BCON extraction context tracking the nesting stack and current BSON traversal.', 'Контекст извлечения BCON со стеком вложенности и текущим обходом BSON.')
rule(C, r'bcon_ensure_.*', '_t', 'Value or storage address passed through the BCON compile-time C-type check; the helper returns it unchanged.', 'Значение или адрес памяти, проходящий проверку C-типа BCON при компиляции; помощник возвращает его без изменения.')
rule(C, 'bcon_new', 'unused', 'Unused fixed argument that anchors the variadic BCON construction interface.', 'Неиспользуемый фиксированный аргумент, задающий начало вариативного интерфейса построения BCON.')
mapping(C, r'utf8proc_.*', {
    'str': ('UTF-8 text to decode, normalize or transform according to this Unicode operation.', 'Текст UTF-8 для декодирования, нормализации или преобразования согласно этой Unicode-операции.'),
    'codepoint|c': ('Unicode code point whose validity, case, category or display width is processed.', 'Кодовая точка Unicode, для которой обрабатываются допустимость, регистр, категория или ширина отображения.'),
    'codepoint1|codepoint2': ('Adjacent Unicode code point used to test the grapheme-cluster boundary between the pair.', 'Соседняя кодовая точка Unicode для проверки границы графемного кластера между парой.'),
    'codepoint_ref': ('Receives the Unicode code point decoded from the next UTF-8 sequence.', 'Принимает кодовую точку Unicode, декодированную из следующей последовательности UTF-8.'),
    'buffer': ('Destination array of decomposed Unicode code points.', 'Целевой массив разложенных кодовых точек Unicode.'),
    'bufsize': ('Capacity of the decomposition destination, measured in Unicode code-point entries.', 'Вместимость назначения разложения, измеренная элементами кодовых точек Unicode.'),
    'options': ('Unicode processing flags selecting normalization, decomposition, case folding and filtering.', 'Флаги обработки Unicode для нормализации, разложения, свёртки регистра и фильтрации.'),
    'dstptr': ('Receives the allocated transformed UTF-8 string.', 'Принимает выделенную преобразованную строку UTF-8.'),
    'custom_func': ('Application callback mapping individual Unicode code points before normalization.', 'Обработчик приложения для преобразования отдельных кодовых точек Unicode перед нормализацией.'),
    'custom_data': ('Application context passed to the custom Unicode mapping callback.', 'Контекст приложения для пользовательского обработчика преобразования Unicode.'),
    'errcode': ('utf8proc error code whose message is requested.', 'Код ошибки utf8proc, сообщение которой запрашивается.'),
})

C = 'control_extra:lwip'
mapping(C, r'(?:ip4_output.*|ip6_output.*)', {
    'ttl': ('IPv4 time-to-live hop limit written into the outgoing packet.', 'Предел числа переходов IPv4 time-to-live, записываемый в исходящий пакет.'),
    'tos': ('IPv4 type-of-service/traffic-class byte for the outgoing packet.', 'Байт типа обслуживания или класса трафика IPv4 для исходящего пакета.'),
    'proto': ('IPv4 protocol number identifying the encapsulated transport payload.', 'Номер протокола IPv4, определяющий вложенные транспортные данные.'),
    'hl': ('IPv6 hop limit for the outgoing packet.', 'Предел числа переходов IPv6 для исходящего пакета.'),
    'tc': ('IPv6 traffic-class field for the outgoing packet.', 'Поле класса трафика IPv6 для исходящего пакета.'),
    'nexth': ('IPv6 next-header protocol number identifying the payload.', 'Номер протокола следующего заголовка IPv6, определяющий полезные данные.'),
    'ip_options': ('IPv4 header option bytes to include in the packet.', 'Байты параметров заголовка IPv4 для включения в пакет.'),
    'optlen': ('Length of the IPv4 options in bytes.', 'Длина параметров IPv4 в байтах.'),
})
mapping(C, r'(?:altcp|tcp|netconn)_.*', {
    'local': ('Whether to query the local endpoint rather than the remote endpoint.', 'Признак запроса локального конца соединения вместо удалённого.'),
    'port': ('Receives the queried local or remote transport port.', 'Принимает запрошенный локальный или удалённый транспортный порт.'),
    'backlog': ('Maximum number of pending incoming TCP connections.', 'Максимальное число ожидающих входящих TCP-соединений.'),
    'ip_type': ('IP address-family mode used to create the connection.', 'Режим семейства IP-адресов для создаваемого соединения.'),
    'shut_rx': ('Whether to stop receiving data on this connection.', 'Признак прекращения приёма данных этим соединением.'),
    'shut_tx': ('Whether to stop transmitting data on this connection.', 'Признак прекращения передачи данных этим соединением.'),
    'apiflags': ('lwIP write/receive flags controlling copying, continuation and blocking behaviour for this operation.', 'Флаги записи или приёма lwIP для копирования, продолжения и блокирующего поведения этой операции.'),
})
rule(C, r'(?:altcp|tcp)_poll', 'interval', 'Polling interval measured in coarse TCP timer ticks.', 'Интервал опроса в тактах медленного таймера TCP.')
rule(C, r'(?:altcp|tcp)_poll', 'poll', 'Callback run periodically while the TCP connection is idle.', 'Обработчик, периодически вызываемый при бездействии TCP-соединения.')
rule(C, 'altcp_accept', 'accept', 'Callback handling newly accepted incoming connections.', 'Обработчик вновь принятых входящих соединений.')
rule(C, 'altcp_connect', 'connected', 'Callback notified when the outgoing connection completes.', 'Обработчик уведомления о завершении исходящего подключения.')
rule(C, 'altcp_err', 'err', 'Callback notified when the connection fails or is aborted.', 'Обработчик уведомления об ошибке или прерывании соединения.')
rule(C, 'altcp_recv', 'recv', 'Callback receiving incoming packet-buffer data or the end-of-stream indication.', 'Обработчик входящих данных в буфере пакета или признака конца потока.')
rule(C, 'altcp_sent', 'sent', 'Callback notified when transmitted TCP bytes are acknowledged.', 'Обработчик уведомления о подтверждении переданных байтов TCP.')
rule(C, 'altcp_arg', 'arg', 'Application connection context passed to the registered altcp callbacks.', 'Контекст соединения приложения для зарегистрированных обработчиков altcp.')
rule(C, 'altcp_tcp_alloc', 'arg', 'Unused allocator-context slot in the plain TCP altcp allocator.', 'Неиспользуемое поле контекста аллокатора в обычном TCP-аллокаторе altcp.')
rule(C, 'altcp_tls_alloc', 'arg', 'TLS configuration passed through the generic altcp allocator context.', 'Настройки TLS, переданные через общий контекст аллокатора altcp.')
rule(C, r'altcp_new.*', 'allocator', 'altcp connection-construction callback and its allocator context.', 'Обработчик создания соединения altcp и связанный контекст аллокатора.')
rule(C, 'altcp_keepalive_enable', 'idle', 'Idle period in milliseconds before TCP keepalive probing begins.', 'Период бездействия в миллисекундах перед началом проверок TCP keepalive.')
rule(C, 'altcp_keepalive_enable', 'intvl', 'Interval in milliseconds between TCP keepalive probes.', 'Интервал между проверками TCP keepalive в миллисекундах.')
rule(C, 'altcp_keepalive_enable', 'count', 'Number of unanswered keepalive probes allowed before the connection is considered failed.', 'Допустимое число проверок keepalive без ответа до признания соединения неисправным.')
rule(C, 'altcp_listen_with_backlog_and_err', 'err', 'Receives the reason conversion to a listening connection failed.', 'Принимает причину ошибки перевода соединения в слушающее состояние.')
rule(C, 'altcp_setprio', 'prio', 'TCP connection priority used when reclaiming connection resources.', 'Приоритет TCP-соединения, используемый при освобождении ресурсов соединений.')
rule(C, r'(?:altcp_recved|netconn_tcp_recvd)', 'len', 'Number of received bytes consumed by the application and returned to the TCP receive window.', 'Число принятых байтов, потреблённых приложением и возвращаемых в окно приёма TCP.')
rule(C, r'(?:altcp_write|netconn_write_partly)', 'dataptr', 'Application bytes to queue for TCP transmission.', 'Байты приложения для постановки в очередь передачи TCP.')
rule(C, r'(?:altcp_write|netconn_write_partly)', 'len|size', 'Number of application bytes offered for TCP transmission.', 'Число байтов приложения, предлагаемых для передачи TCP.')
rule(C, r'netconn_write.*', 'bytes_written', 'Receives the number of input bytes accepted for transmission.', 'Принимает число входных байтов, принятых для передачи.')
rule(C, 'netconn_write_vectors_partly', 'vectors', 'Array of source byte spans to queue as a TCP write.', 'Массив исходных участков байтов для постановки в очередь записи TCP.')
rule(C, 'netconn_write_vectors_partly', 'vectorcnt', 'Number of source byte spans in the vectors array.', 'Число исходных участков байтов в массиве vectors.')
rule(C, r'altcp_tls_.*', 'config|conf', 'TLS configuration containing endpoint credentials, trusted certificates and negotiated-protocol settings.', 'Настройки TLS с учётными данными конца соединения, доверенными сертификатами и настройками согласования протоколов.')
rule(C, r'altcp_tls_.*', 'cert|ca', 'Encoded certificate or trusted-CA certificate bytes required by this TLS configuration operation.', 'Байты закодированного сертификата либо доверенного CA для этой операции настройки TLS.')
rule(C, r'altcp_tls_.*', 'privkey', 'Encoded private-key bytes for the TLS endpoint identity.', 'Байты закодированного закрытого ключа идентификации конца TLS-соединения.')
rule(C, r'altcp_tls_.*', 'privkey_pass', 'Password bytes used to decrypt the encoded TLS private key.', 'Байты пароля для расшифровки закодированного закрытого ключа TLS.')
rule(C, r'altcp_tls_.*', 'protos', 'ALPN protocol-name list offered/accepted during TLS negotiation.', 'Список имён протоколов ALPN, предлагаемых или принимаемых при согласовании TLS.')
rule(C, 'altcp_tls_create_config_server', 'cert_count', 'Number of server certificate/key pairs for which configuration space is reserved.', 'Число пар сертификат/ключ сервера, для которых резервируются настройки.')
rule(C, r'altcp_tls_(?:get|init|free)_session', 'dest', 'TLS session-cache object initialized, populated or released by this operation.', 'Объект кэша TLS-сеанса, инициализируемый, заполняемый или освобождаемый этой операцией.')
rule(C, 'altcp_tls_set_session', 'from', 'Saved TLS session state supplied for session resumption.', 'Сохранённое состояние TLS-сеанса для возобновления.')
rule(C, r'(?:netconn_gethostbyname.*|lwip_gethostbyname.*)', 'name', 'Host name to resolve to an IP address.', 'Имя узла для разрешения в IP-адрес.')
rule(C, 'netconn_gethostbyname_addrtype', 'dns_addrtype', 'IPv4/IPv6 lookup preference for the DNS result.', 'Предпочтение поиска IPv4/IPv6 для DNS-результата.')
rule(C, r'netconn_.*', 'if_idx', 'Network-interface index selecting the interface used by this connection/group operation.', 'Индекс сетевого интерфейса, выбирающий интерфейс операции соединения или группы.')
rule(C, r'netconn_join_leave_group.*', 'join_or_leave', 'Whether to join or leave the selected multicast group.', 'Признак присоединения к выбранной multicast-группе или выхода из неё.')
rule(C, 'netconn_new_with_proto_and_callback', 'proto', 'IP protocol number for the new raw/network connection.', 'Номер IP-протокола нового сырого или сетевого соединения.')
rule(C, 'netconn_new_with_proto_and_callback', 'callback', 'Callback notified of connection send/receive readiness and errors.', 'Обработчик уведомлений о готовности соединения к передаче или приёму и об ошибках.')
rule(C, 'netbuf_alloc', 'size', 'Payload byte capacity to allocate for the network buffer.', 'Вместимость полезных данных сетевого буфера в байтах для выделения.')
rule(C, 'netbuf_ref', 'dataptr', 'External payload bytes referenced by the network buffer.', 'Внешние байты полезных данных, на которые ссылается сетевой буфер.')
rule(C, 'netbuf_ref', 'size', 'Length of the referenced network payload in bytes.', 'Длина указанных полезных данных сети в байтах.')
rule(C, 'netbuf_data', 'dataptr', 'Receives the address of the current network-buffer payload segment.', 'Принимает адрес текущего участка полезных данных сетевого буфера.')
rule(C, 'netbuf_data', 'len', 'Receives the byte length of the current network-buffer payload segment.', 'Принимает длину текущего участка полезных данных сетевого буфера в байтах.')
rule(C, r'netif(?:api_netif)?_add(?:_noaddr)?', 'state', 'Network-interface driver state retained by the netif object.', 'Состояние драйвера сетевого интерфейса, сохраняемое объектом netif.')
rule(C, r'netif(?:api_netif)?_add(?:_noaddr)?', 'init', 'Callback initializing the network-interface driver and link-layer settings.', 'Обработчик инициализации драйвера сетевого интерфейса и параметров канального уровня.')
rule(C, r'netif(?:api_netif)?_add(?:_noaddr)?', 'input', 'Callback delivering received packet buffers from the interface into the IP stack.', 'Обработчик передачи принятых буферов пакетов с интерфейса в IP-стек.')
rule(C, r'netif_set_.*callback', 'link_callback|remove_callback|status_callback', 'Callback notified when the selected interface link/removal/status condition changes.', 'Обработчик уведомления об изменении выбранного состояния канала, удалении или состоянии интерфейса.')
rule(C, 'netifapi_netif_common', 'voidfunc|errtfunc', 'Network-interface operation executed in the TCP/IP thread, with the corresponding void/error-return signature.', 'Операция сетевого интерфейса, выполняемая в потоке TCP/IP, с соответствующей сигнатурой без результата или с кодом ошибки.')
rule(C, r'netifapi_arp_.*', 'type', 'ARP entry kind controlling the permanence/handling of the mapping.', 'Вид ARP-записи, управляющий постоянством и обработкой соответствия.')
rule(C, 'netifapi_arp_add', 'ethaddr', 'Ethernet hardware address to associate with the IP address in ARP.', 'Аппаратный Ethernet-адрес для связывания с IP-адресом в ARP.')
rule(C, r'(?:lwip_if_indextoname|netifapi_netif_index_to_name)', 'ifindex|index', 'Network-interface index to resolve to its name.', 'Индекс сетевого интерфейса для получения его имени.')
rule(C, r'(?:lwip_if_indextoname|netifapi_netif_index_to_name)', 'ifname|name', 'Destination buffer for the network-interface name.', 'Целевой буфер для имени сетевого интерфейса.')
rule(C, r'(?:lwip_if_nametoindex|netifapi_netif_name_to_index)', 'ifname|name', 'Network-interface name whose index is requested.', 'Имя сетевого интерфейса, индекс которого запрашивается.')
rule(C, 'netifapi_netif_name_to_index', 'index', 'Receives the network-interface index.', 'Принимает индекс сетевого интерфейса.')
rule(C, 'raw_recv', 'recv', 'Callback receiving packets delivered to the raw IP connection.', 'Обработчик пакетов, доставленных сырому IP-соединению.')
rule(C, 'raw_recv', 'recv_arg', 'Application context passed to the raw packet-receive callback.', 'Контекст приложения для обработчика приёма сырых пакетов.')
rule(C, r'(?:sys_timeout.*|tcpip_timeout|tcpip_untimeout)', 'handler|h', 'Timeout callback scheduled in or removed from the TCP/IP timer queue.', 'Обработчик тайм-аута, планируемый в очереди таймеров TCP/IP либо удаляемый из неё.')
rule(C, r'(?:sys_timeout.*|tcpip_timeout)', 'msecs', 'Delay before invoking the timeout callback, in milliseconds.', 'Задержка до вызова обработчика тайм-аута, в миллисекундах.')
rule(C, r'(?:sys_timeout.*|tcpip_timeout|tcpip_untimeout|tcpip_init)', 'arg', 'Application context passed to the scheduled timeout/initialization callback.', 'Контекст приложения для запланированного обработчика тайм-аута или инициализации.')
rule(C, 'sys_timeout_debug', 'handler_name', 'Diagnostic name of the scheduled timeout callback.', 'Диагностическое имя запланированного обработчика тайм-аута.')
rule(C, r'tcpip_(?:callback.*|try_callback)', 'function', 'Application callback executed in the TCP/IP core thread.', 'Обработчик приложения, выполняемый в основном потоке TCP/IP.')
rule(C, r'tcpip_(?:callback.*|try_callback)', 'ctx', 'Application context passed to the TCP/IP-thread callback.', 'Контекст приложения для обработчика в потоке TCP/IP.')
rule(C, r'tcpip_callbackmsg_.*', 'msg', 'Preallocated callback message carrying a function and its context for the TCP/IP thread.', 'Предварительно выделенное сообщение с функцией и контекстом для вызова в потоке TCP/IP.')
rule(C, 'tcpip_init', 'tcpip_init_done', 'Callback notified when TCP/IP thread initialization has completed.', 'Обработчик уведомления о завершении инициализации потока TCP/IP.')
rule(C, 'tcpip_inpkt', 'input_fn', 'Protocol input function used to process the submitted packet in the TCP/IP thread.', 'Функция ввода протокола для обработки переданного пакета в потоке TCP/IP.')
rule(C, r'udp_send.*', 'dst_port', 'Destination UDP port for the outgoing datagram.', 'Порт UDP назначения исходящей датаграммы.')
rule(C, r'udp_send.*', 'have_chksum', 'Whether a payload checksum has already been computed and supplied.', 'Признак предварительного вычисления и передачи контрольной суммы полезных данных.')
rule(C, r'udp_send.*', 'chksum', 'Precomputed payload checksum used to build the UDP checksum.', 'Предварительно вычисленная контрольная сумма полезных данных для формирования контрольной суммы UDP.')

C = 'network_extra:libevent'
object_role(C, 'bufferevent_rate_limit_group', 'Shared bandwidth group tracking read/write token budgets and totals across its buffered connections.', 'Общая группа пропускной способности с бюджетами токенов чтения и записи и суммарными счётчиками буферизованных соединений.')
object_role(C, 'ev_token_bucket_cfg', 'Token-bucket configuration with read/write rates, burst limits and replenishment interval.', 'Настройки token bucket со скоростями чтения и записи, пределами всплесков и интервалом пополнения.')
object_role(C, 'event_config', 'Event-loop configuration selecting backend features, dispatch limits and loop behaviour.', 'Настройки цикла событий: возможности бэкенда, пределы диспетчеризации и поведение цикла.')
object_role(C, 'evbuffer_file_segment', 'File region referenced by an event buffer, with its offset, length and cleanup state.', 'Область файла, на которую ссылается буфер событий, со смещением, длиной и состоянием очистки.')
object_role(C, 'evbuffer_cb_entry', 'Registered event-buffer change callback entry.', 'Запись зарегистрированного обработчика изменения буфера событий.')
object_role(C, 'evdns_server_port', 'Listening DNS server endpoint with its socket and request callback.', 'Слушающий конец DNS-сервера с сокетом и обработчиком запросов.')
object_role(C, 'evdns_getaddrinfo_request', 'Pending asynchronous hostname/service-resolution request.', 'Ожидающий асинхронный запрос разрешения имени узла и сервиса.')
object_role(C, 'evhttp_bound_socket', 'HTTP listener binding holding the bound socket and connection listener.', 'Привязка HTTP-слушателя с привязанным сокетом и обработчиком соединений.')
object_role(C, 'evutil_monotonic_timer', 'Clock-conversion state used to obtain monotonic event-loop timestamps.', 'Состояние преобразования часов для получения монотонных временных меток цикла событий.')
object_role(C, 'evrpc_pool', 'RPC client connection pool used to schedule and dispatch outgoing requests.', 'Пул клиентских RPC-соединений для планирования и отправки исходящих запросов.')
object_role(C, 'evrpc_base', 'RPC server registry mapping method names to request handlers and serialization callbacks.', 'Реестр RPC-сервера, сопоставляющий имена методов обработчикам запросов и сериализации.')
object_role(C, 'evrpc', 'RPC method registration containing its request/reply serializers and handler.', 'Регистрация RPC-метода с сериализаторами запросов и ответов и обработчиком.')
object_role(C, 'evrpc_req_generic', 'Active RPC request object containing its decoded request and reply state.', 'Объект активного RPC-запроса с декодированными данными запроса и состоянием ответа.')
object_role(C, 'evrpc_request_wrapper', 'Client RPC request context with its connection-pool association and completion callback.', 'Контекст клиентского RPC-запроса с пулом соединений и обработчиком завершения.')
mapping(C, r'bufferevent_.*', {
    'decr': ('Number of bytes to deduct from the selected read/write token budget.', 'Число байтов, вычитаемых из выбранного бюджета токенов чтения или записи.'),
    'total_read_out': ('Receives the cumulative number of bytes read by the rate-limit group.', 'Принимает суммарное число байтов, прочитанных группой ограничения скорости.'),
    'total_written_out': ('Receives the cumulative number of bytes written by the rate-limit group.', 'Принимает суммарное число байтов, записанных группой ограничения скорости.'),
    'share': ('Minimum per-connection bandwidth share within the rate-limit group, in bytes.', 'Минимальная доля пропускной способности на соединение в группе ограничения, в байтах.'),
    'size': ('Maximum bytes handled by one underlying read/write operation.', 'Максимальное число байтов одной базовой операции чтения или записи.'),
    'allow_dirty_shutdown': ('Whether to treat TLS closure without close-notify as an ordinary shutdown.', 'Признак трактовки закрытия TLS без close-notify как обычного завершения.'),
    'sa': ('Remote socket address for the buffered connection.', 'Удалённый адрес сокета буферизованного соединения.'),
    'socklen': ('Size of the supplied socket-address structure in bytes.', 'Размер переданной структуры адреса сокета в байтах.'),
    'family': ('Address family requested for hostname resolution.', 'Семейство адресов для разрешения имени узла.'),
    'options': ('Callback-trigger options, including deferred invocation where selected.', 'Параметры вызова обработчика, включая отложенный вызов, если он выбран.'),
})
rule(C, r'event(?:_base)?_loop', 'flags', 'Event-loop run flags such as a single iteration or nonblocking dispatch.', 'Флаги запуска цикла событий, например одна итерация или неблокирующая диспетчеризация.')
rule(C, r'event(?:_base)?_loopexit', 'tv', 'Delay after which the event loop should exit; a missing interval requests exit after the current callbacks.', 'Задержка до выхода из цикла событий; отсутствие интервала запрашивает выход после текущих обработчиков.')
rule(C, 'event_base_init_common_timeout', 'duration', 'Timeout interval to share efficiently among many events.', 'Интервал тайм-аута для эффективного совместного использования многими событиями.')
rule(C, 'event_base_gettimeofday_cached', 'tv', 'Receives the event loop cached wall-clock time.', 'Принимает кэшированное время часов реального времени цикла событий.')
rule(C, r'(?:event_gettime_monotonic|evutil_gettime_monotonic)', 'tp', 'Receives the current monotonic time as a timeval.', 'Принимает текущее монотонное время в виде timeval.')
rule(C, 'evutil_gettimeofday', 'tv', 'Receives current wall-clock time as seconds and microseconds.', 'Принимает текущее время часов реального времени в секундах и микросекундах.')
rule(C, 'evutil_gettimeofday', 'tz', 'Legacy timezone output/context slot of the gettimeofday compatibility interface.', 'Устаревшее поле часового пояса интерфейса совместимости gettimeofday.')
rule(C, 'event_base_active_by_signal', 'sig', 'Signal number whose registered events should be activated.', 'Номер сигнала, зарегистрированные события которого следует активировать.')
rule(C, r'event_base_get_(?:num|max)_events', 'type', 'Mask selecting which registered/active/virtual event categories to count.', 'Маска категорий зарегистрированных, активных или виртуальных событий для подсчёта.')
rule(C, 'event_base_get_max_events', 'clear', 'Whether to reset the recorded maximum after querying it.', 'Признак сброса записанного максимума после запроса.')
rule(C, r'event(?:_base)?_priority_init', 'npriorities', 'Number of event priority queues to configure.', 'Число настраиваемых очередей приоритета событий.')
rule(C, 'event_priority_set', 'pri', 'Priority-queue index assigned to the event.', 'Индекс очереди приоритета, назначаемой событию.')
rule(C, 'event_config_set_flag', 'flag', 'Event-base configuration flag to enable.', 'Включаемый флаг настройки базы событий.')
rule(C, r'event_(?:free_)?finalize', 'flags', 'Finalization mode flags defined by the libevent API.', 'Флаги режима завершения, определённые API libevent.')
rule(C, r'event_(?:free_)?finalize', 'cb', 'Callback invoked after the event is safely finalized.', 'Обработчик, вызываемый после безопасного завершения события.')
rule(C, r'event_(?:new|base_once)', 'arg2', 'Socket descriptor or signal number observed by the new event.', 'Дескриптор сокета или номер сигнала, наблюдаемый новым событием.')
rule(C, r'event_(?:new|base_once)', 'arg3', 'Event mask selecting read, write, signal, persistence and other registration flags.', 'Маска события для выбора чтения, записи, сигнала, постоянства и других флагов регистрации.')
rule(C, r'event_(?:new|base_once)', 'arg4', 'Callback invoked when this event becomes active.', 'Обработчик, вызываемый при активации события.')
rule(C, r'event_(?:new|base_once)', 'arg5', 'Application context passed to the event callback.', 'Контекст приложения для обработчика события.')
rule(C, 'event_base_once', 'arg6', 'Timeout interval after which the one-shot event is activated.', 'Интервал тайм-аута, после которого активируется однократное событие.')
rule(C, 'event_assign', 'arg3', 'Socket descriptor or signal number associated with the event.', 'Дескриптор сокета или номер сигнала, связанный с событием.')
rule(C, 'event_assign', 'arg4', 'Read/write/signal/persistence event flags to register.', 'Регистрируемые флаги чтения, записи, сигнала и постоянства события.')
rule(C, 'event_assign', 'arg5', 'Callback invoked when the assigned event becomes active.', 'Обработчик, вызываемый при активации назначенного события.')
rule(C, 'event_assign', 'arg6', 'Application context passed to the assigned event callback.', 'Контекст приложения для обработчика назначенного события.')
mapping(C, r'event_(?:new|assign|once|set|base_once)', {
    'fd': ('Socket descriptor or signal number monitored by the event.', 'Дескриптор сокета или номер сигнала, наблюдаемый событием.'),
    'events': ('Read/write/signal/persistence event flags to register.', 'Регистрируемые флаги чтения, записи, сигнала и постоянства события.'),
    'callback': ('Callback invoked when the registered event is active.', 'Обработчик, вызываемый при активности зарегистрированного события.'),
    'arg': ('Application context passed to the registered event callback.', 'Контекст приложения для зарегистрированного обработчика события.'),
    'tv': ('Timeout interval for the one-shot event.', 'Интервал тайм-аута однократного события.'),
})
mapping(C, 'event_get_assignment', {
    'fd_out': ('Receives the socket/signal descriptor assigned to the event.', 'Принимает дескриптор сокета или сигнала, назначенный событию.'),
    'events_out': ('Receives the event registration flags.', 'Принимает флаги регистрации события.'),
    'callback_out': ('Receives the callback registered for the event.', 'Принимает обработчик, зарегистрированный для события.'),
    'arg_out': ('Receives the application context registered with the callback.', 'Принимает контекст приложения, зарегистрированный с обработчиком.'),
})
rule(C, 'event_set_fatal_callback', 'cb', 'Callback notified of fatal libevent errors.', 'Обработчик уведомления о фатальных ошибках libevent.')
rule(C, 'evbuffer_file_segment_add_cleanup_cb', 'cb', 'Callback invoked when the referenced file segment is no longer needed.', 'Обработчик, вызываемый, когда указанный участок файла больше не нужен.')
rule(C, 'evbuffer_file_segment_add_cleanup_cb', 'arg', 'Application context passed to the file-segment cleanup callback.', 'Контекст приложения для обработчика очистки участка файла.')
rule(C, 'evbuffer_remove_cb', 'cb', 'Previously registered buffer-change callback to remove.', 'Ранее зарегистрированный обработчик изменения буфера для удаления.')
rule(C, 'evbuffer_remove_cb', 'cbarg', 'Registered callback context used together with the function to identify the entry.', 'Зарегистрированный контекст обработчика, используемый вместе с функцией для поиска записи.')
rule(C, 'evconnlistener_new_bind', 'sa', 'Local socket address on which incoming connections are accepted.', 'Локальный адрес сокета для приёма входящих соединений.')
rule(C, 'evconnlistener_set_cb', 'cb', 'Callback handling each newly accepted connection.', 'Обработчик каждого вновь принятого соединения.')
rule(C, 'evconnlistener_set_cb', 'arg', 'Application context passed to the accept callback.', 'Контекст приложения для обработчика приёма соединения.')
rule(C, 'evconnlistener_set_error_cb', 'errorcb', 'Callback notified of errors on the connection listener.', 'Обработчик уведомления об ошибках слушателя соединений.')
mapping(C, r'evdns_.*', {
    'ip_as_string': ('DNS nameserver IP address, optionally with an explicit port, in textual form.', 'Текстовый IP-адрес DNS-сервера с необязательным явным портом.'),
    'hosts_fname': ('Local hosts-file path whose name/address mappings are loaded.', 'Путь локального файла hosts для загрузки соответствий имён и адресов.'),
    'initialize_nameservers': ('Whether to load the system nameserver configuration when creating the DNS base.', 'Признак загрузки системных настроек DNS-серверов при создании базы DNS.'),
    'ttl': ('Time to live in seconds attached to the DNS reply record.', 'Время жизни в секундах, присоединяемое к записи DNS-ответа.'),
    'name': ('DNS owner name of the reply record.', 'DNS-имя владельца записи ответа.'),
    'n': ('Number of IP addresses included in the DNS reply.', 'Число IP-адресов в DNS-ответе.'),
    'addrs': ('Array of binary IPv4/IPv6 addresses returned in the DNS answer.', 'Массив двоичных адресов IPv4/IPv6, возвращаемых в DNS-ответе.'),
    'cname': ('Canonical DNS name used as the CNAME record target.', 'Каноническое DNS-имя цели записи CNAME.'),
    'in': ('IPv4 address for which the reverse PTR answer is constructed.', 'IPv4-адрес, для которого строится обратный ответ PTR.'),
    'inaddr_name': ('Reverse-DNS name supplied for the PTR answer.', 'Имя обратного DNS, переданное для ответа PTR.'),
    'section': ('DNS reply section into which the record is inserted.', 'Раздел DNS-ответа, в который вставляется запись.'),
    'type': ('DNS resource-record type of the inserted answer.', 'Тип ресурсной записи DNS вставляемого ответа.'),
    'dns_class': ('DNS class of the inserted answer.', 'Класс DNS вставляемого ответа.'),
    'is_name': ('Whether the record payload should be encoded as a DNS name.', 'Признак кодирования полезных данных записи как DNS-имени.'),
    'data': ('Type-specific DNS record payload to include in the answer.', 'Полезные данные выбранного типа DNS-записи для включения в ответ.'),
    'socket': ('UDP socket on which the DNS server listens for requests.', 'Сокет UDP, на котором DNS-сервер принимает запросы.'),
})
rule(C, 'evdns_server_request_get_requesting_addr', 'sa', 'Destination for the DNS requester socket address.', 'Место записи адреса сокета отправителя DNS-запроса.')
rule(C, 'evdns_server_request_get_requesting_addr', 'addr_len', 'Capacity of the destination socket-address buffer in bytes.', 'Вместимость целевого буфера адреса сокета в байтах.')
rule(C, 'evdns_base_nameserver_sockaddr_add', 'sa', 'DNS nameserver socket address to add to the resolver.', 'Адрес сокета DNS-сервера для добавления в резолвер.')
rule(C, 'evdns_base_nameserver_sockaddr_add', 'len', 'Size of the nameserver socket-address structure in bytes.', 'Размер структуры адреса сокета DNS-сервера в байтах.')
rule(C, r'evdns_(?:add_server_port|base_nameserver_sockaddr_add|server_request_set_flags)', 'flags', 'DNS server/record setup flags defined for this particular libevent DNS operation.', 'Флаги настройки DNS-сервера или записи, определённые для этой операции DNS в libevent.')
rule(C, 'evdns_add_server_port', 'callback', 'Callback handling DNS requests received on the server socket.', 'Обработчик DNS-запросов, полученных серверным сокетом.')
rule(C, 'evdns_getaddrinfo', 'nodename', 'Host name or numeric host address to resolve.', 'Имя узла либо числовой адрес узла для разрешения.')
rule(C, 'evdns_getaddrinfo', 'servname', 'Service name or numeric port text to resolve for the requested host.', 'Имя сервиса либо текстовый номер порта для разрешения у запрошенного узла.')
rule(C, 'evdns_getaddrinfo', 'hints_in', 'Address-resolution constraints: address family, socket type, protocol and resolution flags.', 'Ограничения разрешения адресов: семейство адресов, тип сокета, протокол и флаги разрешения.')
rule(C, 'evdns_getaddrinfo', 'cb', 'Callback receiving the completed asynchronous address-resolution result.', 'Обработчик завершённого асинхронного результата разрешения адресов.')
rule(C, 'evdns_getaddrinfo', 'arg', 'Application context passed to the address-resolution callback.', 'Контекст приложения для обработчика разрешения адресов.')
rule(C, 'evdns_server_request_respond', 'err', 'DNS response error/status code to send to the requester.', 'Код ошибки или состояния DNS-ответа для отправки запрашивающему.')
rule(C, 'evdns_set_random_bytes_fn', 'fn', 'Random-byte generator used for DNS request randomization.', 'Генератор случайных байтов для рандомизации DNS-запросов.')

C = 'network_extra:libevent'
mapping(C, r'evhttp_.*', {
    'family': ('Address family used for HTTP connection resolution.', 'Семейство адресов для разрешения HTTP-соединения.'),
    'retry_max': ('Maximum number of HTTP connection retry attempts.', 'Максимальное число повторных попыток HTTP-соединения.'),
    'timeout_in_secs': ('HTTP connection timeout in seconds.', 'Тайм-аут HTTP-соединения в секундах.'),
    'tv': ('Timeval interval for the connection timeout or initial retry delay selected by this operation.', 'Интервал timeval для тайм-аута соединения или начальной задержки повтора согласно этой операции.'),
    'new_max_body_size|max_body_size': ('Maximum accepted HTTP message-body size in bytes.', 'Максимальный принимаемый размер тела HTTP-сообщения в байтах.'),
    'new_max_headers_size|max_headers_size': ('Maximum accepted HTTP header-block size in bytes.', 'Максимальный принимаемый размер блока HTTP-заголовков в байтах.'),
    'source_uri': ('URI text to parse into components.', 'Текст URI для разбора на компоненты.'),
    'fragment': ('Fragment component to store in the URI.', 'Компонент фрагмента для сохранения в URI.'),
    'query': ('Query component to store in the URI, without the separating question mark.', 'Компонент запроса для сохранения в URI, без отделяющего вопросительного знака.'),
    'scheme': ('URI scheme name, such as http or https.', 'Имя схемы URI, например http или https.'),
    'userinfo': ('User-information component of the URI authority.', 'Компонент сведений о пользователе в authority URI.'),
    'flags': ('HTTP server/connection/URI mode flags defined for the selected API operation.', 'Флаги режима HTTP-сервера, соединения или URI для выбранной операции API.'),
})
rule(C, 'evhttp_connection_get_peer', 'address', 'Receives the peer address string for the HTTP connection.', 'Принимает строку адреса собеседника HTTP-соединения.')
rule(C, 'evhttp_connection_get_peer', 'port', 'Receives the peer TCP port for the HTTP connection.', 'Принимает TCP-порт собеседника HTTP-соединения.')
rule(C, 'evhttp_connection_new', 'address', 'Remote host/address for the HTTP connection.', 'Удалённый узел или адрес HTTP-соединения.')
rule(C, 'evhttp_connection_set_local_address', 'address', 'Local source address used when opening the HTTP connection.', 'Локальный адрес источника при открытии HTTP-соединения.')
rule(C, 'evhttp_connection_set_closecb', 'cb', 'Callback notified when the HTTP connection closes.', 'Обработчик уведомления о закрытии HTTP-соединения.')
rule(C, 'evhttp_connection_set_closecb', 'cbarg', 'Application context passed to the HTTP connection-close callback.', 'Контекст приложения для обработчика закрытия HTTP-соединения.')
rule(C, 'evhttp_request_new', 'cb', 'Callback receiving completion of the HTTP request.', 'Обработчик завершения HTTP-запроса.')
rule(C, 'evhttp_request_new', 'arg', 'Application context passed to the HTTP request callback.', 'Контекст приложения для обработчика HTTP-запроса.')
rule(C, 'evhttp_request_set_error_cb', 'cb', 'Callback receiving the HTTP request failure reason.', 'Обработчик причины ошибки HTTP-запроса.')
rule(C, 'evhttp_send_reply_chunk_with_cb', 'arg', 'Application context passed when the queued HTTP reply chunk has been sent.', 'Контекст приложения, передаваемый после отправки поставленной в очередь части HTTP-ответа.')
mapping(C, r'evrpc_.*', {
    'request': ('Application request-message object to serialize for the RPC call.', 'Объект прикладного сообщения запроса для сериализации RPC-вызова.'),
    'reply': ('Application reply-message object filled by the RPC response decoder.', 'Объект прикладного сообщения ответа, заполняемый декодером RPC-ответа.'),
    'rpcname|name': ('RPC method name used for dispatch or registration.', 'Имя RPC-метода для диспетчеризации или регистрации.'),
    'cb|callback': ('RPC handler or completion callback associated with the registered/requested method.', 'Обработчик RPC либо завершения, связанный с зарегистрированным или запрошенным методом.'),
    'cbarg|cb_arg': ('Application context passed to the RPC handler/completion callback.', 'Контекст приложения для обработчика RPC или завершения.'),
    'req_new': ('Callback allocating a request-message object.', 'Обработчик выделения объекта сообщения запроса.'),
    'req_new_arg': ('Application context passed to the request-object constructor.', 'Контекст приложения для конструктора объекта запроса.'),
    'req_free': ('Callback releasing a request-message object.', 'Обработчик освобождения объекта сообщения запроса.'),
    'req_unmarshal': ('Callback decoding request bytes from the event buffer into a request object.', 'Обработчик декодирования байтов запроса из буфера событий в объект запроса.'),
    'req_marshal': ('Callback serializing the request object into the event buffer.', 'Обработчик сериализации объекта запроса в буфер событий.'),
    'rpl_new': ('Callback allocating a reply-message object.', 'Обработчик выделения объекта сообщения ответа.'),
    'rpl_new_arg': ('Application context passed to the reply-object constructor.', 'Контекст приложения для конструктора объекта ответа.'),
    'rpl_free': ('Callback releasing a reply-message object.', 'Обработчик освобождения объекта сообщения ответа.'),
    'rpl_complete': ('Callback checking whether the reply object contains all required fields.', 'Обработчик проверки наличия всех обязательных полей объекта ответа.'),
    'rpl_marshal': ('Callback serializing the reply object into the event buffer.', 'Обработчик сериализации объекта ответа в буфер событий.'),
    'rpl_unmarshal': ('Callback decoding response bytes into the application reply object.', 'Обработчик декодирования байтов ответа в прикладной объект ответа.'),
    'rpl_clear': ('Callback resetting the reply object before or after decoding.', 'Обработчик сброса объекта ответа перед декодированием или после него.'),
    'res': ('Hook outcome selecting how the paused RPC request should resume.', 'Результат перехватчика, выбирающий продолжение приостановленного RPC-запроса.'),
})
mapping(C, r'evtag_.*', {
    'tag': ('Field tag number written before this serialized value.', 'Номер тега поля, записываемый перед сериализованным значением.'),
    'need_tag': ('Expected field tag number used to validate the decoded value.', 'Ожидаемый номер тега поля для проверки декодируемого значения.'),
    'ptag': ('Receives the field tag number read from the serialized buffer.', 'Принимает номер тега поля, прочитанный из сериализованного буфера.'),
    'plength': ('Receives the encoded field/payload length.', 'Принимает длину закодированного поля или полезных данных.'),
    'integer|number': ('Unsigned integer value to encode.', 'Беззнаковое целочисленное значение для кодирования.'),
    'pinteger': ('Receives the decoded unsigned integer value.', 'Принимает декодированное беззнаковое целое.'),
    'pstring': ('Receives the decoded string value.', 'Принимает декодированное строковое значение.'),
    'ptv': ('Receives the decoded timeval seconds/microseconds pair.', 'Принимает декодированную пару секунд и микросекунд timeval.'),
    'tv': ('Timeval seconds/microseconds pair to encode.', 'Пара секунд и микросекунд timeval для кодирования.'),
})
rule(C, 'evtag_marshal', 'data', 'Source payload bytes for the tagged field.', 'Исходные байты полезных данных помеченного поля.')
rule(C, 'evtag_marshal', 'len', 'Payload byte length to encode.', 'Длина кодируемых полезных данных в байтах.')
rule(C, 'evtag_unmarshal_fixed', 'data', 'Destination for the fixed-size decoded field.', 'Место записи декодированного поля фиксированного размера.')
rule(C, 'evtag_unmarshal_fixed', 'len', 'Required byte length of the fixed-size decoded field.', 'Требуемая длина декодируемого фиксированного поля в байтах.')
rule(C, 'evthread_set_condition_callbacks', 'cbs', 'Threading backend callbacks for condition-variable allocation, waiting and signaling.', 'Обработчики потокового бэкенда для выделения условных переменных, ожидания и сигнализации.')
rule(C, 'evthread_set_lock_callbacks', 'cbs', 'Threading backend callbacks for lock allocation, acquisition, release and cleanup.', 'Обработчики потокового бэкенда для выделения, захвата, отпускания и очистки блокировок.')
rule(C, r'evutil_ascii_strn?casecmp', 'str1|str2', 'One of the ASCII strings compared without case distinctions.', 'Одна из строк ASCII для сравнения без различия регистра.')
rule(C, 'evutil_ascii_strncasecmp', 'n', 'Maximum number of string bytes to compare.', 'Максимальное число сравниваемых байтов строк.')
rule(C, 'evutil_configure_monotonic_time', 'flags', 'Flags selecting the monotonic clock implementation and precision policy.', 'Флаги выбора реализации монотонных часов и правила точности.')
rule(C, 'evutil_date_rfc1123', 'date', 'Destination for the RFC 1123-formatted date string.', 'Место записи строки даты в формате RFC 1123.')
rule(C, 'evutil_date_rfc1123', 'tm', 'Broken-down UTC date/time to format.', 'Разложенные на компоненты дата и время UTC для форматирования.')
rule(C, 'evutil_secure_rng_get_bytes', 'buf', 'Destination for cryptographically secure random bytes.', 'Место записи криптографически стойких случайных байтов.')
rule(C, 'evutil_secure_rng_get_bytes', 'n', 'Number of random bytes to produce.', 'Число создаваемых случайных байтов.')
rule(C, 'evutil_secure_rng_set_urandom_device_file', 'fname', 'Random-device path used as an entropy source.', 'Путь устройства случайных данных, используемого как источник энтропии.')
rule(C, r'evutil_v?snprintf', 'buf', 'Destination buffer for formatted text.', 'Целевой буфер форматированного текста.')
rule(C, 'evutil_sockaddr_cmp', 'sa1|sa2', 'One of the socket addresses to compare.', 'Один из сравниваемых адресов сокетов.')
rule(C, 'evutil_sockaddr_cmp', 'include_port', 'Whether socket ports participate in address comparison.', 'Признак участия портов сокетов в сравнении адресов.')
rule(C, r'evutil_(?:gai_strerror|socket_error_to_string)', 'err|errcode', 'Address-resolution/socket error code whose message is requested.', 'Код ошибки разрешения адресов или сокета, сообщение которой запрашивается.')
rule(C, 'evutil_socketpair', 'd', 'Address family of the connected socket pair.', 'Семейство адресов соединённой пары сокетов.')
rule(C, 'evutil_socketpair', 'type', 'Socket communication type requested for the pair.', 'Запрошенный тип обмена пары сокетов.')
rule(C, 'evutil_socketpair', 'protocol', 'Protocol number for the connected socket pair.', 'Номер протокола соединённой пары сокетов.')
rule(C, 'evutil_socketpair', 'sv', 'Two-element destination array receiving the connected socket descriptors.', 'Целевой массив из двух элементов для дескрипторов соединённых сокетов.')
rule(C, 'evutil_strtoll', 's', 'Textual integer to parse.', 'Текстовое целое для разбора.')
rule(C, 'evutil_strtoll', 'endptr', 'Receives the position after the parsed integer text.', 'Принимает позицию после разобранного текста целого.')
rule(C, 'evutil_strtoll', 'base', 'Radix of the textual integer.', 'Основание системы счисления текстового целого.')
rule(C, 'evutil_inet_pton_scope', 'indexp', 'Receives the interface/scope index parsed from a scoped IPv6 address.', 'Принимает индекс интерфейса или области, разобранный из IPv6-адреса с областью.')

C = 'systems:libssh2'
mapping(C, r'libssh2_.*', {
    'blocking': ('Whether the SSH session/channel uses blocking I/O.', 'Признак блокирующего ввода-вывода SSH-сеанса или канала.'),
    'stream_id|streamid': ('SSH channel data stream identifier, selecting ordinary or extended data such as stderr.', 'Идентификатор потока данных SSH-канала, выбирающий обычные или расширенные данные, например stderr.'),
    'window_size_initial': ('Receives the initially negotiated channel flow-control window size in bytes.', 'Принимает исходно согласованный размер окна управления потоком канала в байтах.'),
    'read_avail': ('Receives the number of channel bytes currently available for reading.', 'Принимает число байтов канала, доступных сейчас для чтения.'),
    'adjustment': ('Number of bytes by which to increase the peer send allowance in this channel receive window.', 'Число байтов увеличения разрешённого объёма передачи собеседника в окне приёма этого канала.'),
    'force': ('Whether to transmit the window adjustment immediately rather than accumulating it.', 'Признак немедленной отправки изменения окна вместо накопления.'),
    'storewindow': ('Receives the resulting channel receive-window size.', 'Принимает результирующий размер окна приёма канала.'),
    'channel_type': ('SSH channel type string, such as session or direct-tcpip.', 'Строка типа SSH-канала, например session или direct-tcpip.'),
    'window_size': ('Initial receive-window size offered when opening the SSH channel, in bytes.', 'Исходный размер окна приёма, предлагаемый при открытии SSH-канала, в байтах.'),
    'packet_size': ('Maximum SSH channel data-packet size offered to the peer, in bytes.', 'Максимальный размер пакета данных SSH-канала, предлагаемый собеседнику, в байтах.'),
    'request': ('SSH channel request name, such as shell, exec or subsystem.', 'Имя запроса SSH-канала, например shell, exec или subsystem.'),
    'message': ('Request-specific SSH channel payload, such as the command or subsystem name.', 'Полезные данные конкретного запроса SSH-канала, например команда или имя подсистемы.'),
    'ignore_mode': ('Policy for channel extended data: handle separately, merge with normal data or ignore it.', 'Правило расширенных данных канала: отдельная обработка, объединение с обычными данными или игнорирование.'),
    'term': ('Terminal type name requested for the remote pseudo-terminal.', 'Имя типа терминала, запрашиваемого для удалённого псевдотерминала.'),
    'modes': ('Encoded SSH terminal-mode settings for the remote pseudo-terminal.', 'Закодированные настройки режимов SSH-терминала для удалённого псевдотерминала.'),
    'width|height': ('Requested pseudo-terminal width in columns or height in rows.', 'Запрошенная ширина псевдотерминала в столбцах или высота в строках.'),
    'width_px|height_px': ('Requested pseudo-terminal width or height in pixels.', 'Запрошенная ширина или высота псевдотерминала в пикселях.'),
    'varname': ('Environment-variable name to set in the remote channel session.', 'Имя переменной окружения для установки в удалённом сеансе канала.'),
    'signame': ('Signal name to send to the remote channel process.', 'Имя сигнала для отправки удалённому процессу канала.'),
    'shost': ('Originating host address reported for the forwarded connection.', 'Адрес исходного узла, сообщаемый для перенаправляемого соединения.'),
    'sport': ('Originating TCP port reported for the forwarded connection.', 'Исходный TCP-порт, сообщаемый для перенаправляемого соединения.'),
    'socket_path': ('Remote Unix-domain socket path reached through the SSH direct-streamlocal channel.', 'Путь удалённого Unix-сокета, доступного через SSH-канал direct-streamlocal.'),
    'bound_port': ('Receives the remote TCP port actually bound for channel forwarding.', 'Принимает фактический удалённый TCP-порт, привязанный для перенаправления канала.'),
    'queue_maxsize': ('Maximum number of pending forwarded connections to queue.', 'Максимальное число ожидающих перенаправляемых соединений в очереди.'),
    'exitsignal': ('Receives the remote process terminating signal name.', 'Принимает имя сигнала завершения удалённого процесса.'),
    'langtag': ('Receives the language tag associated with the remote exit-error text.', 'Принимает языковую метку удалённого текста ошибки завершения.'),
    'single_connection': ('Whether the X11 forwarding request allows only one connection.', 'Признак разрешения только одного соединения запросом перенаправления X11.'),
    'auth_proto': ('X11 authentication protocol name.', 'Имя протокола аутентификации X11.'),
    'auth_cookie': ('X11 authentication cookie supplied to forwarded clients.', 'Cookie аутентификации X11, предоставляемое перенаправляемым клиентам.'),
    'screen_number': ('X11 display screen number for forwarding.', 'Номер экрана дисплея X11 для перенаправления.'),
    'banner': ('SSH identification or authentication-banner text set or returned by this operation.', 'Текст идентификационного или аутентификационного баннера SSH, задаваемый или возвращаемый этой операцией.'),
    'method_type': ('SSH algorithm category selecting key exchange, host keys, ciphers, MACs or compression.', 'Категория алгоритмов SSH: обмен ключами, ключи узла, шифры, MAC или сжатие.'),
    'prefs': ('Comma-separated preference list of SSH algorithms for the selected category.', 'Список предпочтительных алгоритмов SSH выбранной категории с разделителями-запятыми.'),
    'algs': ('Receives the list of supported SSH algorithm names in the selected category.', 'Принимает список имён поддерживаемых алгоритмов SSH выбранной категории.'),
    'hash_type': ('Hash algorithm selecting the requested host-key fingerprint representation.', 'Алгоритм хеширования, выбирающий представление отпечатка ключа узла.'),
    'want_reply': ('Whether keepalive requests should ask the SSH peer for a reply.', 'Признак запроса ответа собеседника SSH на сообщения keepalive.'),
    'interval': ('SSH keepalive interval in seconds.', 'Интервал SSH keepalive в секундах.'),
    'seconds_to_next': ('Receives the seconds until the next keepalive should be sent.', 'Принимает число секунд до следующей отправки keepalive.'),
    'reason': ('SSH disconnect reason code sent to the peer.', 'Код причины отключения SSH, отправляемый собеседнику.'),
    'description': ('Human-readable SSH disconnect explanation sent to the peer.', 'Читаемое объяснение отключения SSH, отправляемое собеседнику.'),
    'lang': ('Language tag for the disconnect explanation.', 'Языковая метка объяснения отключения.'),
    'req_version_num': ('Minimum libssh2 version required, encoded as the numeric version constant.', 'Минимальная требуемая версия libssh2 в виде числовой константы версии.'),
    'bitmask': ('Mask of libssh2 trace/debug categories to enable.', 'Маска включаемых категорий трассировки и отладки libssh2.'),
})
rule(C, 'libssh2_channel_setenv_ex', 'value', 'Environment-variable value to send to the remote session.', 'Значение переменной окружения для отправки удалённому сеансу.')
rule(C, 'libssh2_channel_read_ex', 'buf', 'Destination for bytes read from the selected SSH channel stream.', 'Место записи байтов, прочитанных из выбранного потока SSH-канала.')
rule(C, 'libssh2_channel_write_ex', 'buf', 'Source bytes to send through the selected SSH channel stream.', 'Исходные байты для передачи через выбранный поток SSH-канала.')
rule(C, 'libssh2_channel_get_exit_signal', 'errmsg', 'Receives the remote process exit-error explanation.', 'Принимает объяснение ошибки завершения удалённого процесса.')
rule(C, 'libssh2_session_set_last_error', 'errcode', 'libssh2 error code to store on the session.', 'Код ошибки libssh2 для сохранения в сеансе.')
rule(C, 'libssh2_session_set_last_error', 'errmsg', 'Diagnostic text to store with the session error.', 'Диагностический текст для сохранения с ошибкой сеанса.')
rule(C, 'libssh2_session_last_error', 'errmsg', 'Receives the session last-error text according to the selected buffer policy.', 'Принимает текст последней ошибки сеанса согласно выбранному правилу буфера.')
rule(C, 'libssh2_session_last_error', 'want_buf', 'Whether to return an allocated copy of the error text instead of the session internal buffer.', 'Признак выдачи выделенной копии текста ошибки вместо внутреннего буфера сеанса.')
rule(C, 'libssh2_session_set_timeout', 'timeout', 'Blocking API timeout in milliseconds; zero disables this timeout.', 'Тайм-аут блокирующих вызовов API в миллисекундах; ноль отключает этот тайм-аут.')
rule(C, 'libssh2_session_set_read_timeout', 'timeout', 'Packet-read timeout in seconds; a nonpositive value selects the library default of 60 seconds.', 'Тайм-аут чтения пакетов в секундах; неположительное значение выбирает стандартные 60 секунд библиотеки.', evidence=[{'path': 'third_party/lmx_c99_compact/vendor/libssh2/src/session.c', 'marker': 'Set a session\'s timeout (in sec) when reading packets'}])
rule(C, 'libssh2_session_hostkey', 'len', 'Receives the length of the remote host public-key blob in bytes.', 'Принимает длину двоичного открытого ключа удалённого узла в байтах.')
rule(C, 'libssh2_session_hostkey', 'type', 'Receives the algorithm/type identifier of the remote host key.', 'Принимает идентификатор алгоритма или типа ключа удалённого узла.')
rule(C, 'libssh2_session_flag', 'flag', 'Session behaviour flag whose value is being changed.', 'Флаг поведения сеанса, значение которого изменяется.')
rule(C, 'libssh2_session_flag', 'value', 'New Boolean setting for the selected session behaviour flag.', 'Новое логическое значение выбранного флага поведения сеанса.')
rule(C, r'libssh2_session_callback_set2?', 'cbtype', 'Session callback category to install or replace.', 'Категория обработчика сеанса для установки или замены.')
rule(C, r'libssh2_session_callback_set2?', 'callback', 'Callback function implementing the selected session callback category.', 'Функция, реализующая выбранную категорию обработчика сеанса.')
rule(C, 'libssh2_session_init_ex', 'my_alloc|my_free|my_realloc', 'Application allocator/free/reallocator callback used for SSH session memory.', 'Прикладной обработчик выделения, освобождения или перевыделения памяти SSH-сеанса.')
rule(C, 'libssh2_session_init_ex', 'abstract', 'Application context retained by the SSH session and passed to its memory and session callbacks.', 'Контекст приложения, сохраняемый SSH-сеансом и передаваемый обработчикам памяти и сеанса.')
rule(C, 'libssh2_trace_sethandler', 'context', 'Application context passed to the SSH trace handler.', 'Контекст приложения для обработчика трассировки SSH.')
rule(C, 'libssh2_trace_sethandler', 'callback', 'Callback receiving libssh2 trace output.', 'Обработчик вывода трассировки libssh2.')
rule(C, 'libssh2_init', 'flags', 'Global library-initialization flags controlling libssh2 setup.', 'Флаги глобальной инициализации libssh2.')
rule(C, 'libssh2_free', 'ptr', 'Memory returned by libssh2 to release with this session allocator.', 'Память, возвращённая libssh2, для освобождения аллокатором этого сеанса.')
object_role(C, 'LIBSSH2_LISTENER', 'Remote-forwarding listener holding pending SSH forwarded-channel connections.', 'Слушатель удалённого перенаправления с ожидающими соединениями перенаправленных SSH-каналов.')
object_role(C, 'LIBSSH2_PUBLICKEY', 'SSH public-key subsystem state used to register, remove and enumerate server-side public keys.', 'Состояние подсистемы открытых ключей SSH для регистрации, удаления и перечисления открытых ключей на сервере.')
rule(C, r'libssh2_knownhost_.*', 'salt', 'Salt used with a hashed known-host name.', 'Соль для хешированного имени известного узла.')
rule(C, r'libssh2_knownhost_.*', 'key', 'Server host public-key data to store or compare.', 'Данные открытого ключа узла сервера для сохранения или сравнения.')
rule(C, r'libssh2_knownhost_.*', 'typemask', 'Mask describing host-name hashing, key encoding and public-key algorithm.', 'Маска, описывающая хеширование имени узла, кодирование ключа и алгоритм открытого ключа.')
rule(C, r'libssh2_knownhost_(?:addc?|get)', 'store', 'Receives the known-host entry added or selected by the operation.', 'Принимает запись известного узла, добавленную или выбранную операцией.')
rule(C, r'libssh2_knownhost_checkp?', 'knownhost', 'Receives the matching or conflicting known-host entry found during verification.', 'Принимает совпадающую или конфликтующую запись известного узла, найденную при проверке.')
rule(C, r'libssh2_knownhost_.*', 'prev|entry|known', 'Known-host entry used as the enumeration predecessor or selected record for removal/serialization.', 'Запись известного узла как предыдущая запись обхода либо выбранная запись для удаления или сериализации.')
rule(C, 'libssh2_knownhost_addc', 'comment', 'Comment text attached to the stored known-host entry.', 'Текст комментария, присоединяемого к сохранённой записи известного узла.')
rule(C, r'libssh2_knownhost_(?:readfile|writefile|readline|writeline)', 'type', 'Known-host file format selector, such as OpenSSH.', 'Выбор формата файла известных узлов, например OpenSSH.')
rule(C, 'libssh2_knownhost_readline', 'line', 'One serialized known-host record to parse.', 'Одна сериализованная запись известного узла для разбора.')
rule(C, 'libssh2_knownhost_readline', 'len', 'Length of the known-host input line in bytes.', 'Длина входной строки известного узла в байтах.')
rule(C, 'libssh2_knownhost_writeline', 'buffer', 'Destination for the serialized known-host line.', 'Место записи сериализованной строки известного узла.')
rule(C, 'libssh2_knownhost_writeline', 'buflen', 'Capacity of the output line buffer in bytes.', 'Вместимость буфера выходной строки в байтах.')
rule(C, 'libssh2_agent_get_identity', 'store', 'Receives the next public-key identity held by the SSH agent.', 'Принимает следующую идентичность открытого ключа SSH-агента.')
rule(C, 'libssh2_agent_get_identity', 'prev', 'Previous agent identity, or the starting sentinel, for enumeration.', 'Предыдущая идентичность агента либо начальное специальное значение для перечисления.')
rule(C, r'libssh2_agent_(?:sign|userauth)', 'identity', 'Agent-held key identity selected for authentication or signing.', 'Идентичность ключа агента, выбранная для аутентификации или подписи.')
rule(C, r'libssh2_(?:agent_sign|sign_sk)', 'sig', 'Receives the generated signature bytes.', 'Принимает сформированные байты подписи.')
rule(C, 'libssh2_agent_sign', 's_len', 'Receives the generated signature length in bytes.', 'Принимает длину сформированной подписи в байтах.')
rule(C, r'libssh2_(?:agent_sign|sign_sk)', 'data', 'Message bytes to sign with the selected authentication key.', 'Байты сообщения для подписи выбранным ключом аутентификации.')
rule(C, 'libssh2_agent_sign', 'd_len', 'Length of the message to sign in bytes.', 'Длина подписываемого сообщения в байтах.')
rule(C, 'libssh2_agent_sign', 'method', 'SSH signature algorithm name requested from the agent.', 'Имя алгоритма подписи SSH, запрашиваемого у агента.')

mapping(C, r'libssh2_sftp_.*', {
    'mode': ('Remote POSIX permission bits for the file or directory being created.', 'Биты прав POSIX удалённого создаваемого файла или каталога.'),
    'open_type': ('Whether the remote path is opened as a regular file or a directory.', 'Выбор открытия удалённого пути как обычного файла либо каталога.'),
    'source_filename': ('Existing remote path to rename or move.', 'Существующий удалённый путь для переименования или перемещения.'),
    'dest_filename': ('New remote path for the renamed or moved entry.', 'Новый удалённый путь переименованной или перемещённой записи.'),
    'srouce_filename_len': ('Length of the source remote pathname in bytes; the misspelling is part of the C declaration.', 'Длина исходного удалённого пути в байтах; опечатка входит в C-объявление.'),
    'buffer_maxlen': ('Capacity of the destination byte buffer for file data or a directory-entry name.', 'Вместимость целевого байтового буфера данных файла либо имени записи каталога.'),
    'longentry': ('Destination for the server-provided long directory-entry description.', 'Место записи развёрнутого описания записи каталога, предоставленного сервером.'),
    'longentry_maxlen': ('Capacity of the long directory-entry description buffer in bytes.', 'Вместимость буфера развёрнутого описания записи каталога в байтах.'),
    'offset': ('Absolute byte offset at which subsequent remote-file I/O starts.', 'Абсолютное смещение в байтах для начала последующих операций с удалённым файлом.'),
    'st': ('Destination for remote-filesystem capacity, block-size and availability statistics.', 'Место записи статистики вместимости, размера блоков и доступного пространства удалённой файловой системы.'),
    'stat_type': ('SFTP metadata operation: stat, lstat or setstat.', 'Операция SFTP с метаданными: stat, lstat либо setstat.'),
    'setstat': ('Selects whether file attributes are written to the remote handle or retrieved from it.', 'Выбирает запись атрибутов удалённого файла либо их получение по дескриптору.'),
    'link_type': ('Selects creation or reading of a symbolic link, or remote realpath resolution.', 'Выбирает создание или чтение символьной ссылки либо разрешение удалённого realpath.'),
})
rule(C, r'libssh2_sftp_open_ex(?:_r)?', 'flags', 'SFTP file-open access and creation flags, including read/write, append, create and truncate.', 'Флаги доступа и создания файла SFTP, включая чтение, запись, дополнение, создание и усечение.')
rule(C, 'libssh2_sftp_rename_ex', 'flags', 'SFTP rename policy flags, including overwrite, atomic and native rename requests.', 'Флаги правил переименования SFTP, включая перезапись, атомарность и запрос нативного переименования.')
rule(C, r'libssh2_sftp_(?:read|readdir_ex)', 'buffer', 'Destination for remote-file bytes or the next directory-entry name.', 'Место записи байтов удалённого файла либо имени следующей записи каталога.')
rule(C, 'libssh2_sftp_write', 'buffer', 'File-content bytes to send to the remote file.', 'Байты содержимого файла для передачи в удалённый файл.')
rule(C, 'libssh2_sftp_write', 'count', 'Number of source file-content bytes offered for writing.', 'Число исходных байтов содержимого файла, предлагаемых для записи.')
rule(C, r'libssh2_sftp_(?:fstat_ex|stat_ex)', 'attrs', 'File attributes to set, or storage receiving queried attributes, as selected by the operation selector.', 'Атрибуты файла для установки либо место записи запрошенных атрибутов согласно переключателю операции.')
rule(C, 'libssh2_sftp_readdir_ex', 'attrs', 'Receives attributes reported for the returned directory entry.', 'Принимает атрибуты возвращённой записи каталога.')
rule(C, 'libssh2_sftp_open_ex_r', 'attrs', 'Additional input attributes for the remote file-open request; permissions are taken from mode.', 'Дополнительные входные атрибуты запроса открытия удалённого файла; права берутся из mode.', evidence=[{'path': 'third_party/lmx_c99_compact/vendor/libssh2/src/sftp.c', 'marker': 'memcpy(&attrs, attrs_in, sizeof(LIBSSH2_SFTP_ATTRIBUTES));'}])
rule(C, 'libssh2_sftp_symlink_ex', 'target', 'Link target supplied for symlink creation, or destination for the readlink/realpath result, selected by link_type.', 'Цель ссылки для создания symlink либо место результата readlink или realpath согласно link_type.')
rule(C, r'libssh2_scp_recv2?', 'sb', 'Receives metadata of the remote file announced by the SCP sender.', 'Принимает метаданные удалённого файла, объявленные отправителем SCP.')
mapping(C, r'libssh2_scp_send(?:64|_ex)', {
    'mode': ('POSIX permission bits to assign to the transferred remote file.', 'Биты прав POSIX для передаваемого удалённого файла.'),
    'size': ('Total file-content size advertised to the SCP receiver, in bytes.', 'Полный размер содержимого файла, объявляемый получателю SCP, в байтах.'),
    'mtime': ('File modification time to send in the SCP timestamp record, in Unix seconds.', 'Время изменения файла для записи времён SCP, в секундах Unix.'),
    'atime': ('File access time to send in the SCP timestamp record, in Unix seconds.', 'Время доступа к файлу для записи времён SCP, в секундах Unix.'),
})
mapping(C, r'libssh2_publickey_.*', {
    'name': ('SSH public-key algorithm name associated with the key blob.', 'Имя алгоритма открытого ключа SSH, связанное с двоичными данными ключа.'),
    'blob': ('Encoded public-key data to register or remove on the server.', 'Закодированные данные открытого ключа для регистрации или удаления на сервере.'),
    'overwrite': ('Whether an existing matching server-side key may be replaced.', 'Признак разрешения замены существующего совпадающего ключа на сервере.'),
    'attrs': ('Attribute records containing names, values and mandatory flags for the public-key registration.', 'Записи атрибутов с именами, значениями и признаками обязательности для регистрации открытого ключа.'),
    'num_keys': ('Receives the number of public-key records returned by the server.', 'Принимает число записей открытых ключей, возвращённых сервером.'),
})
rule(C, 'libssh2_publickey_list_fetch', 'pkey_list', 'Receives the array of server public keys and their attributes.', 'Принимает массив открытых ключей сервера и их атрибутов.')
rule(C, 'libssh2_publickey_list_free', 'pkey_list', 'Previously fetched public-key list whose storage is to be released.', 'Ранее полученный список открытых ключей, память которого освобождается.')
rule(C, r'libssh2_userauth_.*', 'passphrase', 'Passphrase used to decrypt the supplied private key, when it is encrypted.', 'Пароль для расшифрования переданного закрытого ключа, если он зашифрован.')
rule(C, r'libssh2_userauth_.*fromfile_ex', 'publickey', 'Local public-key file used for SSH authentication.', 'Локальный файл открытого ключа для аутентификации SSH.')
rule(C, r'libssh2_userauth_.*fromfile_ex', 'privatekey', 'Local private-key file used to create the SSH authentication signature.', 'Локальный файл закрытого ключа для формирования подписи аутентификации SSH.')
rule(C, 'libssh2_userauth_hostbased_fromfile_ex', 'local_username', 'Local account name asserted in host-based SSH authentication.', 'Имя локальной учётной записи, заявляемое при аутентификации SSH по узлу.')
rule(C, 'libssh2_userauth_publickey_frommemory', 'publickeyfiledata', 'In-memory contents of the public-key file for authentication.', 'Содержимое файла открытого ключа в памяти для аутентификации.')
rule(C, 'libssh2_userauth_publickey_frommemory', 'privatekeyfiledata', 'In-memory contents of the private-key file for signing.', 'Содержимое файла закрытого ключа в памяти для подписи.')
rule(C, r'libssh2_userauth_publickey(?:_sk)?', 'pubkeydata', 'Encoded public key offered to the server for authentication.', 'Закодированный открытый ключ, предлагаемый серверу для аутентификации.')
rule(C, 'libssh2_userauth_publickey_sk', 'privatekeydata', 'In-memory security-key private-key metadata used for authentication.', 'Метаданные закрытого ключа аппаратного ключа безопасности в памяти для аутентификации.')
rule(C, r'libssh2_userauth_publickey(?:_sk)?', 'sign_callback', 'Application signing callback invoked to produce the authentication signature.', 'Прикладной обработчик формирования подписи аутентификации.')
rule(C, r'libssh2_(?:userauth_publickey(?:_sk)?|sign_sk)', 'abstract', 'Address of application signing context passed through the signing callback contract.', 'Адрес прикладного контекста подписи, передаваемый по договору обработчика подписи.')
rule(C, 'libssh2_userauth_keyboard_interactive_ex', 'response_callback', 'Callback supplying responses to the server keyboard-interactive prompts.', 'Обработчик, предоставляющий ответы на запросы сервера при интерактивной аутентификации.')
rule(C, 'libssh2_userauth_password_ex', 'passwd_change_cb', 'Callback supplying a replacement password when the server requests a password change.', 'Обработчик предоставления нового пароля по запросу сервера на смену пароля.')
rule(C, 'libssh2_poll', 'fds', 'Descriptor records containing SSH channels/listeners or sockets, requested events and returned readiness bits.', 'Записи дескрипторов SSH-каналов, слушателей или сокетов с запрошенными событиями и возвращаемыми битами готовности.')
rule(C, 'libssh2_poll', 'timeout', 'Maximum poll wait in milliseconds.', 'Предельное ожидание poll в миллисекундах.')
rule(C, 'libssh2_poll_channel_read', 'extended', 'Selects polling of extended channel data instead of the ordinary data stream.', 'Выбирает проверку расширенных данных канала вместо обычного потока данных.')

C = 'base:curl'
object_role(C, 'curl_mime', 'MIME multipart body containing parts, headers and their data sources.', 'Составное тело MIME с частями, заголовками и источниками их данных.')
object_role(C, 'curl_mimepart', 'One MIME body part whose name, content, media type, encoding and headers are being configured.', 'Одна часть тела MIME, для которой настраиваются имя, содержимое, медиатип, кодирование и заголовки.')
object_role(C, 'CURLU', 'Parsed URL object with separately stored scheme, authority, path, query and fragment components.', 'Объект разобранного URL с отдельно хранимыми компонентами схемы, узла, пути, запроса и фрагмента.')
object_role(C, 'CURLSH', 'Share handle controlling which caches/state are shared by participating easy handles and their locking callbacks.', 'Общий дескриптор, задающий совместное использование кэшей и состояния дескрипторами easy и обработчики блокировки.')
mapping(C, r'curl_.*', {
    'running_handles': ('Receives the number of easy handles whose transfers are still running.', 'Принимает число дескрипторов easy, передачи которых ещё выполняются.'),
    'extra_fds': ('Additional application socket descriptors and requested/returned readiness events to include in the wait.', 'Дополнительные прикладные дескрипторы сокетов с запрошенными и возвращаемыми событиями готовности для ожидания.'),
    'extra_nfds': ('Number of additional descriptor records in extra_fds.', 'Число дополнительных записей дескрипторов в extra_fds.'),
    'msgs_in_queue': ('Receives the number of completion messages still queued after this read.', 'Принимает число сообщений о завершении, оставшихся в очереди после чтения.'),
    'ev_bitmask': ('Bit mask of observed socket readiness/error events supplied to the multi state machine.', 'Битовая маска наблюдаемых событий готовности или ошибки сокета, передаваемая автомату multi.'),
})
rule(C, r'curl_(?:easy_)?(?:escape|unescape)', 'length|inlength', 'Number of input bytes to percent-encode/decode; zero requests a NUL-terminated input string.', 'Число входных байтов для процентного кодирования или декодирования; ноль задаёт входную строку с завершающим NUL.')
rule(C, 'curl_easy_unescape', 'outlength', 'Receives the decoded byte length, which can include embedded NUL bytes.', 'Принимает длину декодированных данных в байтах, включая возможные внутренние байты NUL.')
rule(C, 'curl_easy_getinfo', 'info', 'CURLINFO selector identifying the transfer information to retrieve.', 'Переключатель CURLINFO, выбирающий сведения о передаче для получения.')
rule(C, r'curl_(?:easy|multi|share)_setopt', 'option', 'Typed option identifier selecting the handle setting and the required value contract.', 'Типизированный идентификатор настройки дескриптора, задающий договор требуемого значения.')
rule(C, r'curl_.*strerror', 'error', 'Error/status code in this curl API family whose human-readable explanation is requested.', 'Код ошибки или состояния этой группы API curl, для которого запрашивается читаемое объяснение.')
mapping(C, r'curl_easy_(?:header|nextheader)', {
    'name': ('HTTP header field name to look up.', 'Имя поля HTTP-заголовка для поиска.'),
    'nameindex': ('Zero-based occurrence of this header name among repeated fields.', 'Номер с нуля данного вхождения имени заголовка среди повторяющихся полей.'),
    'origin': ('Mask of header origins to search: ordinary response, trailer, CONNECT, informational or pseudo-header.', 'Маска источников заголовков для поиска: обычный ответ, завершающие поля, CONNECT, промежуточный ответ или псевдозаголовок.'),
    'request': ('Request index within the transfer history whose headers are selected.', 'Индекс запроса в истории передачи, заголовки которого выбираются.'),
    'hout': ('Receives the selected header record with its name, value, repetition count and origin.', 'Принимает выбранную запись заголовка с именем, значением, числом повторов и источником.'),
    'prev': ('Previous header record used to continue header enumeration.', 'Предыдущая запись заголовка для продолжения перечисления.'),
})
rule(C, 'curl_easy_option_by_id', 'id', 'CURLoption identifier whose metadata is requested.', 'Идентификатор CURLoption, метаданные которого запрашиваются.')
rule(C, 'curl_easy_option_by_name', 'name', 'Textual easy-option name to look up in the option registry.', 'Текстовое имя настройки easy для поиска в реестре настроек.')
rule(C, 'curl_easy_option_next', 'prev', 'Previous option-metadata record used to continue enumeration.', 'Предыдущая запись метаданных настройки для продолжения перечисления.')
rule(C, 'curl_easy_pause', 'action', 'Pause-state mask selecting whether sending and/or receiving are paused or resumed.', 'Маска состояния паузы, выбирающая приостановку либо возобновление отправки и приёма.')
rule(C, r'curl_(?:easy|ws)_recv', 'buffer', 'Destination byte buffer for received connection data.', 'Целевой байтовый буфер принятых данных соединения.')
rule(C, r'curl_(?:easy|ws)_recv', 'buflen', 'Capacity of the receive buffer in bytes.', 'Вместимость буфера приёма в байтах.')
rule(C, r'curl_(?:easy|ws)_recv', 'n|recv', 'Receives the number of bytes actually read into the buffer.', 'Принимает число байтов, фактически прочитанных в буфер.')
rule(C, r'curl_(?:easy|ws)_send', 'buffer|buffer_arg', 'Source bytes to send over the established connection.', 'Исходные байты для отправки по установленному соединению.')
rule(C, r'curl_(?:easy|ws)_send', 'buflen', 'Number of source bytes offered in this send call.', 'Число исходных байтов, предлагаемых в данном вызове отправки.')
rule(C, r'curl_(?:easy|ws)_send', 'n|sent', 'Receives the number of source bytes actually accepted for sending.', 'Принимает число исходных байтов, фактически принятых для отправки.')
rule(C, 'curl_ws_recv', 'metap', 'Receives WebSocket frame metadata: type flags, data offset, remaining bytes and current chunk length.', 'Принимает метаданные кадра WebSocket: флаги типа, смещение данных, остаток байтов и длину текущего фрагмента.')
rule(C, r'curl_ws_(?:send|start_frame)', 'flags', 'WebSocket frame flags selecting text/binary, continuation or control-frame behaviour.', 'Флаги кадра WebSocket, выбирающие текст, двоичные данные, продолжение либо управляющее поведение.')
rule(C, 'curl_ws_send', 'fragsize', 'Full frame payload size for a frame sent in partial calls using CURLWS_OFFSET.', 'Полный размер полезных данных кадра, передаваемого частями с CURLWS_OFFSET.')
rule(C, 'curl_ws_start_frame', 'frame_len', 'Payload length in bytes advertised in the new WebSocket frame header.', 'Длина полезных данных в байтах, объявляемая в заголовке нового кадра WebSocket.')
rule(C, 'curl_easy_ssls_export', 'export_fn', 'Callback receiving each cached TLS session/ticket and its associated metadata for export.', 'Обработчик получения каждого кэшированного сеанса или билета TLS и его метаданных для экспорта.')
mapping(C, 'curl_easy_ssls_import', {
    'session_key': ('Cache key identifying the connection context of the exported TLS session.', 'Ключ кэша, определяющий контекст соединения экспортированного сеанса TLS.'),
    'shmac': ('Authentication/HMAC data accompanying the exported TLS session.', 'Данные аутентификации или HMAC, сопровождающие экспортированный сеанс TLS.'),
    'sdata': ('Serialized TLS session/ticket bytes to import into the session cache.', 'Сериализованные байты сеанса или билета TLS для импорта в кэш сеансов.'),
})
rule(C, 'curl_formadd', 'httppost', 'Address of the first record in the legacy multipart form list, updated while adding a part.', 'Адрес первой записи старого списка составной формы, обновляемый при добавлении части.')
rule(C, 'curl_formadd', 'last_post', 'Address of the last multipart-form record, maintained while appending parts.', 'Адрес последней записи составной формы, поддерживаемый при добавлении частей.')
rule(C, r'curl_form(?:free|get)', 'form', 'Legacy multipart form list with field descriptions and body sources.', 'Старый список составной формы с описаниями полей и источниками тела.')
rule(C, 'curl_formget', 'arg', 'Application context passed to the callback consuming serialized form bytes.', 'Контекст приложения для обработчика, принимающего сериализованные байты формы.')
rule(C, 'curl_formget', 'append', 'Callback consuming chunks of the serialized multipart form.', 'Обработчик приёма частей сериализованной составной формы.')
rule(C, 'curl_free', 'p', 'Memory allocated by a curl API and returned to the caller for eventual release.', 'Память, выделенная API curl и возвращённая вызывающей стороне для последующего освобождения.')
rule(C, 'curl_getdate', 'p', 'Textual date/time to parse into a Unix timestamp.', 'Текстовые дата и время для разбора в отметку времени Unix.')
rule(C, 'curl_getdate', 'unused', 'Unused compatibility parameter; it does not supply the current time to this implementation.', 'Неиспользуемый параметр совместимости; в этой реализации он не задаёт текущее время.')
rule(C, 'curl_getenv', 'variable', 'Environment-variable name whose value is requested.', 'Имя переменной окружения, значение которой запрашивается.')
rule(C, r'curl_global_init(?:_mem)?', 'flags', 'Mask selecting global libcurl initialization facilities.', 'Маска выбираемых средств глобальной инициализации libcurl.')
mapping(C, 'curl_global_init_mem', {
    'm': ('Replacement malloc callback for library memory allocation.', 'Замещающий обработчик malloc для выделения памяти библиотекой.'),
    'f': ('Replacement free callback for releasing library memory.', 'Замещающий обработчик free для освобождения памяти библиотеки.'),
    'r': ('Replacement realloc callback for resizing library allocations.', 'Замещающий обработчик realloc для изменения размера выделений библиотеки.'),
    's': ('Replacement strdup callback for copying strings into allocated storage.', 'Замещающий обработчик strdup для копирования строк в выделенную память.'),
    'c': ('Replacement calloc callback for zero-initialized allocations.', 'Замещающий обработчик calloc для выделений с нулевой инициализацией.'),
})
mapping(C, 'curl_global_sslset', {
    'id': ('TLS backend identifier requested for global selection.', 'Идентификатор запрашиваемой для глобального выбора реализации TLS.'),
    'name': ('TLS backend name requested for global selection.', 'Имя запрашиваемой для глобального выбора реализации TLS.'),
    'avail': ('Receives the list of available TLS backends.', 'Принимает список доступных реализаций TLS.'),
})
rule(C, 'curl_global_trace', 'config', 'Text configuration selecting libcurl trace components.', 'Текстовая конфигурация выбора компонентов трассировки libcurl.')
rule(C, 'curl_mime_data', 'data', 'In-memory payload to use as this MIME part body.', 'Полезные данные в памяти для тела этой части MIME.')
mapping(C, 'curl_mime_data_cb', {
    'datasize': ('Known payload size in bytes, or the API unknown-size sentinel for a streamed part.', 'Известный размер данных в байтах либо специальное значение неизвестного размера для потоковой части.'),
    'readfunc': ('Callback supplying body bytes for this MIME part.', 'Обработчик предоставления байтов тела этой части MIME.'),
    'seekfunc': ('Callback repositioning the MIME body data source when retrying or seeking.', 'Обработчик изменения позиции источника тела MIME при повторе или поиске позиции.'),
    'freefunc': ('Callback releasing the application data-source context when the part is cleaned up.', 'Обработчик освобождения прикладного контекста источника данных при очистке части.'),
    'arg': ('Application data-source context passed to this part read, seek and cleanup callbacks.', 'Прикладной контекст источника данных для обработчиков чтения, позиции и очистки части.'),
})
rule(C, 'curl_mime_encoder', 'encoding', 'Content-transfer encoding name applied to the MIME part.', 'Имя кодирования Content-Transfer-Encoding, применяемого к части MIME.')
rule(C, 'curl_mime_headers', 'take_ownership', 'Whether the MIME part assumes responsibility for freeing the supplied header list.', 'Признак передачи части MIME обязанности освободить переданный список заголовков.')
rule(C, 'curl_mime_name', 'name', 'Form field name advertised for this MIME part.', 'Имя поля формы, объявляемое для этой части MIME.')
rule(C, 'curl_mime_type', 'mimetype', 'Media type advertised in this part Content-Type header.', 'Медиатип, объявляемый заголовком Content-Type этой части.')
rule(C, r'curl_mv?s(?:n)?printf', 'buffer', 'Destination for the formatted output text.', 'Место записи форматированного выходного текста.')
rule(C, r'curl_mv?snprintf', 'maxlength', 'Maximum destination-buffer size in bytes, including the terminating NUL.', 'Максимальный размер целевого буфера в байтах, включая завершающий NUL.')
rule(C, 'curl_multi_assign', 'sockfd', 'Socket descriptor to associate with application socket state.', 'Дескриптор сокета для связывания с прикладным состоянием сокета.')
rule(C, 'curl_multi_assign', 'sockp', 'Application socket state later supplied to the multi socket callback.', 'Прикладное состояние сокета, позднее передаваемое обработчику сокетов multi.')
rule(C, r'curl_multi_socket(?:_action)?', 's', 'Socket whose readiness is being processed, or the curl timeout sentinel.', 'Сокет, готовность которого обрабатывается, либо специальное значение тайм-аута curl.')
rule(C, 'curl_multi_fdset', 'read_fd_set|write_fd_set|exc_fd_set', 'Read/write/exception descriptor set populated with sockets relevant to the multi transfers.', 'Набор дескрипторов чтения, записи или исключений, дополняемый сокетами передач multi.')
rule(C, 'curl_multi_fdset', 'max_fd', 'Receives the highest socket descriptor in the returned sets.', 'Принимает максимальный дескриптор сокета в возвращённых наборах.')
rule(C, 'curl_multi_get_offt', 'info', 'Selector of the multi-handle numeric information to retrieve.', 'Выбор числовой информации дескриптора multi для получения.')
rule(C, 'curl_multi_get_offt', 'pvalue', 'Receives the selected multi-handle numeric value.', 'Принимает выбранное числовое значение дескриптора multi.')
rule(C, r'curl_multi_notify_(?:enable|disable)', 'notification', 'Notification category to enable or disable for the multi handle.', 'Категория уведомлений для включения или отключения у дескриптора multi.')
rule(C, r'curl_multi_(?:poll|wait)', 'ret', 'Receives the number of descriptors reporting readiness events.', 'Принимает число дескрипторов, сообщивших события готовности.')
rule(C, 'curl_multi_timeout', 'timeout_ms', 'Receives the maximum recommended wait in milliseconds before the next multi timeout action.', 'Принимает рекомендуемый предел ожидания в миллисекундах до следующей обработки тайм-аута multi.')
mapping(C, 'curl_multi_waitfds', {
    'ufds': ('Destination array for socket descriptors and readiness interests used by the multi handle.', 'Целевой массив дескрипторов сокетов и интересующих событий готовности дескриптора multi.'),
    'size': ('Capacity of the supplied curl_waitfd array in elements.', 'Вместимость переданного массива curl_waitfd в элементах.'),
    'fd_count': ('Receives the number of socket records required by the multi handle.', 'Принимает число записей сокетов, требуемых дескриптору multi.'),
})
rule(C, r'curl_pushheader_by(?:name|num)', 'h', 'HTTP/2 server-push header collection supplied to the push callback.', 'Коллекция заголовков серверной отправки HTTP/2, предоставленная обработчику push.')
rule(C, 'curl_pushheader_byname', 'name', 'Header field name to retrieve from the pushed request.', 'Имя поля заголовка для получения из запроса push.')
rule(C, 'curl_pushheader_bynum', 'num', 'Zero-based index of the pushed request header to retrieve.', 'Индекс с нуля получаемого заголовка запроса push.')
rule(C, 'curl_slist_append', 'data', 'NUL-terminated text to copy into the new string-list entry.', 'Текст с завершающим NUL для копирования в новую запись списка строк.')
rule(C, r'curl_strn?equal|strn?casecmp', 's1|s2|arg1|arg2', 'One of the two input strings compared without regard to case.', 'Одна из двух входных строк, сравниваемых без учёта регистра.')
rule(C, 'curl_strnequal|strncasecmp', 'n|arg3', 'Maximum number of string bytes to compare.', 'Максимальное число сравниваемых байтов строк.')
rule(C, r'curl_url_(?:get|set)', 'what', 'URL component selector, such as the whole URL, scheme, host, path or query.', 'Выбор компонента URL, например всего URL, схемы, узла, пути либо запроса.')
rule(C, 'curl_url_get', 'part', 'Receives the selected URL component as an allocated string.', 'Принимает выбранный компонент URL как выделенную строку.')
rule(C, 'curl_url_set', 'part', 'New textual value of the selected URL component.', 'Новое текстовое значение выбранного компонента URL.')
rule(C, r'curl_url_(?:get|set)', 'flags', 'URL API flags controlling parsing, encoding and component formatting for this operation.', 'Флаги API URL, управляющие разбором, кодированием и оформлением компонента в этой операции.')
rule(C, 'curl_version_info', 'stamp', 'Version-info structure generation understood by the caller.', 'Поколение структуры сведений о версии, известное вызывающей стороне.')
rule(C, 'fread', 'arg1', 'Destination for elements read from the input FILE stream.', 'Место записи элементов, читаемых из входного потока FILE.')
rule(C, 'fwrite', 'arg1', 'Source elements to write to the output FILE stream.', 'Исходные элементы для записи в выходной поток FILE.')
rule(C, 'fread|fwrite', 'arg2', 'Size of one stream element in bytes.', 'Размер одного элемента потока в байтах.')
rule(C, 'fread|fwrite', 'arg3', 'Number of elements requested for the stream transfer.', 'Запрошенное число элементов передачи потока.')

# netCDF auxiliary APIs expose JSON trees, typed-memory values and dispatch
# placeholders. In particular, JSON "sort" means a value kind, not sorting.
C = 'scientific_formats:netcdf'
object_role(C, 'VList', 'Resizable ordered collection of pointers, with its element count and allocated capacity.', 'Расширяемая упорядоченная коллекция указателей с числом элементов и выделенной вместимостью.')
object_role(C, 'VString', 'Resizable byte/string buffer with current contents, length and allocated capacity.', 'Расширяемый байтовый или строковый буфер с текущим содержимым, длиной и выделенной вместимостью.')
rule(C, r'NCJ.*', 'sort|outsort', 'JSON value kind, such as string, integer, double, Boolean, object, array or null.', 'Вид значения JSON, например строка, целое, double, логическое значение, объект, массив либо null.')
rule(C, r'NCJ.*', 'key', 'JSON object member name to find, insert or replace.', 'Имя поля объекта JSON для поиска, вставки или замены.')
rule(C, r'NCJ(?:append|insert|overwrite)', 'value|jvalue', 'JSON value node to attach to the container at the selected member or array position.', 'Узел значения JSON для присоединения к контейнеру в выбранном поле или позиции массива.')
rule(C, r'NCJ(?:addstring|append.*|insert.*|overwrite)', 'object|json', 'Mutable JSON object/array receiving the inserted or appended value.', 'Изменяемый объект или массив JSON, принимающий вставляемое или добавляемое значение.')
rule(C, r'NCJdict.*', 'dict|jdict', 'JSON object whose named members are searched or reordered.', 'Объект JSON, именованные поля которого ищутся либо переупорядочиваются.')
rule(C, r'NCJ(?:clone|cvt|dump|reclaim|totext|unparse)', 'json|value', 'JSON tree or primitive value to copy, convert, serialize or release according to this operation.', 'Дерево либо простое значение JSON для копирования, преобразования, сериализации или освобождения согласно операции.')
rule(C, r'NCJ(?:parse|parsen|new|newstring|newstringn)', 'jsonp|objectp', 'Receives the newly parsed or constructed JSON value node.', 'Принимает заново разобранный либо созданный узел значения JSON.')
rule(C, 'NCJclone', 'clonep', 'Receives the independently cloned JSON tree.', 'Принимает независимо скопированное дерево JSON.')
rule(C, 'NCJdictget', 'valuep', 'Receives the existing JSON value associated with the requested member name.', 'Принимает существующее значение JSON, связанное с запрошенным именем поля.')
rule(C, 'NCJcvt', 'output', 'Destination for the converted primitive Boolean, integer, floating-point or string value.', 'Место записи преобразованного простого логического, целого, вещественного либо строкового значения.')
rule(C, r'NCJ(?:addstring|appendstring|insertstring|newstringn?)', 's|value', 'Textual content used to construct the JSON string or selected primitive value.', 'Текстовое содержимое для создания строки JSON либо выбранного простого значения.')
rule(C, r'NCJ(?:appendint|insertint)', 'n', 'Integer value to append or store in the JSON container.', 'Целое значение для добавления или сохранения в контейнере JSON.')
rule(C, r'NCJ(?:parsen|newstringn)', 'len', 'Number of input text bytes to parse or store.', 'Число байтов входного текста для разбора либо сохранения.')
rule(C, r'NCJ(?:dump|totext|unparse)', 'flags', 'JSON output-format flag slot; this vendored serializer does not change its output according to these flags.', 'Поле флагов оформления JSON; данная сохранённая реализация сериализатора не изменяет вывод согласно этим флагам.')
rule(C, r'NCJparsen?', 'flags', 'Parser option flags passed to the JSON parser context.', 'Флаги параметров, передаваемые контексту разбора JSON.')
rule(C, 'NCJunparse', 'textp', 'Receives the generated JSON serialization text.', 'Принимает сформированный текст сериализации JSON.')
rule(C, 'nc_advise', 'cdf_routine_name', 'Name of the netCDF routine associated with the diagnostic message.', 'Имя функции netCDF, связанной с диагностическим сообщением.')
rule(C, 'nc_rc_set', 'key', 'netCDF runtime-configuration key to set.', 'Ключ конфигурации выполнения netCDF для установки.')
rule(C, 'nc_rc_set', 'value', 'New textual value of the selected netCDF runtime setting.', 'Новое текстовое значение выбранной настройки выполнения netCDF.')
rule(C, r'nc(?:aux_.*|_reclaim_data_all)', 'xtype|xtypeid|typeid', 'netCDF type identifier describing the layout and nested members of the values.', 'Идентификатор типа netCDF, описывающий размещение и вложенные поля значений.', c_type=r'int|nc_type')
rule(C, r'ncaux_.*', 'ncid', 'Open netCDF file/group identifier providing the user-defined type namespace.', 'Идентификатор открытого файла или группы netCDF, задающий пространство пользовательских типов.')
rule(C, r'ncaux_(?:copy_data(?:_all)?|dump_data)', 'memory', 'Source memory containing count values of the specified netCDF type, including their nested data.', 'Исходная память с count значениями указанного типа netCDF, включая их вложенные данные.')
rule(C, r'ncaux_(?:copy_data(?:_all)?|dump_data)', 'count', 'Number of typed values in the source memory.', 'Число типизированных значений в исходной памяти.')
rule(C, 'ncaux_copy_data', 'copy', 'Caller-provided destination storage for copies of the typed values.', 'Предоставленная вызывающей стороной память для копий типизированных значений.')
rule(C, 'ncaux_copy_data_all', 'copyp', 'Receives newly allocated storage holding the copied typed values.', 'Принимает заново выделенную память с копиями типизированных значений.')
rule(C, 'ncaux_dump_data', 'buf', 'Receives text describing the typed values in memory.', 'Принимает текстовое представление типизированных значений в памяти.')
rule(C, r'ncaux_(?:abort_compound|add_field|end_compound)', 'tag', 'Compound-type construction context holding its fields and computed layout.', 'Контекст построения составного типа с его полями и вычисленным размещением.')
rule(C, 'ncaux_begin_compound', 'tag', 'Receives the context used to add fields and finish the new compound type.', 'Принимает контекст добавления полей и завершения нового составного типа.')
rule(C, 'ncaux_begin_compound', 'name', 'Name to give the new netCDF compound type.', 'Имя нового составного типа netCDF.')
rule(C, 'ncaux_begin_compound', 'alignmode', 'Alignment policy used to compute compound-field offsets and total size.', 'Правило выравнивания для вычисления смещений полей и полного размера составного типа.')
mapping(C, 'ncaux_add_field', {
    'name': ('Name of the compound member being added.', 'Имя добавляемого поля составного типа.'),
    'field_type': ('netCDF type identifier of the new member values.', 'Идентификатор типа netCDF значений нового поля.'),
    'ndims': ('Number of dimensions of the member array; zero describes a scalar member.', 'Число измерений массива поля; ноль задаёт скалярное поле.'),
    'dimsizes': ('Extent of each dimension of the compound member array.', 'Размер каждого измерения массива поля составного типа.'),
})
rule(C, 'ncaux_end_compound', 'xtypeid', 'Receives the netCDF identifier of the completed compound type.', 'Принимает идентификатор netCDF завершённого составного типа.')
rule(C, r'ncaux_(?:class|type)_alignment', 'alignp', 'Receives the required memory alignment in bytes for the selected type/class.', 'Принимает требуемое выравнивание памяти в байтах выбранного типа или класса.')
rule(C, 'ncaux_h5filterspec_fix8', 'mem', 'Eight-byte filter parameter whose byte layout is adjusted in place for the HDF5 parameter representation.', 'Восьмибайтовый параметр фильтра, размещение байтов которого изменяется на месте для представления параметров HDF5.')
rule(C, 'ncaux_h5filterspec_fix8', 'decode', 'Nonzero selects decoding from the HDF5 filter layout; zero selects encoding into it.', 'Ненулевое значение выбирает декодирование из размещения фильтра HDF5; ноль — кодирование в него.')
rule(C, 'ncaux_h5filterspec_free', 'f', 'Parsed filter specification containing its filter ID and parameter vector to release.', 'Разобранное описание фильтра с его ID и вектором параметров для освобождения.')
rule(C, 'ncaux_h5filterspec_parse_parameter', 'uiparams', 'Destination unsigned-int words encoding the parsed filter parameter.', 'Целевые слова unsigned int, кодирующие разобранный параметр фильтра.')
mapping(C, 'ncaux_h5filterspec_parselist', {
    'txt0': ('Textual list of filter IDs and their parameter specifications to parse.', 'Текстовый список ID фильтров и описаний их параметров для разбора.'),
    'formatp': ('Receives the filter-specification format identified by the parser.', 'Принимает формат описания фильтров, распознанный анализатором.'),
    'nspecsp': ('Receives the number of parsed filter specifications.', 'Принимает число разобранных описаний фильтров.'),
    'vectorp': ('Receives the vector of parsed filter-specification objects.', 'Принимает вектор объектов разобранных описаний фильтров.'),
})
mapping(C, 'ncaux_inq_any_type', {
    'name': ('Destination for the selected netCDF type name.', 'Место записи имени выбранного типа netCDF.'),
    'size': ('Receives the size in bytes of one value of the selected type.', 'Принимает размер в байтах одного значения выбранного типа.'),
    'basetypep': ('Receives the base type of an enum or variable-length type.', 'Принимает базовый тип перечисления или типа переменной длины.'),
    'nfieldsp': ('Receives the number of compound fields or enum members where applicable.', 'Принимает число полей составного типа либо элементов перечисления, когда применимо.'),
    'classp': ('Receives the netCDF type class, such as compound, enum, opaque or variable-length.', 'Принимает класс типа netCDF, например составной, перечисление, непрозрачный или переменной длины.'),
})
rule(C, r'ncaux_plugin_path_(?:append|prepend)', 'dir', 'Plugin search directory to add at the end or beginning of the search path.', 'Каталог поиска плагинов для добавления в конец либо начало пути поиска.')
rule(C, 'ncaux_plugin_path_tostring', 'catp', 'Receives the combined textual plugin search-path list.', 'Принимает объединённый текстовый список путей поиска плагинов.')
rule(C, 'ncaux_readfile', 'content', 'Receives an allocated buffer holding the file contents.', 'Принимает выделенный буфер с содержимым файла.')
rule(C, 'ncaux_readfile', 'sizep', 'Receives the file-content length in bytes.', 'Принимает длину содержимого файла в байтах.')
rule(C, 'ncaux_writefile', 'content', 'File-content bytes to write.', 'Байты содержимого для записи в файл.')
rule(C, 'ncaux_writefile', 'size', 'Number of content bytes to write.', 'Число записываемых байтов содержимого.')
rule(C, r'ncproplistadd.*', 'key', 'Property name to insert into the netCDF property list.', 'Имя свойства для вставки в список свойств netCDF.')
rule(C, 'ncproplistadd', 'value', 'Word-sized property value stored without an associated reclamation operation.', 'Значение свойства размером в машинное слово, сохраняемое без операции освобождения.')
rule(C, 'ncproplistaddx', 'value', 'Complex property object managed through the supplied type-operation callback.', 'Сложный объект свойства, управляемый переданным обработчиком операций типа.')
rule(C, 'ncproplistaddx', 'size', 'Size of the complex property data passed to the type-operation callback.', 'Размер данных сложного свойства, передаваемый обработчику операций типа.')
rule(C, 'ncproplistclone', 'src', 'Source property list whose keys and typed values are cloned.', 'Исходный список свойств, ключи и типизированные значения которого копируются.')
rule(C, 'ncproplistclone', 'clone', 'Destination property list receiving cloned keys and typed values.', 'Целевой список свойств, принимающий копии ключей и типизированных значений.')
rule(C, 'ncproplistith', 'sizep', 'Receives the stored size of the selected property value.', 'Принимает сохранённый размер выбранного значения свойства.')
rule(C, r'vlist(?:get|insert|remove)', 'index|pos', 'Zero-based element position in the pointer list.', 'Позиция элемента с нуля в списке указателей.')
rule(C, r'vlist(?:insert|push)', 'elem', 'Pointer value to insert into the ordered list.', 'Значение указателя для вставки в упорядоченный список.')
rule(C, 'vsappend', 'elem', 'Single character byte to append to the resizable string.', 'Один байт символа для добавления к расширяемой строке.')
rule(C, 'vsappendn', 'elem', 'Character bytes to append to the string.', 'Байты символов для добавления к строке.')
rule(C, 'vsappendn', 'n', 'Number of character bytes to append.', 'Число добавляемых байтов символов.')
rule(C, 'vsinsertn', 's', 'Source bytes to insert at the selected string position.', 'Исходные байты для вставки в выбранную позицию строки.')
rule(C, 'vsgetp', 'index', 'Byte position in the string whose address is requested.', 'Байтовая позиция строки, адрес которой запрашивается.')
rule(C, 'vssetcontents', 'contents', 'Buffer adopted as the new string contents.', 'Буфер, принимаемый в качестве нового содержимого строки.')
rule(C, 'vssetcontents', 'length', 'Length of the replacement string contents in bytes.', 'Длина заменяющего содержимого строки в байтах.')
rule(C, 'vssetlength', 'newlen', 'New logical byte length of the string buffer.', 'Новая логическая длина строкового буфера в байтах.')

C = 'platform_extra:apr'
object_role(C, 'apr_pool_t', 'APR memory pool that owns allocations and registered cleanup actions for this operation.', 'Пул памяти APR, владеющий выделениями и зарегистрированными действиями очистки этой операции.')
object_role(C, 'apr_allocator_t', 'APR allocator managing reusable memory nodes for its owner pool.', 'Аллокатор APR, управляющий повторно используемыми блоками памяти пула-владельца.')
object_role(C, 'apr_file_t', 'Open APR file object holding its native handle, access flags, buffering and pool association.', 'Открытый файловый объект APR с нативным дескриптором, флагами доступа, буферизацией и связью с пулом.')
object_role(C, 'apr_(?:global|proc)_mutex_t', 'APR process/global mutex object whose native lock or lock-file association is queried.', 'Объект межпроцессного или глобального мьютекса APR, нативная блокировка либо файл блокировки которого запрашивается.')
rule(C, r'apr_cstr_(?:atoi(?:64)?|atoui(?:64)?|strtoui64|strtoi64)', 'n', 'Receives the integer parsed from the input string after range validation.', 'Принимает целое, разобранное из входной строки после проверки диапазона.')
rule(C, r'apr_cstr_strtou?i64', 'base', 'Radix used to interpret the input integer text.', 'Основание системы счисления для интерпретации входного текста целого.')
rule(C, r'apr_cstr_strtou?i64', 'minval', 'Minimum permitted value of the parsed integer.', 'Минимальное допустимое значение разобранного целого.')
rule(C, r'apr_cstr_strtou?i64', 'maxval', 'Maximum permitted value of the parsed integer.', 'Максимальное допустимое значение разобранного целого.')
rule(C, r'apr_cstr_casecmpn?|strn?casecmp', 'str1|str2|a|b', 'One of the two strings compared without regard to letter case.', 'Одна из двух строк, сравниваемых без учёта регистра букв.')
rule(C, 'apr_cstr_casecmpn|strncasecmp', 'n', 'Maximum number of string bytes to compare.', 'Максимальное число сравниваемых байтов строк.')
rule(C, 'apr_cstr_count_newlines', 'msg', 'Text whose newline sequences are counted.', 'Текст, в котором подсчитываются последовательности перевода строки.')
rule(C, r'apr_cstr_match_(?:glob_)?list', 'list', 'Array of candidate strings or glob patterns against which the input is tested.', 'Массив строк-кандидатов либо шаблонов glob, с которыми проверяется входное значение.')
rule(C, 'apr_cstr_skip_prefix', 'prefix', 'String prefix to test and skip at the start of the input.', 'Строковый префикс для проверки и пропуска в начале входа.')
mapping(C, r'apr_cstr_split(?:_append)?', {
    'input': ('Input text to split into string fields.', 'Входной текст для разбиения на строковые поля.'),
    'sep_chars': ('Set of separator characters that delimit the fields.', 'Набор символов-разделителей, разграничивающих поля.'),
    'chop_whitespace': ('Whether leading and trailing whitespace is removed from each field.', 'Признак удаления начальных и конечных пробельных символов каждого поля.'),
    'array': ('Existing APR string array to which the split fields are appended.', 'Существующий массив строк APR, к которому добавляются полученные поля.'),
})
rule(C, 'apr_cstr_tokenize', 'sep', 'Set of separator characters used to find successive tokens.', 'Набор символов-разделителей для поиска последовательных токенов.')
rule(C, 'apr_cstr_tokenize', 'str', 'Address of the mutable text cursor, advanced as tokens are separated in place.', 'Адрес изменяемого указателя текста, продвигаемого при выделении токенов на месте.')
rule(C, 'apr_hashfunc_default', 'key', 'Key bytes from which the default APR hash is computed.', 'Байты ключа для вычисления стандартного хеша APR.')
rule(C, 'apr_hashfunc_default', 'klen', 'Key length in bytes; APR_HASH_KEY_STRING requests string-length detection and is replaced with the detected length.', 'Длина ключа в байтах; APR_HASH_KEY_STRING запрашивает определение длины строки и заменяется найденной длиной.')
rule(C, 'apr_os_global_mutex_get', 'ospmutex', 'Receives the native OS representation of the APR global mutex.', 'Принимает нативное представление глобального мьютекса APR в ОС.')
rule(C, 'apr_os_uuid_get', 'uuid_data', 'Destination for the 16-byte UUID obtained from the operating system.', 'Место записи 16-байтового UUID, полученного от операционной системы.')
rule(C, 'apr_pool_abort_set', 'abortfunc', 'Callback invoked when allocation from the pool fails.', 'Обработчик, вызываемый при неудачном выделении памяти из пула.')
rule(C, 'apr_pool_create_unmanaged', 'newpool', 'Receives the newly created unmanaged APR pool.', 'Принимает заново созданный неуправляемый пул APR.')
rule(C, 'apr_sockaddr_ip_getbuf', 'buf', 'Destination for the printable IP address of the socket address.', 'Место записи печатного IP-адреса из адреса сокета.')
mapping(C, 'memchr', {
    's': ('Memory region to search for the requested byte.', 'Область памяти для поиска заданного байта.'),
    'c': ('Byte value to search for after conversion to unsigned char.', 'Искомое значение байта после преобразования в unsigned char.'),
    'n': ('Number of bytes in the memory region to search.', 'Число байтов области памяти для поиска.'),
})
C = 'platform_extra:apr_util'
rule(C, 'apr_bcrypt_encode', 'pw', 'Password text from which the bcrypt password hash is generated.', 'Текст пароля для формирования парольного хеша bcrypt.')
rule(C, 'apr_dbd_transaction_end', 'pool', 'APR pool associated with the database transaction and its cleanup.', 'Пул APR, связанный с транзакцией базы данных и её очисткой.')
rule(C, r'apr_dynamic_fn_(?:register|retrieve)', 'szName', 'Registry name of the optional function to register or retrieve.', 'Имя дополнительной функции в реестре для регистрации или получения.')
rule(C, 'apr_dynamic_fn_register', 'pfn', 'Function implementation to expose under the optional-function registry name.', 'Реализация функции для публикации под именем в реестре дополнительных функций.')
rule(C, r'apr_(?:memcache|redis)_find_server_hash_default', 'mc|rc', 'Cache-client server pool from which the key hash selects a server.', 'Пул серверов клиента кэша, из которого хеш ключа выбирает сервер.')
rule(C, r'apr_(?:memcache|redis)_find_server_hash_default', 'hash', 'Hash of the cache key used to select a server.', 'Хеш ключа кэша для выбора сервера.')
rule(C, r'apr_(?:memcache|redis)_hash_(?:crc32|default)', 'data', 'Cache-key bytes supplied to the server-distribution hash function.', 'Байты ключа кэша для хеш-функции распределения по серверам.')
rule(C, r'apr_(?:memcache|redis)_(?:hash_(?:crc32|default)|find_server_hash_default)', 'baton', 'Callback-context slot of the hashing/server-selection interface; the default implementation does not use it.', 'Поле контекста обработчика интерфейса хеширования или выбора сервера; стандартная реализация его не использует.')
rule(C, 'apr_thread_pool_destroy', 'me', 'Thread pool containing its worker threads and queued tasks to shut down.', 'Пул потоков с рабочими потоками и ожидающими задачами для завершения.')
rule(C, 'apr_thread_pool_threshold_set', 'val', 'Queued-task threshold above which the pool may create an additional worker thread.', 'Порог числа ожидающих задач, выше которого пул может создать дополнительный рабочий поток.')
rule(C, 'apr_xml_parser_convert_doc', 'convset', 'Character-set conversion descriptor applied to text in the parsed XML document.', 'Дескриптор преобразования кодировки, применяемого к тексту разобранного документа XML.')

C = 'sqlite_vec:sqlite_vec'
rule(C, r'sqlite3_.*init', 'db', 'SQLite connection on which the vector extension registers its functions and modules.', 'Соединение SQLite, на котором векторное расширение регистрирует функции и модули.')
rule(C, r'sqlite3_.*init', 'pzErrMsg', 'Receives extension-initialization error text when initialization fails.', 'Принимает текст ошибки инициализации расширения при неудаче.')
rule(C, r'sqlite3_.*init', 'pApi', 'SQLite extension API function table supplied by the host SQLite library.', 'Таблица функций API расширений SQLite, предоставленная библиотекой SQLite хоста.')
C = 'netsurf_extra:libsvgtiny'
rule(C, 'svgtiny_free', 'svg', 'Parsed SVG diagram containing its shapes, paths, text and allocated storage to release.', 'Разобранная диаграмма SVG с фигурами, путями, текстом и выделенной памятью для освобождения.')
mapping(C, 'svgtiny_parse', {
    'diagram': ('Diagram object receiving the parsed SVG shapes and geometry.', 'Объект диаграммы, принимающий разобранные фигуры и геометрию SVG.'),
    'buffer': ('Input bytes of the SVG document.', 'Входные байты документа SVG.'),
    'size': ('Length of the SVG input in bytes.', 'Длина входа SVG в байтах.'),
    'width': ('Available viewport width used to resolve SVG lengths.', 'Доступная ширина области отображения для разрешения размеров SVG.'),
    'height': ('Available viewport height used to resolve SVG lengths.', 'Доступная высота области отображения для разрешения размеров SVG.'),
})
C = 'storage_extra:spiffs'
object_role(C, 'spiffs', 'Mounted SPIFFS instance with flash geometry, callbacks, work buffers and open-file state.', 'Смонтированный экземпляр SPIFFS с геометрией флеш-памяти, обработчиками, рабочими буферами и состоянием открытых файлов.')
rule(C, 'SPIFFS_buffer_bytes_for_cache', 'num_pages', 'Number of file pages for which cache storage is requested.', 'Число страниц файлов, для которых требуется память кэша.')
rule(C, 'SPIFFS_buffer_bytes_for_filedescs', 'num_descs', 'Number of simultaneously usable file descriptors for which storage is requested.', 'Число одновременно используемых файловых дескрипторов, для которых запрашивается память.')
rule(C, 'SPIFFS_ix_remap', 'offs', 'File byte offset at which the remapped index-map window begins.', 'Байтовое смещение файла, с которого начинается переназначенное окно карты индексов.')
rule(C, 'SPIFFS_update_meta', 'name', 'SPIFFS file name identifying the object whose user metadata is changed.', 'Имя файла SPIFFS, определяющее объект изменения пользовательских метаданных.')
C = 'storage_extra:flashdb'
rule(C, 'fdb_tsl_append_with_ts', 'timestamp', 'Application-supplied timestamp assigned to the new time-series log record, in the configured fdb_time_t time domain.', 'Прикладная отметка времени новой записи временного журнала в настроенной шкале fdb_time_t.')
rule(C, r'fdb_tsl_iter_(?:by_time|reverse)', 'cb_arg', 'Application context passed to the callback for each visited time-series log record.', 'Контекст приложения для обработчика каждой посещённой записи временного журнала.')
rule(C, 'lmx_fdb_set_callbacks', 'db', 'FlashDB database instance whose concurrency callbacks are configured.', 'Экземпляр базы FlashDB, обработчики синхронизации которого настраиваются.')
rule(C, 'lmx_fdb_set_callbacks', 'lock', 'Callback acquiring the database lock before a protected FlashDB operation.', 'Обработчик захвата блокировки базы перед защищённой операцией FlashDB.')
rule(C, 'lmx_fdb_set_callbacks', 'unlock', 'Callback releasing the database lock after a protected FlashDB operation.', 'Обработчик освобождения блокировки базы после защищённой операции FlashDB.')
C = 'netsurf_extra:libnsbmp'
rule(C, 'bmp_decode_trans', 'transparent_colour', 'Replacement background colour for pixels matching the first-pixel transparency index in the limited-transparency mode.', 'Заменяющий фоновый цвет пикселей, совпадающих с индексом прозрачности первого пикселя, в режиме ограниченной прозрачности.')
rule(C, 'ico_collection_create', 'ico', 'Caller-provided icon-collection state initialized with the bitmap callbacks.', 'Предоставленное вызывающей стороной состояние коллекции значков, инициализируемое обработчиками растра.')
C = 'netsurf_extra:libparserutils'
rule(C, 'parserutils_buffer_randomise', 'buffer', 'Resizable buffer whose storage is relocated in debug builds while its contents are preserved, to expose stale-pointer assumptions.', 'Расширяемый буфер, память которого в отладочных сборках перемещается с сохранением содержимого для обнаружения устаревших указателей.')

C = 'scientific_formats:hdf5'
mapping(C, r'H5VL.*', {
    'connector_id1|connector_id2': ('One of the two VOL connector class identifiers to compare.', 'Один из двух идентификаторов классов коннекторов VOL для сравнения.'),
    'cmp|cmp_value': ('Receives the signed comparison result: less than, equal to or greater than the second item.', 'Принимает знаковый результат сравнения: меньше второго элемента, равен ему либо больше него.'),
    'info1|info2': ('One of the connector-specific configuration-information objects to compare.', 'Один из объектов конфигурационной информации коннектора для сравнения.'),
    'src_vol_info': ('Source connector-configuration object to copy.', 'Исходный объект конфигурации коннектора для копирования.'),
    'dst_vol_info': ('Receives the copied connector-configuration object.', 'Принимает скопированный объект конфигурации коннектора.'),
    'vol_info': ('Connector-specific configuration object whose resources are being released.', 'Объект конфигурации коннектора, ресурсы которого освобождаются.'),
    'vipl_id': ('VOL connector initialization property-list identifier.', 'Идентификатор списка свойств инициализации коннектора VOL.'),
    'fcpl_id': ('File-creation property list defining the new HDF5 file layout and creation settings.', 'Список свойств создания файла, задающий размещение и настройки нового файла HDF5.'),
    'cap_flags': ('Receives the capability bit mask supported by the VOL connector.', 'Принимает битовую маску возможностей коннектора VOL.'),
    'conn_value': ('Receives the registered numeric value identifying the VOL connector class.', 'Принимает зарегистрированное числовое значение класса коннектора VOL.'),
    'lvl': ('Connector-stack level whose connector class is requested.', 'Уровень стека коннекторов, класс коннектора которого запрашивается.'),
    'conn_cls': ('Receives the connector class and its operation callbacks at the selected stack level.', 'Принимает класс коннектора и его обработчики операций на выбранном уровне стека.'),
    'subcls': ('VOL operation subclass, such as attribute, dataset, file, link, object or request.', 'Подкласс операций VOL, например атрибут, набор данных, файл, ссылка, объект либо запрос.'),
    'op_name': ('Registered name of the optional VOL operation.', 'Зарегистрированное имя дополнительной операции VOL.'),
    'op_val': ('Receives the numeric identifier assigned to the optional VOL operation.', 'Принимает числовой идентификатор, присвоенный дополнительной операции VOL.'),
    'opt_type': ('Numeric identifier of the optional operation whose support is queried.', 'Числовой идентификатор дополнительной операции, поддержка которой запрашивается.'),
    'src_obj': ('Connector-specific source object for the copy or move.', 'Исходный объект коннектора для копирования либо перемещения.'),
    'dst_obj': ('Connector-specific destination object for the copy or move.', 'Целевой объект коннектора для копирования либо перемещения.'),
    'obj_type': ('HDF5 object kind associated with the connector object or token.', 'Вид объекта HDF5, связанный с объектом либо токеном коннектора.'),
    'opened_type': ('Receives the HDF5 object kind of the opened object.', 'Принимает вид открытого объекта HDF5.'),
})
rule(C, 'H5VLconnector_info_to_str', 'info', 'Connector-configuration object to serialize.', 'Объект конфигурации коннектора для сериализации.')
rule(C, 'H5VLconnector_info_to_str', 'str', 'Receives the serialized connector-configuration string.', 'Принимает сериализованную строку конфигурации коннектора.')
rule(C, 'H5VLconnector_str_to_info', 'info', 'Receives the connector-configuration object parsed from the string.', 'Принимает объект конфигурации коннектора, разобранный из строки.')
rule(C, 'H5VLintrospect_get_cap_flags', 'info', 'Connector-configuration information used when determining connector capabilities.', 'Информация конфигурации коннектора для определения его возможностей.')
rule(C, 'H5VLintrospect_opt_query', 'flags', 'Receives flags describing support and behaviour of the selected optional operation.', 'Принимает флаги поддержки и поведения выбранной дополнительной операции.')
rule(C, r'H5VLdataset_(?:close|get)', 'dset', 'Connector-specific dataset object identifying the dataset and its storage state.', 'Объект набора данных коннектора, определяющий набор и состояние его хранения.')
rule(C, r'H5VLdataset_(?:read|write)', 'dset', 'Array of connector-specific dataset objects participating in the multi-dataset transfer.', 'Массив объектов наборов данных коннектора, участвующих в передаче нескольких наборов.')
rule(C, r'H5VLdataset_(?:read|write)', 'plist_id', 'Dataset-transfer property-list identifier controlling this read or write.', 'Идентификатор списка свойств передачи набора данных, управляющий данным чтением или записью.')
rule(C, r'H5VLdatatype_(?:close|get)', 'dt', 'Connector-specific committed datatype object.', 'Объект именованного зафиксированного типа данных коннектора.')
rule(C, r'H5VLfile_(?:close|get)', 'file', 'Connector-specific open-file object holding the file access state.', 'Объект открытого файла коннектора с состоянием доступа к файлу.')
rule(C, 'H5VLget_file_type', 'file_obj', 'Connector-specific file object providing the file datatype context.', 'Файловый объект коннектора, задающий контекст типов данных файла.')
rule(C, 'H5VLgroup_close', 'grp', 'Connector-specific group object whose resources are closed.', 'Объект группы коннектора, ресурсы которого закрываются.')
rule(C, 'H5VLgroup_optional_op', 'group_id', 'HDF5 group identifier on which the optional connector operation runs.', 'Идентификатор группы HDF5, над которой выполняется дополнительная операция коннектора.')
rule(C, 'H5VLfree_lib_state', 'state', 'Previously captured HDF5 library-state snapshot to release.', 'Ранее сохранённый снимок состояния библиотеки HDF5 для освобождения.')
rule(C, 'H5VLrestore_lib_state', 'state', 'Captured HDF5 library-state snapshot to restore for the current execution context.', 'Сохранённый снимок состояния библиотеки HDF5 для восстановления в текущем контексте выполнения.')
rule(C, 'H5VLretrieve_lib_state', 'state', 'Receives a snapshot of HDF5 library state for later restoration.', 'Принимает снимок состояния библиотеки HDF5 для последующего восстановления.')
rule(C, 'H5VLget_wrap_ctx', 'wrap_ctx', 'Receives the connector wrapping context used to wrap related objects.', 'Принимает контекст оборачивания коннектора для оборачивания связанных объектов.')
rule(C, 'H5VLfree_wrap_ctx', 'wrap_ctx', 'Connector wrapping context whose resources are being released.', 'Контекст оборачивания коннектора, ресурсы которого освобождаются.')
rule(C, 'H5VLwrap_object', 'wrap_ctx', 'Connector wrapping context used to wrap the supplied object.', 'Контекст оборачивания коннектора для оборачивания переданного объекта.')
rule(C, r'H5VLrequest_(?:cancel|wait)', 'status', 'Receives the asynchronous request completion/cancellation state.', 'Принимает состояние завершения или отмены асинхронного запроса.')
rule(C, 'H5VLrequest_wait', 'timeout', 'Maximum wait duration passed to the VOL request wait callback.', 'Предельная длительность ожидания, передаваемая обработчику ожидания запроса VOL.')
rule(C, 'H5VLrequest_notify', 'cb', 'Callback invoked when the asynchronous VOL request completes.', 'Обработчик завершения асинхронного запроса VOL.')
rule(C, 'H5VLrequest_notify', 'ctx', 'Application context passed to the request-completion callback.', 'Контекст приложения для обработчика завершения запроса.')
rule(C, 'H5VLtoken_cmp', 'token1|token2', 'One of the opaque connector object tokens to compare.', 'Один из непрозрачных токенов объектов коннектора для сравнения.')
rule(C, 'H5VLtoken_from_str', 'token_str', 'Serialized textual object token to decode.', 'Сериализованный текстовый токен объекта для декодирования.')
rule(C, 'H5VLtoken_from_str', 'token', 'Receives the decoded opaque object token.', 'Принимает декодированный непрозрачный токен объекта.')
rule(C, 'H5VLtoken_to_str', 'token', 'Opaque object token to serialize as text.', 'Непрозрачный токен объекта для сериализации в текст.')
rule(C, 'H5VLtoken_to_str', 'token_str', 'Receives the textual serialization of the object token.', 'Принимает текстовую сериализацию токена объекта.')

C = 'control_extra:lwip'
mapping(C, r'.*', {
    'managed_addr_config': ('IPv6 router-advertisement managed-address flag controlling DHCPv6 address configuration.', 'Флаг управляемой настройки адресов объявления маршрутизатора IPv6, управляющий конфигурацией адреса DHCPv6.'),
    'other_config': ('IPv6 router-advertisement other-configuration flag controlling DHCPv6 configuration requests.', 'Флаг прочей конфигурации объявления маршрутизатора IPv6, управляющий запросами настройки DHCPv6.'),
    'num_ntp_servers': ('Number of NTP server addresses supplied by DHCP.', 'Число адресов серверов NTP, предоставленных DHCP.'),
    'chksum_len': ('Number of payload bytes included in the partial transport checksum.', 'Число байтов полезных данных, включённых в частичную транспортную контрольную сумму.'),
    'iovcnt': ('Number of scatter/gather buffer entries in the I/O vector.', 'Число участков буфера в векторе разнесённого ввода-вывода.'),
})
rule(C, 'err_to_errno|lwip_strerr', 'err', 'lwIP error code to translate to errno or a diagnostic string.', 'Код ошибки lwIP для преобразования в errno либо диагностическую строку.')
rule(C, 'fcntl', 's', 'Socket descriptor whose descriptor flags are inspected or changed.', 'Дескриптор сокета, флаги которого запрашиваются или изменяются.')
rule(C, 'fcntl|lwip_fcntl', 'cmd', 'Descriptor-control operation, such as querying or changing nonblocking flags.', 'Операция управления дескриптором, например запрос либо изменение неблокирующего режима.')
rule(C, 'lwip_fcntl', 'val', 'Command-specific descriptor flags/value to apply.', 'Значение или флаги дескриптора, применяемые согласно команде.')
rule(C, 'lwip_chksum_copy', 'len', 'Number of bytes copied while computing the checksum.', 'Число копируемых байтов с одновременным вычислением контрольной суммы.')
mapping(C, 'lwip_gethostbyname_r', {
    'ret': ('Caller-owned hostent structure receiving resolved host information.', 'Структура hostent вызывающей стороны для сведений о разрешённом узле.'),
    'buf': ('Caller-owned storage backing strings and address lists in the returned hostent.', 'Память вызывающей стороны для строк и списков адресов возвращённой hostent.'),
    'result': ('Receives the resulting hostent pointer or failure indication.', 'Принимает указатель результирующей hostent либо признак неудачи.'),
    'h_errnop': ('Receives the host-name resolution error code.', 'Принимает код ошибки разрешения имени узла.'),
})
rule(C, 'lwip_ioctl', 'cmd', 'Socket I/O-control request selecting the queried or changed property.', 'Запрос управления вводом-выводом сокета, выбирающий запрашиваемое либо изменяемое свойство.')
rule(C, 'lwip_ioctl', 'argp', 'Request-specific control storage, read or written according to cmd.', 'Память данных управления конкретным запросом, читаемая либо записываемая согласно cmd.')
mapping(C, 'lwip_itoa', {
    'result': ('Destination for the decimal integer text.', 'Место записи десятичного текста целого.'),
    'bufsize': ('Destination capacity in bytes.', 'Вместимость места результата в байтах.'),
    'number': ('Signed integer to format as text.', 'Знаковое целое для форматирования в текст.'),
})
rule(C, 'lwip_memcmp_consttime', 's1|s2', 'One of the two byte sequences compared without data-dependent early termination.', 'Одна из двух последовательностей байтов для сравнения без зависящего от данных раннего завершения.')
rule(C, 'lwip_memcmp_consttime', 'len', 'Number of bytes to compare in each sequence.', 'Число сравниваемых байтов каждой последовательности.')
rule(C, 'lwip_readv', 'iov', 'Vector of destination buffers receiving socket data.', 'Вектор целевых буферов приёма данных сокета.')
rule(C, 'lwip_writev', 'iov', 'Vector of source buffers containing socket data to send.', 'Вектор исходных буферов данных сокета для отправки.')
rule(C, 'lwip_recvmsg', 'message', 'Receive-message descriptor with destination buffers, peer-address storage and ancillary-data storage.', 'Дескриптор принимаемого сообщения с целевыми буферами, местом адреса собеседника и служебных данных.')
rule(C, 'lwip_sendmsg', 'message', 'Send-message descriptor containing source buffers, destination address and ancillary data.', 'Дескриптор отправляемого сообщения с исходными буферами, адресом назначения и служебными данными.')
mapping(C, 'lwip_select', {
    'maxfdp1': ('One greater than the highest descriptor examined by select.', 'Число на единицу больше максимального дескриптора, проверяемого select.'),
    'readset': ('Set of sockets to test for readable data; updated with the ready subset.', 'Набор сокетов для проверки готовности чтения, заменяемый готовым подмножеством.'),
    'writeset': ('Set of sockets to test for write readiness; updated with the ready subset.', 'Набор сокетов для проверки готовности записи, заменяемый готовым подмножеством.'),
    'exceptset': ('Set of sockets to test for exceptional conditions; updated with the ready subset.', 'Набор сокетов для проверки исключительных условий, заменяемый готовым подмножеством.'),
    'timeout': ('Maximum select wait expressed as seconds and microseconds.', 'Предельное ожидание select, выраженное в секундах и микросекундах.'),
})
rule(C, 'lwip_stricmp|lwip_strnicmp', 'str1|str2', 'One of the two strings compared without regard to case.', 'Одна из двух строк, сравниваемых без учёта регистра.')
rule(C, 'lwip_strnicmp', 'len', 'Maximum number of string bytes to compare.', 'Максимальное число сравниваемых байтов строк.')
rule(C, 'lwip_strnistr|lwip_strnstr', 'buffer', 'Text buffer in which to search for the substring.', 'Текстовый буфер для поиска подстроки.')
rule(C, 'lwip_strnistr|lwip_strnstr', 'token', 'Substring to search for in the bounded text.', 'Подстрока для поиска в ограниченном тексте.')
rule(C, 'lwip_strnistr|lwip_strnstr', 'n', 'Maximum number of source-buffer bytes to examine.', 'Максимальное число проверяемых байтов исходного буфера.')
mapping(C, 'lwip_tcp_event', {
    'arg': ('Application callback context associated with the TCP control block.', 'Прикладной контекст обработчика, связанный с управляющим блоком TCP.'),
    'arg3': ('TCP event kind selecting the callback event semantics.', 'Вид события TCP, определяющий смысл события обработчика.'),
    'size': ('Byte count associated with the TCP event, such as acknowledged sent data.', 'Число байтов, связанных с событием TCP, например подтверждённых отправленных данных.'),
    'err': ('lwIP status/error associated with this TCP event.', 'Состояние или ошибка lwIP, связанные с данным событием TCP.'),
})
rule(C, 'mem_free_callback', 'm', 'Heap allocation to release through the TCP/IP-thread callback mechanism.', 'Выделение кучи для освобождения через механизм обработчиков потока TCP/IP.')
rule(C, 'memp_malloc|memp_malloc_fn', 'type', 'Fixed-size lwIP memory-pool category from which an element is allocated.', 'Категория пула lwIP с фиксированным размером, из которого выделяется элемент.')
rule(C, 'memp_malloc_fn', 'file', 'Source-file name recorded for allocation diagnostics.', 'Имя исходного файла, записываемое для диагностики выделения памяти.')
rule(C, 'memp_malloc_fn', 'line', 'Source-line number recorded for allocation diagnostics.', 'Номер строки исходника, записываемый для диагностики выделения памяти.')
rule(C, r'mib2_(?:add|remove)_route_ip4', 'dflt', 'Whether the MIB-II route entry represents the default IPv4 route.', 'Признак представления маршрута IPv4 по умолчанию записью MIB-II.')
rule(C, 'pbuf_add_header_force', 'header_size_increment', 'Number of bytes to expose before the current pbuf payload as a header.', 'Число байтов для открытия перед текущими данными pbuf в качестве заголовка.')
rule(C, 'pbuf_header_force', 'header_size', 'Signed header-size change: positive exposes preceding bytes, negative removes them from the visible payload.', 'Знаковое изменение размера заголовка: положительное открывает предшествующие байты, отрицательное убирает их из видимых данных.')
rule(C, r'stats_display_.*', 'name', 'Label identifying the protocol or memory-pool statistics in the report.', 'Метка статистики протокола либо пула памяти в отчёте.')
rule(C, 'stats_display_igmp', 'igmp', 'IGMP multicast-membership protocol counters to display.', 'Счётчики протокола групповой подписки IGMP для вывода.')
rule(C, 'stats_display_mem|stats_display_memp', 'mem', 'Memory-pool usage, maximum-use and allocation-error counters to display.', 'Счётчики использования, пикового использования и ошибок выделения пула памяти для вывода.')
rule(C, 'stats_display_memp', 'index', 'Memory-pool index used to label the statistics.', 'Индекс пула памяти для обозначения статистики.')
rule(C, 'stats_display_proto', 'proto', 'Protocol packet, error and drop counters to display.', 'Счётчики пакетов, ошибок и потерь протокола для вывода.')
rule(C, 'stats_display_sys', 'sys', 'System semaphore, mutex and mailbox usage statistics to display.', 'Статистика использования системных семафоров, мьютексов и почтовых ящиков для вывода.')
rule(C, 'sys_arch_unprotect', 'pval', 'Previous protection/interrupt state returned by sys_arch_protect, to restore.', 'Предыдущее состояние защиты или прерываний, возвращённое sys_arch_protect, для восстановления.')
rule(C, r'sys_(?:mbox|mutex|sem)_(?:set_invalid|valid)', 'mbox|mutex|sem', 'System mailbox, mutex or semaphore handle whose validity state is queried or cleared.', 'Дескриптор системного ящика, мьютекса либо семафора, состояние действительности которого запрашивается или сбрасывается.')
rule(C, 'tcp_debug_state_str', 's', 'TCP connection-state enum value whose diagnostic name is requested.', 'Значение перечисления состояния соединения TCP, диагностическое имя которого запрашивается.')

C = 'base:sqlite3'
mapping(C, 'sqlite3_create_filename', {
    'zDatabase': ('Database filename to embed in the VFS filename object.', 'Имя файла базы для включения в объект имени файла VFS.'),
    'zJournal': ('Rollback-journal filename associated with the database filename.', 'Имя файла журнала отката, связанного с именем файла базы.'),
    'zWal': ('Write-ahead-log filename associated with the database filename.', 'Имя файла журнала WAL, связанного с именем файла базы.'),
    'nParam': ('Number of URI query key/value pairs stored with the filename.', 'Число пар ключа и значения запроса URI, сохраняемых с именем файла.'),
    'azParam': ('Array of 2*nParam strings containing alternating URI query keys and values.', 'Массив из 2*nParam строк с чередующимися ключами и значениями запроса URI.'),
})
rule(C, r'sqlite3_(?:filename_(?:database|journal|wal)|free_filename|uri_(?:boolean|int64|key|parameter))', 'arg1|z', 'SQLite-managed filename object carrying database/journal/WAL names and URI query parameters.', 'Управляемый SQLite объект имени файла с именами базы, журналов и параметрами запроса URI.')
rule(C, 'sqlite3_database_file_object', 'zName', 'SQLite filename obtained in the VFS filename contract, identifying its underlying database file object.', 'Имя файла, полученное по договору имён VFS SQLite и определяющее его нижележащий файловый объект базы.')
rule(C, 'sqlite3_get_clientdata', 'zName', 'Name of the application-data association to retrieve from the connection.', 'Имя связи прикладных данных для получения из соединения.')
rule(C, r'sqlite3_uri_(?:boolean|int64|parameter)', 'zParam|arg2', 'URI query parameter name to look up in the filename object.', 'Имя параметра запроса URI для поиска в объекте имени файла.')
rule(C, r'sqlite3_uri_(?:boolean|int64)', 'bDefault|arg3', 'Fallback value returned when the URI parameter is absent or cannot be interpreted as required.', 'Резервное значение при отсутствии параметра URI либо невозможности требуемой интерпретации.')
rule(C, 'sqlite3_uri_key', 'N', 'Zero-based ordinal of the URI query key to retrieve.', 'Порядковый номер с нуля ключа запроса URI для получения.')
rule(C, r'sqlite3_(?:auto_extension|cancel_auto_extension)', 'xEntryPoint', 'Extension initialization entry point to add to or remove from automatic connection initialization.', 'Точка входа инициализации расширения для добавления или удаления из автоматической инициализации соединений.')
rule(C, 'sqlite3_busy_handler', 'xBusy', 'Callback deciding whether a locked-database operation should be retried.', 'Обработчик, решающий, повторять ли операцию с заблокированной базой.')
rule(C, 'sqlite3_busy_handler', 'pArg', 'Application context passed to the busy-retry callback.', 'Контекст приложения для обработчика повторов при занятости базы.')
rule(C, 'sqlite3_autovacuum_pages', 'arg2', 'Callback choosing how many free pages an auto-vacuum operation should reclaim.', 'Обработчик выбора числа свободных страниц для освобождения операцией auto-vacuum.')
rule(C, 'sqlite3_autovacuum_pages', 'arg3', 'Application context passed to the auto-vacuum page-selection callback.', 'Контекст приложения для обработчика выбора страниц auto-vacuum.')
rule(C, 'sqlite3_autovacuum_pages', 'arg4', 'Destructor for the application context when the auto-vacuum callback registration is discarded.', 'Деструктор прикладного контекста при удалении регистрации обработчика auto-vacuum.')
rule(C, 'sqlite3_preupdate_hook', 'xPreUpdate', 'Callback notified before a database row is inserted, updated or deleted.', 'Обработчик уведомления перед вставкой, изменением либо удалением строки базы.')
rule(C, 'sqlite3_preupdate_hook', 'arg3', 'Application context delivered to the pre-update callback.', 'Контекст приложения для обработчика перед изменением строки.')
rule(C, r'sqlite3_preupdate_(?:new|old)', 'iIdx', 'Zero-based column number whose new or old value is requested in the pre-update hook.', 'Номер столбца с нуля, новое или старое значение которого запрашивается в обработчике перед изменением.')
rule(C, 'sqlite3_profile', 'xProfile', 'Callback notified when a statement finishes, with its SQL and execution time.', 'Обработчик завершения инструкции, получающий её SQL и длительность выполнения.')
rule(C, 'sqlite3_profile', 'arg3', 'Application context passed to the statement-profile callback.', 'Контекст приложения для обработчика профилирования инструкций.')
rule(C, 'sqlite3_progress_handler', 'nOps', 'Approximate number of virtual-machine instructions between progress-callback invocations.', 'Приблизительное число инструкций виртуальной машины между вызовами обработчика прогресса.')
rule(C, 'sqlite3_progress_handler', 'xProgress', 'Callback periodically reporting progress; a nonzero return requests interruption.', 'Периодический обработчик прогресса; ненулевой результат запрашивает прерывание.')
rule(C, 'sqlite3_progress_handler', 'pArg', 'Application context passed to the progress callback.', 'Контекст приложения для обработчика прогресса.')
rule(C, 'sqlite3_rtree_geometry_callback', 'zGeom', 'SQL name under which the R-tree geometry test is registered.', 'Имя SQL для регистрации геометрической проверки R-tree.')
rule(C, 'sqlite3_rtree_geometry_callback', 'xGeom', 'Geometry-test callback used by the R-tree MATCH operator.', 'Обработчик геометрической проверки оператора MATCH дерева R-tree.')
rule(C, 'sqlite3_rtree_geometry_callback', 'pContext', 'Application context associated with the R-tree geometry callback.', 'Контекст приложения, связанный с обработчиком геометрии R-tree.')
rule(C, 'sqlite3_set_authorizer', 'xAuth', 'Callback deciding whether SQL operations are allowed during statement preparation.', 'Обработчик разрешения операций SQL при подготовке инструкции.')
rule(C, 'sqlite3_update_hook', 'arg2', 'Callback notified after a row-level INSERT, UPDATE or DELETE.', 'Обработчик уведомления после INSERT, UPDATE либо DELETE отдельной строки.')
rule(C, 'sqlite3_update_hook', 'arg3', 'Application context passed to the row-update callback.', 'Контекст приложения для обработчика изменения строки.')
rule(C, 'sqlite3_trace', 'xTrace', 'Legacy callback receiving SQL statement execution trace text.', 'Старый обработчик получения текста трассировки выполнения инструкций SQL.')
rule(C, 'sqlite3_trace', 'pArg', 'Application context passed to the SQL trace callback.', 'Контекст приложения для обработчика трассировки SQL.')
rule(C, 'sqlite3_wal_hook', 'xCallback', 'Callback notified after a transaction commits to the write-ahead log.', 'Обработчик уведомления после фиксации транзакции в журнале WAL.')
rule(C, 'sqlite3_snapshot_cmp', 'p1|p2', 'One of the WAL snapshot objects whose relative age is compared.', 'Один из объектов снимков WAL, относительный возраст которых сравнивается.')
rule(C, r'sqlite3_snapshot_(?:free|open)', 'pSnapshot', 'WAL snapshot recording the database read state to open or release.', 'Снимок WAL, фиксирующий состояние чтения базы для открытия либо освобождения.')
rule(C, 'sqlite3_snapshot_get', 'ppSnapshot', 'Receives a WAL snapshot of the current database read state.', 'Принимает снимок WAL текущего состояния чтения базы.')
rule(C, 'sqlite3_keyword_check', 'zName', 'Token text to test for membership in the SQLite keyword set.', 'Текст токена для проверки в наборе ключевых слов SQLite.')
rule(C, 'sqlite3_keyword_check', 'nName', 'Length of the token text in bytes.', 'Длина текста токена в байтах.')
rule(C, 'sqlite3_keyword_name', 'i', 'Zero-based index of the SQLite keyword to retrieve.', 'Индекс с нуля ключевого слова SQLite для получения.')
rule(C, 'sqlite3_keyword_name', 'pzName', 'Receives a pointer to the selected keyword text.', 'Принимает указатель текста выбранного ключевого слова.')
rule(C, 'sqlite3_keyword_name', 'pnName', 'Receives the selected keyword length in bytes.', 'Принимает длину выбранного ключевого слова в байтах.')
rule(C, 'sqlite3_overload_function', 'zFuncName', 'SQL function name whose implementation may be supplied by a virtual table.', 'Имя функции SQL, реализация которой может предоставляться виртуальной таблицей.')
rule(C, 'sqlite3_overload_function', 'nArg', 'Number of SQL arguments for the overloaded function signature.', 'Число аргументов SQL перегружаемой сигнатуры функции.')
rule(C, 'sqlite3_stmt_explain', 'eMode', 'Statement execution mode: ordinary execution, EXPLAIN or EXPLAIN QUERY PLAN.', 'Режим инструкции: обычное выполнение, EXPLAIN либо EXPLAIN QUERY PLAN.')
rule(C, 'sqlite3_mprintf', 'arg1', 'SQLite printf-format template controlling the generated string.', 'Шаблон формата printf SQLite для формируемой строки.')
rule(C, 'sqlite3_snprintf', 'arg3', 'SQLite printf-format template controlling the output.', 'Шаблон формата printf SQLite для вывода.')
rule(C, 'sqlite3_snprintf|sqlite3_vsnprintf', 'arg1|n', 'Output-buffer capacity in bytes, including room for the terminating NUL.', 'Вместимость выходного буфера в байтах, включая место завершающего NUL.')
rule(C, 'sqlite3_snprintf|sqlite3_vsnprintf', 'arg2|zBuf', 'Destination for the formatted, NUL-terminated output.', 'Место записи форматированного вывода с завершающим NUL.')
rule(C, 'sqlite3_str_append|sqlite3_str_appendall', 'zIn', 'Text to append to the accumulating SQLite string.', 'Текст для добавления к накапливаемой строке SQLite.')
rule(C, 'sqlite3_str_append', 'N', 'Number of input text bytes to append.', 'Число добавляемых байтов входного текста.')
rule(C, 'sqlite3_str_appendchar', 'N', 'Number of copies of the character to append.', 'Число добавляемых копий символа.')
rule(C, 'sqlite3_str_appendchar', 'C', 'Character byte to repeat in the appended text.', 'Байт символа для повторения в добавляемом тексте.')
rule(C, 'sqlite3_str_truncate', 'N', 'New byte length after truncating the accumulated string.', 'Новая длина в байтах после усечения накапливаемой строки.')
rule(C, 'sqlite3_strglob|sqlite3_strlike', 'zGlob', 'GLOB/LIKE match pattern whose wildcard syntax controls matching.', 'Шаблон GLOB или LIKE, синтаксис подстановок которого управляет сопоставлением.')
rule(C, 'sqlite3_strglob|sqlite3_strlike', 'zStr', 'Text to test against the GLOB/LIKE pattern.', 'Текст для проверки по шаблону GLOB либо LIKE.')
rule(C, 'sqlite3_strlike', 'cEsc', 'Escape character used to treat LIKE wildcard characters literally.', 'Экранирующий символ для буквальной трактовки подстановочных символов LIKE.')
rule(C, 'sqlite3_stricmp|sqlite3_strnicmp', 'zLeft|zRight', 'One of the two UTF-8 strings compared using SQLite case folding.', 'Одна из двух строк UTF-8, сравниваемых с правилами регистра SQLite.')
rule(C, 'sqlite3_strnicmp', 'N', 'Maximum number of bytes to compare in each string.', 'Максимальное число сравниваемых байтов каждой строки.')
mapping(C, 'sqlite3_memory_alarm', {
    'arg1|xCallback': ('Former memory-alarm callback; this deprecated implementation ignores it and returns SQLITE_OK.', 'Прежний обработчик предупреждения памяти; данная устаревшая реализация игнорирует его и возвращает SQLITE_OK.'),
    'arg2|pArg': ('Former memory-alarm application context; ignored by this no-op implementation.', 'Прежний прикладной контекст предупреждения памяти; игнорируется данной пустой реализацией.'),
    'arg3|iThreshold': ('Former memory-alarm threshold; ignored by this no-op implementation.', 'Прежний порог предупреждения памяти; игнорируется данной пустой реализацией.'),
})

C = 'databases:mongo_c_driver'
rule(C, 'bson_json_data_reader_new', 'size', 'Read-buffer size in bytes used by the in-memory JSON-to-BSON reader.', 'Размер буфера чтения в байтах для преобразователя JSON в BSON из памяти.')
object_role(C, 'gcp_request', 'Google Cloud metadata HTTP request, with its path, host and headers, used to obtain authentication information.', 'HTTP-запрос метаданных Google Cloud с путём, узлом и заголовками для получения сведений аутентификации.')
object_role(C, 'mcd_azure_imds_request', 'Azure Instance Metadata Service HTTP request, with its path, host and headers, used to retrieve authentication information.', 'HTTP-запрос службы метаданных экземпляра Azure с путём, узлом и заголовками для получения сведений аутентификации.')
rule(C, 'mongoc_auto_encryption_opts_set_keyvault_client_pool', 'pool', 'Client pool used for key-vault collection operations during automatic encryption.', 'Пул клиентов для операций с коллекцией хранилища ключей при автоматическом шифровании.')
rule(C, 'mongoc_bulk_operation_set_client', 'client', 'MongoDB client through which this bulk operation will execute.', 'Клиент MongoDB, через который выполняется данная пакетная операция.')
rule(C, r'mongoc_(?:client_get_server_descriptions|topology_description_get_servers|server_descriptions_destroy_all)', 'n', 'Number of server-description records returned or supplied for destruction.', 'Число возвращаемых записей описаний серверов либо записей, переданных для освобождения.')
rule(C, r'mongoc_(?:client_session_advance_operation_time|session_opts_set_snapshot_time)', 'timestamp', 'Seconds component of the BSON logical timestamp used for operation/snapshot time.', 'Составляющая секунд логической отметки времени BSON для времени операции или снимка.')
rule(C, r'mongoc_(?:client_session_advance_operation_time|session_opts_set_snapshot_time)', 'increment', 'Increment component ordering events within the BSON logical timestamp second.', 'Составляющая приращения, упорядочивающая события внутри секунды логической отметки BSON.')
rule(C, r'mongoc_(?:client_session_get_(?:operation|snapshot)_time|session_opts_get_snapshot_time)', 'timestamp', 'Receives the seconds component of the session logical timestamp.', 'Принимает составляющую секунд логической отметки времени сеанса.')
rule(C, r'mongoc_(?:client_session_get_(?:operation|snapshot)_time|session_opts_get_snapshot_time)', 'increment', 'Receives the increment component of the session logical timestamp.', 'Принимает составляющую приращения логической отметки времени сеанса.')
rule(C, 'mongoc_collection_aggregate', 'flags', 'Legacy query flags applied to the aggregation cursor.', 'Старые флаги запроса, применяемые к курсору агрегирования.')
rule(C, 'mongoc_collection_insert', 'flags', 'Insert-operation flags controlling insertion behaviour.', 'Флаги операции вставки, управляющие её поведением.')
rule(C, 'mongoc_collection_remove', 'flags', 'Delete-operation flags, including whether only one matching document is removed.', 'Флаги удаления, включая выбор удаления только одного подходящего документа.')
rule(C, 'mongoc_collection_update', 'flags', 'Update-operation flags, including upsert and multi-document update.', 'Флаги изменения, включая upsert и изменение нескольких документов.')
rule(C, 'mongoc_find_and_modify_opts_set_flags', 'flags', 'Find-and-modify options selecting removal, upsert or return of the modified document.', 'Параметры find-and-modify, выбирающие удаление, upsert либо возврат изменённого документа.')
rule(C, 'mongoc_collection_create_indexes_with_opts', 'models', 'Array of index models containing key patterns and index options.', 'Массив моделей индексов со схемами ключей и настройками индексов.')
rule(C, 'mongoc_collection_find_and_modify', '_remove', 'Whether the matched document is removed instead of updated.', 'Признак удаления подходящего документа вместо его изменения.')
rule(C, 'mongoc_collection_find_and_modify', '_new', 'Whether to return the document after modification instead of its previous contents.', 'Признак возврата документа после изменения вместо прежнего содержимого.')
rule(C, 'mongoc_cursor_get_host', 'host', 'Receives the server host/address associated with the cursor.', 'Принимает узел или адрес сервера, связанного с курсором.')
rule(C, 'mongoc_gridfs_file_readv', 'iov', 'Scatter buffers receiving bytes read from the GridFS file.', 'Разнесённые буферы приёма байтов, прочитанных из файла GridFS.')
rule(C, 'mongoc_gridfs_file_writev', 'iov', 'Gather buffers containing bytes to write to the GridFS file.', 'Собираемые буферы с байтами для записи в файл GridFS.')
rule(C, r'mongoc_gridfs_file_(?:readv|writev)', 'iovcnt', 'Number of buffer entries in the GridFS I/O vector.', 'Число записей буферов в векторе ввода-вывода GridFS.')
rule(C, 'mongoc_gridfs_file_readv', 'min_bytes', 'Minimum number of bytes the read attempts to obtain before returning normally.', 'Минимальное число байтов, которое чтение пытается получить перед обычным возвратом.')
rule(C, 'mongoc_optional_set_value', 'val', 'Boolean value to store while marking the optional setting as present.', 'Логическое значение для сохранения с пометкой наличия необязательной настройки.')
rule(C, 'mongoc_rand_add|mongoc_rand_seed', 'buf', 'Entropy/seed bytes supplied to the cryptographic random generator.', 'Байты энтропии либо начального состояния для криптографического генератора случайных чисел.')
rule(C, 'mongoc_rand_add|mongoc_rand_seed', 'num', 'Number of supplied entropy/seed bytes.', 'Число переданных байтов энтропии либо начального состояния.')
rule(C, 'mongoc_rand_add', 'entropy', 'Estimated entropy contribution of the supplied bytes for the random-generator backend.', 'Оценка вклада энтропии переданных байтов для реализации генератора случайных чисел.')
rule(C, 'mongoc_server_api_new|mongoc_server_api_version_to_string', 'version', 'MongoDB stable server API version to configure or format.', 'Версия стабильного серверного API MongoDB для настройки либо форматирования.')
rule(C, 'mongoc_server_api_version_from_string', 'version', 'Textual stable server API version to parse.', 'Текстовая версия стабильного серверного API для разбора.')
rule(C, 'mongoc_server_api_version_from_string', 'out', 'Receives the parsed stable server API version enum.', 'Принимает разобранное перечисление версии стабильного серверного API.')
rule(C, r'mongoc_socket_.*', 'expire_at', 'Absolute expiration time on the monotonic microsecond clock; zero is nonblocking and -1 requests no time limit.', 'Абсолютный срок истечения по монотонным часам в микросекундах; ноль задаёт неблокирующее действие, -1 — отсутствие ограничения времени.')
rule(C, r'mongoc_socket_(?:bind|connect)', 'addr', 'Socket address to bind locally or connect to remotely.', 'Адрес сокета для локальной привязки либо удалённого соединения.')
rule(C, 'mongoc_socket_getsockname', 'addr', 'Destination for the socket local address.', 'Место записи локального адреса сокета.')
rule(C, 'mongoc_socket_inet_ntop', 'rp', 'Resolved address record whose numeric IP address is formatted.', 'Запись разрешённого адреса, числовой IP-адрес которой форматируется.')
rule(C, 'mongoc_socket_listen', 'backlog', 'Maximum pending-connection queue length requested from the socket implementation.', 'Запрашиваемая у реализации сокетов предельная длина очереди ожидающих соединений.')
mapping(C, 'mongoc_socket_new', {
    'domain': ('Socket address family, such as IPv4 or IPv6.', 'Семейство адресов сокета, например IPv4 либо IPv6.'),
    'type': ('Socket communication type, such as a stream socket.', 'Тип обмена сокета, например потоковый сокет.'),
    'protocol': ('Transport protocol number for the new socket.', 'Номер транспортного протокола нового сокета.'),
})
rule(C, 'mongoc_socket_poll', 'sds', 'Array of sockets with requested readiness events and returned event bits.', 'Массив сокетов с запрошенными событиями готовности и возвращаемыми битами событий.')
rule(C, 'mongoc_socket_poll', 'timeout', 'Maximum poll wait in milliseconds.', 'Предельное ожидание poll в миллисекундах.')
rule(C, 'mongoc_socket_recv', 'buf', 'Destination for received socket bytes.', 'Место записи принятых байтов сокета.')
rule(C, 'mongoc_socket_recv', 'flags', 'Native receive flags controlling this socket read.', 'Нативные флаги приёма, управляющие данным чтением сокета.')
rule(C, 'mongoc_socket_send', 'buf', 'Source bytes to transmit through the socket.', 'Исходные байты для передачи через сокет.')
rule(C, 'mongoc_socket_sendv', 'iov', 'Vector of source buffers to transmit through the socket.', 'Вектор исходных буферов для передачи через сокет.')
rule(C, 'mongoc_socket_sendv', 'iovcnt', 'Number of source buffers in the socket send vector.', 'Число исходных буферов в векторе отправки сокета.')
mapping(C, r'mongoc_(?:socket|stream)_setsockopt', {
    'level': ('Protocol layer to which the socket option belongs.', 'Уровень протокола, которому принадлежит настройка сокета.'),
    'optname': ('Identifier of the socket option to set.', 'Идентификатор настройки сокета для установки.'),
    'optval': ('Input value of the selected socket option.', 'Входное значение выбранной настройки сокета.'),
    'optlen': ('Size of the socket-option value in bytes.', 'Размер значения настройки сокета в байтах.'),
})
rule(C, 'mongoc_stream_buffered_new', 'buffer_size', 'Size in bytes of the buffering layer around the underlying stream.', 'Размер в байтах слоя буферизации нижележащего потока.')
rule(C, 'mongoc_stream_file_get_fd', 'stream', 'File-backed MongoDB stream whose native file descriptor is requested.', 'Файловый поток MongoDB, нативный файловый дескриптор которого запрашивается.')
rule(C, 'mongoc_stream_file_new', 'fd', 'Native file descriptor to wrap as a MongoDB stream.', 'Нативный файловый дескриптор для оборачивания потоком MongoDB.')
rule(C, 'mongoc_stream_file_new_for_path', 'flags', 'Native file-open flags selecting access and creation behaviour.', 'Нативные флаги открытия файла, выбирающие доступ и поведение создания.')
rule(C, 'mongoc_stream_socket_get_socket', 'stream', 'Socket-backed MongoDB stream whose underlying socket is requested.', 'Сокетный поток MongoDB, нижележащий сокет которого запрашивается.')
rule(C, 'mongoc_stream_tls_handshake', 'events', 'Receives the socket readiness events needed to continue the TLS handshake.', 'Принимает события готовности сокета для продолжения согласования TLS.')
rule(C, r'mongoc_stream_tls_.*new', 'client', 'Whether the TLS stream acts as a client rather than a server.', 'Признак работы потока TLS в роли клиента, а не сервера.')
rule(C, r'mongoc_structured_log_.*', 'component', 'Structured-log component/category whose name or verbosity is selected.', 'Компонент или категория структурированного журнала, имя либо подробность которой выбирается.')
rule(C, r'mongoc_structured_log_.*', 'level', 'Structured-log severity/verbosity level to select or format.', 'Уровень важности либо подробности структурированного журнала для выбора или форматирования.')
rule(C, 'mongoc_structured_log_get_named_component', 'name', 'Text name of the structured-log component to parse.', 'Текстовое имя компонента структурированного журнала для разбора.')
rule(C, 'mongoc_structured_log_get_named_component', 'out', 'Receives the parsed structured-log component identifier.', 'Принимает разобранный идентификатор компонента структурированного журнала.')
rule(C, 'mongoc_structured_log_get_named_level', 'name', 'Text name of the structured-log severity level to parse.', 'Текстовое имя уровня важности структурированного журнала для разбора.')
rule(C, 'mongoc_structured_log_get_named_level', 'out', 'Receives the parsed structured-log severity level.', 'Принимает разобранный уровень важности структурированного журнала.')
rule(C, 'mongoc_structured_log_opts_set_max_document_length', 'max_document_length', 'Maximum serialized document length allowed in structured log records.', 'Предельная длина сериализованного документа в записях структурированного журнала.')
rule(C, r'mongoc_uri_(?:get_option_as_.*|set_option_as_.*)', 'option', 'MongoDB connection-string option name to retrieve or change.', 'Имя настройки строки подключения MongoDB для получения либо изменения.')
rule(C, r'mongoc_uri_(?:has_option|option_is_.*)', 'key', 'MongoDB connection-string option name whose presence or value type is tested.', 'Имя настройки строки подключения MongoDB, наличие либо тип значения которой проверяется.')
rule(C, r'mongoc_uri_get_option_as_.*', 'fallback', 'Default value returned when the connection-string option is absent.', 'Стандартное значение, возвращаемое при отсутствии настройки строки подключения.')
rule(C, r'mongoc_uri_set_option_as_.*', 'value', 'New typed value of the named connection-string option.', 'Новое типизированное значение именованной настройки строки подключения.')
for suffix, en, ru in [
    ('appname', 'Application name reported to the MongoDB server.', 'Имя приложения, сообщаемое серверу MongoDB.'),
    ('auth_mechanism', 'Authentication mechanism name to select for this connection URI.', 'Имя механизма аутентификации для данного URI подключения.'),
    ('auth_source', 'Authentication database name used to verify the credentials.', 'Имя базы аутентификации для проверки учётных данных.'),
    ('compressors', 'Comma-separated compression algorithms offered for the MongoDB wire protocol.', 'Разделённые запятыми алгоритмы сжатия, предлагаемые протоколу обмена MongoDB.'),
    ('server_monitoring_mode', 'Server-monitoring mode name configured in the connection URI.', 'Имя режима наблюдения за сервером, настроенного в URI подключения.'),
]:
    rule(C, 'mongoc_uri_set_' + suffix, 'value', en, ru)
rule(C, 'mongoc_uri_unescape', 'escaped_string', 'URI component text whose percent escapes are decoded.', 'Текст компонента URI для декодирования процентных escape-последовательностей.')
rule(C, 'mongoc_usleep_default_impl', 'usec', 'Requested sleep interval in microseconds.', 'Запрошенный интервал ожидания в микросекундах.')

C = 'postgresql:postgresql-libpq'
rule(C, 'PQdefaultSSLKeyPassHook_OpenSSL', 'buf', 'Destination for the passphrase used to decrypt the TLS client private key.', 'Место записи пароля расшифрования закрытого ключа клиента TLS.')
rule(C, 'PQdefaultSSLKeyPassHook_OpenSSL', 'size', 'Capacity of the passphrase output buffer in bytes.', 'Вместимость выходного буфера пароля в байтах.')
rule(C, 'PQprint', 'po', 'Formatting options for the query-result table, including headers, field separators, alignment and output style.', 'Настройки оформления таблицы результата запроса, включая заголовки, разделители полей, выравнивание и вид вывода.')
rule(C, 'PQconninfoParse', 'errmsg', 'Receives an allocated diagnostic when parsing the connection string fails.', 'Принимает выделенный диагностический текст при ошибке разбора строки подключения.')
rule(C, 'PQsetAuthDataHook', 'hook', 'Application hook supplying additional authentication data, such as OAuth credentials.', 'Прикладной обработчик предоставления дополнительных данных аутентификации, например учётных данных OAuth.')
rule(C, 'PQsetSSLKeyPassHook_OpenSSL', 'hook', 'Application hook providing the passphrase for an encrypted TLS private key.', 'Прикладной обработчик предоставления пароля зашифрованного закрытого ключа TLS.')
rule(C, 'PQinitSSL', 'do_init', 'Whether libpq initializes the SSL library on behalf of the application.', 'Признак выполнения libpq инициализации библиотеки SSL от имени приложения.')
rule(C, 'PQinitOpenSSL', 'do_ssl', 'Whether libpq initializes the OpenSSL SSL subsystem.', 'Признак инициализации подсистемы SSL OpenSSL библиотекой libpq.')
rule(C, 'PQinitOpenSSL', 'do_crypto', 'Whether libpq initializes the OpenSSL cryptography subsystem.', 'Признак инициализации криптографической подсистемы OpenSSL библиотекой libpq.')
rule(C, 'PQregisterThreadLock', 'newhandler', 'Application lock/unlock callback used by libpq for shared thread-sensitive facilities.', 'Прикладной обработчик блокировки и разблокировки для общих средств libpq, чувствительных к многопоточности.')
rule(C, 'PQsslAttribute', 'attribute_name', 'Name of the TLS connection attribute to retrieve.', 'Имя атрибута соединения TLS для получения.')
rule(C, 'PQsslStruct', 'struct_name', 'TLS implementation name selecting the backend-specific connection structure.', 'Имя реализации TLS для выбора структуры соединения конкретной реализации.')
rule(C, 'PQdisplayTuples', 'quiet', 'Whether the legacy table printer suppresses the final query row-count message.', 'Признак подавления заключительного сообщения о числе строк запроса старым средством печати таблиц.')
rule(C, 'PQdefaultAuthDataHook', 'type', 'Authentication-data request kind selecting the interpretation of data.', 'Вид запроса данных аутентификации, определяющий интерпретацию data.')
rule(C, 'PQdefaultAuthDataHook', 'data', 'Request-specific authentication data structure, interpreted according to type.', 'Структура данных конкретного запроса аутентификации, интерпретируемая согласно type.')
rule(C, 'PQcancel', 'errbuf', 'Destination for the error message if sending the query cancellation fails.', 'Место записи сообщения об ошибке при неудачной отправке отмены запроса.')
C = 'databases:hiredis'
rule(C, 'on_handle_close|on_timer_close', 'handle', 'libuv handle whose close callback releases the associated Redis event-adapter state.', 'Дескриптор libuv, обработчик закрытия которого освобождает связанное состояние событийного адаптера Redis.')
rule(C, 'redisLibuvPoll', 'status', 'libuv poll completion status; a negative value reports an event-loop error.', 'Состояние завершения poll libuv; отрицательное значение сообщает ошибку цикла событий.')
rule(C, 'redisLibuvTimeout', 'status', 'Legacy libuv timer callback status slot, ignored by this timeout handler.', 'Поле состояния старого обработчика таймера libuv, игнорируемое данным обработчиком тайм-аута.')
rule(C, 'redisMacOSAsyncCallback', 's', 'Core Foundation socket callback slot, unused by this Redis adapter.', 'Поле сокета обработчика Core Foundation, не используемое данным адаптером Redis.')
rule(C, 'redisMacOSAsyncCallback', 'address', 'Core Foundation peer-address callback slot, unused by this Redis adapter.', 'Поле адреса собеседника обработчика Core Foundation, не используемое данным адаптером Redis.')
rule(C, 'redisMacOSAsyncCallback', 'data', 'Core Foundation callback data slot, unused by this Redis adapter.', 'Поле данных обработчика Core Foundation, не используемое данным адаптером Redis.')
rule(C, 'redisMacOSAsyncCallback', 'callbackType', 'Read-ready or write-ready callback kind selecting Redis event processing.', 'Вид обработчика готовности чтения либо записи для выбора обработки событий Redis.')
rule(C, 'redisMacOSAsyncCallback', 'info', 'Redis asynchronous context attached to the Core Foundation socket callback.', 'Асинхронный контекст Redis, связанный с обработчиком сокета Core Foundation.')
rule(C, 'win32_gai_strerror', 'errcode', 'Address-resolution error code whose message is requested.', 'Код ошибки разрешения адреса, сообщение которой запрашивается.')
rule(C, 'win32_ioctl', 'request', 'Winsock I/O-control request selecting the socket setting.', 'Запрос управления вводом-выводом Winsock, выбирающий настройку сокета.')
rule(C, 'win32_ioctl', 'argp', 'Command-specific socket-control value read or written according to request.', 'Значение управления сокетом, читаемое либо записываемое согласно request.')
rule(C, 'win32_redisKeepAlive', 'sockfd', 'Winsock socket on which TCP keepalive is configured.', 'Сокет Winsock для настройки проверки активности TCP.')
rule(C, 'win32_redisKeepAlive', 'interval_ms', 'TCP keepalive idle time and subsequent probe interval, both set to this number of milliseconds.', 'Время простоя и последующий интервал проверок активности TCP; оба задаются этим числом миллисекунд.')
C = 'storage_extra:tinycbor'
rule(C, 'cbor_encoder_init', 'flags', 'Reserved encoder-initialization flags; the documented value is zero.', 'Зарезервированные флаги инициализации кодировщика; документированное значение — ноль.')
rule(C, 'cbor_parser_init', 'flags', 'CBOR parser global flags controlling decoding.', 'Глобальные флаги анализатора CBOR, управляющие декодированием.')
rule(C, 'cbor_error_string', 'error', 'CBOR error code whose explanatory text is requested.', 'Код ошибки CBOR, поясняющий текст которого запрашивается.')
C = 'http_parser:llhttp'
rule(C, 'llhttp__internal_execute', 'p', 'Beginning/current position of the input byte span consumed by the generated HTTP parser.', 'Начало или текущая позиция входного диапазона байтов, обрабатываемого сгенерированным анализатором HTTP.')
rule(C, 'llhttp__internal_execute', 'endp', 'One-past-the-end pointer delimiting the available HTTP input span.', 'Указатель сразу после конца доступного входного диапазона HTTP.')
C = 'systems:enet'
mapping(C, 'enet_range_coder_compress', {
    'arg1|context': ('Range-coder state holding adaptive probability models and symbols.', 'Состояние диапазонного кодировщика с адаптивными вероятностными моделями и символами.'),
    'arg2|inBuffers': ('Array of source byte spans containing the packet data to compress.', 'Массив исходных диапазонов байтов с данными пакета для сжатия.'),
    'arg3|inBufferCount': ('Number of source buffer spans in the packet.', 'Число исходных диапазонов буферов пакета.'),
    'arg4|inLimit': ('Declared input byte count; this implementation tests it for nonzero and then follows the individual buffer lengths.', 'Объявленное число входных байтов; данная реализация проверяет его на ненулевое значение, затем использует длины отдельных буферов.'),
    'arg5|outData': ('Destination byte buffer for the range-coded packet.', 'Целевой байтовый буфер пакета после диапазонного кодирования.'),
    'arg6|outLimit': ('Maximum number of compressed bytes that fit in the output buffer.', 'Максимальное число сжатых байтов, помещающихся в выходном буфере.'),
})
C = 'scientific_formats:netcdf'
rule(C, 'nc_filter_path_query', 'id', 'Filter identifier whose plugin search-path availability is queried by this declared API.', 'Идентификатор фильтра, доступность пути поиска плагина которого запрашивается данным объявленным API.')
C = 'scientific_formats:libxml2'
rule(C, 'xmlDllMain', 'hinstDLL', 'Windows DLL module-instance callback parameter; this entry point does not use it.', 'Параметр экземпляра модуля обработчика DLL Windows; эта точка входа его не использует.')
rule(C, 'xmlDllMain', 'fdwReason', 'Windows DLL notification reason, such as process or thread attachment/detachment.', 'Причина уведомления DLL Windows, например присоединение или отсоединение процесса либо потока.')
rule(C, 'xmlDllMain', 'lpvReserved', 'Reserved Windows DLL callback parameter; unused by this entry point.', 'Зарезервированный параметр обработчика DLL Windows; не используется этой точкой входа.')

def infer_role(record, argument, name):
    contextual = dynamic_role(record, argument, name)
    if contextual:
        return contextual
    values = {'component': record['component'], 'symbol': record['symbol'], 'name': name,
              'c_type': argument['c_type'], 'base_type': type_base(argument['c_type']) or ''}
    # An explicitly reviewed single operation takes precedence over its family
    # rule (for example, file-config vs filesystem-config or a query out-slot).
    if record['component'] not in RULE_CACHE:
        local = [(i, item) for i, item in enumerate(RULES) if item['_rx']['component'].fullmatch(record['component'])]
        RULE_CACHE[record['component']] = sorted(local, key=lambda pair:
            (not bool(re.fullmatch(r'[A-Za-z_]\w*', pair[1]['symbol'])), pair[0]))
    for _, item in RULE_CACHE[record['component']]:
        if all(item['_rx'][key].fullmatch(value) for key, value in values.items() if key in item):
            return {'description': item['en'], 'description_ru': item['ru'],
                    'meaning_kind': 'inferred_data_network_role',
                    'inference_rule': item['id'], **({'hints': item['evidence']} if item.get('evidence') else {})}
    return None


def meaning(en, ru, key):
    return {'description': en, 'description_ru': ru,
            'meaning_kind': 'inferred_data_network_role', 'inference_rule': key}


def dynamic_role(record, argument, name):
    component, symbol, ctype = record['component'], record['symbol'], argument['c_type']
    if component == 'scientific_formats:netcdf':
        # These dispatch hooks explicitly reject the operation. Their fields
        # retain the public operation contract, but no output is written.
        roles = {
            'NC_NOTNC4_insert_array_compound': {
                'arg1': ('file/group identifier', 'идентификатор файла или группы'),
                'arg2': ('compound type identifier', 'идентификатор составного типа'),
                'arg3': ('new member name', 'имя нового поля'),
                'arg4': ('member byte offset', 'байтовое смещение поля'),
                'arg5': ('member value type identifier', 'идентификатор типа значений поля'),
                'arg6': ('member array dimension count', 'число измерений массива поля'),
                'arg7': ('member array dimension extents', 'размеры измерений массива поля'),
            },
            'NC_NOTNC4_insert_compound': {'field_typeid': ('member value type identifier', 'идентификатор типа значений поля')},
            'NC_NOTNC4_inq_compound_field': {
                'field_typeidp': ('member type result slot', 'место результата типа поля'),
                'dim_sizesp': ('member dimension-size result array', 'массив результата размеров поля'),
            },
            'NC_NOTNC4_def_opaque': {'datum_size': ('opaque value size in bytes', 'размер непрозрачного значения в байтах')},
            'NC_RO_put_att': {'mem_type': ('attribute input memory type', 'тип входных данных атрибута в памяти')},
            'NC_RO_put_vara': {
                'ncid': ('file/group identifier', 'идентификатор файла или группы'),
                'varid': ('variable identifier', 'идентификатор переменной'),
                'start': ('starting index vector', 'вектор начальных индексов'),
                'count': ('element-count vector', 'вектор числа элементов'),
                'value': ('source value memory', 'исходная память значений'),
                'arg6': ('source memory type', 'тип исходной памяти'),
            },
        }
        if symbol in roles and name in roles[symbol]:
            en, ru = roles[symbol][name]
            readonly = symbol.startswith('NC_RO_')
            code = 'NC_EPERM' if readonly else 'NC_ENOTNC4'
            out = meaning(f'Operation slot for the {en}; this dispatch stub ignores it and returns {code}.',
                          f'Поле операции «{ru}»; данная заглушка диспетчеризации игнорирует его и возвращает {code}.',
                          'netcdf-rejecting-dispatch-slot')
            out['meaning_kind'] = 'inferred_reviewed_operation_role'
            path = 'third_party/lmx_c99_compact/vendor/netcdf/libdispatch/' + ('dreadonly.c' if readonly else 'dnotnc4.c')
            out['hints'] = [{'path': path, 'marker': symbol + '(int ncid'}]
            return out
    if component == 'scientific_formats:libxml2':
        roles = {
            'htmlElementAllowedHere': {'arg1': ('parent-element description', 'описание родительского элемента'), 'arg2': ('child element name', 'имя дочернего элемента')},
            'htmlElementStatusHere': {'arg1': ('parent-element description', 'описание родительского элемента'), 'arg2': ('child-element description', 'описание дочернего элемента')},
            'htmlAttrAllowed': {'arg1': ('element description', 'описание элемента'), 'arg2': ('attribute name', 'имя атрибута'), 'arg3': ('legacy-attribute allowance flag', 'флаг разрешения устаревших атрибутов')},
            'htmlNodeStatus': {'arg2': ('legacy-element allowance flag', 'флаг разрешения устаревших элементов')},
        }
        if symbol in roles and name in roles[symbol]:
            en, ru = roles[symbol][name]
            result = '1' if symbol == 'htmlElementAllowedHere' else 'HTML_VALID'
            out = meaning(f'Former {en} slot; this deprecated compatibility stub ignores it and always returns {result}.',
                          f'Прежнее поле «{ru}»; данная устаревшая заглушка совместимости игнорирует его и всегда возвращает {result}.',
                          'libxml-obsolete-html-validation')
            out['meaning_kind'] = 'inferred_reviewed_operation_role'
            out['hints'] = [{'path': 'third_party/lmx_c99_compact/vendor/libxml2/HTMLparser.c', 'marker': symbol + '('}]
            return out
    if component == 'scientific_formats:libxml2' and (symbol.startswith('xmlNanoHTTP') or symbol in ('xmlIOHTTPOpenW', 'xmlIOHTTPRead', 'xmlIOHTTPClose')):
        historical = {
            'ctx': ('HTTP client context', 'контекст HTTP-клиента'),
            'ctxt': ('HTTP client context', 'контекст HTTP-клиента'),
            'context': ('HTTP client context', 'контекст HTTP-клиента'),
            'URL': ('request/proxy URL', 'URL запроса или прокси'),
            'post_uri': ('destination URI for the HTTP upload', 'URI назначения отправки HTTP'),
            'method': ('HTTP request method', 'метод HTTP-запроса'),
            'input': ('HTTP request-body text', 'текст тела HTTP-запроса'),
            'headers': ('additional HTTP request headers', 'дополнительные заголовки HTTP-запроса'),
            'ilen': ('request-body length in bytes', 'длина тела запроса в байтах'),
            'buffer': ('HTTP receive destination', 'буфер приёма HTTP'),
            'len': ('receive-buffer capacity in bytes', 'вместимость буфера приёма в байтах'),
            'compression': ('HTTP upload compression setting', 'настройка сжатия отправки HTTP'),
        }
        if name in ('contentType', 'redir'):
            en_item, ru_item = ('Content-Type', 'Content-Type') if name == 'contentType' else ('redirect URL', 'URL перенаправления')
            out = meaning(f'Compatibility output for the {en_item}; this vendored HTTP stub clears a supplied output slot to NULL.',
                          f'Выход совместимости для {ru_item}; данная сохранённая заглушка HTTP очищает переданное место результата до NULL.', 'libxml-removed-http-output')
        elif name in historical:
            en_item, ru_item = historical[name]
            out = meaning(f'Former {en_item} slot; this vendored compatibility implementation ignores it because the HTTP client was removed.',
                          f'Прежнее поле «{ru_item}»; сохранённая реализация совместимости игнорирует его, поскольку HTTP-клиент удалён.', 'libxml-removed-http-unused')
        else:
            return None
        out['meaning_kind'] = 'inferred_reviewed_operation_role'
        out['hints'] = [{'path': 'third_party/lmx_c99_compact/vendor/libxml2/nanohttp.c',
                         'marker': 'nanohttp.c: ABI compatibility stubs for removed HTTP client'}]
        return out
    if component == 'netsurf_extra:libcss' and symbol.startswith('css_computed_'):
        prop = symbol[len('css_computed_'):].replace('_', '-')
        # The computed.h accessors return a status/type byte and store the
        # numeric value plus its unit separately; length is not a byte count.
        if name in ('length', 'hlength', 'vlength') and ctype == 'css_fixed *':
            axis_en, axis_ru = {'hlength': ('horizontal ', 'горизонтальной '),
                                'vlength': ('vertical ', 'вертикальной ')}.get(name, ('', ''))
            return meaning(f'Receives the {axis_en}numeric component of computed CSS {prop}; its unit is returned separately.',
                           f'Принимает числовую величину {axis_ru}составляющей вычисленного CSS-свойства «{prop}»; единица измерения выдаётся отдельно.',
                           'css-computed-dimension')
        if name in ('unit', 'hunit', 'vunit') and ctype == 'css_unit *':
            return meaning(f'Receives the CSS unit associated with the returned {prop} dimension.',
                           f'Принимает единицу CSS для возвращаемого размера свойства «{prop}».', 'css-computed-unit')
        if name == 'color' and ctype == 'css_color *':
            return meaning(f'Receives the computed CSS {prop} colour value.',
                           f'Принимает вычисленное значение цвета CSS-свойства «{prop}».', 'css-computed-colour')
        scalar = {'opacity', 'fill_opacity', 'stroke_opacity', 'column_count', 'z_index', 'order', 'orphans', 'widows', 'number'}
        if name in scalar and ctype in ('css_fixed *', 'int32_t *'):
            return meaning(f'Receives the numeric value of the computed CSS {prop} property.',
                           f'Принимает числовое значение вычисленного CSS-свойства «{prop}».', 'css-computed-number')
    if component == 'http_parser:llhttp' and symbol.startswith('llhttp_set_lenient_') and name == 'enabled' and ctype == 'int':
        policy = symbol[len('llhttp_set_lenient_'):].replace('_', ' ')
        return meaning(f'Enables the parser leniency option for {policy}; zero keeps that strict parsing check.',
                       f'Включает послабление проверки HTTP «{policy}»; ноль сохраняет строгую проверку.', 'llhttp-leniency-switch')
    return None


def declaration_source(raw):
    """Keep only real C identifiers after phase-2 and directive masking.

    The documentation lexer also sees macro bodies so it can recover prose.
    A macro-body prototype must not count as an independent C declaration.
    Physical offsets let us retain the original evidence line numbers.
    """
    data = _source_data(raw)
    spliced, offsets = splice_source(data[1])
    clean = clean_comments(spliced)
    parts, previous = [], 0
    for begin, end, directive in logical_preprocessor(clean):
        parts.extend([clean[previous:begin], ''.join('\n' if c == '\n' else ' ' for c in directive)])
        previous = end
    parts.append(clean[previous:])
    live = {offsets[match.start()] for match in re.finditer(r'\b[A-Za-z_]\w*\s*\(', ''.join(parts))}
    return data, live


def checked_declarations(records, evidence):
    """Verify entire parameter vectors, not a positional/name-only guess."""
    by_file, result = defaultdict(list), {}
    for row in records.values():
        source = next((s for s in row.get('sources', []) if s.get('role') == 'native_declaration'), None)
        if source:
            by_file[source['path']].append(row)
    for relative, local in sorted(by_file.items()):
        evidence.verify(relative)
        parsed = defaultdict(list)
        data, live = declaration_source((evidence.project / relative).read_bytes())
        for decl in _declarations(data, {row['symbol'] for row in local}):
            if decl['position'] in live:
                parsed[decl['symbol']].append(decl)
        for row in local:
            matches = [decl for decl in parsed[row['symbol']]
                       if _same_signature(decl['parts'], row['arguments']) is not None]
            if matches:
                result[row['id']] = matches[0]
        # Inline DOM wrappers follow continued #define aliases. The canonical
        # source scanner applies C phase-2 and masks the complete directive;
        # its exact signature is a second, independent full-vector proof.
        unmatched = {row['symbol']: row for row in local if row['id'] not in result}
        if unmatched:
            for decl in inventory_declarations(data[1]):
                row = unmatched.get(decl['name'])
                if row is None or decl['kind'] == 'callback':
                    continue
                if (decl['signature'] == row['signature'] and
                    [(a['name'], a['c_type']) for a in decl['parameters']] ==
                    [(a['c_name'], a['c_type']) for a in row['arguments']]):
                    result[row['id']] = {'line': data[1].count('\n', 0, decl['offset']) + 1}
        if relative.endswith('/bson/bson-bcon.h'):
            # The public BCON_ENSURE_DECLARE macro expands to an identity
            # function. Verify its complete body and each invocation, then
            # compare the expanded signature and its sole native formal.
            spliced, _ = splice_source(data[1])
            clean = clean_comments(spliced)
            expected = '# define BCON_ENSURE_DECLARE ( fun , type ) static BSON_INLINE type bcon_ensure_ ## fun ( type _t ) { return _t ; }'
            definitions = [' '.join(m[0] for m in TOKEN.finditer(part))
                           for _, _, part in logical_preprocessor(clean)
                           if re.match(r'\s*#\s*define\s+BCON_ENSURE_DECLARE\b', part)]
            if definitions == [expected]:
                for match in re.finditer(r'(?m)^\s*BCON_ENSURE_DECLARE\(\s*(\w+)\s*,\s*([^\n)]+)\)', clean):
                    typ = ' '.join(m[0] for m in TOKEN.finditer(match[2]))
                    symbol = 'bcon_ensure_' + match[1]
                    row = unmatched.get(symbol)
                    signature = f'static BSON_INLINE {typ} {symbol} ( {typ} _t )'
                    # The first invocation retains the preceding C/C++ linkage
                    # marker in this census. It does not alter the type vector.
                    if (row and row['signature'] in (signature, 'BSON_BEGIN_DECLS ' + signature) and
                        [(a['c_name'], a['c_type']) for a in row['arguments']] == [('_t', typ)]):
                        result[row['id']] = {'line': next(s['line'] for s in row['sources'] if s['role'] == 'native_declaration')}
    return result


def collect(project, records, revision, *, definition_names=None):
    selected = {k: v for k, v in records.items() if v['component'] in COMPONENTS
                and any(not a.get('description') for a in v.get('arguments', []))}
    evidence = Evidence(project, revision)
    declarations = checked_declarations(selected, evidence)
    if definition_names is None:
        candidates, recovery_report = recover_definition_names(selected, evidence)
    else:
        candidates, recovery_report = definition_names, {'input_cache': True}
    # A saved recovery is only an acceleration hint. Re-read its source and
    # compare the entire vector. Also reject declarations inside macro bodies
    # or continued comments, for fresh and cached definition-name recoveries.
    recovered, by_source = {}, defaultdict(list)
    for key, value in candidates.items():
        if key in selected:
            by_source[value['source']['path']].append((key, value))
    for relative, group in by_source.items():
        data, live = declaration_source((evidence.project / relative).read_bytes())
        definitions = defaultdict(list)
        targets = {selected[key]['symbol'] for key, _ in group}
        for declaration in _declarations(data, targets):
            if declaration['body'] is not None and declaration['position'] in live:
                definitions[declaration['symbol']].append(declaration)
        for key, value in group:
            row = selected[key]
            source = value['source']
            evidence.source(source['path'], source['line'], source['role'], source.get('sha256'))
            shapes = [_same_signature(d['parts'], row['arguments']) for d in definitions[row['symbol']]]
            names = {tuple(n for n, t in shape) for shape in shapes if shape is not None and all(n for n, t in shape)}
            if names == {tuple(value['names'])}:
                recovered[key] = value
    output, remaining, rejected, counts, used_rules = {}, [], [], Counter(), Counter()
    for key, row in sorted(selected.items()):
        source = evidence.declaration(row)
        named = recovered.get(key)
        for index, arg in enumerate(row['arguments']):
            if arg.get('description'):
                continue
            name = named['names'][index] if named and ANONYMOUS.fullmatch(arg['c_name']) else arg['c_name']
            info = {'id': key, 'component': row['component'], 'symbol': row['symbol'],
                    'c_name': arg['c_name'], 'c_type': arg['c_type'], 'resolved_name': name}
            found = infer_role(row, arg, name)
            if not found:
                remaining.append(info)
                continue
            if source is None or key not in declarations:
                rejected.append({**info, 'reason': 'complete source declaration did not match'})
                remaining.append(info)
                continue
            related = []
            for s in row.get('sources', []):
                if s.get('role') in ('declaration_documentation', 'implementation_documentation'):
                    related.append(evidence.source(s['path'], s['line'],
                                                   'native_contract_support_for_inference', s.get('sha256')))
            if named and ANONYMOUS.fullmatch(arg['c_name']):
                related.extend([named['source'], *named.get('related_sources', [])])
                found['meaning_kind'] = 'inferred_definition_role'
            for hint in found.pop('hints', []):
                text = (evidence.project / hint['path']).read_text(errors='replace')
                if text.count(hint['marker']) != 1:
                    raise ValueError('Missing/ambiguous role evidence: ' + hint['marker'])
                line = 1 + text.count('\n', 0, text.index(hint['marker']))
                related.append(evidence.source(hint['path'], line, 'reviewed_contract_support_for_inference'))
            found['source'] = {**source, 'inference_rule': found['inference_rule'],
                               'inference_name': name,
                               'native_signature_sha256': hashlib.sha256(row['signature'].encode()).hexdigest(),
                               'ordered_c_parameter_types': [a['c_type'] for a in row['arguments']]}
            found['related_sources'] = related
            found['c_type'] = arg['c_type']
            output.setdefault(key, {})[arg['c_name']] = found
            counts[row['component']] += 1
            used_rules[found['inference_rule']] += 1
    before = sum(not a.get('description') for r in selected.values() for a in r['arguments'])
    report = {'format': 'lmx.argument-round2-data-network.v1', 'source_revision': revision,
              'gaps_before': before, 'proposed': sum(counts.values()), 'gaps_after': len(remaining),
              'methods': len(output), 'by_component': dict(sorted(counts.items())),
              'by_rule': dict(sorted(used_rules.items())), 'rules': len(RULES),
              'definition_recovery': recovery_report, 'verified_source_files': len(evidence.cache),
              'rejected_contracts': rejected,
              'scope': 'Bilingual source-backed interpretations; no upstream quotation or runtime claim.'}
    return output, report, remaining, recovered


def catalog_artifact_diagnostics(project, records, revision):
    """Keep the one malformed native record separate from real argument roles.

    This is an explicit retained-census diagnosis. It does not rename a native
    entry, pretend the erroneous C type exists, or alter its calling contract.
    """
    key = 'capi_128612db227d4819'
    row = records.get(key)
    signature = 'static inline void ( bson_error_reset ) ( bson_error_t * * error , bson_error_t * localptr )'
    if not row or row['symbol'] != 'void' or row['signature'] != signature:
        return {}, {'artifact_count': 0, 'reason': 'Known malformed record is absent or changed.'}
    if [(a['c_name'], a['c_type']) for a in row['arguments']] != [('arg1', 'bson_error_reset')]:
        return {}, {'artifact_count': 0, 'reason': 'Known malformed parameter vector changed.'}
    if row['arguments'][0].get('description'):
        return {}, {'artifact_count': 0, 'reason': 'Existing meaning is preserved.'}
    evidence = Evidence(project, revision)
    source = evidence.declaration(row)
    path = 'third_party/lmx_c99_compact/vendor/mongo_c_driver/src/libbson/src/bson/error.h'
    if not source or source['path'] != path:
        return {}, {'artifact_count': 0, 'reason': 'Unexpected declaration source.'}
    text = (Path(project) / path).read_text()
    real_decl = 'static inline void(bson_error_reset)(bson_error_t **error, bson_error_t *localptr)'
    if text.count(real_decl) != 1:
        raise ValueError('The bson_error_reset artifact diagnosis no longer matches its source')
    en = ('The token bson_error_reset is the function name in void (bson_error_reset)'
          '(bson_error_t **error, bson_error_t *localptr). It was misparsed as this slot; '
          'it is not a real argument. The real function clears an error object, using localptr when *error is NULL.')
    ru = ('Токен bson_error_reset является именем функции в void (bson_error_reset)'
          '(bson_error_t **error, bson_error_t *localptr). Он ошибочно разобран как это поле; '
          'реальным аргументом не является. Настоящая функция очищает объект ошибки, используя localptr при *error == NULL.')
    item = {'description': en, 'description_ru': ru, 'meaning_kind': 'inferred_catalog_artifact',
            'c_type': 'bson_error_reset', 'source': {**source, 'role': 'retained_catalog_artifact_diagnosis',
            'native_signature_sha256': hashlib.sha256(signature.encode()).hexdigest(),
            'ordered_c_parameter_types': ['bson_error_reset'],
            'actual_symbol': 'bson_error_reset', 'actual_parameter_types': ['bson_error_t **', 'bson_error_t *']}}
    return {key: {'arg1': item}}, {'artifact_count': 1, 'id': key, 'retained_symbol': 'void',
        'actual_symbol': 'bson_error_reset', 'native_contract_changed': False,
        'separate_review_required': True, 'source': source}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, default=Path(__file__).resolve().parents[3])
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--definition-names', type=Path)
    args = parser.parse_args()
    project = args.project_root.resolve()
    root = project / 'docs/core_catalog/bindings'
    records = enrich_argument_meanings(read_json(root / 'help/index.json.gz')['entries'],
                                       read_json(root / 'argument_help_sources.json.gz'))
    revision = read_json(root / 'method_help_sources.json')['source_revision']
    proposal, report, remaining, recovered = collect(project, records, revision,
        definition_names=read_json(args.definition_names) if args.definition_names else None)
    artifacts, artifact_report = catalog_artifact_diagnostics(project, records, revision)
    report['input_sha256'] = {str(p.relative_to(project)): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in (root / 'help/index.json.gz', root / 'argument_help_sources.json.gz',
                  root / 'method_help_sources.json', Path(__file__))}
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, payload in (('proposal.json', proposal), ('report.json', report),
                              ('remaining.json', remaining), ('definition-names.json', recovered),
                              ('catalog-artifacts-proposal.json', artifacts),
                              ('catalog-artifacts-report.json', artifact_report)):
        (args.output_dir / filename).write_text(json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2) + '\n')
    print(json.dumps({k: report[k] for k in ('gaps_before', 'proposed', 'gaps_after', 'methods')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
