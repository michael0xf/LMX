# geospatial:geodesic — справка по методам

Закреплённая версия исходников: `2.2`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_0c21c2a7b33f129b"></a>
## `geod_direct`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lat1` | `double` | [in] Широта точки 1 (градусы). |
| `lon1` | `double` | [in] Долгота точки 1 (градусы). |
| `azi1` | `double` | [in] Азимут на точку 1 (градусы). |
| `s12` | `double` | [in] расстояние от точки 1 до точки 2 (метры); оно может быть отрицательным. |
| `plat2` | `@double` | [out] pointer широты точки 2 (градусы). |
| `plon2` | `@double` | [out] pointer долготы точки 2 (градусы). |
| `pazi2` | `@double` | [out] pointer на (прямой) азимут в точке 2 (градусы). |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_direct ( const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , double s12 , double * plat2 , double * plon2 , double * pazi2 )
```

Решите прямую геодезическую задачу.

g должен быть инициализирован вызовом geod_init().  `lat1`
 и должен находиться в диапазоне [-90°, 90°].  Возвращаемые значения `lon2` и `azi2` находятся в диапазоне [-180°, 180°].  Любой из argument "return" `plat2` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.

Если какая-либо точка находится на полюсе, азимут определяется путем сохранения фиксированной долготы, записи `lat` = ±(90° − ε) и принятия предела ε → 0+.  Длина дуги, превышающая 180°, означает геодезическую, которая не является кратчайшим путем.  (Для вытянутого эллипсоида необходимо дополнительное условие кратчайшего пути: продольная протяженность не должна превышать 180°.)

Пример определения точки 10000 км NE из JFK:
********************************************************************

**Нативный результат:** `void GEOD_DLL`.

**Пример из документации:**

```c
   struct geod_geodesic g;
   double lat, lon;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_direct(&g, 40.64, -73.78, 45.0, 10e6, &lat, &lon, 0);
   printf("%.5f %.5f\n", lat, lon);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Фрагмент исходного примера:**

```c
  double lat1, lon1, azi1, lat2, lon2, azi2, s12;
  struct geod_geodesic g;

  geod_init(&g, a, f);
  while (scanf("%lf %lf %lf %lf", &lat1, &lon1, &azi1, &s12) == 4) {
    geod_direct(&g, lat1, lon1, azi1, s12, &lat2, &lon2, &azi2);
    printf("%.15f %.15f %.15f\n", lat2, lon2, azi2);
  }
  return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Числовые строки в stdin; форматы аргументов описаны в комментарии исходника.

**Форма вызова [`geod_direct`](../geo.lm2#L2078):**

```lm2
geo\geodesic\geod_direct(input_g input_lat1 input_lon1 input_azi1 input_s12 input_plat2 input_plon2 input_pazi2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:692](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-692)

