# libdom — dom/core/attr.h … libdom/bindings/xml/xmlparser.h

[Все группы операторов](../operators.ru.md) · [DOM](document-dom.ru.md)

Группа: `document\dom`.

<a id="library-netsurf-extra-libdom"></a>
## libdom

Построение и просмотр DOM-объектов со счётчиками ссылок строк и узлов.

[Справка библиотеки](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/netsurf_extra_libdom.lm3) · [Каталог операций](../../docs/core_catalog/catalog/netsurf_extra_libdom.lmx)

### Пример

Строка DOM с ASCII-текстом LMX имеет длину 3 байта.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_netsurf_extra_libdom\capi_faf6f2a2f9a6c60e(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `str` | Live dom\_string created successfully from the three bytes L,M,X with an explicit length of 3. |

Условия примера:

- Keep the string reference live and release it with dom\_string\_unref after the call; byte count is distinct from character count.

В проверке примера ожидается: `3`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/netsurf_extra_libdom.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

#### `libdom/bindings/hubbub/parser.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_hubbub_fragment_parser_create`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/hubbub/parser.h#L74) | `dom_hubbub_error dom_hubbub_fragment_parser_create ( dom_hubbub_parser_params * params , dom_document * document , dom_hubbub_parser * * parser , dom_document_fragment * * fragment )` |
| [`document\dom\dom_hubbub_parser_completed`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/hubbub/parser.h#L91) | `dom_hubbub_error dom_hubbub_parser_completed ( dom_hubbub_parser * parser )` |
| [`document\dom\dom_hubbub_parser_create`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/hubbub/parser.h#L69) | `dom_hubbub_error dom_hubbub_parser_create ( dom_hubbub_parser_params * params , dom_hubbub_parser * * parser , dom_document * * document )` |
| [`document\dom\dom_hubbub_parser_destroy`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/hubbub/parser.h#L80) | `void dom_hubbub_parser_destroy ( dom_hubbub_parser * parser )` |
| [`document\dom\dom_hubbub_parser_get_encoding`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/hubbub/parser.h#L94) | `const char * dom_hubbub_parser_get_encoding ( dom_hubbub_parser * parser , dom_hubbub_encoding_source * source )` |
| [`document\dom\dom_hubbub_parser_insert_chunk`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/hubbub/parser.h#L87) | `dom_hubbub_error dom_hubbub_parser_insert_chunk ( dom_hubbub_parser * parser , const uint8_t * data , size_t length )` |
| [`document\dom\dom_hubbub_parser_parse_chunk`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/hubbub/parser.h#L83) | `dom_hubbub_error dom_hubbub_parser_parse_chunk ( dom_hubbub_parser * parser , const uint8_t * data , size_t len )` |
| [`document\dom\dom_hubbub_parser_pause`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/hubbub/parser.h#L105) | Set the Parse pause state. `dom_hubbub_error dom_hubbub_parser_pause ( dom_hubbub_parser * parser , bool pause )` |

#### `libdom/bindings/xml/xmlparser.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_xml_parser_completed`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/xml/xmlparser.h#L32) | `dom_xml_error dom_xml_parser_completed ( dom_xml_parser * parser )` |
| [`document\dom\dom_xml_parser_create`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/xml/xmlparser.h#L21) | `dom_xml_parser * dom_xml_parser_create ( const char * enc , const char * int_enc , dom_msg msg , void * mctx , dom_document * * document )` |
| [`document\dom\dom_xml_parser_destroy`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/xml/xmlparser.h#L25) | `void dom_xml_parser_destroy ( dom_xml_parser * parser )` |
| [`document\dom\dom_xml_parser_parse_chunk`](../../third_party/lmx_c99_compact/vendor/libdom/bindings/xml/xmlparser.h#L28) | `dom_xml_error dom_xml_parser_parse_chunk ( dom_xml_parser * parser , uint8_t * data , size_t len )` |

#### `dom/core/attr.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_attr_get_bool`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L142) | `dom_exception dom_attr_get_bool ( dom_attr * a , bool * value )` |
| [`document\dom\dom_attr_get_integer`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L138) | `dom_exception dom_attr_get_integer ( dom_attr * a , uint32_t * value )` |
| [`document\dom\dom_attr_get_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L53) | `static inline dom_exception dom_attr_get_name ( struct dom_attr * attr , dom_string * * result )` |
| [`document\dom\dom_attr_get_owner_element`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L86) | `static inline dom_exception dom_attr_get_owner_element ( struct dom_attr * attr , struct dom_element * * result )` |
| [`document\dom\dom_attr_get_schema_type_info`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L95) | `static inline dom_exception dom_attr_get_schema_type_info ( struct dom_attr * attr , struct dom_type_info * * result )` |
| [`document\dom\dom_attr_get_short`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L140) | `dom_exception dom_attr_get_short ( dom_attr * a , unsigned short * value )` |
| [`document\dom\dom_attr_get_specified`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L61) | `static inline dom_exception dom_attr_get_specified ( struct dom_attr * attr , bool * result )` |
| [`document\dom\dom_attr_get_type`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L137) | Following are our implementation specific APIs. `dom_attr_type dom_attr_get_type ( dom_attr * a )` |
| [`document\dom\dom_attr_get_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L70) | `static inline dom_exception dom_attr_get_value ( struct dom_attr * attr , dom_string * * result )` |
| [`document\dom\dom_attr_is_id`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L104) | `static inline dom_exception dom_attr_is_id ( struct dom_attr * attr , bool * result )` |
| [`document\dom\dom_attr_mark_readonly`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L145) | `void dom_attr_mark_readonly ( dom_attr * a )` |
| [`document\dom\dom_attr_set_bool`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L143) | `dom_exception dom_attr_set_bool ( dom_attr * a , bool value )` |
| [`document\dom\dom_attr_set_integer`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L139) | `dom_exception dom_attr_set_integer ( dom_attr * a , uint32_t value )` |
| [`document\dom\dom_attr_set_short`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L141) | `dom_exception dom_attr_set_short ( dom_attr * a , unsigned short value )` |
| [`document\dom\dom_attr_set_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/attr.h#L78) | `static inline dom_exception dom_attr_set_value ( struct dom_attr * attr , dom_string * value )` |

#### `dom/core/characterdata.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_characterdata_append_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/characterdata.h#L88) | `static inline dom_exception dom_characterdata_append_data ( struct dom_characterdata * cdata , dom_string * data )` |
| [`document\dom\dom_characterdata_delete_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/characterdata.h#L107) | `static inline dom_exception dom_characterdata_delete_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count )` |
| [`document\dom\dom_characterdata_get_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/characterdata.h#L48) | `static inline dom_exception dom_characterdata_get_data ( struct dom_characterdata * cdata , dom_string * * data )` |
| [`document\dom\dom_characterdata_get_length`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/characterdata.h#L66) | `static inline dom_exception dom_characterdata_get_length ( struct dom_characterdata * cdata , dom_ulong * length )` |
| [`document\dom\dom_characterdata_insert_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/characterdata.h#L97) | `static inline dom_exception dom_characterdata_insert_data ( struct dom_characterdata * cdata , uint32_t offset , dom_string * data )` |
| [`document\dom\dom_characterdata_replace_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/characterdata.h#L118) | `static inline dom_exception dom_characterdata_replace_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count , dom_string * data )` |
| [`document\dom\dom_characterdata_set_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/characterdata.h#L57) | `static inline dom_exception dom_characterdata_set_data ( struct dom_characterdata * cdata , dom_string * data )` |
| [`document\dom\dom_characterdata_substring_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/characterdata.h#L75) | `static inline dom_exception dom_characterdata_substring_data ( struct dom_characterdata * cdata , uint32_t offset , uint32_t count , dom_string * * data )` |

#### `dom/core/document.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_document_adopt_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L415) | `static inline dom_exception dom_document_adopt_node ( struct dom_document * doc , struct dom_node * node , struct dom_node * * result )` |
| [`document\dom\dom_document_create_attribute`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L230) | `static inline dom_exception dom_document_create_attribute ( struct dom_document * doc , dom_string * name , struct dom_attr * * result )` |
| [`document\dom\dom_document_create_attribute_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L288) | `static inline dom_exception dom_document_create_attribute_ns ( struct dom_document * doc , dom_string * namespace , dom_string * qname , struct dom_attr * * result )` |
| [`document\dom\dom_document_create_cdata_section`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L205) | `static inline dom_exception dom_document_create_cdata_section ( struct dom_document * doc , dom_string * data , struct dom_cdata_section * * result )` |
| [`document\dom\dom_document_create_comment`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L194) | `static inline dom_exception dom_document_create_comment ( struct dom_document * doc , dom_string * data , struct dom_comment * * result )` |
| [`document\dom\dom_document_create_document_fragment`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L172) | `static inline dom_exception dom_document_create_document_fragment ( struct dom_document * doc , struct dom_document_fragment * * result )` |
| [`document\dom\dom_document_create_element`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L161) | `static inline dom_exception dom_document_create_element ( struct dom_document * doc , dom_string * tag_name , struct dom_element * * result )` |
| [`document\dom\dom_document_create_element_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L275) | `static inline dom_exception dom_document_create_element_ns ( struct dom_document * doc , dom_string * namespace , dom_string * qname , struct dom_element * * result )` |
| [`document\dom\dom_document_create_entity_reference`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L241) | `static inline dom_exception dom_document_create_entity_reference ( struct dom_document * doc , dom_string * name , struct dom_entity_reference * * result )` |
| [`document\dom\dom_document_create_processing_instruction`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L216) | `static inline dom_exception dom_document_create_processing_instruction ( struct dom_document * doc , dom_string * target , dom_string * data , struct dom_processing_instruction * * result )` |
| [`document\dom\dom_document_create_text_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L183) | `static inline dom_exception dom_document_create_text_node ( struct dom_document * doc , dom_string * data , struct dom_text * * result )` |
| [`document\dom\dom_document_get_doctype`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L133) | `static inline dom_exception dom_document_get_doctype ( struct dom_document * doc , struct dom_document_type * * result )` |
| [`document\dom\dom_document_get_document_element`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L151) | `static inline dom_exception dom_document_get_document_element ( struct dom_document * doc , struct dom_element * * result )` |
| [`document\dom\dom_document_get_dom_config`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L424) | `static inline dom_exception dom_document_get_dom_config ( struct dom_document * doc , struct dom_configuration * * result )` |
| [`document\dom\dom_document_get_element_by_id`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L312) | `static inline dom_exception dom_document_get_element_by_id ( struct dom_document * doc , dom_string * id , struct dom_element * * result )` |
| [`document\dom\dom_document_get_elements_by_tag_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L253) | `static inline dom_exception dom_document_get_elements_by_tag_name ( struct dom_document * doc , dom_string * tagname , struct dom_nodelist * * result )` |
| [`document\dom\dom_document_get_elements_by_tag_name_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L300) | `static inline dom_exception dom_document_get_elements_by_tag_name_ns ( struct dom_document * doc , dom_string * namespace , dom_string * localname , struct dom_nodelist * * result )` |
| [`document\dom\dom_document_get_implementation`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L142) | `static inline dom_exception dom_document_get_implementation ( struct dom_document * doc , dom_implementation * * result )` |
| [`document\dom\dom_document_get_input_encoding`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L323) | `static inline dom_exception dom_document_get_input_encoding ( struct dom_document * doc , dom_string * * result )` |
| [`document\dom\dom_document_get_quirks_mode`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L453) | `static inline dom_exception dom_document_get_quirks_mode ( dom_document * doc , dom_document_quirks_mode * result )` |
| [`document\dom\dom_document_get_strict_error_checking`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L377) | `static inline dom_exception dom_document_get_strict_error_checking ( struct dom_document * doc , bool * result )` |
| [`document\dom\dom_document_get_uri`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L397) | `static inline dom_exception dom_document_get_uri ( struct dom_document * doc , dom_string * * result )` |
| [`document\dom\dom_document_get_xml_encoding`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L332) | `static inline dom_exception dom_document_get_xml_encoding ( struct dom_document * doc , dom_string * * result )` |
| [`document\dom\dom_document_get_xml_standalone`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L341) | `static inline dom_exception dom_document_get_xml_standalone ( struct dom_document * doc , bool * result )` |
| [`document\dom\dom_document_get_xml_version`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L359) | `static inline dom_exception dom_document_get_xml_version ( struct dom_document * doc , dom_string * * result )` |
| [`document\dom\dom_document_import_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L265) | `static inline dom_exception dom_document_import_node ( struct dom_document * doc , struct dom_node * node , bool deep , struct dom_node * * result )` |
| [`document\dom\dom_document_normalize`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L433) | `static inline dom_exception dom_document_normalize ( struct dom_document * doc )` |
| [`document\dom\dom_document_rename_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L440) | `static inline dom_exception dom_document_rename_node ( struct dom_document * doc , struct dom_node * node , dom_string * namespace , dom_string * qname , struct dom_node * * result )` |
| [`document\dom\dom_document_set_quirks_mode`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L462) | `static inline dom_exception dom_document_set_quirks_mode ( dom_document * doc , dom_document_quirks_mode quirks )` |
| [`document\dom\dom_document_set_strict_error_checking`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L387) | `static inline dom_exception dom_document_set_strict_error_checking ( struct dom_document * doc , bool strict )` |
| [`document\dom\dom_document_set_uri`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L406) | `static inline dom_exception dom_document_set_uri ( struct dom_document * doc , dom_string * uri )` |
| [`document\dom\dom_document_set_xml_standalone`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L350) | `static inline dom_exception dom_document_set_xml_standalone ( struct dom_document * doc , bool standalone )` |
| [`document\dom\dom_document_set_xml_version`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document.h#L368) | `static inline dom_exception dom_document_set_xml_version ( struct dom_document * doc , dom_string * version )` |

#### `dom/core/document_type.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_document_type_get_entities`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document_type.h#L51) | `static inline dom_exception dom_document_type_get_entities ( struct dom_document_type * doc_type , struct dom_namednodemap * * result )` |
| [`document\dom\dom_document_type_get_internal_subset`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document_type.h#L93) | `static inline dom_exception dom_document_type_get_internal_subset ( struct dom_document_type * doc_type , dom_string * * result )` |
| [`document\dom\dom_document_type_get_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document_type.h#L42) | `static inline dom_exception dom_document_type_get_name ( struct dom_document_type * doc_type , dom_string * * result )` |
| [`document\dom\dom_document_type_get_notations`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document_type.h#L61) | `static inline dom_exception dom_document_type_get_notations ( struct dom_document_type * doc_type , struct dom_namednodemap * * result )` |
| [`document\dom\dom_document_type_get_public_id`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document_type.h#L71) | `static inline dom_exception dom_document_type_get_public_id ( struct dom_document_type * doc_type , dom_string * * result )` |
| [`document\dom\dom_document_type_get_system_id`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/document_type.h#L82) | `static inline dom_exception dom_document_type_get_system_id ( struct dom_document_type * doc_type , dom_string * * result )` |

#### `dom/core/element.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_element_get_attribute`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L110) | `static inline dom_exception dom_element_get_attribute ( struct dom_element * element , dom_string * name , dom_string * * value )` |
| [`document\dom\dom_element_get_attribute_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L139) | `static inline dom_exception dom_element_get_attribute_node ( struct dom_element * element , dom_string * name , struct dom_attr * * result )` |
| [`document\dom\dom_element_get_attribute_node_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L224) | `static inline dom_exception dom_element_get_attribute_node_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , struct dom_attr * * result )` |
| [`document\dom\dom_element_get_attribute_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L186) | `static inline dom_exception dom_element_get_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , dom_string * * value )` |
| [`document\dom\dom_element_get_classes`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L327) | `static inline dom_exception dom_element_get_classes ( struct dom_element * element , lwc_string * * * classes , uint32_t * n_classes )` |
| [`document\dom\dom_element_get_elements_by_tag_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L174) | `static inline dom_exception dom_element_get_elements_by_tag_name ( struct dom_element * element , dom_string * name , struct dom_nodelist * * result )` |
| [`document\dom\dom_element_get_elements_by_tag_name_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L249) | `static inline dom_exception dom_element_get_elements_by_tag_name_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , struct dom_nodelist * * result )` |
| [`document\dom\dom_element_get_schema_type_info`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L282) | `static inline dom_exception dom_element_get_schema_type_info ( struct dom_element * element , struct dom_type_info * * result )` |
| [`document\dom\dom_element_get_tag_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L101) | `static inline dom_exception dom_element_get_tag_name ( struct dom_element * element , dom_string * * name )` |
| [`document\dom\dom_element_has_attribute`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L261) | `static inline dom_exception dom_element_has_attribute ( struct dom_element * element , dom_string * name , bool * result )` |
| [`document\dom\dom_element_has_attribute_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L271) | `static inline dom_exception dom_element_has_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , bool * result )` |
| [`document\dom\dom_element_has_class`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L338) | `static inline dom_exception dom_element_has_class ( struct dom_element * element , lwc_string * name , bool * match )` |
| [`document\dom\dom_element_named_ancestor_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L353) | `dom_exception dom_element_named_ancestor_node ( dom_element * element , lwc_string * name , dom_element * * ancestor )` |
| [`document\dom\dom_element_named_parent_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L355) | `dom_exception dom_element_named_parent_node ( dom_element * element , lwc_string * name , dom_element * * parent )` |
| [`document\dom\dom_element_parent_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L357) | `dom_exception dom_element_parent_node ( dom_element * element , dom_element * * parent )` |
| [`document\dom\dom_element_remove_attribute`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L130) | `static inline dom_exception dom_element_remove_attribute ( struct dom_element * element , dom_string * name )` |
| [`document\dom\dom_element_remove_attribute_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L161) | `static inline dom_exception dom_element_remove_attribute_node ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )` |
| [`document\dom\dom_element_remove_attribute_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L211) | `static inline dom_exception dom_element_remove_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname )` |
| [`document\dom\dom_element_set_attribute`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L120) | `static inline dom_exception dom_element_set_attribute ( struct dom_element * element , dom_string * name , dom_string * value )` |
| [`document\dom\dom_element_set_attribute_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L150) | `static inline dom_exception dom_element_set_attribute_node ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )` |
| [`document\dom\dom_element_set_attribute_node_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L237) | `static inline dom_exception dom_element_set_attribute_node_ns ( struct dom_element * element , struct dom_attr * attr , struct dom_attr * * result )` |
| [`document\dom\dom_element_set_attribute_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L198) | `static inline dom_exception dom_element_set_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * qname , dom_string * value )` |
| [`document\dom\dom_element_set_id_attribute`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L292) | `static inline dom_exception dom_element_set_id_attribute ( struct dom_element * element , dom_string * name , bool is_id )` |
| [`document\dom\dom_element_set_id_attribute_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L315) | `static inline dom_exception dom_element_set_id_attribute_node ( struct dom_element * element , struct dom_attr * id_attr , bool is_id )` |
| [`document\dom\dom_element_set_id_attribute_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/element.h#L303) | `static inline dom_exception dom_element_set_id_attribute_ns ( struct dom_element * element , dom_string * namespace , dom_string * localname , bool is_id )` |

#### `dom/core/implementation.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_implementation_create_document`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/implementation.h#L41) | `dom_exception dom_implementation_create_document ( uint32_t impl_type , const char * namespace , const char * qname , struct dom_document_type * doctype , dom_events_default_action_fetcher daf , void * daf_ctx , struct dom_document * * doc )` |
| [`document\dom\dom_implementation_create_document_type`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/implementation.h#L36) | `dom_exception dom_implementation_create_document_type ( const char * qname , const char * public_id , const char * system_id , struct dom_document_type * * doctype )` |
| [`document\dom\dom_implementation_get_feature`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/implementation.h#L49) | `dom_exception dom_implementation_get_feature ( const char * feature , const char * version , void * * object )` |
| [`document\dom\dom_implementation_has_feature`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/implementation.h#L32) | `dom_exception dom_implementation_has_feature ( const char * feature , const char * version , bool * result )` |

#### `dom/core/namednodemap.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_namednodemap_get_length`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/namednodemap.h#L22) | `dom_exception dom_namednodemap_get_length ( struct dom_namednodemap * map , dom_ulong * length )` |
| [`document\dom\dom_namednodemap_ref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/namednodemap.h#L19) | `void dom_namednodemap_ref ( struct dom_namednodemap * map )` |
| [`document\dom\dom_namednodemap_unref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/namednodemap.h#L20) | `void dom_namednodemap_unref ( struct dom_namednodemap * map )` |

#### `dom/core/node.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_node_append_child`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L368) | `static inline dom_exception dom_node_append_child ( struct dom_node * node , struct dom_node * new_child , struct dom_node * * result )` |
| [`document\dom\dom_node_clone_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L389) | `static inline dom_exception dom_node_clone_node ( struct dom_node * node , bool deep , struct dom_node * * result )` |
| [`document\dom\dom_node_compare_document_position`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L466) | `static inline dom_exception dom_node_compare_document_position ( struct dom_node * node , struct dom_node * other , uint16_t * result )` |
| [`document\dom\dom_node_get_attributes`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L310) | `static inline dom_exception dom_node_get_attributes ( struct dom_node * node , struct dom_namednodemap * * result )` |
| [`document\dom\dom_node_get_base`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L458) | `static inline dom_exception dom_node_get_base ( struct dom_node * node , dom_string * * result )` |
| [`document\dom\dom_node_get_child_nodes`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L260) | `static inline dom_exception dom_node_get_child_nodes ( struct dom_node * node , struct dom_nodelist * * result )` |
| [`document\dom\dom_node_get_feature`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L548) | `static inline dom_exception dom_node_get_feature ( struct dom_node * node , dom_string * feature , dom_string * version , void * * result )` |
| [`document\dom\dom_node_get_first_child`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L269) | `static inline dom_exception dom_node_get_first_child ( struct dom_node * node , dom_node * * result )` |
| [`document\dom\dom_node_get_last_child`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L279) | `static inline dom_exception dom_node_get_last_child ( struct dom_node * node , dom_node * * result )` |
| [`document\dom\dom_node_get_local_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L441) | `static inline dom_exception dom_node_get_local_name ( struct dom_node * node , dom_string * * result )` |
| [`document\dom\dom_node_get_namespace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L417) | `static inline dom_exception dom_node_get_namespace ( struct dom_node * node , dom_string * * result )` |
| [`document\dom\dom_node_get_next_sibling`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L300) | `static inline dom_exception dom_node_get_next_sibling ( struct dom_node * node , dom_node * * result )` |
| [`document\dom\dom_node_get_node_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L215) | `static inline dom_exception dom_node_get_node_name ( struct dom_node * node , dom_string * * result )` |
| [`document\dom\dom_node_get_node_type`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L241) | `static inline dom_exception dom_node_get_node_type ( struct dom_node * node , dom_node_type * result )` |
| [`document\dom\dom_node_get_node_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L223) | `static inline dom_exception dom_node_get_node_value ( struct dom_node * node , dom_string * * result )` |
| [`document\dom\dom_node_get_owner_document`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L319) | `static inline dom_exception dom_node_get_owner_document ( struct dom_node * node , struct dom_document * * result )` |
| [`document\dom\dom_node_get_parent_node`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L250) | `static inline dom_exception dom_node_get_parent_node ( struct dom_node * node , dom_node * * result )` |
| [`document\dom\dom_node_get_prefix`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L425) | `static inline dom_exception dom_node_get_prefix ( struct dom_node * node , dom_string * * result )` |
| [`document\dom\dom_node_get_previous_sibling`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L289) | `static inline dom_exception dom_node_get_previous_sibling ( struct dom_node * node , dom_node * * result )` |
| [`document\dom\dom_node_get_text_content`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L479) | `static inline dom_exception dom_node_get_text_content ( struct dom_node * node , dom_string * * result )` |
| [`document\dom\dom_node_get_user_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L570) | `static inline dom_exception dom_node_get_user_data ( const struct dom_node * node , const dom_string * key , void * * result )` |
| [`document\dom\dom_node_has_attributes`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L449) | `static inline dom_exception dom_node_has_attributes ( struct dom_node * node , bool * result )` |
| [`document\dom\dom_node_has_child_nodes`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L380) | `static inline dom_exception dom_node_has_child_nodes ( struct dom_node * node , bool * result )` |
| [`document\dom\dom_node_insert_before`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L328) | `static inline dom_exception dom_node_insert_before ( struct dom_node * node , struct dom_node * new_child , struct dom_node * ref_child , struct dom_node * * result )` |
| [`document\dom\dom_node_is_default_namespace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L517) | `static inline dom_exception dom_node_is_default_namespace ( struct dom_node * node , dom_string * namespace , bool * result )` |
| [`document\dom\dom_node_is_equal`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L537) | `static inline dom_exception dom_node_is_equal ( struct dom_node * node , struct dom_node * other , bool * result )` |
| [`document\dom\dom_node_is_same`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L497) | `static inline dom_exception dom_node_is_same ( struct dom_node * node , struct dom_node * other , bool * result )` |
| [`document\dom\dom_node_is_supported`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L406) | `static inline dom_exception dom_node_is_supported ( struct dom_node * node , dom_string * feature , dom_string * version , bool * result )` |
| [`document\dom\dom_node_lookup_namespace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L528) | `static inline dom_exception dom_node_lookup_namespace ( struct dom_node * node , dom_string * prefix , dom_string * * result )` |
| [`document\dom\dom_node_lookup_prefix`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L508) | `static inline dom_exception dom_node_lookup_prefix ( struct dom_node * node , dom_string * namespace , dom_string * * result )` |
| [`document\dom\dom_node_normalize`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L399) | `static inline dom_exception dom_node_normalize ( struct dom_node * node )` |
| [`document\dom\dom_node_ref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L178) | `static inline dom_node * dom_node_ref ( dom_node * node )` |
| [`document\dom\dom_node_remove_child`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L356) | `static inline dom_exception dom_node_remove_child ( struct dom_node * node , struct dom_node * old_child , struct dom_node * * result )` |
| [`document\dom\dom_node_replace_child`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L342) | `static inline dom_exception dom_node_replace_child ( struct dom_node * node , struct dom_node * new_child , struct dom_node * old_child , struct dom_node * * result )` |
| [`document\dom\dom_node_set_node_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L232) | `static inline dom_exception dom_node_set_node_value ( struct dom_node * node , dom_string * value )` |
| [`document\dom\dom_node_set_prefix`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L433) | `static inline dom_exception dom_node_set_prefix ( struct dom_node * node , dom_string * prefix )` |
| [`document\dom\dom_node_set_text_content`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L488) | `static inline dom_exception dom_node_set_text_content ( struct dom_node * node , dom_string * content )` |
| [`document\dom\dom_node_set_user_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L558) | `static inline dom_exception dom_node_set_user_data ( struct dom_node * node , dom_string * key , void * data , dom_user_data_handler handler , void * * result )` |
| [`document\dom\dom_node_try_destroy`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L188) | `static inline dom_exception dom_node_try_destroy ( dom_node * node )` |
| [`document\dom\dom_node_unref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/node.h#L195) | `static inline void dom_node_unref ( dom_node * node )` |

#### `dom/core/nodelist.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_nodelist_get_length`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/nodelist.h#L20) | `dom_exception dom_nodelist_get_length ( struct dom_nodelist * list , uint32_t * length )` |
| [`document\dom\dom_nodelist_ref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/nodelist.h#L17) | `void dom_nodelist_ref ( struct dom_nodelist * list )` |
| [`document\dom\dom_nodelist_unref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/nodelist.h#L18) | `void dom_nodelist_unref ( struct dom_nodelist * list )` |

#### `dom/core/string.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_string_at`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L84) | `dom_exception dom_string_at ( dom_string * str , uint32_t index , uint32_t * ch )` |
| [`document\dom\dom_string_byte_length`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L79) | `size_t dom_string_byte_length ( const dom_string * str )` |
| [`document\dom\dom_string_caseless_isequal`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L56) | `bool dom_string_caseless_isequal ( const dom_string * s1 , const dom_string * s2 )` |
| [`document\dom\dom_string_caseless_lwc_isequal`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L61) | `bool dom_string_caseless_lwc_isequal ( const dom_string * s1 , lwc_string * s2 )` |
| [`document\dom\dom_string_concat`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L88) | `dom_exception dom_string_concat ( dom_string * s1 , dom_string * s2 , dom_string * * result )` |
| [`document\dom\dom_string_create`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L44) | `dom_exception dom_string_create ( const uint8_t * ptr , size_t len , dom_string * * str )` |
| [`document\dom\dom_string_create_interned`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L46) | `dom_exception dom_string_create_interned ( const uint8_t * ptr , size_t len , dom_string * * str )` |
| [`document\dom\dom_string_data`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L76) | Get the raw character data of the dom\_string. `const char * dom_string_data ( const dom_string * str )` |
| [`document\dom\dom_string_destroy`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L33) | `void dom_string_destroy ( dom_string * str )` |
| [`document\dom\dom_string_hash`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L114) | `uint32_t dom_string_hash ( dom_string * str )` |
| [`document\dom\dom_string_index`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L64) | `uint32_t dom_string_index ( dom_string * str , uint32_t chr )` |
| [`document\dom\dom_string_insert`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L96) | `dom_exception dom_string_insert ( dom_string * target , dom_string * source , uint32_t offset , dom_string * * result )` |
| [`document\dom\dom_string_intern`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L50) | `dom_exception dom_string_intern ( dom_string * str , struct lwc_string_s * * lwcstr )` |
| [`document\dom\dom_string_isequal`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L54) | `bool dom_string_isequal ( const dom_string * s1 , const dom_string * s2 )` |
| [`document\dom\dom_string_length`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L69) | `uint32_t dom_string_length ( dom_string * str )` |
| [`document\dom\dom_string_lwc_isequal`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L59) | `bool dom_string_lwc_isequal ( const dom_string * s1 , lwc_string * s2 )` |
| [`document\dom\dom_string_ref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L25) | `static inline dom_string * dom_string_ref ( dom_string * str )` |
| [`document\dom\dom_string_replace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L101) | `dom_exception dom_string_replace ( dom_string * target , dom_string * source , uint32_t i1 , uint32_t i2 , dom_string * * result )` |
| [`document\dom\dom_string_rindex`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L66) | `uint32_t dom_string_rindex ( dom_string * str , uint32_t chr )` |
| [`document\dom\dom_string_substr`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L92) | `dom_exception dom_string_substr ( dom_string * str , uint32_t i1 , uint32_t i2 , dom_string * * result )` |
| [`document\dom\dom_string_tolower`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L110) | `dom_exception dom_string_tolower ( dom_string * source , bool ascii_only , dom_string * * lower )` |
| [`document\dom\dom_string_toupper`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L106) | `dom_exception dom_string_toupper ( dom_string * source , bool ascii_only , dom_string * * upper )` |
| [`document\dom\dom_string_unref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/string.h#L36) | `static inline void dom_string_unref ( dom_string * str )` |

#### `dom/core/text.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_text_get_is_element_content_whitespace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/text.h#L42) | `static inline dom_exception dom_text_get_is_element_content_whitespace ( struct dom_text * text , bool * result )` |
| [`document\dom\dom_text_get_whole_text`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/text.h#L53) | `static inline dom_exception dom_text_get_whole_text ( struct dom_text * text , dom_string * * result )` |
| [`document\dom\dom_text_replace_whole_text`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/text.h#L61) | `static inline dom_exception dom_text_replace_whole_text ( struct dom_text * text , dom_string * content , struct dom_text * * result )` |
| [`document\dom\dom_text_split_text`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/text.h#L33) | `static inline dom_exception dom_text_split_text ( struct dom_text * text , uint32_t offset , struct dom_text * * result )` |

#### `dom/core/tokenlist.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_tokenlist_add`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L39) | `dom_exception dom_tokenlist_add ( struct dom_tokenlist * list , struct dom_string * value )` |
| [`document\dom\dom_tokenlist_contains`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L37) | `dom_exception dom_tokenlist_contains ( struct dom_tokenlist * list , struct dom_string * value , bool * contains )` |
| [`document\dom\dom_tokenlist_create`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L21) | `dom_exception dom_tokenlist_create ( struct dom_element * ele , struct dom_string * attr , dom_tokenlist * * list )` |
| [`document\dom\dom_tokenlist_get_length`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L23) | `dom_exception dom_tokenlist_get_length ( struct dom_tokenlist * list , uint32_t * length )` |
| [`document\dom\dom_tokenlist_get_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L31) | `dom_exception dom_tokenlist_get_value ( struct dom_tokenlist * list , struct dom_string * * value )` |
| [`document\dom\dom_tokenlist_ref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L18) | `void dom_tokenlist_ref ( struct dom_tokenlist * list )` |
| [`document\dom\dom_tokenlist_remove`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L41) | `dom_exception dom_tokenlist_remove ( struct dom_tokenlist * list , struct dom_string * value )` |
| [`document\dom\dom_tokenlist_set_value`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L34) | `dom_exception dom_tokenlist_set_value ( struct dom_tokenlist * list , struct dom_string * value )` |
| [`document\dom\dom_tokenlist_unref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/core/tokenlist.h#L19) | `void dom_tokenlist_unref ( struct dom_tokenlist * list )` |

#### `dom/dom.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_namespace_finalise`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/dom.h#L122) | `extern dom_exception dom_namespace_finalise ( void )` |

#### `dom/events/event_listener.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_event_listener_create`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/events/event_listener.h#L20) | `dom_exception dom_event_listener_create ( handle_event handler , void * pw , dom_event_listener * * listener )` |
| [`document\dom\dom_event_listener_ref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/events/event_listener.h#L23) | `void dom_event_listener_ref ( dom_event_listener * listener )` |
| [`document\dom\dom_event_listener_unref`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/events/event_listener.h#L24) | `void dom_event_listener_unref ( dom_event_listener * listener )` |

#### `dom/events/event_target.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_event_target_add_event_listener`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/events/event_target.h#L48) | `static inline dom_exception dom_event_target_add_event_listener ( dom_event_target * et , dom_string * type , struct dom_event_listener * listener , bool capture )` |
| [`document\dom\dom_event_target_add_event_listener_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/events/event_target.h#L82) | `static inline dom_exception dom_event_target_add_event_listener_ns ( dom_event_target * et , dom_string * namespace , dom_string * type , struct dom_event_listener * listener , bool capture )` |
| [`document\dom\dom_event_target_dispatch_event`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/events/event_target.h#L72) | `static inline dom_exception dom_event_target_dispatch_event ( dom_event_target * et , struct dom_event * evt , bool * success )` |
| [`document\dom\dom_event_target_remove_event_listener`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/events/event_target.h#L60) | `static inline dom_exception dom_event_target_remove_event_listener ( dom_event_target * et , dom_string * type , struct dom_event_listener * listener , bool capture )` |
| [`document\dom\dom_event_target_remove_event_listener_ns`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/events/event_target.h#L96) | `static inline dom_exception dom_event_target_remove_event_listener_ns ( dom_event_target * et , dom_string * namespace , dom_string * type , struct dom_event_listener * listener , bool capture )` |

#### `dom/html/html_anchor_element.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_html_anchor_element_blur`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L91) | `dom_exception dom_html_anchor_element_blur ( dom_html_anchor_element * ele )` |
| [`document\dom\dom_html_anchor_element_focus`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L92) | `dom_exception dom_html_anchor_element_focus ( dom_html_anchor_element * ele )` |
| [`document\dom\dom_html_anchor_element_get_access_key`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L19) | `dom_exception dom_html_anchor_element_get_access_key ( dom_html_anchor_element * anchor , dom_string * * access_key )` |
| [`document\dom\dom_html_anchor_element_get_charset`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L25) | `dom_exception dom_html_anchor_element_get_charset ( dom_html_anchor_element * anchor , dom_string * * charset )` |
| [`document\dom\dom_html_anchor_element_get_coords`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L31) | `dom_exception dom_html_anchor_element_get_coords ( dom_html_anchor_element * anchor , dom_string * * coords )` |
| [`document\dom\dom_html_anchor_element_get_href`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L37) | `dom_exception dom_html_anchor_element_get_href ( dom_html_anchor_element * anchor , dom_string * * href )` |
| [`document\dom\dom_html_anchor_element_get_hreflang`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L43) | `dom_exception dom_html_anchor_element_get_hreflang ( dom_html_anchor_element * anchor , dom_string * * hreflang )` |
| [`document\dom\dom_html_anchor_element_get_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L49) | `dom_exception dom_html_anchor_element_get_name ( dom_html_anchor_element * anchor , dom_string * * name )` |
| [`document\dom\dom_html_anchor_element_get_rel`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L55) | `dom_exception dom_html_anchor_element_get_rel ( dom_html_anchor_element * anchor , dom_string * * rel )` |
| [`document\dom\dom_html_anchor_element_get_rev`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L61) | `dom_exception dom_html_anchor_element_get_rev ( dom_html_anchor_element * anchor , dom_string * * rev )` |
| [`document\dom\dom_html_anchor_element_get_shape`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L67) | `dom_exception dom_html_anchor_element_get_shape ( dom_html_anchor_element * anchor , dom_string * * shape )` |
| [`document\dom\dom_html_anchor_element_get_tab_index`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L85) | `dom_exception dom_html_anchor_element_get_tab_index ( dom_html_anchor_element * anchor , int32_t * tab_index )` |
| [`document\dom\dom_html_anchor_element_get_target`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L73) | `dom_exception dom_html_anchor_element_get_target ( dom_html_anchor_element * anchor , dom_string * * target )` |
| [`document\dom\dom_html_anchor_element_get_type`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L79) | `dom_exception dom_html_anchor_element_get_type ( dom_html_anchor_element * anchor , dom_string * * type )` |
| [`document\dom\dom_html_anchor_element_set_access_key`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L22) | `dom_exception dom_html_anchor_element_set_access_key ( dom_html_anchor_element * anchor , dom_string * access_key )` |
| [`document\dom\dom_html_anchor_element_set_charset`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L28) | `dom_exception dom_html_anchor_element_set_charset ( dom_html_anchor_element * anchor , dom_string * charset )` |
| [`document\dom\dom_html_anchor_element_set_coords`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L34) | `dom_exception dom_html_anchor_element_set_coords ( dom_html_anchor_element * anchor , dom_string * coords )` |
| [`document\dom\dom_html_anchor_element_set_href`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L40) | `dom_exception dom_html_anchor_element_set_href ( dom_html_anchor_element * anchor , dom_string * href )` |
| [`document\dom\dom_html_anchor_element_set_hreflang`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L46) | `dom_exception dom_html_anchor_element_set_hreflang ( dom_html_anchor_element * anchor , dom_string * hreflang )` |
| [`document\dom\dom_html_anchor_element_set_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L52) | `dom_exception dom_html_anchor_element_set_name ( dom_html_anchor_element * anchor , dom_string * name )` |
| [`document\dom\dom_html_anchor_element_set_rel`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L58) | `dom_exception dom_html_anchor_element_set_rel ( dom_html_anchor_element * anchor , dom_string * rel )` |
| [`document\dom\dom_html_anchor_element_set_rev`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L64) | `dom_exception dom_html_anchor_element_set_rev ( dom_html_anchor_element * anchor , dom_string * rev )` |
| [`document\dom\dom_html_anchor_element_set_shape`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L70) | `dom_exception dom_html_anchor_element_set_shape ( dom_html_anchor_element * anchor , dom_string * shape )` |
| [`document\dom\dom_html_anchor_element_set_tab_index`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L88) | `dom_exception dom_html_anchor_element_set_tab_index ( dom_html_anchor_element * anchor , uint32_t tab_index )` |
| [`document\dom\dom_html_anchor_element_set_target`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L76) | `dom_exception dom_html_anchor_element_set_target ( dom_html_anchor_element * anchor , dom_string * target )` |
| [`document\dom\dom_html_anchor_element_set_type`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_anchor_element.h#L82) | `dom_exception dom_html_anchor_element_set_type ( dom_html_anchor_element * anchor , dom_string * type )` |

#### `dom/html/html_applet_element.h`

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`document\dom\dom_html_applet_element_get_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L18) | `dom_exception dom_html_applet_element_get_align ( dom_html_applet_element * applet , dom_string * * align )` |
| [`document\dom\dom_html_applet_element_get_alt`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L24) | `dom_exception dom_html_applet_element_get_alt ( dom_html_applet_element * applet , dom_string * * alt )` |
| [`document\dom\dom_html_applet_element_get_archive`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L30) | `dom_exception dom_html_applet_element_get_archive ( dom_html_applet_element * applet , dom_string * * archive )` |
| [`document\dom\dom_html_applet_element_get_code`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L36) | `dom_exception dom_html_applet_element_get_code ( dom_html_applet_element * applet , dom_string * * code )` |
| [`document\dom\dom_html_applet_element_get_code_base`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L42) | `dom_exception dom_html_applet_element_get_code_base ( dom_html_applet_element * applet , dom_string * * code_base )` |
| [`document\dom\dom_html_applet_element_get_height`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L48) | `dom_exception dom_html_applet_element_get_height ( dom_html_applet_element * applet , dom_string * * height )` |
| [`document\dom\dom_html_applet_element_get_hspace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L73) | `dom_exception dom_html_applet_element_get_hspace ( dom_html_applet_element * applet , int32_t * hspace )` |
| [`document\dom\dom_html_applet_element_get_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L54) | `dom_exception dom_html_applet_element_get_name ( dom_html_applet_element * applet , dom_string * * name )` |
| [`document\dom\dom_html_applet_element_get_object`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L60) | `dom_exception dom_html_applet_element_get_object ( dom_html_applet_element * applet , dom_string * * object )` |
| [`document\dom\dom_html_applet_element_get_vspace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L79) | `dom_exception dom_html_applet_element_get_vspace ( dom_html_applet_element * applet , int32_t * vspace )` |
| [`document\dom\dom_html_applet_element_get_width`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L66) | `dom_exception dom_html_applet_element_get_width ( dom_html_applet_element * applet , dom_string * * width )` |
| [`document\dom\dom_html_applet_element_set_align`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L21) | `dom_exception dom_html_applet_element_set_align ( dom_html_applet_element * applet , dom_string * align )` |
| [`document\dom\dom_html_applet_element_set_alt`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L27) | `dom_exception dom_html_applet_element_set_alt ( dom_html_applet_element * applet , dom_string * alt )` |
| [`document\dom\dom_html_applet_element_set_archive`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L33) | `dom_exception dom_html_applet_element_set_archive ( dom_html_applet_element * applet , dom_string * archive )` |
| [`document\dom\dom_html_applet_element_set_code`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L39) | `dom_exception dom_html_applet_element_set_code ( dom_html_applet_element * applet , dom_string * code )` |
| [`document\dom\dom_html_applet_element_set_code_base`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L45) | `dom_exception dom_html_applet_element_set_code_base ( dom_html_applet_element * applet , dom_string * code_base )` |
| [`document\dom\dom_html_applet_element_set_height`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L51) | `dom_exception dom_html_applet_element_set_height ( dom_html_applet_element * applet , dom_string * height )` |
| [`document\dom\dom_html_applet_element_set_hspace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L76) | `dom_exception dom_html_applet_element_set_hspace ( dom_html_applet_element * applet , uint32_t hspace )` |
| [`document\dom\dom_html_applet_element_set_name`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L57) | `dom_exception dom_html_applet_element_set_name ( dom_html_applet_element * applet , dom_string * name )` |
| [`document\dom\dom_html_applet_element_set_object`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L63) | `dom_exception dom_html_applet_element_set_object ( dom_html_applet_element * applet , dom_string * object )` |
| [`document\dom\dom_html_applet_element_set_vspace`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L82) | `dom_exception dom_html_applet_element_set_vspace ( dom_html_applet_element * applet , uint32_t vspace )` |
| [`document\dom\dom_html_applet_element_set_width`](../../third_party/lmx_c99_compact/vendor/libdom/include/dom/html/html_applet_element.h#L69) | `dom_exception dom_html_applet_element_set_width ( dom_html_applet_element * applet , dom_string * width )` |

[Все группы операторов](../operators.ru.md) · [DOM](document-dom.ru.md)
