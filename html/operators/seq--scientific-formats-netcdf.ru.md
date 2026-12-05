# netCDF

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)

Группа: `seq`.

<a id="library-scientific-formats-netcdf"></a>
## netCDF

Научные массивы используют целочисленные ID файлов, размерностей и именованных переменных. C-ошибки возвращаются знаковыми кодами состояния.

[Справка библиотеки](../../docs/core_catalog/bindings/scientific_formats_netcdf.help.lmx) · [Адаптеры LMX](../../docs/core_catalog/bindings/scientific_formats_netcdf.lm3) · [Каталог операций](../../docs/core_catalog/catalog/scientific_formats_netcdf.lmx)

### Операции

В первом столбце указан путь из каталога; сигнатура описывает интерфейс C.

| Операция | Краткая справка и сигнатура C |
| --- | --- |
| [`seq\ncproplistadd`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L104) | `OPTEXPORT int ncproplistadd ( NCproplist * plist , const char * key , uintptr_t value )` |
| [`seq\ncproplistaddbytes`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L108) | `OPTEXPORT int ncproplistaddbytes ( NCproplist * plist , const char * key , void * value , uintptr_t size )` |
| [`seq\ncproplistaddstring`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L105) | `OPTEXPORT int ncproplistaddstring ( NCproplist * plist , const char * key , const char * str )` |
| [`seq\ncproplistaddx`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L111) | `OPTEXPORT int ncproplistaddx ( NCproplist * plist , const char * key , void * value , uintptr_t size , uintptr_t userdata , NCPtypefcn typefcn )` |
| [`seq\ncproplistclone`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L114) | `OPTEXPORT int ncproplistclone ( const NCproplist * src , NCproplist * clone )` |
| [`seq\ncproplistfree`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L101) | `OPTEXPORT int ncproplistfree ( NCproplist * )` |
| [`seq\ncproplistget`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L120) | `OPTEXPORT int ncproplistget ( const NCproplist * , const char * key , uintptr_t * datap , uintptr_t * sizep )` |
| [`seq\ncproplistith`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L128) | `OPTEXPORT int ncproplistith ( const NCproplist * , size_t i , char * const * keyp , uintptr_t const * valuep , uintptr_t * sizep )` |
| [`seq\ncproplistnew`](../../third_party/lmx_c99_compact/vendor/netcdf/include/ncproplist.h#L100) | `OPTEXPORT NCproplist * ncproplistnew ( void )` |

[Все группы операторов](../operators.ru.md) · [Последовательности](seq.ru.md)