Источник: [geodesic.h:147](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L147) · [geodesic.h:183](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L183) · [direct.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/direct.c#L28)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_direct](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L183)


<a id="method-capi_56093e955659ac4e"></a>
## `geod_directline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [out] — pointer на инициализируемый object. |
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lat1` | `double` | [in] Широта точки 1 (градусы). |
| `lon1` | `double` | [in] Долгота точки 1 (градусы). |
| `azi1` | `double` | [in] Азимут на точку 1 (градусы). |
| `s12` | `double` | [in] расстояние от точки 1 до точки 2 (метры); оно может быть отрицательным. |
| `caps` | `uint` | [in] битовая комбинация значений ::geod_mask, определяющая возможности, которыми должен обладать object geod_geodesicline, т. е. какие количества могут быть возвращены при вызовах geod_position() и geod_genposition().  Эта function устанавливает точку 3 из geod_geodesicline в соответствие точке 2 прямой геодезической задачи.  См. geod_lineinit() для получения дополнительной информации. ******************************************************************** |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_directline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , double s12 , unsigned caps )
```

Инициализируйте object geod_geodesicline с точки зрения прямой геодезической задачи.

**Нативный результат:** `void GEOD_DLL`.

**Форма вызова [`geod_directline`](../geo.lm2#L2420):**

```lm2
geo\geodesic\geod_directline(input_l input_g input_lat1 input_lon1 input_azi1 input_s12 input_caps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-438)

Источник: [geodesic.h:354](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L354) · [geodesic.h:375](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L375)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_directline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L375)


<a id="method-capi_ff5d23aa23cd4fa2"></a>
## `geod_gendirect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lat1` | `double` | [in] Широта точки 1 (градусы). |
| `lon1` | `double` | [in] Долгота точки 1 (градусы). |
| `azi1` | `double` | [in] Азимут на точку 1 (градусы). |
| `flags` | `uint` | Битовая комбинация [in] ::geod_flags; `flags` & ::GEOD_ARCMODE определяет значение `s12_a12` и `flags` & ::GEOD_LONG_UNROLL "unrolls" `lon2.` |
| `s12_a12` | `double` | [in], если `flags` &:GEOD_ARCMODE равно 0, это расстояние от точки 1 до точки 2 (в метрах); в противном случае это длина дуги от точки 1 до точки 2 (градусы); оно может быть отрицательным. |
| `plat2` | `@double` | [out] pointer широты точки 2 (градусы). |
| `plon2` | `@double` | [out] pointer долготы точки 2 (градусы). |
| `pazi2` | `@double` | [out] pointer на (прямой) азимут в точке 2 (градусы). |
| `ps12` | `@double` | [out] pointer расстояния от точки 1 до точки 2 (в метрах). |
| `pm12` | `@double` | [out] pointer на уменьшенную длину геодезической (метры). |
| `pM12` | `@double` | [out] pointer геодезического масштаба точки 2 относительно точки 1 (безразмерный). |
| `pM21` | `@double` | [out] pointer геодезического масштаба точки 1 относительно точки 2 (безразмерный). |
| `pS12` | `@double` | [out] pointer площади под геодезическими (метры <sup>2</sup>). |

**Тип результата LMX:** `double_GEOD_DLL`.

```c
double GEOD_DLL geod_gendirect ( const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned flags , double s12_a12 , double * plat2 , double * plon2 , double * pazi2 , double * ps12 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )
```

Общая прямая геодезическая задача.

g должен быть инициализирован вызовом geod_init().  `lat1`
 и должен находиться в диапазоне [-90°, 90°].  Значение function \e a12 равно `s12_a12`, если `flags` &::GEOD_ARCMODE.  Любой из argument "return", `plat2` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.

При установленных bit `flags` и ::GEOD_LONG_UNROLL долгота равна "unrolled", так что величина `lon2` − `lon1` указывает, сколько раз и в каком смысле геодезическая окружает эллипсоид.
********************************************************************

**Результат:** `a12` Длина дуги от точки 1 до точки 2 (градусы).

**Форма вызова [`geod_gendirect`](../geo.lm2#L2176):**

```lm2
geo\geodesic\geod_gendirect(input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-668)

Источник: [geodesic.h:187](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L187) · [geodesic.h:225](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L225)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_gendirect](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L225)


<a id="method-capi_a095513452939bb2"></a>
## `geod_gendirectline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [out] — pointer на инициализируемый object. |
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lat1` | `double` | [in] Широта точки 1 (градусы). |
| `lon1` | `double` | [in] Долгота точки 1 (градусы). |
| `azi1` | `double` | [in] Азимут на точку 1 (градусы). |
| `flags` | `uint` | [in] либо ::GEOD_NOFLAGS, либо ::GEOD_ARCMODE для определения значения `s12_a12.`. |
| `s12_a12` | `double` | [in], если `flags` = ::GEOD_NOFLAGS, , то это расстояние от точки 1 до точки 2 (метры); если `flags` = ::GEOD_ARCMODE, it — длина дуги от точки 1 до точки 2 (градусы); оно может быть отрицательным. |
| `caps` | `uint` | [in] битовая комбинация значений ::geod_mask, определяющая возможности, которыми должен обладать object geod_geodesicline, т. е. какие количества могут быть возвращены при вызовах geod_position() и geod_genposition().  Эта function устанавливает точку 3 из geod_geodesicline в соответствие точке 2 прямой геодезической задачи.  См. geod_lineinit() для получения дополнительной информации. ******************************************************************** |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_gendirectline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned flags , double s12_a12 , unsigned caps )
```

Инициализируйте object geod_geodesicline с точки зрения прямой геодезической задачи, заданной либо расстоянием, либо длиной дуги.

**Нативный результат:** `void GEOD_DLL`.

**Форма вызова [`geod_gendirectline`](../geo.lm2#L2477):**

```lm2
geo\geodesic\geod_gendirectline(input_l input_g input_lat1 input_lon1 input_azi1 input_flags input_s12_a12 input_caps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-429)

Источник: [geodesic.h:381](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L381) · [geodesic.h:406](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L406)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_gendirectline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L406)


<a id="method-capi_526003efb9fc7595"></a>
## `geod_geninverse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lat1` | `double` | [in] Широта точки 1 (градусы). |
| `lon1` | `double` | [in] Долгота точки 1 (градусы). |
| `lat2` | `double` | [in] Широта точки 2 (градусы). |
| `lon2` | `double` | [in] Долгота точки 2 (градусы). |
| `ps12` | `@double` | [out] pointer расстояния от точки 1 до точки 2 (в метрах). |
| `pazi1` | `@double` | [out] pointer азимута на точку 1 (градусы). |
| `pazi2` | `@double` | [out] pointer на (прямой) азимут в точке 2 (градусы). |
| `pm12` | `@double` | [out] pointer на уменьшенную длину геодезической (метры). |
| `pM12` | `@double` | [out] pointer геодезического масштаба точки 2 относительно точки 1 (безразмерный). |
| `pM21` | `@double` | [out] pointer геодезического масштаба точки 1 относительно точки 2 (безразмерный). |
| `pS12` | `@double` | [out] pointer площади под геодезическими (метры <sup>2</sup>). |

**Тип результата LMX:** `double_GEOD_DLL`.

```c
double GEOD_DLL geod_geninverse ( const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , double * ps12 , double * pazi1 , double * pazi2 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )
```

Общий обратный геодезический расчет.

g должен быть инициализирован вызовом geod_init().  `lat1` , а lat2 должен находиться в диапазоне [-90°, 90°].  Любой из argument "return" `ps12` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.
********************************************************************

**Результат:** `a12` Длина дуги от точки 1 до точки 2 (градусы).

**Форма вызова [`geod_geninverse`](../geo.lm2#L2136):**

```lm2
geo\geodesic\geod_geninverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2 input_pm12 input_pM12 input_pM21 input_pS12)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1054](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1054)

Источник: [geodesic.h:276](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L276) · [geodesic.h:303](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L303)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_geninverse](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L303)


