# Astronomical calculations

[All operator groups](../operators.en.md)

Group: `astro`.

<a id="library-science-extra-erfa"></a>
## erfa

Astronomical reference algorithms, including normalization of angles into standard ranges.

[Library help](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/science_extra_erfa.lm3) · [Operation catalog](../../docs/core_catalog/catalog/science_extra_erfa.lmx)

### Example

Normalize -0.1 radians into the interval from zero inclusive to 2*pi exclusive.

```lmx
Examples:
    usage:
        double: a -0.1
        return: double
        run:
            return: C99Direct_capi_d75e5c4f7bf302fb\invoke(a := a)
```

Expected value used by the example check: `6.183185307179587`.

[Example, result check and source references](../../docs/core_catalog/bindings/science_extra_erfa.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

#### `erfa/src/erfa.h`

| Operation | Reference and C signature |
| --- | --- |
| [`astro\eraA2af`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L443) | `void eraA2af ( int ndp , double angle , char * sign , int idmsf [ 4 ] )` |
| [`astro\eraA2tf`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L444) | `void eraA2tf ( int ndp , double angle , char * sign , int ihmsf [ 4 ] )` |
| [`astro\eraAb`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L61) | `void eraAb ( double pnat [ 3 ] , double v [ 3 ] , double s , double bm1 , double ppr [ 3 ] )` |
| [`astro\eraAe2hd`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L424) | `void eraAe2hd ( double az , double el , double phi , double * ha , double * dec )` |
| [`astro\eraAf2a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L445) | `int eraAf2a ( char s , int ideg , int iamin , double asec , double * rad )` |
| [`astro\eraAnp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L446) | `double eraAnp ( double a )` |
| [`astro\eraAnpm`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L447) | `double eraAnpm ( double a )` |
| [`astro\eraApcg`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L63) | `void eraApcg ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )` |
| [`astro\eraApcg13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L66) | `void eraApcg13 ( double date1 , double date2 , eraASTROM * astrom )` |
| [`astro\eraApci`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L67) | `void eraApci ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , double x , double y , double s , eraASTROM * astrom )` |
| [`astro\eraApci13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L71) | `void eraApci13 ( double date1 , double date2 , eraASTROM * astrom , double * eo )` |
| [`astro\eraApco`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L73) | `void eraApco ( double date1 , double date2 , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , double x , double y , double s , double theta , double elong , double phi , double hm , double xp , double yp , double sp , double refa , double refb , eraASTROM * astrom )` |
| [`astro\eraApco13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L80) | `int eraApco13 ( double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , eraASTROM * astrom , double * eo )` |
| [`astro\eraApcs`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L84) | `void eraApcs ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , double ebpv [ 2 ] [ 3 ] , double ehp [ 3 ] , eraASTROM * astrom )` |
| [`astro\eraApcs13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L87) | `void eraApcs13 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] , eraASTROM * astrom )` |
| [`astro\eraAper`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L89) | `void eraAper ( double theta , eraASTROM * astrom )` |
| [`astro\eraAper13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L90) | `void eraAper13 ( double ut11 , double ut12 , eraASTROM * astrom )` |
| [`astro\eraApio`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L91) | `void eraApio ( double sp , double theta , double elong , double phi , double hm , double xp , double yp , double refa , double refb , eraASTROM * astrom )` |
| [`astro\eraApio13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L95) | `int eraApio13 ( double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , eraASTROM * astrom )` |
| [`astro\eraAtcc13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L99) | `void eraAtcc13 ( double rc , double dc , double pr , double pd , double px , double rv , double date1 , double date2 , double * ra , double * da )` |
| [`astro\eraAtccq`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L103) | `void eraAtccq ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , double * ra , double * da )` |
| [`astro\eraAtci13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L106) | `void eraAtci13 ( double rc , double dc , double pr , double pd , double px , double rv , double date1 , double date2 , double * ri , double * di , double * eo )` |
| [`astro\eraAtciq`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L110) | `void eraAtciq ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , double * ri , double * di )` |
| [`astro\eraAtciqn`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L113) | `void eraAtciqn ( double rc , double dc , double pr , double pd , double px , double rv , eraASTROM * astrom , int n , eraLDBODY b [ ] , double * ri , double * di )` |
| [`astro\eraAtciqz`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L116) | `void eraAtciqz ( double rc , double dc , eraASTROM * astrom , double * ri , double * di )` |
| [`astro\eraAtco13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L118) | `int eraAtco13 ( double rc , double dc , double pr , double pd , double px , double rv , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * aob , double * zob , double * hob , double * dob , double * rob , double * eo )` |
| [`astro\eraAtic13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L125) | `void eraAtic13 ( double ri , double di , double date1 , double date2 , double * rc , double * dc , double * eo )` |
| [`astro\eraAticq`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L128) | `void eraAticq ( double ri , double di , eraASTROM * astrom , double * rc , double * dc )` |
| [`astro\eraAticqn`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L130) | `void eraAticqn ( double ri , double di , eraASTROM * astrom , int n , eraLDBODY b [ ] , double * rc , double * dc )` |
| [`astro\eraAtio13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L132) | `int eraAtio13 ( double ri , double di , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * aob , double * zob , double * hob , double * dob , double * rob )` |
| [`astro\eraAtioq`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L138) | `void eraAtioq ( double ri , double di , eraASTROM * astrom , double * aob , double * zob , double * hob , double * dob , double * rob )` |
| [`astro\eraAtoc13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L141) | `int eraAtoc13 ( const char * type , double ob1 , double ob2 , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * rc , double * dc )` |
| [`astro\eraAtoi13`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L146) | `int eraAtoi13 ( const char * type , double ob1 , double ob2 , double utc1 , double utc2 , double dut1 , double elong , double phi , double hm , double xp , double yp , double phpa , double tc , double rh , double wl , double * ri , double * di )` |
| [`astro\eraAtoiq`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L151) | `void eraAtoiq ( const char * type , double ob1 , double ob2 , eraASTROM * astrom , double * ri , double * di )` |
| [`astro\eraBi00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L195) | `void eraBi00 ( double * dpsibi , double * depsbi , double * dra )` |
| [`astro\eraBp00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L196) | `void eraBp00 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )` |
| [`astro\eraBp06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L198) | `void eraBp06 ( double date1 , double date2 , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] )` |
| [`astro\eraBpn2xy`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L200) | `void eraBpn2xy ( double rbpn [ 3 ] [ 3 ] , double * x , double * y )` |
| [`astro\eraC2i00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L201) | `void eraC2i00a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )` |
| [`astro\eraC2i00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L202) | `void eraC2i00b ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )` |
| [`astro\eraC2i06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L203) | `void eraC2i06a ( double date1 , double date2 , double rc2i [ 3 ] [ 3 ] )` |
| [`astro\eraC2ibpn`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L204) | `void eraC2ibpn ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] , double rc2i [ 3 ] [ 3 ] )` |
| [`astro\eraC2ixy`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L206) | `void eraC2ixy ( double date1 , double date2 , double x , double y , double rc2i [ 3 ] [ 3 ] )` |
| [`astro\eraC2ixys`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L208) | `void eraC2ixys ( double x , double y , double s , double rc2i [ 3 ] [ 3 ] )` |
| [`astro\eraC2s`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L491) | `void eraC2s ( double p [ 3 ] , double * theta , double * phi )` |
| [`astro\eraC2t00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L209) | `void eraC2t00a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )` |
| [`astro\eraC2t00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L211) | `void eraC2t00b ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )` |
| [`astro\eraC2t06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L213) | `void eraC2t06a ( double tta , double ttb , double uta , double utb , double xp , double yp , double rc2t [ 3 ] [ 3 ] )` |
| [`astro\eraC2tcio`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L215) | `void eraC2tcio ( double rc2i [ 3 ] [ 3 ] , double era , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )` |
| [`astro\eraC2teqx`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L217) | `void eraC2teqx ( double rbpn [ 3 ] [ 3 ] , double gst , double rpom [ 3 ] [ 3 ] , double rc2t [ 3 ] [ 3 ] )` |
| [`astro\eraC2tpe`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L219) | `void eraC2tpe ( double tta , double ttb , double uta , double utb , double dpsi , double deps , double xp , double yp , double rc2t [ 3 ] [ 3 ] )` |
| [`astro\eraC2txy`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L222) | `void eraC2txy ( double tta , double ttb , double uta , double utb , double x , double y , double xp , double yp , double rc2t [ 3 ] [ 3 ] )` |
| [`astro\eraCal2jd`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L51) | `int eraCal2jd ( int iy , int im , int id , double * djm0 , double * djm )` |
| [`astro\eraCp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L458) | `void eraCp ( double p [ 3 ] , double c [ 3 ] )` |
| [`astro\eraCpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L459) | `void eraCpv ( double pv [ 2 ] [ 3 ] , double c [ 2 ] [ 3 ] )` |
| [`astro\eraCr`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L460) | `void eraCr ( double r [ 3 ] [ 3 ] , double c [ 3 ] [ 3 ] )` |
| [`astro\eraD2dtf`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L391) | `int eraD2dtf ( const char * scale , int ndp , double d1 , double d2 , int * iy , int * im , int * id , int ihmsf [ 4 ] )` |
| [`astro\eraD2tf`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L448) | `void eraD2tf ( int ndp , double days , char * sign , int ihmsf [ 4 ] )` |
| [`astro\eraDat`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L393) | `int eraDat ( int iy , int im , int id , double fd , double * deltat )` |
| [`astro\eraDtdb`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L394) | `double eraDtdb ( double date1 , double date2 , double ut , double elong , double u , double v )` |
| [`astro\eraDtf2d`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L396) | `int eraDtf2d ( const char * scale , int iy , int im , int id , int ihr , int imn , double sec , double * d1 , double * d2 )` |
| [`astro\eraEceq06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L366) | `void eraEceq06 ( double date1 , double date2 , double dl , double db , double * dr , double * dd )` |
| [`astro\eraEcm06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L368) | `void eraEcm06 ( double date1 , double date2 , double rm [ 3 ] [ 3 ] )` |
| [`astro\eraEe00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L304) | `double eraEe00 ( double date1 , double date2 , double epsa , double dpsi )` |
| [`astro\eraEe00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L305) | `double eraEe00a ( double date1 , double date2 )` |
| [`astro\eraEe00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L306) | `double eraEe00b ( double date1 , double date2 )` |
| [`astro\eraEe06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L307) | `double eraEe06a ( double date1 , double date2 )` |
| [`astro\eraEect00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L308) | `double eraEect00 ( double date1 , double date2 )` |
| [`astro\eraEform`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L380) | `int eraEform ( int n , double * a , double * f )` |
| [`astro\eraEo06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L225) | `double eraEo06a ( double date1 , double date2 )` |
| [`astro\eraEors`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L226) | `double eraEors ( double rnpb [ 3 ] [ 3 ] , double s )` |
| [`astro\eraEpb`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L52) | `double eraEpb ( double dj1 , double dj2 )` |
| [`astro\eraEpb2jd`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L53) | `void eraEpb2jd ( double epb , double * djm0 , double * djm )` |
| [`astro\eraEpj`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L54) | `double eraEpj ( double dj1 , double dj2 )` |
| [`astro\eraEpj2jd`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L55) | `void eraEpj2jd ( double epj , double * djm0 , double * djm )` |
| [`astro\eraEpv00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L173) | `int eraEpv00 ( double date1 , double date2 , double pvh [ 2 ] [ 3 ] , double pvb [ 2 ] [ 3 ] )` |
| [`astro\eraEqec06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L369) | `void eraEqec06 ( double date1 , double date2 , double dr , double dd , double * dl , double * db )` |
| [`astro\eraEqeq94`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L309) | `double eraEqeq94 ( double date1 , double date2 )` |
| [`astro\eraEra00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L310) | `double eraEra00 ( double dj1 , double dj2 )` |
| [`astro\eraFad03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L179) | `double eraFad03 ( double t )` |
| [`astro\eraFae03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L180) | `double eraFae03 ( double t )` |
| [`astro\eraFaf03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L181) | `double eraFaf03 ( double t )` |
| [`astro\eraFaju03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L182) | `double eraFaju03 ( double t )` |
| [`astro\eraFal03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L183) | `double eraFal03 ( double t )` |
| [`astro\eraFalp03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L184) | `double eraFalp03 ( double t )` |
| [`astro\eraFama03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L185) | `double eraFama03 ( double t )` |
| [`astro\eraFame03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L186) | `double eraFame03 ( double t )` |
| [`astro\eraFane03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L187) | `double eraFane03 ( double t )` |
| [`astro\eraFaom03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L188) | `double eraFaom03 ( double t )` |
| [`astro\eraFapa03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L189) | `double eraFapa03 ( double t )` |
| [`astro\eraFasa03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L190) | `double eraFasa03 ( double t )` |
| [`astro\eraFaur03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L191) | `double eraFaur03 ( double t )` |
| [`astro\eraFave03`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L192) | `double eraFave03 ( double t )` |
| [`astro\eraFk425`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L329) | `void eraFk425 ( double r1950 , double d1950 , double dr1950 , double dd1950 , double p1950 , double v1950 , double * r2000 , double * d2000 , double * dr2000 , double * dd2000 , double * p2000 , double * v2000 )` |
| [`astro\eraFk45z`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L335) | `void eraFk45z ( double r1950 , double d1950 , double bepoch , double * r2000 , double * d2000 )` |
| [`astro\eraFk524`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L337) | `void eraFk524 ( double r2000 , double d2000 , double dr2000 , double dd2000 , double p2000 , double v2000 , double * r1950 , double * d1950 , double * dr1950 , double * dd1950 , double * p1950 , double * v1950 )` |
| [`astro\eraFk52h`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L343) | `void eraFk52h ( double r5 , double d5 , double dr5 , double dd5 , double px5 , double rv5 , double * rh , double * dh , double * drh , double * ddh , double * pxh , double * rvh )` |
| [`astro\eraFk54z`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L347) | `void eraFk54z ( double r2000 , double d2000 , double bepoch , double * r1950 , double * d1950 , double * dr1950 , double * dd1950 )` |
| [`astro\eraFk5hip`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L350) | `void eraFk5hip ( double r5h [ 3 ] [ 3 ] , double s5h [ 3 ] )` |
| [`astro\eraFk5hz`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L351) | `void eraFk5hz ( double r5 , double d5 , double date1 , double date2 , double * rh , double * dh )` |
| [`astro\eraFw2m`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L227) | `void eraFw2m ( double gamb , double phib , double psi , double eps , double r [ 3 ] [ 3 ] )` |
| [`astro\eraFw2xy`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L229) | `void eraFw2xy ( double gamb , double phib , double psi , double eps , double * x , double * y )` |
| [`astro\eraG2icrs`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L376) | `void eraG2icrs ( double dl , double db , double * dr , double * dd )` |
| [`astro\eraGc2gd`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L381) | `int eraGc2gd ( int n , double xyz [ 3 ] , double * elong , double * phi , double * height )` |
| [`astro\eraGc2gde`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L383) | `int eraGc2gde ( double a , double f , double xyz [ 3 ] , double * elong , double * phi , double * height )` |
| [`astro\eraGd2gc`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L385) | `int eraGd2gc ( int n , double elong , double phi , double height , double xyz [ 3 ] )` |
| [`astro\eraGd2gce`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L387) | `int eraGd2gce ( double a , double f , double elong , double phi , double height , double xyz [ 3 ] )` |
| [`astro\eraGmst00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L311) | `double eraGmst00 ( double uta , double utb , double tta , double ttb )` |
| [`astro\eraGmst06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L312) | `double eraGmst06 ( double uta , double utb , double tta , double ttb )` |
| [`astro\eraGmst82`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L313) | `double eraGmst82 ( double dj1 , double dj2 )` |
| [`astro\eraGst00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L314) | `double eraGst00a ( double uta , double utb , double tta , double ttb )` |
| [`astro\eraGst00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L315) | `double eraGst00b ( double uta , double utb )` |
| [`astro\eraGst06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L316) | `double eraGst06 ( double uta , double utb , double tta , double ttb , double rnpb [ 3 ] [ 3 ] )` |
| [`astro\eraGst06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L318) | `double eraGst06a ( double uta , double utb , double tta , double ttb )` |
| [`astro\eraGst94`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L319) | `double eraGst94 ( double uta , double utb )` |
| [`astro\eraH2fk5`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L353) | `void eraH2fk5 ( double rh , double dh , double drh , double ddh , double pxh , double rvh , double * r5 , double * d5 , double * dr5 , double * dd5 , double * px5 , double * rv5 )` |
| [`astro\eraHd2ae`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L426) | `void eraHd2ae ( double ha , double dec , double phi , double * az , double * el )` |
| [`astro\eraHd2pa`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L428) | `double eraHd2pa ( double ha , double dec , double phi )` |
| [`astro\eraHfk5z`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L357) | `void eraHfk5z ( double rh , double dh , double date1 , double date2 , double * r5 , double * d5 , double * dr5 , double * dd5 )` |
| [`astro\eraIcrs2g`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L377) | `void eraIcrs2g ( double dr , double dd , double * dl , double * db )` |
| [`astro\eraIr`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L465) | `void eraIr ( double r [ 3 ] [ 3 ] )` |
| [`astro\eraJd2cal`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L56) | `int eraJd2cal ( double dj1 , double dj2 , int * iy , int * im , int * id , double * fd )` |
| [`astro\eraJdcalf`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L58) | `int eraJdcalf ( int ndp , double dj1 , double dj2 , int iymdf [ 4 ] )` |
| [`astro\eraLd`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L154) | `void eraLd ( double bm , double p [ 3 ] , double q [ 3 ] , double e [ 3 ] , double em , double dlim , double p1 [ 3 ] )` |
| [`astro\eraLdn`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L156) | `void eraLdn ( int n , eraLDBODY b [ ] , double ob [ 3 ] , double sc [ 3 ] , double sn [ 3 ] )` |
| [`astro\eraLdsun`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L158) | `void eraLdsun ( double p [ 3 ] , double e [ 3 ] , double em , double p1 [ 3 ] )` |
| [`astro\eraLteceq`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L371) | `void eraLteceq ( double epj , double dl , double db , double * dr , double * dd )` |
| [`astro\eraLtecm`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L372) | `void eraLtecm ( double epj , double rm [ 3 ] [ 3 ] )` |
| [`astro\eraLteqec`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L373) | `void eraLteqec ( double epj , double dr , double dd , double * dl , double * db )` |
| [`astro\eraLtp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L231) | `void eraLtp ( double epj , double rp [ 3 ] [ 3 ] )` |
| [`astro\eraLtpb`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L232) | `void eraLtpb ( double epj , double rpb [ 3 ] [ 3 ] )` |
| [`astro\eraLtpecl`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L233) | `void eraLtpecl ( double epj , double vec [ 3 ] )` |
| [`astro\eraLtpequ`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L234) | `void eraLtpequ ( double epj , double veq [ 3 ] )` |
| [`astro\eraMoon98`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L175) | `void eraMoon98 ( double date1 , double date2 , double pv [ 2 ] [ 3 ] )` |
| [`astro\eraNum00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L235) | `void eraNum00a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )` |
| [`astro\eraNum00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L236) | `void eraNum00b ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )` |
| [`astro\eraNum06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L237) | `void eraNum06a ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )` |
| [`astro\eraNumat`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L238) | `void eraNumat ( double epsa , double dpsi , double deps , double rmatn [ 3 ] [ 3 ] )` |
| [`astro\eraNut00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L239) | `void eraNut00a ( double date1 , double date2 , double * dpsi , double * deps )` |
| [`astro\eraNut00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L240) | `void eraNut00b ( double date1 , double date2 , double * dpsi , double * deps )` |
| [`astro\eraNut06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L241) | `void eraNut06a ( double date1 , double date2 , double * dpsi , double * deps )` |
| [`astro\eraNut80`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L242) | `void eraNut80 ( double date1 , double date2 , double * dpsi , double * deps )` |
| [`astro\eraNutm80`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L243) | `void eraNutm80 ( double date1 , double date2 , double rmatn [ 3 ] [ 3 ] )` |
| [`astro\eraObl06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L244) | `double eraObl06 ( double date1 , double date2 )` |
| [`astro\eraObl80`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L245) | `double eraObl80 ( double date1 , double date2 )` |
| [`astro\eraP06e`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L246) | `void eraP06e ( double date1 , double date2 , double * eps0 , double * psia , double * oma , double * bpa , double * bqa , double * pia , double * bpia , double * epsa , double * chia , double * za , double * zetaa , double * thetaa , double * pa , double * gam , double * phi , double * psi )` |
| [`astro\eraP2pv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L461) | `void eraP2pv ( double p [ 3 ] , double pv [ 2 ] [ 3 ] )` |
| [`astro\eraP2s`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L492) | `void eraP2s ( double p [ 3 ] , double * theta , double * phi , double * r )` |
| [`astro\eraPap`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L485) | `double eraPap ( double a [ 3 ] , double b [ 3 ] )` |
| [`astro\eraPas`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L486) | `double eraPas ( double al , double ap , double bl , double bp )` |
| [`astro\eraPb06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L252) | `void eraPb06 ( double date1 , double date2 , double * bzeta , double * bz , double * btheta )` |
| [`astro\eraPdp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L503) | `double eraPdp ( double a [ 3 ] , double b [ 3 ] )` |
| [`astro\eraPfw06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L254) | `void eraPfw06 ( double date1 , double date2 , double * gamb , double * phib , double * psib , double * epsa )` |
| [`astro\eraPlan94`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L176) | `int eraPlan94 ( double date1 , double date2 , int np , double pv [ 2 ] [ 3 ] )` |
| [`astro\eraPm`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L504) | `double eraPm ( double p [ 3 ] )` |
| [`astro\eraPmat00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L256) | `void eraPmat00 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )` |
| [`astro\eraPmat06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L257) | `void eraPmat06 ( double date1 , double date2 , double rbp [ 3 ] [ 3 ] )` |
| [`astro\eraPmat76`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L258) | `void eraPmat76 ( double date1 , double date2 , double rmatp [ 3 ] [ 3 ] )` |
| [`astro\eraPmp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L505) | `void eraPmp ( double a [ 3 ] , double b [ 3 ] , double amb [ 3 ] )` |
| [`astro\eraPmpx`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L159) | `void eraPmpx ( double rc , double dc , double pr , double pd , double px , double rv , double pmt , double pob [ 3 ] , double pco [ 3 ] )` |
| [`astro\eraPmsafe`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L162) | `int eraPmsafe ( double ra1 , double dec1 , double pmr1 , double pmd1 , double px1 , double rv1 , double ep1a , double ep1b , double ep2a , double ep2b , double * ra2 , double * dec2 , double * pmr2 , double * pmd2 , double * px2 , double * rv2 )` |
| [`astro\eraPn`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L506) | `void eraPn ( double p [ 3 ] , double * r , double u [ 3 ] )` |
| [`astro\eraPn00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L259) | `void eraPn00 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )` |
| [`astro\eraPn00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L263) | `void eraPn00a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )` |
| [`astro\eraPn00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L267) | `void eraPn00b ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )` |
| [`astro\eraPn06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L271) | `void eraPn06 ( double date1 , double date2 , double dpsi , double deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )` |
| [`astro\eraPn06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L275) | `void eraPn06a ( double date1 , double date2 , double * dpsi , double * deps , double * epsa , double rb [ 3 ] [ 3 ] , double rp [ 3 ] [ 3 ] , double rbp [ 3 ] [ 3 ] , double rn [ 3 ] [ 3 ] , double rbpn [ 3 ] [ 3 ] )` |
| [`astro\eraPnm00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L279) | `void eraPnm00a ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )` |
| [`astro\eraPnm00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L280) | `void eraPnm00b ( double date1 , double date2 , double rbpn [ 3 ] [ 3 ] )` |
| [`astro\eraPnm06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L281) | `void eraPnm06a ( double date1 , double date2 , double rnpb [ 3 ] [ 3 ] )` |
| [`astro\eraPnm80`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L282) | `void eraPnm80 ( double date1 , double date2 , double rmatpn [ 3 ] [ 3 ] )` |
| [`astro\eraPom00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L283) | `void eraPom00 ( double xp , double yp , double sp , double rpom [ 3 ] [ 3 ] )` |
| [`astro\eraPpp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L507) | `void eraPpp ( double a [ 3 ] , double b [ 3 ] , double apb [ 3 ] )` |
| [`astro\eraPpsp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L508) | `void eraPpsp ( double a [ 3 ] , double s , double b [ 3 ] , double apsb [ 3 ] )` |
| [`astro\eraPr00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L284) | `void eraPr00 ( double date1 , double date2 , double * dpsipr , double * depspr )` |
| [`astro\eraPrec76`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L286) | `void eraPrec76 ( double date01 , double date02 , double date11 , double date12 , double * zeta , double * z , double * theta )` |
| [`astro\eraPv2p`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L462) | `void eraPv2p ( double pv [ 2 ] [ 3 ] , double p [ 3 ] )` |
| [`astro\eraPv2s`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L493) | `void eraPv2s ( double pv [ 2 ] [ 3 ] , double * theta , double * phi , double * r , double * td , double * pd , double * rd )` |
| [`astro\eraPvdpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L509) | `void eraPvdpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double adb [ 2 ] )` |
| [`astro\eraPvm`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L510) | `void eraPvm ( double pv [ 2 ] [ 3 ] , double * r , double * s )` |
| [`astro\eraPvmpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L511) | `void eraPvmpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double amb [ 2 ] [ 3 ] )` |
| [`astro\eraPvppv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L512) | `void eraPvppv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double apb [ 2 ] [ 3 ] )` |
| [`astro\eraPvstar`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L322) | `int eraPvstar ( double pv [ 2 ] [ 3 ] , double * ra , double * dec , double * pmr , double * pmd , double * px , double * rv )` |
| [`astro\eraPvtob`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L167) | `void eraPvtob ( double elong , double phi , double height , double xp , double yp , double sp , double theta , double pv [ 2 ] [ 3 ] )` |
| [`astro\eraPvu`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L513) | `void eraPvu ( double dt , double pv [ 2 ] [ 3 ] , double upv [ 2 ] [ 3 ] )` |
| [`astro\eraPvup`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L514) | `void eraPvup ( double dt , double pv [ 2 ] [ 3 ] , double p [ 3 ] )` |
| [`astro\eraPvxpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L515) | `void eraPvxpv ( double a [ 2 ] [ 3 ] , double b [ 2 ] [ 3 ] , double axb [ 2 ] [ 3 ] )` |
| [`astro\eraPxp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L516) | `void eraPxp ( double a [ 3 ] , double b [ 3 ] , double axb [ 3 ] )` |
| [`astro\eraRefco`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L169) | `void eraRefco ( double phpa , double tc , double rh , double wl , double * refa , double * refb )` |
| [`astro\eraRm2v`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L481) | `void eraRm2v ( double r [ 3 ] [ 3 ] , double w [ 3 ] )` |
| [`astro\eraRv2m`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L482) | `void eraRv2m ( double w [ 3 ] , double r [ 3 ] [ 3 ] )` |
| [`astro\eraRx`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L453) | `void eraRx ( double phi , double r [ 3 ] [ 3 ] )` |
| [`astro\eraRxp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L475) | `void eraRxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double rp [ 3 ] )` |
| [`astro\eraRxpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L476) | `void eraRxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double rpv [ 2 ] [ 3 ] )` |
| [`astro\eraRxr`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L471) | `void eraRxr ( double a [ 3 ] [ 3 ] , double b [ 3 ] [ 3 ] , double atb [ 3 ] [ 3 ] )` |
| [`astro\eraRy`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L454) | `void eraRy ( double theta , double r [ 3 ] [ 3 ] )` |
| [`astro\eraRz`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L455) | `void eraRz ( double psi , double r [ 3 ] [ 3 ] )` |
| [`astro\eraS00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L289) | `double eraS00 ( double date1 , double date2 , double x , double y )` |
| [`astro\eraS00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L290) | `double eraS00a ( double date1 , double date2 )` |
| [`astro\eraS00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L291) | `double eraS00b ( double date1 , double date2 )` |
| [`astro\eraS06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L292) | `double eraS06 ( double date1 , double date2 , double x , double y )` |
| [`astro\eraS06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L293) | `double eraS06a ( double date1 , double date2 )` |
| [`astro\eraS2c`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L496) | `void eraS2c ( double theta , double phi , double c [ 3 ] )` |
| [`astro\eraS2p`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L497) | `void eraS2p ( double theta , double phi , double r , double p [ 3 ] )` |
| [`astro\eraS2pv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L498) | `void eraS2pv ( double theta , double phi , double r , double td , double pd , double rd , double pv [ 2 ] [ 3 ] )` |
| [`astro\eraS2xpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L517) | `void eraS2xpv ( double s1 , double s2 , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )` |
| [`astro\eraSepp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L487) | `double eraSepp ( double a [ 3 ] , double b [ 3 ] )` |
| [`astro\eraSeps`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L488) | `double eraSeps ( double al , double ap , double bl , double bp )` |
| [`astro\eraSp00`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L294) | `double eraSp00 ( double date1 , double date2 )` |
| [`astro\eraStarpm`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L359) | `int eraStarpm ( double ra1 , double dec1 , double pmr1 , double pmd1 , double px1 , double rv1 , double ep1a , double ep1b , double ep2a , double ep2b , double * ra2 , double * dec2 , double * pmr2 , double * pmd2 , double * px2 , double * rv2 )` |
| [`astro\eraStarpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L324) | `int eraStarpv ( double ra , double dec , double pmr , double pmd , double px , double rv , double pv [ 2 ] [ 3 ] )` |
| [`astro\eraSxp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L518) | `void eraSxp ( double s , double p [ 3 ] , double sp [ 3 ] )` |
| [`astro\eraSxpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L519) | `void eraSxpv ( double s , double pv [ 2 ] [ 3 ] , double spv [ 2 ] [ 3 ] )` |
| [`astro\eraTaitt`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L398) | `int eraTaitt ( double tai1 , double tai2 , double * tt1 , double * tt2 )` |
| [`astro\eraTaiut1`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L399) | `int eraTaiut1 ( double tai1 , double tai2 , double dta , double * ut11 , double * ut12 )` |
| [`astro\eraTaiutc`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L401) | `int eraTaiutc ( double tai1 , double tai2 , double * utc1 , double * utc2 )` |
| [`astro\eraTcbtdb`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L402) | `int eraTcbtdb ( double tcb1 , double tcb2 , double * tdb1 , double * tdb2 )` |
| [`astro\eraTcgtt`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L403) | `int eraTcgtt ( double tcg1 , double tcg2 , double * tt1 , double * tt2 )` |
| [`astro\eraTdbtcb`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L404) | `int eraTdbtcb ( double tdb1 , double tdb2 , double * tcb1 , double * tcb2 )` |
| [`astro\eraTdbtt`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L405) | `int eraTdbtt ( double tdb1 , double tdb2 , double dtr , double * tt1 , double * tt2 )` |
| [`astro\eraTf2a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L449) | `int eraTf2a ( char s , int ihour , int imin , double sec , double * rad )` |
| [`astro\eraTf2d`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L450) | `int eraTf2d ( char s , int ihour , int imin , double sec , double * days )` |
| [`astro\eraTpors`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L431) | `int eraTpors ( double xi , double eta , double a , double b , double * a01 , double * b01 , double * a02 , double * b02 )` |
| [`astro\eraTporv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L433) | `int eraTporv ( double xi , double eta , double v [ 3 ] , double v01 [ 3 ] , double v02 [ 3 ] )` |
| [`astro\eraTpsts`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L435) | `void eraTpsts ( double xi , double eta , double a0 , double b0 , double * a , double * b )` |
| [`astro\eraTpstv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L437) | `void eraTpstv ( double xi , double eta , double v0 [ 3 ] , double v [ 3 ] )` |
| [`astro\eraTpxes`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L438) | `int eraTpxes ( double a , double b , double a0 , double b0 , double * xi , double * eta )` |
| [`astro\eraTpxev`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L440) | `int eraTpxev ( double v [ 3 ] , double v0 [ 3 ] , double * xi , double * eta )` |
| [`astro\eraTr`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L472) | `void eraTr ( double r [ 3 ] [ 3 ] , double rt [ 3 ] [ 3 ] )` |
| [`astro\eraTrxp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L477) | `void eraTrxp ( double r [ 3 ] [ 3 ] , double p [ 3 ] , double trp [ 3 ] )` |
| [`astro\eraTrxpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L478) | `void eraTrxpv ( double r [ 3 ] [ 3 ] , double pv [ 2 ] [ 3 ] , double trpv [ 2 ] [ 3 ] )` |
| [`astro\eraTttai`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L407) | `int eraTttai ( double tt1 , double tt2 , double * tai1 , double * tai2 )` |
| [`astro\eraTttcg`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L408) | `int eraTttcg ( double tt1 , double tt2 , double * tcg1 , double * tcg2 )` |
| [`astro\eraTttdb`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L409) | `int eraTttdb ( double tt1 , double tt2 , double dtr , double * tdb1 , double * tdb2 )` |
| [`astro\eraTtut1`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L411) | `int eraTtut1 ( double tt1 , double tt2 , double dt , double * ut11 , double * ut12 )` |
| [`astro\eraUt1tai`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L413) | `int eraUt1tai ( double ut11 , double ut12 , double dta , double * tai1 , double * tai2 )` |
| [`astro\eraUt1tt`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L415) | `int eraUt1tt ( double ut11 , double ut12 , double dt , double * tt1 , double * tt2 )` |
| [`astro\eraUt1utc`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L417) | `int eraUt1utc ( double ut11 , double ut12 , double dut1 , double * utc1 , double * utc2 )` |
| [`astro\eraUtctai`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L419) | `int eraUtctai ( double utc1 , double utc2 , double * tai1 , double * tai2 )` |
| [`astro\eraUtcut1`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L420) | `int eraUtcut1 ( double utc1 , double utc2 , double dut1 , double * ut11 , double * ut12 )` |
| [`astro\eraXy06`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L295) | `void eraXy06 ( double date1 , double date2 , double * x , double * y )` |
| [`astro\eraXys00a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L296) | `void eraXys00a ( double date1 , double date2 , double * x , double * y , double * s )` |
| [`astro\eraXys00b`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L298) | `void eraXys00b ( double date1 , double date2 , double * x , double * y , double * s )` |
| [`astro\eraXys06a`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L300) | `void eraXys06a ( double date1 , double date2 , double * x , double * y , double * s )` |
| [`astro\eraZp`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L466) | `void eraZp ( double p [ 3 ] )` |
| [`astro\eraZpv`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L467) | `void eraZpv ( double pv [ 2 ] [ 3 ] )` |
| [`astro\eraZr`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfa.h#L468) | `void eraZr ( double r [ 3 ] [ 3 ] )` |

#### `erfa/src/erfaextra.h`

| Operation | Reference and C signature |
| --- | --- |
| [`astro\eraGetLeapSeconds`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L74) | `int eraGetLeapSeconds ( eraLEAPSECOND * * leapseconds )` |
| [`astro\eraSetLeapSeconds`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L75) | `void eraSetLeapSeconds ( eraLEAPSECOND * leapseconds , int count )` |
| [`astro\eraSofaVersion`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L62) | `const char * eraSofaVersion ( void )` |
| [`astro\eraVersion`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L34) | `const char * eraVersion ( void )` |
| [`astro\eraVersionMajor`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L41) | `int eraVersionMajor ( void )` |
| [`astro\eraVersionMicro`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L55) | `int eraVersionMicro ( void )` |
| [`astro\eraVersionMinor`](../../third_party/lmx_c99_compact/vendor/erfa/src/erfaextra.h#L48) | `int eraVersionMinor ( void )` |

[All operator groups](../operators.en.md)
