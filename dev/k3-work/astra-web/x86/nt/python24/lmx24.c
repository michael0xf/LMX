/* CPython 2.4 x86, dynamically loaded or statically registered. */
#include <Python.h>
#include <limits.h>
#include "pyabi.h"

static PyObject *run(PyObject *args, int put)
{
    const char *input, *key;
    int size;
    long value;
    PyObject *answer = NULL;
    lmx_py_result r = {0};
    if (!PyArg_ParseTuple(args, put ? "s#sl:put_long" : "s#s:get_long",
                          &input, &size, &key, &value)) return NULL;
    if (!lmx_py_run(&r, input, size, key, put ? &value : NULL)) {
        PyErr_SetString(PyExc_ValueError, "LMX document, key or integer invalid");
    } else if (!put) {
        answer = PyInt_FromLong(r.number);
    } else if (r.size > INT_MAX) {
        PyErr_SetString(PyExc_OverflowError, "LMX output too large");
    } else {
        answer = PyString_FromStringAndSize((const char *)r.data, (int)r.size);
    }
    lmx_py_clear(&r);
    return answer;
}

static PyObject *get_long(PyObject *self, PyObject *args) { return run(args, 0); }
static PyObject *put_long(PyObject *self, PyObject *args) { return run(args, 1); }
static PyMethodDef methods[] = {
    {"get_long", get_long, METH_VARARGS, "get_long(document, key) -> int"},
    {"put_long", put_long, METH_VARARGS, "put_long(document, key, int) -> document"},
    {NULL, NULL, 0, NULL}
};
PyMODINIT_FUNC initlmx24(void) { Py_InitModule("lmx24", methods); }

#ifdef LMX_EMBED_PY24
int main(void)
{
    int rc;
    if (PyImport_AppendInittab("lmx24", initlmx24) == -1) return 2;
    Py_NoSiteFlag = 1;
    Py_Initialize();
    rc = PyRun_SimpleString("execfile('check.py')");
    Py_Finalize();
    return rc ? 1 : 0;
}
#endif