<a id="method-capi_d523970b980f6516"></a>
## `geod_genposition`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@const_struct_geod_geodesicline` | [in] — pointer на object geod_geodesicline, задающий геодезическую линию. |
| `flags` | `uint` | Битовая комбинация [in] ::geod_flags; `flags` & ::GEOD_ARCMODE определяет значение `s12_a12` и `flags` & ::GEOD_LONG_UNROLL "unrolls" `lon2`; , если `flags` & ::GEOD_ARCMODE 0, затем `l` должен быть инициализирован с помощью `caps` \|= ::GEOD_DISTANCE_IN.. |
| `s12_a12` | `double` | [in], если `flags` &:GEOD_ARCMODE равно 0, это расстояние от точки 1 до точки 2 (в метрах); в противном случае это длина дуги от точки 1 до точки 2 (градусы); оно может быть отрицательным. |
| `plat2` | `@double` | [out] pointer широты точки 2 (градусы). |
| `plon2` | `@double` | [out] pointer долготы точки 2 (градусы); требует, чтобы `l` был инициализирован с помощью `caps` \|= ::GEOD_LONGITUDE. |
| `pazi2` | `@double` | [out] pointer на (прямой) азимут в точке 2 (градусы). |
| `ps12` | `@double` | pointer [out] на расстояние от точки 1 до точки 2 (метры); требует, чтобы `l` был инициализирован с помощью `caps` \|= ::GEOD_DISTANCE. |
| `pm12` | `@double` | [out] pointer уменьшенной длины геодезической (метры); требует, чтобы `l` был инициализирован с помощью `caps` \|= ::GEOD_REDUCEDLENGTH. |
| `pM12` | `@double` | [out] pointer геодезического масштаба точки 2 относительно точки 1 (безразмерный); требует, чтобы `l` был инициализирован с помощью `caps` \|= ::GEOD_GEODESICSCALE. |
| `pM21` | `@double` | [out] pointer геодезического масштаба точки 1 относительно точки 2 (безразмерный); требует, чтобы `l` был инициализирован с помощью `caps` \|= ::GEOD_GEODESICSCALE. |
| `pS12` | `@double` | [out] pointer на область под геодезической линией (метры. <sup>2</sup>);  требует, чтобы `l` был инициализирован с помощью `caps` \|= ::GEOD_AREA. |

**Тип результата LMX:** `double_GEOD_DLL`.

```c
double GEOD_DLL geod_genposition ( const struct geod_geodesicline * l , unsigned flags , double s12_a12 , double * plat2 , double * plon2 , double * pazi2 , double * ps12 , double * pm12 , double * pM12 , double * pM21 , double * pS12 )
```

function общего положения.

l должен быть инициализирован вызовом geod_lineinit() с \e caps |= ::GEOD_DISTANCE_IN.  Возвращаемое значение `azi2` находится в диапазоне [-180°, 180°].  Любой из argument "return" `plat2` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.  Запрос значения, которое `l` не может вычислить, не является ошибкой; соответствующий argument не будет изменен.

При установленных bit `flags` и ::GEOD_LONG_UNROLL долгота равна "unrolled", так что величина `lon2` − `lon1` указывает, сколько раз и в каком смысле геодезическая окружает эллипсоид.

Пример: вычислите точки пути между JFK и сингапурским аэропортом Чанги с помощью geod_genposition().  В этом примере точки равномерно расположены по длине дуги (и, следовательно, только примерно одинаково по расстоянию).  Это быстрее, чем использование geod_position(), и будет уместно при рисовании пути на карте.
********************************************************************

**Результат:** `a12` Длина дуги от точки 1 до точки 2 (градусы).

**Пример из документации:**

```c
   struct geod_geodesic g;
   struct geod_geodesicline l;
   double lat[101], lon[101];
   int i;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_inverseline(&l, &g, 40.64, -73.78, 1.36, 103.99,
                    GEOD_LATITUDE | GEOD_LONGITUDE);
   for (i = 0; i <= 100; ++i) {
     geod_genposition(&l, GEOD_ARCMODE, i * l.a13 * 0.01,
                      lat + i, lon + i, 0, 0, 0, 0, 0, 0);
     printf("%.5f %.5f\n", lat[i], lon[i]);
   }
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`geod_genposition`](../geo.lm2#L2363):**

```lm2
geo\geodesic\geod_genposition(input_l input_flags input_s12_a12 input_plat2 input_plon2 input_pazi2 input_ps12 input_pm12 input_pM12 input_pM21 input_pS12)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-445)

Источник: [geodesic.h:486](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L486) · [geodesic.h:550](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L550)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_genposition](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L550)


<a id="method-capi_6d51b443b7581cfe"></a>
## `geod_gensetdistance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [in,out] — pointer на object geod_geodesicline. |
| `flags` | `uint` | [in] либо ::GEOD_NOFLAGS, либо ::GEOD_ARCMODE для определения значения `s13_a13.`. |
| `s13_a13` | `double` | [in], если `flags` = ::GEOD_NOFLAGS, , то это расстояние от точки 1 до точки 3 (метры); если `flags` = ::GEOD_ARCMODE, it – длина дуги от точки 1 до точки 3 (градусы); оно может быть отрицательным.  Если flags = ::GEOD_NOFLAGS, вызывается geod_setdistance().  Если flags = ::GEOD_ARCMODE, `s13` устанавливается только в том случае, если object geod_geodesicline был создан с помощью `caps` \|= ::GEOD_DISTANCE. ********************************************************************. |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_gensetdistance ( struct geod_geodesicline * l , unsigned flags , double s13_a13 )
```

Укажите положение точки 3 либо по расстоянию, либо по длине дуги.

**Нативный результат:** `void GEOD_DLL`.

**Форма вызова [`geod_gensetdistance`](../geo.lm2#L2519):**

```lm2
geo\geodesic\geod_gensetdistance(input_l input_flags input_s13_a13)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:655](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-655)

Источник: [geodesic.h:569](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L569) · [geodesic.h:584](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L584)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_gensetdistance](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L584)


