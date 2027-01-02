import assert from 'node:assert/strict';
export function checkScience(api) {
  const values=[-153,42];
  for (const format of ['hdf5','mat','netcdf','pnetcdf']) {
    const result=api.vector(format,values);
    assert.deepEqual(result.values,values,format);
    assert(result.bytes.length>32);
    assert.equal(result.bytes.subarray(0,3).toString('hex'),
                 {hdf5:'894844',mat:'4d4154',netcdf:'434446',pnetcdf:'434446'}[format]);
  }
  return ['libhdf5.a','libhdf5_hl.a','liblmx_matio.a','libnetcdf.a','libpnetcdf.a'];
}
