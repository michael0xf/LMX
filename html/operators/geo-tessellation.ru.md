# Разбиение геометрических фигур

[Все группы операторов](../operators.ru.md)

Группа: `geo\tessellation`.

<a id="library-text-hash-extra-libtess2"></a>
## libtess2

Тесселяция многоугольников формирует вершины и индексы элементов по выбранному правилу заполнения контуров (winding rule).

[Справка библиотеки](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/text_hash_extra_libtess2.lm3) · [Каталог операций](../../docs/core_catalog/catalog/text_hash_extra_libtess2.lmx)

### Пример

Тесселяция треугольника (0,0), (1,0), (0,1) с получением одного треугольного элемента.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_hash_extra_libtess2\capi_91d3e09bf582cb8b(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `arg_tess` | A live TESStesselator after tessAddContour with the three two-dimensional vertices and a successful tessTesselate using TESS\_WINDING\_ODD, TESS\_POLYGONS, polySize=3 and vertexSize=2. |

Условия примера:

- Create the tessellator successfully and check tessTesselate returned 1 before reading output counts. Use the selected TESSreal layout and correct vertex stride.
- The tessellator owns generated vertex and index arrays. Keep it live while reading results and destroy it with tessDeleteTess.

В проверке примера ожидается: `1`.

[Пример, проверка результата и источники](../../docs/core_catalog/bindings/text_hash_extra_libtess2.help.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`geo\tessellation\tessAddContour`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L208) | tessAddContour() - Adds a contour to be tesselated. `void tessAddContour ( TESStesselator * tess , int size , const void * pointer , int stride , int count )` |
| [`geo\tessellation\tessDeleteTess`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L198) | tessDeleteTess() - Deletes a tesselator. `void tessDeleteTess ( TESStesselator * tess )` |
| [`geo\tessellation\tessGetElementCount`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L242) | tessGetElementCount() - Returns number of elements in the the tesselated output. `int tessGetElementCount ( TESStesselator * tess )` |
| [`geo\tessellation\tessGetElements`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L245) | tessGetElements() - Returns pointer to the first element. `const TESSindex * tessGetElements ( TESStesselator * tess )` |
| [`geo\tessellation\tessGetStatus`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L257) | `TESSstatus tessGetStatus ( TESStesselator * tess )` |
| [`geo\tessellation\tessGetVertexCount`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L230) | tessGetVertexCount() - Returns number of vertices in the tesselated output. `int tessGetVertexCount ( TESStesselator * tess )` |
| [`geo\tessellation\tessGetVertexIndices`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L239) | tessGetVertexIndices() - Returns pointer to first vertex index. `const TESSindex * tessGetVertexIndices ( TESStesselator * tess )` |
| [`geo\tessellation\tessGetVertices`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L233) | tessGetVertices() - Returns pointer to first coordinate of first vertex. `const TESSreal * tessGetVertices ( TESStesselator * tess )` |
| [`geo\tessellation\tessNewTess`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L193) | tessNewTess() - Creates a new tesselator. `TESStesselator * tessNewTess ( TESSalloc * alloc )` |
| [`geo\tessellation\tessSetOption`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L214) | tessSetOption() - Toggles optional tessellation parameters `void tessSetOption ( TESStesselator * tess , int option , int value )` |
| [`geo\tessellation\tessTesselate`](../../third_party/lmx_c99_compact/vendor/libtess2/Include/tesselator.h#L227) | tessTesselate() - tesselate contours. `int tessTesselate ( TESStesselator * tess , int windingRule , int elementType , int polySize , int vertexSize , const TESSreal * normal )` |

[Все группы операторов](../operators.ru.md)