<a id="method-capi_aa25a8704ef3bb24"></a>
## `geod_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@struct_geod_geodesic` | [out] — pointer на инициализируемый object. |
| `a` | `double` | [in] экваториальный радиус (метры). |
| `f` | `double` | [in] сплющивание. ******************************************************************** |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_init ( struct geod_geodesic * g , double a , double f )
```

Инициализируйте object geod_geodesic.

**Нативный результат:** `void GEOD_DLL`.

**Фрагмент исходного примера:**

```c
int main(void) {
  double a = 6378137, f = 1/298.257223563; /* WGS84 */
  double lat1, lon1, azi1, lat2, lon2, azi2, s12;
  struct geod_geodesic g;

  geod_init(&g, a, f);
  while (scanf("%lf %lf %lf %lf", &lat1, &lon1, &azi1, &s12) == 4) {
    geod_direct(&g, lat1, lon1, azi1, s12, &lat2, &lon2, &azi2);
    printf("%.15f %.15f %.15f\n", lat2, lon2, azi2);
  }
  return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Числовые строки в stdin; форматы аргументов описаны в комментарии исходника.

**Форма вызова [`geod_init`](../geo.lm2#L2378):**

```lm2
geo\geodesic\geod_init(input_g input_a input_f)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-302)

Источник: [geodesic.h:138](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L138) · [geodesic.h:145](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L145) · [direct.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/direct.c#L26)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_init](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L145)


<a id="method-capi_1ddf2392ac9cac68"></a>
## `geod_inverse`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lat1` | `double` | [in] Широта точки 1 (градусы). |
| `lon1` | `double` | [in] Долгота точки 1 (градусы). |
| `lat2` | `double` | [in] Широта точки 2 (градусы). |
| `lon2` | `double` | [in] Долгота точки 2 (градусы). |
| `ps12` | `@double` | [out] pointer расстояния от точки 1 до точки 2 (в метрах). |
| `pazi1` | `@double` | [out] pointer азимута на точку 1 (градусы). |
| `pazi2` | `@double` | [out] pointer на (прямой) азимут в точке 2 (градусы). |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_inverse ( const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , double * ps12 , double * pazi1 , double * pazi2 )
```

Решите обратную геодезическую задачу.

g должен быть инициализирован вызовом geod_init().  `lat1` , а lat2 должен находиться в диапазоне [-90°, 90°].  Возвращаемые значения azi1 и `azi2` находятся в диапазоне [-180°, 180°].
Любой из argument "return", `ps12` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.

Если какая-либо точка находится на полюсе, азимут определяется путем сохранения фиксированной долготы, записи `lat` = ±(90° − ε) и принятия предела ε → 0+.

Решение обратной задачи находится method Ньютона.  Если сходиться не удается (это маловероятно в геодезических приложениях, но случается для очень эксцентричных эллипсоидов), то для уточнения решения используется method деления пополам.

Пример, определим расстояние между JFK и сингапурским аэропортом Чанги:
********************************************************************

**Нативный результат:** `void GEOD_DLL`.

**Пример из документации:**

```c
   struct geod_geodesic g;
   double s12;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, 0, 0);
   printf("%.3f\n", s12);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Фрагмент исходного примера:**

```c
  double lat1, lon1, azi1, lat2, lon2, azi2, s12;
  struct geod_geodesic g;

  geod_init(&g, a, f);
  while (scanf("%lf %lf %lf %lf", &lat1, &lon1, &lat2, &lon2) == 4) {
    geod_inverse(&g, lat1, lon1, lat2, lon2, &s12, &azi1, &azi2);
    printf("%.15f %.15f %.10f\n", azi1, azi2, s12);
  }
  return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Числовые строки в stdin; форматы аргументов описаны в комментарии исходника.

**Форма вызова [`geod_inverse`](../geo.lm2#L2102):**

```lm2
geo\geodesic\geod_inverse(input_g input_lat1 input_lon1 input_lat2 input_lon2 input_ps12 input_pazi1 input_pazi2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1085](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1085)

Источник: [geodesic.h:233](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L233) · [geodesic.h:271](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L271) · [inverse.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/inverse.c#L28)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_inverse](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L271)


<a id="method-capi_ca37107106eb5591"></a>
## `geod_inverseline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [out] — pointer на инициализируемый object. |
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lat1` | `double` | [in] Широта точки 1 (градусы). |
| `lon1` | `double` | [in] Долгота точки 1 (градусы). |
| `lat2` | `double` | [in] Широта точки 2 (градусы). |
| `lon2` | `double` | [in] Долгота точки 2 (градусы). |
| `caps` | `uint` | [in] битовая комбинация значений ::geod_mask, определяющая возможности, которыми должен обладать object geod_geodesicline, т. е. какие количества могут быть возвращены при вызовах geod_position() и geod_genposition().  Эта function устанавливает точку 3 из geod_geodesicline в соответствие точке 2 обратной геодезической задачи.  См. geod_lineinit() для получения дополнительной информации. ******************************************************************** |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_inverseline ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double lat2 , double lon2 , unsigned caps )
```

Инициализируйте object geod_geodesicline с точки зрения обратной геодезической задачи.

**Нативный результат:** `void GEOD_DLL`.

**Форма вызова [`geod_inverseline`](../geo.lm2#L2446):**

```lm2
geo\geodesic\geod_inverseline(input_l input_g input_lat1 input_lon1 input_lat2 input_lon2 input_caps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1068)

Источник: [geodesic.h:412](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L412) · [geodesic.h:432](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L432)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_inverseline](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L432)


<a id="method-capi_7596259e58406e18"></a>
## `geod_lineinit`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [out] — pointer на инициализируемый object. |
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lat1` | `double` | [in] Широта точки 1 (градусы). |
| `lon1` | `double` | [in] Долгота точки 1 (градусы). |
| `azi1` | `double` | [in] Азимут на точку 1 (градусы). |
| `caps` | `uint` | [in] битовая комбинация значений ::geod_mask, определяющая возможности, которыми должен обладать object geod_geodesicline, т. е. какие количества могут быть возвращены при вызовах geod_position() и geod_genposition(). |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_lineinit ( struct geod_geodesicline * l , const struct geod_geodesic * g , double lat1 , double lon1 , double azi1 , unsigned caps )
```

Инициализируйте object geod_geodesicline.

g должен быть инициализирован вызовом geod_init().  `lat1`
 и должен находиться в диапазоне [-90°, 90°].

Значения ::geod_mask:
- `caps` |= ::GEOD_LATITUDE  для широты `lat2`; это добавляется автоматически,
- `caps` |= ::GEOD_LONGITUDE  для широты `lon2`,
- `caps` |= ::GEOD_AZIMUTH  для широты `azi2`; это добавляется автоматически,
- `caps` |= ::GEOD_DISTANCE  для расстояния `s12`,
- `caps` |= ::GEOD_REDUCEDLENGTH  для уменьшенной длины `m12`,
- `caps` |= ::GEOD_GEODESICSCALE  для геодезических масштабов `M12` и `M21`,
- `caps` |= ::GEOD_AREA  для площади `S12`,
- `caps` |= ::GEOD_DISTANCE_IN  позволяет задавать длину геодезической в единицах `s12`; без этой возможности длину можно указать только в единицах длины дуги.
.
Значение `caps` = 0  рассматривается как ::GEOD_LATITUDE | ::GEOD_LONGITUDE |
::GEOD_AZIMUTH | ::GEOD_DISTANCE_IN ( для поддержки решения прямой задачи "standard").

При инициализации этой function точка 3 не определена (l->s13 = l->a13 = NaN).
********************************************************************

**Нативный результат:** `void GEOD_DLL`.

**Форма вызова [`geod_lineinit`](../geo.lm2#L2500):**

```lm2
geo\geodesic\geod_lineinit(input_l input_g input_lat1 input_lon1 input_azi1 input_caps)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-419)

Источник: [geodesic.h:310](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L310) · [geodesic.h:349](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L349)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_lineinit](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L349)


<a id="method-capi_27244952222eeab7"></a>
## `geod_polygon_addedge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `p` | `@struct_geod_polygon` | [in,out] — pointer на object geod_polygon, задающий многоугольник. |
| `azi` | `double` | [in] Азимут в текущей точке (градусы). |
| `s` | `double` | [in] Расстояние от текущей точки до следующей точки (метры). |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygon_addedge ( const struct geod_geodesic * g , struct geod_polygon * p , double azi , double s )
```

Добавьте ребро к многоугольнику или полилинии.

g и `p` должны быть инициализированы вызовами geod_init() и geod_polygon_init() соответственно.  Один и тот же `g` должен использоваться для всех точек и ребер многоугольника.  Это ничего не дает, если еще не добавлено ни одного балла.  field `lat` и `lon` в `p` указывают местоположение новой vertex.
********************************************************************

**Нативный результат:** `void GEOD_DLL`.

**Форма вызова [`geod_polygon_addedge`](../geo.lm2#L2284):**

```lm2
geo\geodesic\geod_polygon_addedge(input_g input_p input_azi input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1847)

Источник: [geodesic.h:637](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L637) · [geodesic.h:653](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L653)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_addedge](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L653)


