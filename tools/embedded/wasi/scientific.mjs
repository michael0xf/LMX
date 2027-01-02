import {vector as serial} from './science/index.mjs';
import {vector as twoRanks} from './mpi/index.mjs';

export function vector(format, values) {
  return (format==='pnetcdf'?twoRanks:serial)(format,values);
}
