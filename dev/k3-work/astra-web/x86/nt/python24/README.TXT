LMX ABI 1 for 32-bit CPython 2.4 on Windows NT 4.0

This is a data adapter for a legacy, isolated machine. Use the regular
lmx/ package with supported Python 3 installations instead. The LMX archive
does not contain Python. In the LMX directory run GET PYTHON and PYTEST
to install and check the signed NT package with its prebuilt adapter.
The separate upstream installer used for the original build is https://www.python.org/ftp/python/2.4.4/python-2.4.4.msi
SHA-256 93efed0587db9d9930199e02a458612de7240ea78423462fcdba84f262e12699

On a Linux build host with msitools and i686-w64-mingw32-gcc, extract
the MSI and run the following from this directory in the extracted SDK.

    msiextract -C /tmp/py24 /path/to/python-2.4.4.msi
    sh build.sh /tmp/py24

Copy the extracted runtime (python.exe, python24.dll, msvcr71.dll and
Lib) to C:\PY24 on the test machine. Keep lmx.dll one level above
python24, or place it beside python.exe. In the python24 directory run

    set PYTHONHOME=C:\PY24
    set PATH=C:\PY24;..;%PATH%
    set PYTHONPATH=C:\PY24\Lib;.
    python -S check.py
    embed.exe

Both print count 42. The first imports lmx24.pyd. The second registers
the same adapter in an embedded interpreter before running check.py.
Pass UTF-8 byte strings to get_long(document, key) and
put_long(document, key, integer). The latter returns a new document.
Missing or non-integer reads raise ValueError. See check.py for usage.
Use the Python license supplied with the runtime if redistributing it.