<a id="method-capi_80429e3911b491b0"></a>
## `geod_polygon_addpoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `p` | `@struct_geod_polygon` | [in,out] — pointer на object geod_polygon, задающий многоугольник. |
| `lat` | `double` | [in] широта точки (градусы). |
| `lon` | `double` | [in] долгота точки (градусы). |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygon_addpoint ( const struct geod_geodesic * g , struct geod_polygon * p , double lat , double lon )
```

Добавьте точку к многоугольнику или полилинии.

g и `p` должны быть инициализированы вызовами geod_init() и geod_polygon_init() соответственно.  Один и тот же `g` должен использоваться для всех точек и ребер многоугольника.  `lat` должен находиться в диапазоне [-90°, 90°].

Пример использования этой function приведен в документации к geod_polygon_compute().
********************************************************************

**Нативный результат:** `void GEOD_DLL`.

**Фрагмент исходного примера:**

```c
  struct geod_polygon p;
  geod_init(&g, a, f);
  geod_polygon_init(&p, 0);

  while (scanf("%lf %lf", &lat, &lon) == 2)
    geod_polygon_addpoint(&g, &p, lat, lon);
  n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
  printf("%d %.8f %.3f\n", n, P, A);
  return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Числовые строки в stdin; форматы аргументов описаны в комментарии исходника.

**Форма вызова [`geod_polygon_addpoint`](../geo.lm2#L2300):**

```lm2
geo\geodesic\geod_polygon_addpoint(input_g input_p input_lat input_lon)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1826)

Источник: [geodesic.h:615](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L615) · [geodesic.h:633](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L633) · [planimeter.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/planimeter.c#L33)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_addpoint](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L633)


<a id="method-capi_d7459d3e8916986e"></a>
## `geod_polygon_clear`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_geod_polygon` | [in,out] — pointer на очищаемый object. ******************************************************************** |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygon_clear ( struct geod_polygon * p )
```

Очистите многоугольник, позволяя начать новый многоугольник.

**Нативный результат:** `void GEOD_DLL`.

**Форма вызова [`geod_polygon_clear`](../geo.lm2#L2551):**

```lm2
geo\geodesic\geod_polygon_clear(input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1819)

Источник: [geodesic.h:608](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L608) · [geodesic.h:613](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L613)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_clear](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L613)


<a id="method-capi_3b3aaeb3065dffda"></a>
## `geod_polygon_compute`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `p` | `@const_struct_geod_polygon` | [in] — pointer на object geod_polygon, задающий многоугольник. |
| `reverse` | `int` | [in], если ненулевое значение, то обход по часовой стрелке (а не против часовой стрелки) считается положительной областью. |
| `sign` | `int` | [in], если не ноль, возвращает результат со знаком для площади, если многоугольник пересекается в направлении "wrong", вместо возврата площади для остальной части Земли. |
| `pA` | `@double` | [out] pointer на площадь многоугольника (meters<sup>2</sup>); устанавливается только в том случае, если `polyline` не равен нулю при вызове geod_polygon_init(). |
| `pP` | `@double` | [out] pointer на периметр многоугольника или длину ломаной линии (в метрах). |

**Тип результата LMX:** `unsigned_GEOD_DLL`.

```c
unsigned GEOD_DLL geod_polygon_compute ( const struct geod_geodesic * g , const struct geod_polygon * p , int reverse , int sign , double * pA , double * pP )
```

Возвращает результаты для многоугольника.

pA или `pP` на ноль, если вы не хотите, чтобы возвращалось соответствующее количество.

После этого вызова к многоугольнику можно добавить больше точек.

Пример: вычислите периметр и площадь геодезического треугольника с vertex (0°N,0°E), (0°N,90°E), (90°N,0°E).
********************************************************************

**Результат:** количество очков.

Площадь и периметр суммируются с точностью, в два раза превышающей стандартную точность с плавающей запятой, чтобы предотвратить потерю точности при работе с многосторонними многоугольниками.  Допускаются полигоны произвольной сложности.  В случае самопересекающихся полигонов площадь накапливается "algebraically", например, площади петель 2 в полигоне-фигуре 8 частично сокращаются.
Нет необходимости "close" многоугольника, повторяя первую vertex.  Установить

**Пример из документации:**

```c
   double A, P;
   int n;
   struct geod_geodesic g;
   struct geod_polygon p;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_polygon_init(&p, 0);

   geod_polygon_addpoint(&g, &p,  0,  0);
   geod_polygon_addpoint(&g, &p,  0, 90);
   geod_polygon_addpoint(&g, &p, 90,  0);
   n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
   printf("%d %.8f %.3f\n", n, P, A);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Фрагмент исходного примера:**

```c
  geod_init(&g, a, f);
  geod_polygon_init(&p, 0);

  while (scanf("%lf %lf", &lat, &lon) == 2)
    geod_polygon_addpoint(&g, &p, lat, lon);
  n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
  printf("%d %.8f %.3f\n", n, P, A);
  return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Числовые строки в stdin; форматы аргументов описаны в комментарии исходника.

**Форма вызова [`geod_polygon_compute`](../geo.lm2#L2267):**

```lm2
geo\geodesic\geod_polygon_compute(input_g input_p input_reverse input_sign input_pA input_pP)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1868)

Источник: [geodesic.h:657](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L657) · [geodesic.h:702](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L702) · [planimeter.c:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/planimeter.c#L34)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_compute](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L702)


<a id="method-capi_8080e962e56ab2a9"></a>
## `geod_polygon_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `p` | `@struct_geod_polygon` | [out] — pointer на инициализируемый object. |
| `polylinep` | `int` | [in] ненулевое значение, если вместо многоугольника используется ломаная линия.  Если `polylinep` равен нулю, то последовательность vertex и ребер, добавленная с помощью geod_polygon_addpoint() и geod_polygon_addedge(), определяет многоугольник, а периметр и площадь возвращаются с помощью geod_polygon_compute().  Если \e полилиния не равна нулю, то vertex и ребра определяют ломаную линию, и geod_polygon_compute() возвращает только периметр.  Площадь и периметр суммируются с точностью, в два раза превышающей стандартную точность с плавающей запятой, чтобы предотвратить потерю точности при работе с многосторонними многоугольниками.  В любой момент вы можете запросить периметр и площадь на данный момент.  Пример использования этой function приведен в документации к geod_polygon_compute(). ******************************************************************** |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygon_init ( struct geod_polygon * p , int polylinep )
```

Инициализируйте object geod_polygon.

**Нативный результат:** `void GEOD_DLL`.

**Фрагмент исходного примера:**

```c
  double lat, lon, A, P;
  int n;
  struct geod_geodesic g;
  struct geod_polygon p;
  geod_init(&g, a, f);
  geod_polygon_init(&p, 0);

  while (scanf("%lf %lf", &lat, &lon) == 2)
    geod_polygon_addpoint(&g, &p, lat, lon);
  n = geod_polygon_compute(&g, &p, 0, 1, &A, &P);
  printf("%d %.8f %.3f\n", n, P, A);
  return 0;
}
```

Фрагмент исходной программы использования библиотеки; подключаемые заголовки, инициализация, освобождение ресурсов и вспомогательные файлы приведены в полном исходнике. Лицензия: MIT. Пример не запускался (NOT_RUN). Условия запуска: Числовые строки в stdin; форматы аргументов описаны в комментарии исходника.

**Форма вызова [`geod_polygon_init`](../geo.lm2#L2539):**

```lm2
geo\geodesic\geod_polygon_init(input_p input_polylinep)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1814)

Источник: [geodesic.h:587](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L587) · [geodesic.h:606](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L606) · [planimeter.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/geodesic/tools/planimeter.c#L30)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_init](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L606)


<a id="method-capi_9f42006a5ac78ac8"></a>
## `geod_polygon_testedge`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `p` | `@const_struct_geod_polygon` | [in] — pointer на object geod_polygon, задающий многоугольник. |
| `azi` | `double` | [in] Азимут в текущей точке (градусы). |
| `s` | `double` | [in] Расстояние от текущей точки до конечной контрольной точки (метры). |
| `reverse` | `int` | [in], если ненулевое значение, то обход по часовой стрелке (а не против часовой стрелки) считается положительной областью. |
| `sign` | `int` | [in], если не ноль, возвращает результат со знаком для площади, если многоугольник пересекается в направлении "wrong", вместо возврата площади для остальной части Земли. |
| `pA` | `@double` | [out] pointer на площадь многоугольника (meters<sup>2</sup>); устанавливается только в том случае, если `polyline` не равен нулю при вызове geod_polygon_init(). |
| `pP` | `@double` | [out] pointer на периметр многоугольника или длину ломаной линии (в метрах). |

**Тип результата LMX:** `unsigned_GEOD_DLL`.

```c
unsigned GEOD_DLL geod_polygon_testedge ( const struct geod_geodesic * g , const struct geod_polygon * p , double azi , double s , int reverse , int sign , double * pA , double * pP )
```

Возвращает результаты, предполагая, что предварительная конечная контрольная точка добавлена через азимут и расстояние; однако данные для контрольной точки не сохраняются. Это позволяет вам сообщать о текущих результатах по периметру и площади при перемещении пользователем курсора мыши. Для накопления данных для контрольной точки используется обычная арифметика с плавающей запятой; таким образом, возвращаемые площадь и периметр менее точны, чем при использовании geod_polygon_addedge() и geod_polygon_compute().

**Результат:** количество очков.
********************************************************************

**Форма вызова [`geod_polygon_testedge`](../geo.lm2#L2207):**

```lm2
geo\geodesic\geod_polygon_testedge(input_g input_p input_azi input_s input_reverse input_sign input_pA input_pP)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1932)

Источник: [geodesic.h:739](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L739) · [geodesic.h:764](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L764)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_testedge](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L764)


<a id="method-capi_b1ad9400e99ac427"></a>
## `geod_polygon_testpoint`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `p` | `@const_struct_geod_polygon` | [in] — pointer на object geod_polygon, задающий многоугольник. |
| `lat` | `double` | [in] широта контрольной точки (градусы). |
| `lon` | `double` | [in] долгота контрольной точки (градусы). |
| `reverse` | `int` | [in], если ненулевое значение, то обход по часовой стрелке (а не против часовой стрелки) считается положительной областью. |
| `sign` | `int` | [in], если не ноль, возвращает результат со знаком для площади, если многоугольник пересекается в направлении "wrong", вместо возврата площади для остальной части Земли. |
| `pA` | `@double` | [out] pointer на площадь многоугольника (meters<sup>2</sup>); устанавливается только в том случае, если `polyline` не равен нулю при вызове geod_polygon_init(). |
| `pP` | `@double` | [out] pointer на периметр многоугольника или длину ломаной линии (в метрах). |

**Тип результата LMX:** `unsigned_GEOD_DLL`.

```c
unsigned GEOD_DLL geod_polygon_testpoint ( const struct geod_geodesic * g , const struct geod_polygon * p , double lat , double lon , int reverse , int sign , double * pA , double * pP )
```

Возвращает результаты, предполагая, что добавлена предварительная финальная контрольная точка; однако данные для контрольной точки не сохраняются. Это позволяет вам сообщать о текущих результатах по периметру и площади при перемещении пользователем курсора мыши. Для накопления данных для контрольной точки используется обычная арифметика с плавающей запятой; таким образом, возвращаемые площадь и периметр менее точны, чем при использовании geod_polygon_addpoint() и geod_polygon_compute().

широта должна находиться в диапазоне [−90°, 90°].
********************************************************************

**Результат:** количество очков.

**Форма вызова [`geod_polygon_testpoint`](../geo.lm2#L2238):**

```lm2
geo\geodesic\geod_polygon_testpoint(input_g input_p input_lat input_lon input_reverse input_sign input_pA input_pP)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1893)

Источник: [geodesic.h:707](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L707) · [geodesic.h:733](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L733)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygon_testpoint](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L733)


<a id="method-capi_5d48fa951877e053"></a>
## `geod_polygonarea`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `g` | `@const_struct_geod_geodesic` | [in] — pointer на object geod_geodesic, задающий эллипсоид. |
| `lats` | `double_array_parameter` | [in] array широт vertex многоугольника (градусы). |
| `lons` | `double_array_parameter` | [in] array долгот vertex многоугольника (градусы). |
| `n` | `int` | [in] количество vertex. |
| `pA` | `@double` | [out] pointer площади многоугольника (метры<sup>2</sup>). |
| `pP` | `@double` | [out] pointer периметра многоугольника (метры). |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_polygonarea ( const struct geod_geodesic * g , double lats [ ] , double lons [ ] , int n , double * pA , double * pP )
```

Простой интерфейс для вычисления площади геодезического многоугольника.

лат должен находиться в диапазоне [−90°, 90°].

Допускаются полигоны произвольной сложности.  В случае самопересечения полигонов площадь суммируется "algebraically", например, площади петель 2 в полигоне «фигура-8» частично сокращаются.  Нет необходимости "close" многоугольника, повторяя первую vertex.  Возвращенная область подписывается, при этом обход против часовой стрелки считается положительным.

Пример, вычислите площадь Антарктиды:
********************************************************************

**Нативный результат:** `void GEOD_DLL`.

**Пример из документации:**

```c
   double
     lats[] = {-72.9, -71.9, -74.9, -74.3, -77.5, -77.4, -71.7, -65.9, -65.7,
               -66.6, -66.9, -69.8, -70.0, -71.0, -77.3, -77.9, -74.7},
     lons[] = {-74, -102, -102, -131, -163, 163, 172, 140, 113,
                88, 59, 25, -4, -14, -33, -46, -61};
   struct geod_geodesic g;
   double A, P;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_polygonarea(&g, lats, lons, (sizeof lats) / (sizeof lats[0]), &A, &P);
   printf("%.0f %.2f\n", A, P);
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`geod_polygonarea`](../geo.lm2#L2053):**

```lm2
geo\geodesic\geod_polygonarea(input_g input_lats input_lons input_n input_pA input_pP)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:1974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-1974)

Источник: [geodesic.h:770](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L770) · [geodesic.h:803](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L803)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_polygonarea](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L803)


<a id="method-capi_d166686d72f355ea"></a>
## `geod_position`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@const_struct_geod_geodesicline` | [in] — pointer на object geod_geodesicline, задающий геодезическую линию. |
| `s12` | `double` | [in] расстояние от точки 1 до точки 2 (метры); оно может быть отрицательным. |
| `plat2` | `@double` | [out] pointer широты точки 2 (градусы). |
| `plon2` | `@double` | [out] pointer долготы точки 2 (градусы); требует, чтобы `l` был инициализирован с помощью `caps` \|= ::GEOD_LONGITUDE. |
| `pazi2` | `@double` | [out] pointer на (прямой) азимут в точке 2 (градусы). |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_position ( const struct geod_geodesicline * l , double s12 , double * plat2 , double * plon2 , double * pazi2 )
```

Вычислите положение по geod_geodesicline.

l должен быть инициализирован вызовом, например, geod_lineinit(), `caps` |= ::GEOD_DISTANCE_IN ( или `caps` = 0).  . Возвращаемые значения \e lon2 и `azi2` находятся в диапазоне [-180°, 180°].
Любой из argument "return" `plat2` и т. д. можно заменить на 0, если вам не нужно вычислять некоторые величины.

Пример: вычислите точки пути между JFK и сингапурским аэропортом Чанги по пути "obvious" с помощью geod_direct():
Более быстрый способ использования geod_position():
********************************************************************

**Нативный результат:** `void GEOD_DLL`.

**Пример из документации:**

```c
   struct geod_geodesic g;
   double s12, azi1, lat[101], lon[101];
   int i;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_inverse(&g, 40.64, -73.78, 1.36, 103.99, &s12, &azi1, 0);
   for (i = 0; i < 101; ++i) {
     geod_direct(&g, 40.64, -73.78, azi1, i * s12 * 0.01, lat + i, lon + i, 0);
     printf("%.5f %.5f\n", lat[i], lon[i]);
   }
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Пример из документации:**

```c
   struct geod_geodesic g;
   struct geod_geodesicline l;
   double lat[101], lon[101];
   int i;
   geod_init(&g, 6378137, 1/298.257223563);
   geod_inverseline(&l, &g, 40.64, -73.78, 1.36, 103.99, 0);
   for (i = 0; i <= 100; ++i) {
     geod_position(&l, i * l.s13 * 0.01, lat + i, lon + i, 0);
     printf("%.5f %.5f\n", lat[i], lon[i]);
   }
```

Пример из документации закреплённой версии исходников; здесь не запускался.

**Форма вызова [`geod_position`](../geo.lm2#L2321):**

```lm2
geo\geodesic\geod_position(input_l input_s12 input_plat2 input_plon2 input_pazi2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-662)

Источник: [geodesic.h:438](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L438) · [geodesic.h:483](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L483)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_position](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L483)


<a id="method-capi_9ede2e257a1b2a28"></a>
## `geod_setdistance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `l` | `@struct_geod_geodesicline` | [in,out] — pointer на object geod_geodesicline. |
| `s13` | `double` | [in] расстояние от точки 1 до точки 3 (метры); оно может быть отрицательным.  Это полезно только в том случае, если object geod_geodesicline был создан с помощью `caps` \|= ::GEOD_DISTANCE_IN. ********************************************************************. |

**Тип результата LMX:** `void_GEOD_DLL`.

```c
void GEOD_DLL geod_setdistance ( struct geod_geodesicline * l , double s13 )
```

Укажите положение точки 3 с точки зрения расстояния.

**Нативный результат:** `void GEOD_DLL`.

**Форма вызова [`geod_setdistance`](../geo.lm2#L2393):**

```lm2
geo\geodesic\geod_setdistance(input_l input_s13)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [geodesic.c:643](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgeodesic%2Fsrc%2Fgeodesic.c&lang=ru#line-643)

Источник: [geodesic.h:557](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L557) · [geodesic.h:567](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L567)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Геодезические на эллипсоиде](https://ru.wikipedia.org/wiki/%D0%93%D0%B5%D0%BE%D0%B4%D0%B5%D0%B7%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B8%D0%B5_%D0%BD%D0%B0_%D1%8D%D0%BB%D0%BB%D0%B8%D0%BF%D1%81%D0%BE%D0%B8%D0%B4%D0%B5) · [Репозиторий: geodesic: geod_setdistance](https://github.com/geographiclib/geographiclib-c/blob/321c9a61359661fc2afa650dc888f5b1f5652443/src/geodesic.h#L567)
