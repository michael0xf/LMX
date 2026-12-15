"""Reviewed argument roles for pinned native API families.

The component, exact symbol and complete C parameter vector must match retained
source before a role is returned. Names alone never determine semantics. The
English/Russian prose is authored together; no translation service is called.
Existing argument descriptions are preserved. This module never writes files.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
from pathlib import Path
import re
import subprocess

PNETCDF = "scientific_formats:pnetcdf"
PN_ROOT = "third_party/lmx_c99_compact/vendor/pnetcdf/"
# These are the actual sources reviewed for the rules below. A source update
# requires a new review, even when a declaration or comment still has its name.
REVIEWED_SOURCES = {
    "man": ("man/pnetcdf.m4", "ccc7089ec22f22a1efd6d3696895dbcf2874c5d2ae41ff2cc3f8fb91a3f6374c"),
    "header": ("src/include/pnetcdf.h.in", "427dc594903d0d27fdcc4aaac42f33f1e2c7e34872761eb532590089410c3ddf"),
    "io": ("src/dispatchers/var_getput.m4", "fded19d0904cd2ced94119ce1b6dc5ea783d72be671836a460cf017bba75c6c2"),
    "att": ("src/dispatchers/attr_getput.m4", "adb602f036e93d222dc0cdac93b5ba099ce8d95e0b449166ed768f80ea64a816"),
    "file": ("src/dispatchers/file.c", "02d1eb330e9acf1d9b723024d28e73265d2b8b776b61e64458ec1ff013a3f730"),
    "variable": ("src/dispatchers/variable.c", "1a7e80d241e6b7b2f9649d439481ca883cb7fd5339da4409ffa36b83c4b53cc1"),
    "attribute": ("src/dispatchers/attribute.c", "fd80fc19b8a1f38e1924a33e588c601387f19da93f891151d10d1cfc2254b04f"),
    "dimension": ("src/dispatchers/dimension.c", "911d66d4aa7160284230807c21a5cf6486a764808be81c3526959e912134e2a5"),
    "cdl": ("src/dispatchers/cdl_header_parser.c", "49c78ee1d2f5f48216b17b2216e7ae51355280540d49bdb35109043f4f2031e5"),
    "misc": ("src/drivers/ncmpio/ncmpio_file_misc.c", "9db308ae7220670d9976019b98e966b7dbc1cb293516ca317d7b0e2893741cdb"),
    "malloc": ("src/drivers/common/mem_alloc.c", "f06c256d41dcfb21ee02f03fb6e07a008dbc07e34c283cd93f232ea9803d6349"),
    "pack": ("src/drivers/common/pack_unpack.c", "09355240a1525cf4800f37753e1d6b5134e596d22592bad7a562c17d1fb0c7dc"),
    "enddef": ("src/drivers/ncmpio/ncmpio_enddef.c", "4db16923e74cca3868c55d9912a892aab57568ca10a103bab245f07993ad4bb3"),
    "wait": ("src/drivers/ncmpio/ncmpio_wait.c", "4f12d019277483b483bd1091507a0fc1649432174fea7bf637fc93235f2d8133"),
    "bput": ("src/drivers/ncmpio/ncmpio_bput.c", "8675478390f2b00af4a58d1d5159a4d0b2765e3fcd74e40c49a99469979f3f03"),
}


@dataclass(frozen=True)
class Role:
    en: str
    ru: str
    source: str
    anchor: str
    direction: str = "in"


class Sources:
    def __init__(self, root, revision, prefix=PN_ROOT, reviewed=REVIEWED_SOURCES,
                 evidence_role="reviewed_pnetcdf_argument_semantics"):
        self.root = Path(root)
        if not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ValueError("Argument semantics requires an exact source revision")
        self.revision = revision
        self.prefix = prefix
        self.reviewed = reviewed
        self.evidence_role = evidence_role
        self.cache = {}

    def text(self, key):
        if key not in self.cache:
            relative, expected = self.reviewed[key]
            relative = self.prefix + relative
            data = (self.root / relative).read_bytes()
            actual = hashlib.sha256(data).hexdigest()
            if actual != expected:
                raise ValueError("Reviewed argument-semantics source changed: " + relative)
            pinned = subprocess.run(["git", "show", self.revision + ":" + relative],
                                    cwd=self.root, check=True, capture_output=True).stdout
            if pinned != data:
                raise ValueError("Argument-semantics source differs from pinned revision: " + relative)
            self.cache[key] = data.decode("utf-8")
        return self.cache[key]

    def evidence(self, role):
        text = self.text(role.source)
        offset = text.find(role.anchor)
        if offset < 0:
            raise ValueError("Reviewed argument-semantics anchor missing: " + role.anchor)
        relative, digest = self.reviewed[role.source]
        return {"path": self.prefix + relative, "line": text.count("\n", 0, offset) + 1,
                "sha256": digest, "role": self.evidence_role}


def normalized_type(text):
    return re.sub(r"\s+", "", text)


def declared_parameters(header, symbol):
    """Read only named, non-callback prototypes used by this pinned header."""
    matches = list(re.finditer(r"\b" + re.escape(symbol) + r"\s*\(([^()]*)\)\s*;", header))
    if not matches:
        return None
    vectors = []
    for match in matches:
        parameters = []
        for text in match[1].split(","):
            text = text.strip()
            if text in {"", "void"}:
                continue
            found = re.search(r"\b([A-Za-z_]\w*)\s*((?:\[[^]]*\]\s*)*)$", text)
            if found is None:
                raise ValueError("Unrecognized pinned PnetCDF parameter: " + text)
            parameters.append((found[1], normalized_type(text[:found.start()] + found[2])))
        vectors.append(parameters)
    if any(vector != vectors[0] for vector in vectors[1:]):
        raise ValueError("Conflicting pinned PnetCDF prototypes: " + symbol)
    return vectors[0]


NCID = Role("ID of the open netCDF dataset, returned by ncmpi_open or ncmpi_create.",
            "ID открытого netCDF dataset, полученный от ncmpi_open или ncmpi_create.",
            "man", "INCID()\nis the netCDF ID")
VARID = Role("ID of the variable within this netCDF dataset.",
             "ID переменной в этом netCDF dataset.", "man", "IVARID()\nis the ID")
ATT_VARID = Role("ID of the variable whose attribute is accessed, or NC_GLOBAL for a dataset-level attribute.",
                 "ID переменной, к attribute которой обращается вызов; NC_GLOBAL выбирает attribute всего dataset.",
                 "man", "IVARID()\nis the ID")
START = Role("Zero-based starting indices, one for each variable dimension in declaration order.",
             "Начальные indices с отсчётом от 0: по одному на каждую dimension переменной, в порядке их объявления.",
             "man", "ISTART()\nspecifies")
INDEX = Role("Zero-based coordinates of the single element; provide one index for each variable dimension.",
             "Координаты единственного элемента с отсчётом от 0; требуется по одному index на каждую dimension переменной.",
             "man", "IINDEX()\nspecifies")
COUNT = Role("Number of selected elements along each variable dimension, in the same order as start.",
             "Число выбранных элементов по каждой dimension переменной, в том же порядке, что start.",
             "man", "ICOUNT()\nspecifies")
STRIDE = Role("Sampling step along each variable dimension, measured in elements. NULL means a step of 1 in every dimension.",
              "Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions.",
              "man", "ISTRIDE()\nspecifies")
IMAP = Role("Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the variable's normal layout.",
            "Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует обычный layout переменной.",
            "man", "IIMAP()\nspecifies")
NUM_SUBARRAYS = Role("Number of subarray requests: the number of start/count vector pairs.",
                     "Число запросов subarray: количество пар векторов start/count.",
                     "io", "num:    number of start and count pairs")
STARTS = Role("Array of num coordinate vectors; starts[i] gives the zero-based starting indices of subarray i.",
              "Array из num векторов координат; starts[i] задаёт начальные indices subarray i с отсчётом от 0.",
              "io", "starts: an 2D array")
COUNTS = Role("Array of num count vectors, one element count per variable dimension. NULL counts or a NULL counts[i] selects one element per dimension for that request.",
              "Array из num векторов count: число элементов по каждой dimension переменной. При NULL в counts или counts[i] этот запрос выбирает по одному элементу на dimension.",
              "io", "/* when counts or counts[i] is NULL")
BUFCOUNT = Role("Number of buftype instances in the memory buffer. Ignored for MPI_DATATYPE_NULL; otherwise the data amount must match the selection, and NC_COUNT_IGNORE requires a predefined MPI datatype.",
                "Число instances buftype в memory buffer. При MPI_DATATYPE_NULL игнорируется; иначе объём данных должен соответствовать выборке, а NC_COUNT_IGNORE требует predefined MPI datatype.",
                "io", "/* when bufcount == NC_COUNT_IGNORE")
BUFTYPE = Role("MPI datatype describing the memory buffer layout. MPI_DATATYPE_NULL uses the variable's file datatype and ignores bufcount.",
               "MPI datatype, описывающий layout memory buffer. MPI_DATATYPE_NULL использует file datatype переменной и игнорирует bufcount.",
               "io", "bufcount and buftype: these 2 arguments")
REQUEST = Role("Output location for the nonblocking request ID, subsequently passed to a wait or cancel operation.",
               "Место для ID nonblocking request; затем этот ID передают операции wait или cancel.",
               "io", "reqid:  request ID returned to user", "out")
READ_BUFFER = Role("Writable memory buffer receiving the selected variable values.",
                   "Доступный для записи memory buffer, в который поступают выбранные значения переменной.",
                   "man", 'FUNC_FAMILY(<<GET_VAR>>)\n.sp', "out")
WRITE_BUFFER = Role("Memory buffer containing the variable values to write.",
                    "Memory buffer со значениями переменной, которые требуется записать.",
                    "man", 'FUNC_FAMILY(<<PUT_VAR>>)\n.sp')
NUM_VARIABLES = Role("Number of variable operations; the varids and per-variable buffer/layout arrays have this many entries.",
                     "Число операций над переменными; столько же entries содержат varids и arrays buffer/layout для отдельных переменных.",
                     "io", "MAPINAME($1,$2,$3,$4)(int")
VARIDS = Role("Array of num variable IDs; entry i selects the variable for the i-th buffer and selection vectors.",
              "Array из num ID переменных; entry i выбирает переменную для i-го buffer и векторов выборки.",
              "io", "int               *varids,")
MULTI_STARTS = Role("Array of per-variable zero-based coordinate vectors. starts[i] follows the dimensions of varids[i].",
                    "Array векторов координат для отдельных переменных, с отсчётом от 0. starts[i] соответствует dimensions переменной varids[i].",
                    "io", "define(`MStartCount'")
MULTI_COUNTS = Role("Array of per-variable element-count vectors. counts[i] selects how many values to access along each dimension of varids[i].",
                    "Array векторов числа элементов для отдельных переменных. counts[i] задаёт число значений по каждой dimension переменной varids[i].",
                    "io", "define(`MStartCount'")
MULTI_STRIDES = Role("Array of per-variable sampling-step vectors, in elements; strides[i] supplies the stride for varids[i].",
                     "Array векторов шага выборки для отдельных переменных, в элементах; strides[i] задаёт stride для varids[i].",
                     "io", "MPI_Offset* const *strides,")
MULTI_IMAPS = Role("Array of per-variable memory-mapping vectors, in elements; imaps[i] maps the buffer for varids[i].",
                   "Array векторов memory mapping для отдельных переменных, в элементах; imaps[i] задаёт layout buffer для varids[i].",
                   "io", "MPI_Offset* const *imaps,")
MULTI_READ_BUFFERS = Role("Array of num writable buffer pointers; buffer i receives values from varids[i].",
                         "Array из num pointers на доступные для записи buffers; buffer i получает значения varids[i].",
                         "io", "`void **bufs,'", "out")
MULTI_WRITE_BUFFERS = Role("Array of num buffer pointers; buffer i supplies the values written to varids[i].",
                          "Array из num pointers на buffers; buffer i содержит значения для записи в varids[i].",
                          "io", "`void* const *bufs,'")
MULTI_BUFCOUNTS = Role("Array of per-buffer MPI datatype instance counts; bufcounts[i] is paired with datatypes[i].",
                      "Array количества instances MPI datatype для отдельных buffers; bufcounts[i] соответствует datatypes[i].",
                      "io", "const MPI_Offset *bufcounts,")
MULTI_DATATYPES = Role("Array of MPI datatypes describing the individual memory buffers, paired with bufcounts.",
                      "Array MPI datatypes, описывающих layout отдельных memory buffers; соответствует bufcounts.",
                      "io", "const MPI_Datatype *buftypes")
FILETYPE = Role("MPI datatype declaring the variable's file access layout. The retained vard implementation returns NC_ENOTSUPPORT without performing I/O.",
                "MPI datatype для layout доступа к переменной в файле. Сохранённая реализация vard возвращает NC_ENOTSUPPORT без выполнения I/O.",
                "io", "MPI_Datatype  filetype,  /* access layout")
XTYPE = Role("External netCDF datatype used to store the variable or attribute in the file.",
             "Внешний netCDF datatype для хранения переменной или attribute в файле.",
             "man", "IXTYPE()\nspecifies")
ATT_NAME = Role("Zero-terminated name of the attribute within the selected variable or dataset.",
                "Завершающееся нулём имя attribute выбранной переменной или dataset.",
                "man", "ONAME()\nis the name")
ATT_LENGTH = Role("Number of attribute elements to write; this is an element count, not a byte count.",
                  "Число элементов attribute для записи; единица измерения — элемент.",
                  "man", "The parameter LEN() is the number of values")
ATT_INPUT = Role("Memory buffer containing the attribute values to write.",
                 "Memory buffer со значениями attribute для записи.", "man", 'FDECL(put_att,')
ATT_OUTPUT = Role("Writable buffer receiving the attribute values.",
                  "Доступный для записи buffer, в который поступают значения attribute.", "man", 'FDECL(get_att,', "out")

SCALAR_SUFFIX = r"text|schar|uchar|short|ushort|int|uint|long|float|double|longlong|ulonglong"
VARIABLE_FAMILY = re.compile(r"ncmpi_(get|put|iget|iput|bput|mget|mput)_var(1|a|s|m|n|d)?(?:_(" + SCALAR_SUFFIX + r"))?(_all)?$")
ATTRIBUTE_FAMILY = re.compile(r"ncmpi_(get|put)_att(?:_(" + SCALAR_SUFFIX + r"|ubyte))?$")


def family_roles(symbol, arguments):
    match = VARIABLE_FAMILY.fullmatch(symbol)
    if match:
        operation, selection, scalar, collective = match.groups()
        selection = selection or ""
        multi = operation.startswith("m")
        read = operation in {"get", "iget", "mget"}
        nonblocking = operation in {"iget", "iput", "bput"}
        if ((multi and selection in {"n", "d"}) or
                (nonblocking and (collective or selection == "d")) or
                (selection == "d" and scalar)):
            return None
        if multi:
            roles = [("ncid", NCID), ("num", NUM_VARIABLES), ("varids", VARIDS)]
            if selection:
                roles.append(("starts", MULTI_STARTS))
            if selection in {"a", "s", "m"}:
                roles.append(("counts", MULTI_COUNTS))
            if selection in {"s", "m"}:
                roles.append(("strides", MULTI_STRIDES))
            if selection == "m":
                roles.append(("imaps", MULTI_IMAPS))
            roles.append((("buf", "bufs"), MULTI_READ_BUFFERS if read else MULTI_WRITE_BUFFERS))
            if scalar is None:
                roles += [("bufcounts", MULTI_BUFCOUNTS), ("datatypes", MULTI_DATATYPES)]
        else:
            roles = [("ncid", NCID), ("varid", VARID)]
            if selection == "n":
                roles += [("num", NUM_SUBARRAYS), ("starts", STARTS), ("counts", COUNTS)]
            elif selection == "d":
                roles.append(("filetype", FILETYPE))
            else:
                if selection:
                    roles.append(("start", INDEX if selection == "1" else START))
                if selection in {"a", "s", "m"}:
                    roles.append(("count", COUNT))
                if selection in {"s", "m"}:
                    roles.append(("stride", STRIDE))
                if selection == "m":
                    roles.append(("imap", IMAP))
            roles.append((("ip", "op", "buf"), READ_BUFFER if read else WRITE_BUFFER))
            if scalar is None:
                roles += [("bufcount", BUFCOUNT), ("buftype", BUFTYPE)]
            if nonblocking:
                roles.append(("req", REQUEST))
        if len(roles) != len(arguments):
            raise ValueError("PnetCDF family argument count changed: " + symbol)
        output = {}
        for arg, (names, role) in zip(arguments, roles):
            names = (names,) if isinstance(names, str) else names
            if arg["c_name"] not in names:
                raise ValueError("PnetCDF family argument position changed: " + symbol)
            output[arg["c_name"]] = role
        return output
    match = ATTRIBUTE_FAMILY.fullmatch(symbol)
    if match:
        operation, scalar = match.groups()
        roles = {"ncid": NCID, "varid": ATT_VARID, "name": ATT_NAME}
        if operation == "put":
            if scalar != "text":
                roles["xtype"] = XTYPE
            roles["nelems" if scalar is None else "len"] = ATT_LENGTH
        roles["value" if scalar is None else "ip" if operation == "get" else "op"] = ATT_OUTPUT if operation == "get" else ATT_INPUT
        return roles
    return None


def metadata_roles():
    """Explicit public inquiry/control and retained CDL helper contracts."""
    entries = {}
    def add(names, fields, source="file", anchor=None):
        for name in names.split():
            entries[name] = {key: value if isinstance(value, Role) else Role(*value[:2], source, anchor or name + "(", value[2] if len(value) > 2 else "in")
                             for key, value in fields.items()}
    add("ncmpi_abort ncmpi_begin_indep_data ncmpi_buffer_detach ncmpi_close ncmpi_end_indep_data ncmpi_enddef ncmpi_flush ncmpi_redef ncmpi_sync ncmpi_sync_numrecs", {"ncid": NCID})
    for symbol, mode in (("ncmpi_create", "cmode"), ("ncmpi_open", "omode")):
        add(symbol, {"comm": ("MPI communicator containing the processes that collectively create or open the dataset.", "MPI communicator процессов, которые совместно создают или открывают dataset."),
                     "path": ("Zero-terminated path of the dataset file.", "Завершающийся нулём путь к файлу dataset."),
                     mode: ("File creation flags; the same value is required on all participating MPI processes." if mode == "cmode" else "File opening flags; the same access mode is required on all participating MPI processes.", "Flags создания файла; значение должно совпадать у всех участвующих MPI processes." if mode == "cmode" else "Flags открытия файла; access mode должен совпадать у всех участвующих MPI processes."),
                     "info": ("MPI_Info object supplying file-access and performance hints.", "MPI_Info object с hints для доступа к файлу и настройки производительности."),
                     "ncidp": ("Output location for the new open dataset ID.", "Место для ID нового открытого dataset.", "out")}, "man", 'FDECL(create,' if mode == "cmode" else 'FDECL(open,')
    add("ncmpi_delete", {"filename": ("Zero-terminated path of the dataset file to remove.", "Завершающийся нулём путь к удаляемому файлу dataset."), "info": ("MPI_Info hints passed to MPI_File_delete.", "MPI_Info hints, передаваемые в MPI_File_delete.")}, "misc")
    add("ncmpi__enddef", {"ncid": NCID,
        "h_minfree": ("Minimum padding in bytes after the file header.", "Минимальный padding в bytes после file header."),
        "v_align": ("Requested alignment in bytes for the fixed-size variable data section; higher-priority I/O hints can override it.", "Запрошенное alignment секции данных fixed-size variables, в bytes; I/O hints с большим приоритетом могут его переопределить."),
        "v_minfree": ("Minimum padding in bytes after the fixed-size variable data section.", "Минимальный padding в bytes после секции данных fixed-size variables."),
        "r_align": ("Requested alignment in bytes for the record-variable data section; higher-priority I/O hints can override it.", "Запрошенное alignment секции данных record variables, в bytes; I/O hints с большим приоритетом могут его переопределить.")}, "enddef", "h_minfree  Sets the pad")
    add("ncmpi_set_default_format", {"format": ("NetCDF file-format constant to use for subsequent dataset creation.", "NetCDF file-format constant для последующего создания datasets."), "old_formatp": ("Optional output location for the previous default format; NULL discards it.", "Необязательное место для прежнего default format; NULL пропускает этот результат.", "out")})
    add("ncmpi_inq_default_format", {"formatp": ("Output location for the current default file-format constant.", "Место для текущего default file-format constant.", "out")})
    add("ncmpi_set_fill", {"ncid": NCID, "fillmode": ("NC_FILL or NC_NOFILL, selecting whether variable storage is prefilled.", "NC_FILL или NC_NOFILL: выбор предварительного заполнения storage переменных."), "old_modep": ("Output location for the previous fill mode.", "Место для прежнего fill mode.", "out")})
    add("ncmpi_def_var_fill", {"ncid": NCID, "varid": VARID, "no_fill": ("Nonzero disables prefilling for the variable; zero enables it.", "Ненулевое значение отключает prefilling переменной; 0 включает его."), "fill_value": ("Pointer to one fill value in the variable's datatype, or NULL to use the default fill value.", "Pointer на одно fill value в datatype переменной либо NULL для default fill value.")}, "variable")
    add("ncmpi_inq_var_fill", {"ncid": NCID, "varid": VARID, "no_fill": ("Output location: 1 means no-fill mode, 0 means fill mode.", "Место для результата: 1 означает no-fill mode, 0 — fill mode.", "out"), "fill_value": ("Output storage for the variable's user-defined or default fill value.", "Output storage для пользовательского или default fill value переменной.", "out")}, "variable")
    add("ncmpi_fill_var_rec", {"ncid": NCID, "varid": VARID, "recno": ("Zero-based record number to fill in the selected record variable.", "Номер record для заполнения в выбранной record variable, с отсчётом от 0.")}, "variable")
    dimid = Role("ID of the selected dimension in the dataset.", "ID выбранной dimension в dataset.", "man", "IDIMID()\nis the ID")
    name_dim = ("Zero-terminated dimension name.", "Завершающееся нулём имя dimension.")
    name_var = ("Zero-terminated variable name.", "Завершающееся нулём имя переменной.")
    dimids = Role("Dimension-ID vector defining the variable shape, ordered from the slowest-varying to the fastest-varying dimension.", "Вектор ID dimensions, задающий shape переменной: от dimension с самым медленным изменением index к самой быстрой.", "man", "ODIMIDS()\nis a vector")
    add("ncmpi_def_dim", {"ncid": NCID, "name": name_dim, "len": ("Dimension length in elements, or NC_UNLIMITED for the unlimited record dimension.", "Длина dimension в элементах либо NC_UNLIMITED для unlimited record dimension."), "idp": ("Output location for the new dimension ID.", "Место для ID новой dimension.", "out")}, "dimension")
    add("ncmpi_def_var", {"ncid": NCID, "name": name_var, "xtype": XTYPE, "ndims": ("Number of dimensions in dimidsp; zero defines a scalar variable.", "Число dimensions в dimidsp; 0 задаёт scalar variable."), "dimidsp": dimids, "varidp": ("Output location for the new variable ID.", "Место для ID новой переменной.", "out")}, "variable")
    add("ncmpi_rename_dim", {"ncid": NCID, "dimid": dimid, "name": ("New zero-terminated name for the selected dimension.", "Новое завершающееся нулём имя выбранной dimension.")}, "dimension")
    add("ncmpi_rename_var", {"ncid": NCID, "varid": VARID, "name": ("New zero-terminated name for the selected variable.", "Новое завершающееся нулём имя выбранной переменной.")}, "variable")
    output_fields = {
        "ndimsp": ("Output location for the number of dimensions in the dataset.", "Место для числа dimensions в dataset.", "out"),
        "nvarsp": ("Output location for the number of variables in the dataset.", "Место для числа переменных в dataset.", "out"),
        "ngattsp": ("Output location for the number of global attributes.", "Место для числа global attributes.", "out"),
        "unlimdimidp": ("Output location for the unlimited dimension ID, or -1 if none exists.", "Место для ID unlimited dimension; при её отсутствии записывается -1.", "out"),
    }
    add("ncmpi_inq", {"ncid": NCID, **output_fields})
    for suffix, field in (("ndims", "ndimsp"), ("nvars", "nvarsp"), ("natts", "ngattsp"), ("unlimdim", "unlimdimidp")):
        add("ncmpi_inq_" + suffix, {"ncid": NCID, field: output_fields[field]})
    add("ncmpi_inq_format", {"ncid": NCID, "formatp": ("Output location for the opened dataset's file-format constant.", "Место для file-format constant открытого dataset.", "out")})
    add("ncmpi_inq_file_format", {"filename": ("Zero-terminated path of the file whose format is inspected.", "Завершающийся нулём путь к файлу, format которого проверяется."), "formatp": ("Output location for the detected file-format constant.", "Место для обнаруженного file-format constant.", "out")})
    add("ncmpi_inq_version", {"ncid": NCID, "NC_mode": ("Output location for the format-version mode bits derived from the dataset format.", "Место для mode bits версии format, определённых по format dataset.", "out")})
    for suffix, phrase_en, phrase_ru in (("fix", "fixed-size", "fixed-size"), ("rec", "record", "record")):
        add("ncmpi_inq_num_" + suffix + "_vars", {"ncid": NCID, "nvarsp": ("Output location for the number of " + phrase_en + " variables.", "Место для числа " + phrase_ru + " variables.", "out")})
    add("ncmpi_inq_dimid", {"ncid": NCID, "name": name_dim, "idp": ("Output location for the named dimension ID.", "Место для ID dimension с указанным именем.", "out")}, "dimension")
    dim_outputs = {"name": ("Writable buffer receiving the zero-terminated dimension name.", "Доступный для записи buffer для имени dimension с завершающим нулём.", "out"), "lenp": ("Output location for the current dimension length in elements.", "Место для текущей длины dimension, в элементах.", "out")}
    add("ncmpi_inq_dim", {"ncid": NCID, "dimid": dimid, **dim_outputs}, "dimension")
    for suffix, field in (("name", "name"), ("len", "lenp")):
        add("ncmpi_inq_dim" + suffix, {"ncid": NCID, "dimid": dimid, field: dim_outputs[field]}, "dimension")
    var_outputs = {"name": ("Writable buffer receiving the zero-terminated variable name.", "Доступный для записи buffer для имени переменной с завершающим нулём.", "out"), "xtypep": ("Output location for the variable's external netCDF datatype.", "Место для внешнего netCDF datatype переменной.", "out"), "ndimsp": ("Output location for the variable rank, the number of its dimensions.", "Место для rank переменной — числа её dimensions.", "out"), "dimidsp": ("Output array receiving the variable's dimension IDs in declaration order.", "Output array для ID dimensions переменной, в порядке объявления.", "out"), "nattsp": ("Output location for the number of attributes belonging to this variable.", "Место для числа attributes этой переменной.", "out")}
    add("ncmpi_inq_var", {"ncid": NCID, "varid": VARID, **var_outputs}, "variable")
    for suffix, field in (("name", "name"), ("type", "xtypep"), ("ndims", "ndimsp"), ("dimid", "dimidsp"), ("natts", "nattsp")):
        add("ncmpi_inq_var" + suffix, {"ncid": NCID, "varid": VARID, field: var_outputs[field]}, "variable")
    add("ncmpi_inq_varid", {"ncid": NCID, "name": name_var, "varidp": ("Output location for the named variable ID.", "Место для ID переменной с указанным именем.", "out")}, "variable")
    add("ncmpi_inq_varoffset", {"ncid": NCID, "varid": VARID, "offset": ("Output location for the variable's starting file offset in bytes.", "Место для начального file offset переменной, в bytes.", "out")}, "variable")
    attr_outputs = {"xtypep": ("Output location for the attribute's external netCDF datatype.", "Место для внешнего netCDF datatype attribute.", "out"), "lenp": ("Output location for the number of attribute elements.", "Место для числа элементов attribute.", "out")}
    add("ncmpi_inq_att", {"ncid": NCID, "varid": ATT_VARID, "name": ATT_NAME, **attr_outputs}, "attribute")
    for suffix, field in (("type", "xtypep"), ("len", "lenp")):
        add("ncmpi_inq_att" + suffix, {"ncid": NCID, "varid": ATT_VARID, "name": ATT_NAME, field: attr_outputs[field]}, "attribute")
    add("ncmpi_inq_attid", {"ncid": NCID, "varid": ATT_VARID, "name": ATT_NAME, "idp": ("Output location for the attribute's zero-based ordinal number.", "Место для порядкового номера attribute с отсчётом от 0.", "out")}, "attribute")
    add("ncmpi_inq_attname", {"ncid": NCID, "varid": ATT_VARID, "attnum": ("Zero-based ordinal number of the attribute whose name is requested.", "Порядковый номер attribute, имя которого запрашивается, с отсчётом от 0."), "name": ("Writable buffer receiving the zero-terminated attribute name.", "Доступный для записи buffer для имени attribute с завершающим нулём.", "out")}, "attribute")
    add("ncmpi_copy_att", {"ncid_in": ("ID of the open source dataset.", "ID открытого исходного dataset."), "varid_in": ("Source variable ID, or NC_GLOBAL for a global attribute.", "ID исходной переменной либо NC_GLOBAL для global attribute."), "name": ATT_NAME, "ncid_out": ("ID of the open destination dataset.", "ID открытого dataset назначения."), "varid_out": ("Destination variable ID, or NC_GLOBAL for a global attribute.", "ID переменной назначения либо NC_GLOBAL для global attribute.")}, "attribute")
    add("ncmpi_rename_att", {"ncid": NCID, "varid": ATT_VARID, "name": ATT_NAME, "newname": ("New zero-terminated attribute name.", "Новое завершающееся нулём имя attribute.")}, "attribute")
    add("ncmpi_del_att", {"ncid": NCID, "varid": ATT_VARID, "name": ATT_NAME}, "attribute")
    add("ncmpi_inq_file_info ncmpi_get_file_info", {"ncid": NCID, "info_used": ("Output location for a duplicated MPI_Info object containing the effective file-access hints.", "Место для duplicated MPI_Info object с действующими file-access hints.", "out")}, "misc", "if (info_used != NULL)")
    add("ncmpi_inq_path", {"ncid": NCID, "pathlen": ("Output location for the pathname length, excluding the terminating zero.", "Место для длины pathname без завершающего нуля.", "out"), "path": ("Caller-allocated buffer receiving the pathname used to open or create the dataset, including the terminating zero.", "Выделенный вызывающим кодом buffer для pathname, использованного при открытии или создании dataset, включая завершающий нуль.", "out")}, "misc", "/* Get the file pathname")
    misc_outputs = {
        "put_size": ("size", "Number of bytes written to the file system so far.", "Число bytes, записанных в file system к этому моменту.", "/* the amount of writes"),
        "get_size": ("size", "Number of bytes read from the file system so far.", "Число bytes, прочитанных из file system к этому моменту.", "/* the amount of reads"),
        "header_size": ("size", "Size of the serialized file header in bytes, excluding the reserved padding.", "Размер сериализованного file header в bytes, без зарезервированного padding.", "if (header_size != NULL)"),
        "header_extent": ("extent", "Header extent in bytes, including padding up to the first variable's data.", "Header extent в bytes: header вместе с padding до данных первой переменной.", "if (header_extent != NULL)"),
        "recsize": ("recsize", "Size in bytes of one record across the dataset's record variables.", "Размер одного record в bytes по всем record variables dataset.", "if (recsize != NULL)"),
        "nreqs": ("nreqs", "Number of outstanding nonblocking read and write requests.", "Число незавершённых nonblocking read/write requests.", "if (nreqs != NULL)"),
        "buffer_usage": ("usage", "Current number of occupied bytes in the attached buffered-write storage.", "Текущее число занятых bytes в присоединённом storage для buffered write.", "if (usage != NULL)"),
        "buffer_size": ("buf_size", "Total capacity in bytes of the attached buffered-write storage.", "Полная capacity присоединённого storage для buffered write, в bytes.", "if (buf_size != NULL)"),
    }
    for suffix, (name, en, ru, anchor) in misc_outputs.items():
        add("ncmpi_inq_" + suffix, {"ncid": NCID, name: ("Output location for the " + en[0].lower() + en[1:], "Место для результата: " + ru[0].lower() + ru[1:], "out")}, "misc", anchor)
    add("ncmpi_inq_striping", {"ncid": NCID, "striping_size": ("Output location for the file-system stripe size from MPI-IO hints; zero when unavailable.", "Место для размера file-system stripe из MPI-IO hints; 0, если сведений нет.", "out"), "striping_count": ("Output location for the stripe count from MPI-IO hints; zero when unavailable.", "Место для stripe count из MPI-IO hints; 0, если сведений нет.", "out")}, "misc", "/* obtain file (system) striping settings")
    add("ncmpi_buffer_attach", {"ncid": NCID, "bufsize": ("Capacity in bytes to allocate for buffered nonblocking writes on this dataset.", "Capacity в bytes для выделяемого buffer nonblocking writes этого dataset.")}, "bput", "ncmpio_buffer_attach(void")
    add("ncmpi_inq_files_opened", {"num": ("Required output location for the number of currently open datasets.", "Обязательное место для числа открытых datasets.", "out"), "ncids": ("Optional output array receiving the open dataset IDs; NULL requests only the count.", "Необязательный output array для ID открытых datasets; NULL запрашивает только их число.", "out")})
    for suffix, en, ru in (("size", "Current aggregate bytes allocated by PnetCDF and not yet freed.", "Текущее суммарное число bytes, выделенных PnetCDF и ещё не освобождённых."), ("max_size", "Maximum aggregate allocated-byte count recorded by PnetCDF's allocation tracing.", "Максимальное суммарное число выделенных bytes, зарегистрированное allocation tracing PnetCDF.")):
        add("ncmpi_inq_malloc_" + suffix, {"size": (en, ru, "out")}, "malloc")
    for symbol in ("ncmpi_wait", "ncmpi_wait_all", "ncmpi_cancel"):
        cancel = symbol.endswith("cancel")
        add(symbol, {"ncid": NCID, "num" if cancel else "count": ("Number of request IDs in the request array, or a supported NC_REQ_ALL/NC_GET_REQ_ALL/NC_PUT_REQ_ALL selector.", "Число request IDs в array либо поддерживаемый selector NC_REQ_ALL/NC_GET_REQ_ALL/NC_PUT_REQ_ALL."), "reqs" if cancel else "array_of_requests": ("Input/output array of request IDs to cancel." if cancel else "Input/output array of request IDs to complete.", "Input/output array ID отменяемых requests." if cancel else "Input/output array ID завершаемых requests.", "inout"), "statuses" if cancel else "array_of_statuses": ("Optional output array of per-request status codes; NULL discards individual statuses.", "Необязательный output array отдельных request status codes; NULL пропускает эти результаты.", "out")})
        count_key = "num" if cancel else "count"
        old = entries[symbol][count_key]
        entries[symbol][count_key] = Role(old.en, old.ru, "wait",
            "argument num_req can be NC_REQ_ALL" if cancel else "Input value of num_reqs can be NC_REQ_ALL")
    add("ncmpi_strerror ncmpi_strerrno", {"err": ("NetCDF/PnetCDF error code to describe.", "NetCDF/PnetCDF error code, для которого запрашивается описание.")}, "man", "DECL(RETSTR(), strerror")
    # CDL helpers expose parsed header metadata, not an open netCDF dataset.
    hid = Role("ID of a parsed CDL header returned by cdl_hdr_open.", "ID разобранного CDL header, полученный от cdl_hdr_open.", "cdl", "/* Reads a CDL header file")
    add("cdl_hdr_open", {"filename": ("Path of the text CDL header file to parse.", "Путь к текстовому файлу CDL header для разбора."), "hid": ("Output location for the parsed CDL header ID.", "Место для ID разобранного CDL header.", "out")}, "cdl")
    add("cdl_hdr_close", {"hid": hid}, "cdl")
    for suffix, field, en, ru in (("format", "format", "CDF format number stored in the parsed header.", "Номер CDF format в разобранном header."), ("ndims", "ndims", "Number of dimensions in the parsed CDL header.", "Число dimensions в разобранном CDL header."), ("nvars", "nvars", "Number of variables in the parsed CDL header.", "Число переменных в разобранном CDL header.")):
        add("cdl_hdr_inq_" + suffix, {"hid": hid, field: (en, ru, "out")}, "cdl")
    cdl_varid = ("Variable ID in the parsed header; NC_GLOBAL selects global attributes.", "ID переменной в разобранном header; NC_GLOBAL выбирает global attributes.")
    add("cdl_hdr_inq_nattrs", {"hid": hid, "varid": cdl_varid, "nattrs": ("Output location for the number of attributes in the selected scope.", "Место для числа attributes выбранной области.", "out")}, "cdl")
    borrowed_name = ("Output location for a pointer to the header's stored name; do not modify the returned string.", "Место для pointer на имя в storage header; возвращённую string изменять нельзя.", "out")
    add("cdl_hdr_inq_dim", {"hid": hid, "dimid": ("Dimension ID in the parsed CDL header.", "ID dimension в разобранном CDL header."), "name": borrowed_name, "size": ("Output location for the stored dimension size.", "Место для сохранённого размера dimension.", "out")}, "cdl")
    add("cdl_hdr_inq_var", {"hid": hid, "varid": ("Variable ID in the parsed CDL header.", "ID переменной в разобранном CDL header."), "name": borrowed_name, "xtype": ("Output location for the external netCDF datatype.", "Место для внешнего netCDF datatype.", "out"), "ndims": ("Output location for the variable's dimension count.", "Место для числа dimensions переменной.", "out"), "dimids": ("Output location for a pointer to the stored dimension-ID array; do not modify that array.", "Место для pointer на сохранённый array ID dimensions; изменять этот array нельзя.", "out")}, "cdl")
    add("cdl_hdr_inq_attr", {"hid": hid, "varid": cdl_varid, "attrid": ("Zero-based attribute index within the selected variable or global scope.", "Index attribute в выбранной переменной или global scope, с отсчётом от 0."), "name": borrowed_name, "xtype": ("Output location for the attribute's external netCDF datatype.", "Место для внешнего netCDF datatype attribute.", "out"), "nelems": ("Output location for the number of stored attribute elements.", "Место для числа сохранённых элементов attribute.", "out"), "value": ("Output location for a pointer to the stored attribute values in external big-endian representation; do not modify those values.", "Место для pointer на сохранённые значения attribute во внешнем big-endian representation; изменять эти значения нельзя.", "out")}, "cdl")
    return entries


METADATA = metadata_roles()


def collect_pnetcdf_argument_semantics(project_root, records, source_revision):
    """Return only verified missing PnetCDF meanings, keyed by ID and C name."""
    selected = [record for record in records.values() if record.get("component") == PNETCDF
                and any(not arg.get("description") for arg in record.get("arguments", []))]
    if not selected:
        return {}
    sources = Sources(project_root, source_revision)
    header = sources.text("header")
    result = {}
    for record in selected:
        symbol = record["symbol"]
        arguments = record["arguments"]
        declared = declared_parameters(header, symbol)
        if declared is None:
            continue
        actual = [(arg["c_name"], normalized_type(arg["c_type"])) for arg in arguments]
        if actual != declared:
            raise ValueError("Argument vector differs from reviewed PnetCDF header: " + symbol)
        roles = family_roles(symbol, arguments)
        if roles is None:
            roles = METADATA.get(symbol)
        if roles is None:
            continue
        if roles.keys() != {arg["c_name"] for arg in arguments}:
            raise ValueError("Incomplete reviewed argument roles: " + symbol)
        meanings = {}
        for argument in arguments:
            if argument.get("description"):
                continue
            role = roles[argument["c_name"]]
            meanings[argument["c_name"]] = {"description": role.en, "description_ru": role.ru,
                "direction": role.direction, "source": sources.evidence(role), "meaning_kind": "verified_family"}
        if meanings:
            result[record["id"]] = meanings
    return result


SDL = "platform_extra:sdl3"
SDL_ROOT = "third_party/lmx_c99_compact/vendor/sdl3/"
SDL_REVIEWED = {
    "SDL_endian.h": ("include/SDL3/SDL_endian.h", "19405eb59c29e5a4eb69afdcf3c38bd678fcf5660a529ec0b8015a82ba602d91"),
    "SDL_error.h": ("include/SDL3/SDL_error.h", "c3fb65e2899d341f84ab3a0bbe99646d51efab252290fff28ce36ffc7b5f9a34"),
    "SDL_init.h": ("include/SDL3/SDL_init.h", "4b13bf96c7f2c2efd1bdf9d935ab0d436cd238d626f5f09bd7f27adeff27b0c7"),
    "SDL_iostream.h": ("include/SDL3/SDL_iostream.h", "81f8719b82f61d00a96dac7b97313115172e82e05361878dbcbaad96e334aed8"),
    "SDL_log.h": ("include/SDL3/SDL_log.h", "15f28418f4fe636b41f78541bd73217c32ec0e11a2ef0f39c2ba8033fc3702cf"),
    "SDL_render.h": ("include/SDL3/SDL_render.h", "110376ab20590a303ea8430d2311d0a4f9dc18f8b59f0c5e520c4dcd624901bb"),
    "SDL_stdinc.h": ("include/SDL3/SDL_stdinc.h", "e0d5fca5b28872c2bb67daed0d4c3ad38d349a5a790b85193f02b917f941ce35"),
    "SDL_test_assert.h": ("include/SDL3/SDL_test_assert.h", "016c81211ca7d724e7482d55914900ec25d72efe3117e363f069aa7ae167866a"),
    "SDL_test_compare.h": ("include/SDL3/SDL_test_compare.h", "d4f06234ec5734cea2ecfe0513cb6ecd1c7e13b3bd04a5f5940763dfd0b9c140"),
    "SDL_test_crc32.h": ("include/SDL3/SDL_test_crc32.h", "7d5b4fc7c7bea9e7355198c1b479700ce078a0e2a6aad4ef1cdd767c06407c16"),
    "SDL_test_font.h": ("include/SDL3/SDL_test_font.h", "14079a136e0399c71e6b148ce80c6a9b0e392cc1851c6ce8ef7736d4b0c9b42b"),
    "SDL_test_log.h": ("include/SDL3/SDL_test_log.h", "001e91743189c4468dd3e93afcb4ccd55f09bd28ed794611323bee41530c7ff7"),
    "SDL_test_assert.c": ("src/test/SDL_test_assert.c", "069703ddd2b1e4a2433e88a8c1282cf482b781ac0bfab90c728e7a735bab9442"),
    "SDL_test_compare.c": ("src/test/SDL_test_compare.c", "8c97a3e3b1ce18098a82759f65a678a98413fff539b9e8a92775a1b66619da87"),
    "SDL_test_crc32.c": ("src/test/SDL_test_crc32.c", "a9081ddc194f30347951eae44722ec96101ec5a60ae97d2d27156d310b2de628"),
    "SDL_test_font.c": ("src/test/SDL_test_font.c", "daf42297b1b1e299831d6c8172ea4a2287ae7156dc0abded34f9492083a2ef04"),
    "SDL_test_log.c": ("src/test/SDL_test_log.c", "17bbf161a7ebeef3d7c89fd5d67c736b88e4b762bce16eba67424c556cc473ce"),
}
SDL_FORMAT_FUNCTIONS = {
    **{name: ("SDL_log.h", "fmt") for name in (
        "SDL_Log", "SDL_LogCritical", "SDL_LogDebug", "SDL_LogError", "SDL_LogInfo",
        "SDL_LogMessage", "SDL_LogTrace", "SDL_LogVerbose", "SDL_LogWarn")},
    **{name: ("SDL_stdinc.h", "fmt") for name in ("SDL_asprintf", "SDL_snprintf", "SDL_swprintf")},
    **{name: ("SDL_test_assert.c", "assertDescription") for name in (
        "SDLTest_Assert", "SDLTest_AssertCheck", "SDLTest_AssertPass")},
    **{name: ("SDL_test_log.c", "fmt") for name in ("SDLTest_Log", "SDLTest_LogError", "SDLTest_LogMessage")},
    "SDLTest_TextWindowAddText": ("SDL_test_font.c", "fmt"),
    "SDL_IOprintf": ("SDL_iostream.h", "fmt"),
    "SDL_RenderDebugTextFormat": ("SDL_render.h", "fmt"),
    "SDL_SetError": ("SDL_error.h", "fmt"),
}


def sdl_roles(symbol):
    if symbol in SDL_FORMAT_FUNCTIONS:
        source, formal = SDL_FORMAT_FUNCTIONS[symbol]
        return {"varargs": Role(
            "Additional arguments for the printf-style " + formal + " format string; their number and types must match its conversions.",
            "Дополнительные аргументы printf-style format string " + formal + "; их число и types должны соответствовать conversions этой string.",
            source, symbol + "(", "")}
    if symbol == "SDL_sscanf":
        return {"varargs": Role("Pointers to writable values receiving the scanned items; each pointer type must match the corresponding fmt conversion.",
            "Pointers на доступные для записи значения, куда поступают распознанные items; type каждого pointer должен соответствовать conversion в fmt.",
            "SDL_stdinc.h", "\\param ... a list of pointers to values", "out")}
    if symbol in {"SDL_Swap16", "SDL_Swap32", "SDL_Swap64"}:
        return {"arg1": Role("The integer value whose byte order is reversed.",
            "Целое значение, порядок bytes которого разворачивается.", "SDL_endian.h", "\\param x the value to byte-swap.")}
    if symbol == "SDL_SetAppMetadataProperty":
        return {
            "name": Role("Name of the application metadata property to set.", "Имя устанавливаемого app metadata property.", "SDL_init.h", "\\param name the name of the metadata property"),
            "value": Role("New property value, or NULL to remove that metadata property.", "Новое значение property либо NULL для удаления этого metadata property.", "SDL_init.h", "\\param value the value of the property, or NULL"),
        }
    if symbol in {"SDL_size_mul_check_overflow_builtin", "SDL_size_add_check_overflow_builtin"}:
        multiply = "_mul_" in symbol
        return {
            "a": Role("Multiplicand of the size_t multiplication." if multiply else "First addend of the size_t addition.", "Множимое операции size_t multiplication." if multiply else "Первое слагаемое size_t addition.", "SDL_stdinc.h", symbol + "("),
            "b": Role("Multiplier of the size_t multiplication." if multiply else "Second addend of the size_t addition.", "Множитель операции size_t multiplication." if multiply else "Второе слагаемое size_t addition.", "SDL_stdinc.h", symbol + "("),
            "ret": Role("Non-NULL output pointer receiving the multiplication result when no overflow occurs." if multiply else "Non-NULL output pointer receiving the addition result when no overflow occurs.", "Ненулевой output pointer для результата умножения при отсутствии overflow." if multiply else "Ненулевой output pointer для результата сложения при отсутствии overflow.", "SDL_stdinc.h", symbol + "(", "out"),
        }
    if symbol in {"SDLTest_Crc32CalcStart", "SDLTest_Crc32CalcEnd", "SDLTest_Crc32CalcBuffer"}:
        roles = {"crcContext": Role("CRC32 context for the calculation sequence; this step checks that it is non-NULL.", "CRC32 context последовательности вычислений; на этом шаге проверяется, что он не NULL.", "SDL_test_crc32.c", symbol + "(")}
        if symbol.endswith("Start"):
            roles["crc32"] = Role("Output location for the initial CRC32 register value 0xffffffff.", "Место для начального значения CRC32 register: 0xffffffff.", "SDL_test_crc32.c", "*crc32 = 0xffffffff;", "out")
        elif symbol.endswith("End"):
            roles["crc32"] = Role("Input/output CRC32 state; its bitwise complement becomes the final checksum.", "Input/output CRC32 state; побитовое дополнение этого state становится итоговой checksum.", "SDL_test_crc32.c", "*crc32 = (~(*crc32));", "inout")
        else:
            roles.update({
                "crcContext": Role("Initialized CRC32 context supplying the byte lookup table.", "Инициализированный CRC32 context с byte lookup table.", "SDL_test_crc32.c", "crcContext->crc32_table[(crc ^ *p)"),
                "inBuf": Role("Input byte buffer whose contents are added to the running CRC32.", "Входной byte buffer, содержимое которого добавляется к текущей CRC32.", "SDL_test_crc32.c", "for (p = inBuf; inLen > 0;"),
                "inLen": Role("Number of bytes to read from inBuf.", "Число bytes для чтения из inBuf.", "SDL_test_crc32.c", "for (p = inBuf; inLen > 0;"),
                "crc32": Role("Input/output running CRC32 state, updated with the bytes from inBuf.", "Input/output state текущей CRC32, обновляемый bytes из inBuf.", "SDL_test_crc32.c", "crc = *crc32;", "inout"),
            })
        return roles
    if symbol == "SDLTest_CompareSurfacesIgnoreTransparentPixels":
        return {
            "surface": Role("Surface whose RGB pixels are compared with the reference surface.", "Surface, RGB pixels которой сравниваются с reference surface.", "SDL_test_compare.c", symbol + "("),
            "referenceSurface": Role("Reference surface; positions whose reference alpha is SDL_ALPHA_TRANSPARENT are skipped.", "Reference surface; позиции с alpha, равной SDL_ALPHA_TRANSPARENT в reference, пропускаются.", "SDL_test_compare.c", "if (Ad == SDL_ALPHA_TRANSPARENT)"),
            "allowable_error": Role("Maximum allowed sum of squared RGB differences for a pixel; a larger difference counts as a mismatch.", "Максимально допустимая сумма квадратов разностей RGB для pixel; большая разность считается несовпадением.", "SDL_test_compare.c", "if (Ad == SDL_ALPHA_TRANSPARENT)"),
        }
    return None


def sdl_declared_vectors(text, symbol):
    """Read the simple prototypes of the explicitly reviewed SDL operations."""
    pattern = (r"\b" + re.escape(symbol)
               + r"\s*\(((?:[^()]|SDL_OUT_Z_CAP\([^()]*\))*)\)\s*"
               r"(?:SDL_(?:PRINTF|WPRINTF|SCANF)_VARARG_FUNC\s*\(\s*\d+\s*\)\s*)?(?:;|\{)")
    vectors = []
    for match in re.finditer(pattern, text):
        vector = []
        for index, parameter in enumerate(match[1].split(","), 1):
            parameter = parameter.strip()
            if parameter in {"", "void"}:
                continue
            if parameter == "...":
                vector.append(("varargs", "..."))
                continue
            if re.fullmatch(r"Uint(?:16|32|64)", parameter):
                vector.append(("arg" + str(index), parameter))
                continue
            formal = re.search(r"\b([A-Za-z_]\w*)\s*$", parameter)
            if formal is None or not parameter[:formal.start()].strip():
                break
            vector.append((formal[1], normalized_type(parameter[:formal.start()])))
        else:
            vectors.append(vector)
    return vectors


def collect_sdl_argument_semantics(project_root, records, source_revision):
    selected = [record for record in records.values() if record.get("component") == SDL
                and record.get("symbol", "").startswith("SDL")
                and any(not arg.get("description") for arg in record.get("arguments", []))]
    if not selected:
        return {}
    sources = Sources(project_root, source_revision, SDL_ROOT, SDL_REVIEWED,
                      "reviewed_sdl_argument_semantics")
    result = {}
    for record in selected:
        roles = sdl_roles(record["symbol"])
        if roles is None:
            continue
        declarations = [source for source in record.get("sources", []) if source.get("role") == "native_declaration"]
        if len(declarations) != 1:
            raise ValueError("Expected one reviewed SDL declaration: " + record["symbol"])
        relative = declarations[0]["path"]
        key = Path(relative).name
        if key not in SDL_REVIEWED or relative != SDL_ROOT + SDL_REVIEWED[key][0]:
            raise ValueError("SDL declaration lies outside its reviewed header: " + relative)
        vectors = sdl_declared_vectors(sources.text(key), record["symbol"])
        actual = [(arg["c_name"], normalized_type(arg["c_type"])) for arg in record["arguments"]]
        if actual not in vectors:
            raise ValueError("Argument vector differs from reviewed SDL header: " + record["symbol"])
        meanings = {}
        for argument in record["arguments"]:
            role = roles.get(argument["c_name"])
            if role is None or argument.get("description"):
                continue
            info = {"description": role.en, "description_ru": role.ru,
                    "source": sources.evidence(role), "meaning_kind": "verified_family"}
            if role.direction:
                info["direction"] = role.direction
            meanings[argument["c_name"]] = info
        if meanings:
            result[record["id"]] = meanings
    return result


NETCDF = "scientific_formats:netcdf"
NC_ROOT = "third_party/lmx_c99_compact/vendor/netcdf/"
NC_REVIEWED = {
    "header": ("include/netcdf.h", "2bff59e03bcb5a724e1d085ee237061d1afccbf478bfa42e01009eb7de147e3a"),
    "man": ("docs/netcdf.m4", "6159ce6c044333f83fb2a01072c1e0534630c4c5cdd97643b6b27bc694575be0"),
    "get": ("libdispatch/dvarget.c", "767850ed527ebe6844f439ec4d9147dee6e917675d0622df17be3c6cb133e69f"),
    "put": ("libdispatch/dvarput.c", "3b31b32d23a84961416a589cce3abef2d5327b8020fb167018f97ef55ce404f8"),
}
NC_VARIABLE_FAMILY = re.compile(
    r"nc_(get|put)_var(1|a|s|m)?(?:_(text|schar|uchar|ubyte|short|ushort|int|uint|long|float|double|longlong|ulonglong|string))?")


def netcdf_variable_roles(symbol):
    match = NC_VARIABLE_FAMILY.fullmatch(symbol)
    if not match:
        return None
    operation, selection, _ = match.groups()
    roles = {
        "ncid": Role("ID of the open netCDF dataset or group containing the variable.",
                     "ID открытого netCDF dataset или group, содержащего переменную.",
                     "get", "\\param ncid NetCDF or group ID."),
        "varid": Role("ID of the variable within that netCDF dataset or group.",
                      "ID переменной в этом netCDF dataset или group.", "man", "IVARID()\nis the ID"),
    }
    if selection == "1":
        roles["indexp"] = Role("Zero-based coordinates of the single element; one index per variable dimension, in declaration order.",
            "Координаты единственного элемента с отсчётом от 0; по одному index на dimension переменной, в порядке объявления.",
            "man", "IINDEX()\nspecifies")
    elif selection:
        roles["startp"] = Role("Zero-based starting coordinates of the selected array section, one per variable dimension.",
            "Начальные координаты выбранного участка array с отсчётом от 0, по одной на dimension переменной.",
            "man", "ISTART()\nspecifies")
        roles["countp"] = Role("Number of selected elements along each variable dimension, in the same order as startp.",
            "Число выбранных элементов по каждой dimension переменной, в том же порядке, что startp.",
            "man", "ICOUNT()\nspecifies")
        if selection in {"s", "m"}:
            roles["stridep"] = Role("Sampling interval along each variable dimension, measured in elements. NULL means an interval of 1 in every dimension.",
                "Шаг выборки по каждой dimension переменной, в элементах. NULL задаёт шаг 1 по всем dimensions.",
                "man", "ISTRIDE()\nspecifies")
        if selection == "m":
            roles["imapp"] = Role("Memory distance between adjacent elements along each variable dimension, in elements rather than bytes. NULL uses the same layout as the variable.",
                "Расстояние в memory между соседними элементами по каждой dimension переменной, в элементах. NULL использует тот же layout, что у переменной.",
                "man", "IMAP()\nspecifies")
    if operation == "get":
        roles["ip"] = Role("Writable buffer receiving the selected variable values; the caller provides storage for all selected elements.",
            "Доступный для записи buffer для выбранных значений переменной; caller выделяет storage для всех выбранных элементов.",
            "get", "\\param value Pointer where the data will be copied.", "out")
    else:
        roles["op"] = Role("Input buffer containing the variable values to write for the selected elements.",
            "Входной buffer со значениями переменной, записываемыми для выбранных элементов.",
            "put", "nc_put_var(int ncid, int varid, const void *op)")
    return roles


def collect_netcdf_argument_semantics(project_root, records, source_revision):
    selected = [record for record in records.values() if record.get("component") == NETCDF
                and NC_VARIABLE_FAMILY.fullmatch(record.get("symbol", ""))
                and any(not arg.get("description") for arg in record.get("arguments", []))]
    if not selected:
        return {}
    sources = Sources(project_root, source_revision, NC_ROOT, NC_REVIEWED,
                      "reviewed_netcdf_argument_semantics")
    header = sources.text("header")
    result = {}
    for record in selected:
        symbol = record["symbol"]
        actual = [(arg["c_name"], normalized_type(arg["c_type"])) for arg in record["arguments"]]
        if declared_parameters(header, symbol) != actual:
            raise ValueError("Argument vector differs from reviewed netCDF header: " + symbol)
        roles = netcdf_variable_roles(symbol)
        if roles.keys() != {arg["c_name"] for arg in record["arguments"]}:
            raise ValueError("Incomplete reviewed netCDF argument roles: " + symbol)
        # The family is documented together. Its typed wrappers still have to
        # be present in the reviewed implementation, as well as in the header.
        operation = NC_VARIABLE_FAMILY.fullmatch(symbol)[1]
        if not re.search(r"\b" + re.escape(symbol) + r"\s*\(", sources.text(operation)):
            raise ValueError("Reviewed netCDF variable implementation absent: " + symbol)
        meanings = {}
        for argument in record["arguments"]:
            if argument.get("description"):
                continue
            role = roles[argument["c_name"]]
            meanings[argument["c_name"]] = {"description": role.en, "description_ru": role.ru,
                "direction": role.direction, "source": sources.evidence(role), "meaning_kind": "verified_family"}
        if meanings:
            result[record["id"]] = meanings
    return result


SODIUM = "base:libsodium"
SODIUM_ROOT = "third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/"
SODIUM_REVIEWED = {
    'crypto_stream/salsa208/ref/stream_salsa208_ref.c': ('crypto_stream/salsa208/ref/stream_salsa208_ref.c', '752f3518f8facd2dd73052e41db1af2dc23a68d887720d6b055daa4f5d76e21d'),
    'crypto_stream/salsa2012/ref/stream_salsa2012_ref.c': ('crypto_stream/salsa2012/ref/stream_salsa2012_ref.c', '20cc0512f97f70bcf65561e9bef9f0b042ab49640c443d7e9d454d2401ca166a'),
    'crypto_aead/aegis128l/aead_aegis128l.c': ('crypto_aead/aegis128l/aead_aegis128l.c', '96b73322fa01edd4c0eb8eb6105a49bf1603154f998745c49a4b9aa2e56ea092'),
    'crypto_aead/aegis256/aead_aegis256.c': ('crypto_aead/aegis256/aead_aegis256.c', 'a9251c6f7eb3a39d202a3111a1258232f80195fd946cbf3466f630d95361dd38'),
    'crypto_aead/aes256gcm/aead_aes256gcm.c': ('crypto_aead/aes256gcm/aead_aes256gcm.c', '9e2a97db7f9d53e1ee403d265874a37ff75cea7679a9e1e908c482b936f68fa1'),
    'crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c': ('crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c', '9bb88570c7d4bef26102b2f963f03fd6da80b4472b14c302a8c0c7fa90a3c51e'),
    'crypto_aead/chacha20poly1305/aead_chacha20poly1305.c': ('crypto_aead/chacha20poly1305/aead_chacha20poly1305.c', '23dc6ec560c5c79d6f50141cf96319449042380a2e23c96e3aec6ff2f5919b22'),
    'crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c': ('crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c', '0941f6bcc3a781168fbeaf7b6bda820a062d40978e20b268812568c4285776c2'),
    'crypto_auth/crypto_auth.c': ('crypto_auth/crypto_auth.c', '0949551db403830e60d0526a2074a12c9cdfc4772ea9706a6ed1e205b676d40c'),
    'crypto_auth/hmacsha256/auth_hmacsha256.c': ('crypto_auth/hmacsha256/auth_hmacsha256.c', 'b85f3421505b2151222704c0d6e9eeaef6a036e41fe040e554b8efad6974360c'),
    'crypto_auth/hmacsha512/auth_hmacsha512.c': ('crypto_auth/hmacsha512/auth_hmacsha512.c', 'dfab05ce17ad825c5733043337ad5078e30f42db162dddfde8d1b868d212fd18'),
    'crypto_auth/hmacsha512256/auth_hmacsha512256.c': ('crypto_auth/hmacsha512256/auth_hmacsha512256.c', '00c3cf87a9765b90f5432c8705b4cd074938c46da2265bdaac69ee214d043fe5'),
    'crypto_box/crypto_box.c': ('crypto_box/crypto_box.c', '8741972f4f816baaf1b7409cd6412b06f85b8d02ee9aef9161522f5591b50911'),
    'crypto_box/crypto_box_easy.c': ('crypto_box/crypto_box_easy.c', '2907cbad61e9d2cdaa7cf3f7f35196e5a3bd070c8e0cfcfbe0a16f2ef0cc5f63'),
    'crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c': ('crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c', 'aa8f07e7f107c1753ea18500363ff8eb2b4487e15a1f78ed5227d7234bdee8f1'),
    'crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c': ('crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c', '8d26f13312405f057e690db240c3e5dc296a582dec38dbe61d13b9c4a5d19d95'),
    'crypto_hash/crypto_hash.c': ('crypto_hash/crypto_hash.c', 'bdc3db640637230f93fa859bc2715ec5905d911d32817b2fdf3bbf787b98d293'),
    'crypto_hash/sha256/cp/hash_sha256_cp.c': ('crypto_hash/sha256/cp/hash_sha256_cp.c', '6bf28c4633eea0ad9c6cf7aafb078fab63d52199a718b5b2311ff5935bfad1fb'),
    'crypto_hash/sha3/hash_sha3.c': ('crypto_hash/sha3/hash_sha3.c', '4c49bc43b001581a5d4036717371bb4a6cc89e2c2d72c3bee65ffcc4bf087137'),
    'crypto_hash/sha512/cp/hash_sha512_cp.c': ('crypto_hash/sha512/cp/hash_sha512_cp.c', '5b796efeaf882feda2e79c62d060d36208f2a469b52df9649c23b39253ca408b'),
    'crypto_onetimeauth/crypto_onetimeauth.c': ('crypto_onetimeauth/crypto_onetimeauth.c', 'f9ccd6b3801c5819855a24bc3a0ad3ed4a9f397d59286fd4b9cff2063051711e'),
    'crypto_onetimeauth/poly1305/onetimeauth_poly1305.c': ('crypto_onetimeauth/poly1305/onetimeauth_poly1305.c', '0bbd1eec53c47abe43246962c8e655f7c159d152205b107c09d189e8d92792ad'),
    'crypto_secretbox/crypto_secretbox.c': ('crypto_secretbox/crypto_secretbox.c', '7c9a3e3a11e709094c3c5fbdf0851810427dbca514c69bb22aabd97c148731a3'),
    'crypto_secretbox/crypto_secretbox_easy.c': ('crypto_secretbox/crypto_secretbox_easy.c', 'b4debbf698d80e4c27477570b93fe9be6d5c4067c04b5a8eb89062bb6b3dd0ea'),
    'crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c': ('crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c', '806e3b147f3dc1cbccfa53c7887193928013f36b852f39a8e1c30cb253844ec5'),
    'crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c': ('crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c', '42d474cdc23d74da0cd8cdf7fdb0bc19073e6290080305d370d4c9181608039e'),
    'crypto_stream/chacha20/stream_chacha20.c': ('crypto_stream/chacha20/stream_chacha20.c', '7b732ebaa223dea9b716f97baf21d4c3b65dcc6cd6a31dfe4669f9779b21c2d4'),
    'crypto_stream/crypto_stream.c': ('crypto_stream/crypto_stream.c', 'c22d3728361f741eb89c220d0f2289168e1cf4ccc129f4bf6f6858dc209184f3'),
    'crypto_stream/salsa20/stream_salsa20.c': ('crypto_stream/salsa20/stream_salsa20.c', 'c6c04b4e217544a164d02e25de9fd804f20895aaa9d5ca72b59b5a822ca55a81'),
    'crypto_stream/salsa2012/stream_salsa2012.c': ('crypto_stream/salsa2012/stream_salsa2012.c', '2aaba5e9e9c6db319ff14e5dea314e911cfb10298430d202d66cea3f33b484dd'),
    'crypto_stream/salsa208/stream_salsa208.c': ('crypto_stream/salsa208/stream_salsa208.c', 'e811f440cf24dbeb8abe93164c4f5abfbb7bca17d1b3e1bb03f2b0c02e2bcdfa'),
    'crypto_stream/xchacha20/stream_xchacha20.c': ('crypto_stream/xchacha20/stream_xchacha20.c', 'c0dec48d717be32ac17e4f1c572bc35628e6e9c569333e380708487ec794a73b'),
    'crypto_stream/xsalsa20/stream_xsalsa20.c': ('crypto_stream/xsalsa20/stream_xsalsa20.c', '0c3d8b9b45ee606ac9b7a4b651347e72b2f629e6d17e513c7a7aa161058c4aec'),
    'include/sodium/crypto_aead_aegis128l.h': ('include/sodium/crypto_aead_aegis128l.h', 'ded06ba339dfb2e2a5442f8838b7dd1428879828b88c79f20b72c1b3f85782a2'),
    'include/sodium/crypto_aead_aegis256.h': ('include/sodium/crypto_aead_aegis256.h', '112b4b9540fc65ed37dbab20285ea3da3e4c827d26792d5bf046e0c2c92978f8'),
    'include/sodium/crypto_aead_aes256gcm.h': ('include/sodium/crypto_aead_aes256gcm.h', 'b9d20e820519211b0cdbc37ccfad2195ccf1b0009965840ea87865054b7aab4e'),
    'include/sodium/crypto_aead_chacha20poly1305.h': ('include/sodium/crypto_aead_chacha20poly1305.h', '829054e89c68f98c660c5f5cc65318e2fda345a888a0c337534a338bc96ee757'),
    'include/sodium/crypto_aead_xchacha20poly1305.h': ('include/sodium/crypto_aead_xchacha20poly1305.h', 'be76cd253ee5ba929156186ff6b21477dac7f5e8d23da881b5a7babc3c2eba39'),
    'include/sodium/crypto_auth.h': ('include/sodium/crypto_auth.h', '6728e121bde1e328687d7222fe29e0eb5f95fecc982f179f2788735369da8fa2'),
    'include/sodium/crypto_auth_hmacsha256.h': ('include/sodium/crypto_auth_hmacsha256.h', '634f263b6bdb1c58b6b04172a1cec7cb9e114030227e3df36901240101a4f866'),
    'include/sodium/crypto_auth_hmacsha512.h': ('include/sodium/crypto_auth_hmacsha512.h', '696d1cad98c16cb4fb63d0cf3ab3bc581ead5e1130e42915e9349be1b6c4357f'),
    'include/sodium/crypto_auth_hmacsha512256.h': ('include/sodium/crypto_auth_hmacsha512256.h', 'a30f9c02e3b60842200523c062e2da1a29c9cc61a3cae10203a468a70fd41816'),
    'include/sodium/crypto_box.h': ('include/sodium/crypto_box.h', '400153ce5d5c5da3513738b3e5b34c39f99fb9839a5ba5a01684d7e6ecfe1026'),
    'include/sodium/crypto_box_curve25519xchacha20poly1305.h': ('include/sodium/crypto_box_curve25519xchacha20poly1305.h', 'fd18828324c974159902e1fb21813b9c0be04da96ccb96f261bf989ddd7fd87a'),
    'include/sodium/crypto_box_curve25519xsalsa20poly1305.h': ('include/sodium/crypto_box_curve25519xsalsa20poly1305.h', '069ca8e79bcc8d316ef614f73383644b5490d22391283e1dfc9a9b3cdc6baf31'),
    'include/sodium/crypto_hash.h': ('include/sodium/crypto_hash.h', 'cab323e1104af62880afeddcd29a347c2c2954d33cc6646f33b6b7c5c42b4840'),
    'include/sodium/crypto_hash_sha256.h': ('include/sodium/crypto_hash_sha256.h', 'cdbed462d0edb03afe0a1a34c62fdc45d0728a68a01a121b69b081e016d72f68'),
    'include/sodium/crypto_hash_sha3.h': ('include/sodium/crypto_hash_sha3.h', 'ce2476af0205ee30352f4256d75ac984f60fc5d6ba26d473165697c047572330'),
    'include/sodium/crypto_hash_sha512.h': ('include/sodium/crypto_hash_sha512.h', 'b0d62c01d3fc61ec54b6bed58ed42b57602da3413979a34e285d8aab4472b8bf'),
    'include/sodium/crypto_onetimeauth.h': ('include/sodium/crypto_onetimeauth.h', '4d07e9033ba62f556ceb3a7412226e0d74481014026953d6815cb5c4d9955891'),
    'include/sodium/crypto_onetimeauth_poly1305.h': ('include/sodium/crypto_onetimeauth_poly1305.h', '975d68c7eb7ad13df9aba0ef536a2799b9470ecb35f8f1a90383bde7207b859b'),
    'include/sodium/crypto_secretbox.h': ('include/sodium/crypto_secretbox.h', '49655e9cf0302539ffa7de8d025f598fea330481575e767c134c5e06a2ac1f55'),
    'include/sodium/crypto_secretbox_xchacha20poly1305.h': ('include/sodium/crypto_secretbox_xchacha20poly1305.h', 'dbbe1bf02d5abd16ad0604b9ff976f028340eac0eecd3ea5dd3512e29cfdd9b6'),
    'include/sodium/crypto_secretbox_xsalsa20poly1305.h': ('include/sodium/crypto_secretbox_xsalsa20poly1305.h', 'c03da9bf0c12555ba39a86ba9bf8e923272f5721530de69d658b477d2da27321'),
    'include/sodium/crypto_stream.h': ('include/sodium/crypto_stream.h', '8a8d9eb227bae361f4af71bbea29b4aea352042f32594a687e5d54eb7129ca5f'),
    'include/sodium/crypto_stream_chacha20.h': ('include/sodium/crypto_stream_chacha20.h', 'e4ece6ece524777d8fab8c73e91e87b83303f7689a74f54f67cf35aa816f22af'),
    'include/sodium/crypto_stream_salsa20.h': ('include/sodium/crypto_stream_salsa20.h', '9d0e95c2814b77ebae7bd41badb0287625f9292740dfcde814cb0c7d2bb1f8f7'),
    'include/sodium/crypto_stream_salsa2012.h': ('include/sodium/crypto_stream_salsa2012.h', 'f4bc10302377a3d06eb1eb15fa664db8f53af788ba432187da626f374802f0bf'),
    'include/sodium/crypto_stream_salsa208.h': ('include/sodium/crypto_stream_salsa208.h', '24772a4c3ba6363f037b003855a7dd6d430f60e849a7880bd5d774ceacdbb7a2'),
    'include/sodium/crypto_stream_xchacha20.h': ('include/sodium/crypto_stream_xchacha20.h', '676427c59256a5be18fd2f169387d002cc0888ab45b3dffa77ae316455847d2a'),
    'include/sodium/crypto_stream_xsalsa20.h': ('include/sodium/crypto_stream_xsalsa20.h', 'e543c52f1f0c2f381566fd9800c1d67b24bd64322cea6cd49ef458b695ba27d7'),
}
SODIUM_FAMILIES = {
    'crypto_aead_chacha20poly1305': ('aead', 'include/sodium/crypto_aead_chacha20poly1305.h', ['crypto_aead/chacha20poly1305/aead_chacha20poly1305.c']),
    'crypto_aead_chacha20poly1305_ietf': ('aead', 'include/sodium/crypto_aead_chacha20poly1305.h', ['crypto_aead/chacha20poly1305/aead_chacha20poly1305.c']),
    'crypto_aead_xchacha20poly1305_ietf': ('aead', 'include/sodium/crypto_aead_xchacha20poly1305.h', ['crypto_aead/xchacha20poly1305/aead_xchacha20poly1305.c']),
    'crypto_aead_aegis128l': ('aead', 'include/sodium/crypto_aead_aegis128l.h', ['crypto_aead/aegis128l/aead_aegis128l.c']),
    'crypto_aead_aegis256': ('aead', 'include/sodium/crypto_aead_aegis256.h', ['crypto_aead/aegis256/aead_aegis256.c']),
    'crypto_aead_aes256gcm': ('aead', 'include/sodium/crypto_aead_aes256gcm.h', ['crypto_aead/aes256gcm/aesni/aead_aes256gcm_aesni.c', 'crypto_aead/aes256gcm/aead_aes256gcm.c']),
    'crypto_stream': ('stream', 'include/sodium/crypto_stream.h', ['crypto_stream/crypto_stream.c']),
    'crypto_stream_xsalsa20': ('stream', 'include/sodium/crypto_stream_xsalsa20.h', ['crypto_stream/xsalsa20/stream_xsalsa20.c']),
    'crypto_stream_salsa20': ('stream', 'include/sodium/crypto_stream_salsa20.h', ['crypto_stream/salsa20/stream_salsa20.c']),
    'crypto_stream_salsa2012': ('stream', 'include/sodium/crypto_stream_salsa2012.h', ['crypto_stream/salsa2012/stream_salsa2012.c', 'crypto_stream/salsa2012/ref/stream_salsa2012_ref.c']),
    'crypto_stream_salsa208': ('stream', 'include/sodium/crypto_stream_salsa208.h', ['crypto_stream/salsa208/stream_salsa208.c', 'crypto_stream/salsa208/ref/stream_salsa208_ref.c']),
    'crypto_stream_xchacha20': ('stream', 'include/sodium/crypto_stream_xchacha20.h', ['crypto_stream/xchacha20/stream_xchacha20.c']),
    'crypto_stream_chacha20': ('stream', 'include/sodium/crypto_stream_chacha20.h', ['crypto_stream/chacha20/stream_chacha20.c']),
    'crypto_stream_chacha20_ietf': ('stream', 'include/sodium/crypto_stream_chacha20.h', ['crypto_stream/chacha20/stream_chacha20.c']),
    'crypto_auth': ('auth', 'include/sodium/crypto_auth.h', ['crypto_auth/crypto_auth.c']),
    'crypto_auth_hmacsha256': ('auth', 'include/sodium/crypto_auth_hmacsha256.h', ['crypto_auth/hmacsha256/auth_hmacsha256.c']),
    'crypto_auth_hmacsha512': ('auth', 'include/sodium/crypto_auth_hmacsha512.h', ['crypto_auth/hmacsha512/auth_hmacsha512.c']),
    'crypto_auth_hmacsha512256': ('auth', 'include/sodium/crypto_auth_hmacsha512256.h', ['crypto_auth/hmacsha512256/auth_hmacsha512256.c']),
    'crypto_onetimeauth': ('auth', 'include/sodium/crypto_onetimeauth.h', ['crypto_onetimeauth/crypto_onetimeauth.c']),
    'crypto_onetimeauth_poly1305': ('auth', 'include/sodium/crypto_onetimeauth_poly1305.h', ['crypto_onetimeauth/poly1305/onetimeauth_poly1305.c']),
    'crypto_hash': ('hash', 'include/sodium/crypto_hash.h', ['crypto_hash/crypto_hash.c']),
    'crypto_hash_sha256': ('hash', 'include/sodium/crypto_hash_sha256.h', ['crypto_hash/sha256/cp/hash_sha256_cp.c']),
    'crypto_hash_sha512': ('hash', 'include/sodium/crypto_hash_sha512.h', ['crypto_hash/sha512/cp/hash_sha512_cp.c']),
    'crypto_hash_sha3256': ('hash', 'include/sodium/crypto_hash_sha3.h', ['crypto_hash/sha3/hash_sha3.c']),
    'crypto_hash_sha3512': ('hash', 'include/sodium/crypto_hash_sha3.h', ['crypto_hash/sha3/hash_sha3.c']),
    'crypto_secretbox': ('secretbox', 'include/sodium/crypto_secretbox.h', ['crypto_secretbox/crypto_secretbox.c', 'crypto_secretbox/crypto_secretbox_easy.c']),
    'crypto_secretbox_xsalsa20poly1305': ('secretbox', 'include/sodium/crypto_secretbox_xsalsa20poly1305.h', ['crypto_secretbox/xsalsa20poly1305/secretbox_xsalsa20poly1305.c']),
    'crypto_secretbox_xchacha20poly1305': ('secretbox', 'include/sodium/crypto_secretbox_xchacha20poly1305.h', ['crypto_secretbox/xchacha20poly1305/secretbox_xchacha20poly1305.c']),
    'crypto_box': ('box', 'include/sodium/crypto_box.h', ['crypto_box/crypto_box.c', 'crypto_box/crypto_box_easy.c']),
    'crypto_box_curve25519xsalsa20poly1305': ('box', 'include/sodium/crypto_box_curve25519xsalsa20poly1305.h', ['crypto_box/curve25519xsalsa20poly1305/box_curve25519xsalsa20poly1305.c']),
    'crypto_box_curve25519xchacha20poly1305': ('box', 'include/sodium/crypto_box_curve25519xchacha20poly1305.h', ['crypto_box/curve25519xchacha20poly1305/box_curve25519xchacha20poly1305.c']),
}


def sodium_family(symbol):
    for base in sorted(SODIUM_FAMILIES, key=len, reverse=True):
        if symbol == base or symbol.startswith(base + '_'):
            kind, header, implementations = SODIUM_FAMILIES[base]
            suffix = symbol[len(base):]
            suffixes = {
                'aead': {'_encrypt', '_decrypt', '_encrypt_detached', '_decrypt_detached', '_keygen'},
                'stream': {'', '_xor', '_xor_ic', '_keygen'},
                'hash': {'', '_init', '_update', '_final'},
                'auth': {'', '_verify', '_init', '_update', '_final', '_keygen'},
                'secretbox': {'', '_open', '_easy', '_open_easy', '_detached', '_open_detached', '_keygen'},
                'box': {'', '_open', '_afternm', '_open_afternm', '_easy', '_open_easy',
                        '_easy_afternm', '_open_easy_afternm', '_detached', '_open_detached',
                        '_detached_afternm', '_open_detached_afternm', '_keypair', '_seed_keypair', '_beforenm'},
            }
            return (base, kind, suffix, header, implementations) if suffix in suffixes[kind] else None
    return None


def sodium_roles(base, kind, suffix, source, anchor):
    def role(en, ru, direction='in'):
        return Role(en, ru, source, anchor, direction)
    def size_role(en, ru, constant, direction='in'):
        return role(en + ' Requires ' + constant + ' bytes.',
                    ru + ' Требуется ' + constant + ' bytes.', direction)
    key = size_role('Secret key used by this operation.', 'Secret key для этой операции.', base + '_KEYBYTES')
    nonce = size_role('Nonce used for this operation.', 'Nonce для этой операции.', base + '_NONCEBYTES')
    if suffix == '_keygen':
        return {'k': size_role('Output buffer for the randomly generated secret key.',
            'Output buffer для случайно сгенерированного secret key.', base + '_KEYBYTES', 'out')}
    if kind in {'hash', 'auth'}:
        roles = {
            'in': role('Input message bytes to hash.' if kind == 'hash' else 'Input message bytes to authenticate.',
                'Входные bytes сообщения для вычисления hash.' if kind == 'hash' else 'Входные bytes сообщения для вычисления authentication tag.'),
            'inlen': role('Number of bytes to read from in.', 'Число bytes для чтения из in.'),
            'out': size_role('Output buffer for the hash digest.' if kind == 'hash' else 'Output buffer for the authentication tag.',
                'Output buffer для hash digest.' if kind == 'hash' else 'Output buffer для authentication tag.', base + '_BYTES', 'out'),
            'h': size_role('Expected authentication tag to compare with the tag calculated from the message.',
                'Ожидаемый authentication tag для сравнения с tag, вычисленным для сообщения.', base + '_BYTES'),
            'k': key,
            'key': role('Secret key bytes used to initialize the authentication state.', 'Bytes secret key для инициализации authentication state.'),
            'keylen': role('Number of bytes in key.', 'Число bytes в key.'),
            'state': role('State object initialized for a new incremental hash calculation.' if kind == 'hash' else 'State object initialized for a new incremental authentication calculation.',
                'Объект state, инициализируемый для нового incremental hash calculation.' if kind == 'hash' else 'Объект state, инициализируемый для нового incremental authentication calculation.', 'out')
                if suffix == '_init' else role('Incremental calculation state updated with the next message bytes.' if suffix == '_update' else ('Incremental hash state finalized to produce the digest.' if kind == 'hash' else 'Incremental authentication state finalized to produce the tag.'),
                'State incremental calculation, обновляемый очередными bytes сообщения.' if suffix == '_update' else ('State incremental hash calculation, завершаемого для получения digest.' if kind == 'hash' else 'State incremental authentication calculation, завершаемого для получения tag.'), 'inout'),
        }
        if base.startswith('crypto_onetimeauth'):
            roles['key'] = size_role('One-time authentication key used to initialize the state.',
                'One-time authentication key для инициализации state.', base + '_KEYBYTES')
            roles['k'] = size_role('One-time secret key for authenticating this message.',
                'Одноразовый secret key для authentication этого сообщения.', base + '_KEYBYTES')
        return roles
    if kind == 'stream':
        return {
            'c': role('Output buffer receiving the generated keystream.' if suffix == '' else 'Output buffer receiving the input bytes XORed with the keystream.',
                'Output buffer для сгенерированного keystream.' if suffix == '' else 'Output buffer для результата XOR входных bytes и keystream.', 'out'),
            'clen': role('Number of keystream bytes to generate into c.', 'Число bytes keystream, создаваемых в c.'),
            'm': role('Input plaintext or ciphertext bytes to XOR with the keystream.', 'Входные bytes plaintext или ciphertext для XOR с keystream.'),
            'mlen': role('Number of bytes to process from m and write to c.', 'Число bytes, обрабатываемых из m и записываемых в c.'),
            'ic': role('Initial stream block counter; this is a block index, not a byte offset.', 'Начальное значение stream block counter; это index блока, а не byte offset.'),
            'n': nonce, 'k': key,
        }
    if kind == 'aead':
        decrypt = suffix.startswith('_decrypt')
        detached = suffix.endswith('_detached')
        roles = {
            'm': role('Output buffer receiving the authenticated plaintext.' if decrypt else 'Input plaintext to encrypt and authenticate.',
                'Output buffer для plaintext после проверки authentication.' if decrypt else 'Входной plaintext для encryption и authentication.', 'out' if decrypt else 'in'),
            'mlen': role('Number of plaintext bytes in m.', 'Число bytes plaintext в m.'),
            'c': role(('Input ciphertext; its authentication tag is supplied separately.' if detached else 'Input ciphertext followed by the authentication tag.') if decrypt else
                ('Output buffer for the ciphertext; the tag is written separately to mac.' if detached else 'Output buffer for the ciphertext followed by the authentication tag.'),
                ('Входной ciphertext; authentication tag передаётся отдельно.' if detached else 'Входной ciphertext, за которым следует authentication tag.') if decrypt else
                ('Output buffer для ciphertext; tag записывается отдельно в mac.' if detached else 'Output buffer для ciphertext, за которым следует authentication tag.'), 'in' if decrypt else 'out'),
            'clen': role('Number of ciphertext bytes, excluding the separately supplied tag.' if detached else 'Number of input bytes in c, including the appended authentication tag.',
                'Число bytes ciphertext без отдельно передаваемого tag.' if detached else 'Число входных bytes в c, включая добавленный authentication tag.'),
            'mac': size_role('Separate authentication tag to verify.' if decrypt else 'Output buffer for the separate authentication tag.',
                'Отдельный authentication tag для проверки.' if decrypt else 'Output buffer для отдельного authentication tag.', base + '_ABYTES', 'in' if decrypt else 'out'),
            'ad': role('Additional data to authenticate without encrypting it.', 'Дополнительные данные для authentication без encryption.'),
            'adlen': role('Number of additional-data bytes in ad.', 'Число bytes дополнительных данных в ad.'),
            'nsec': role('Unused secret-nonce parameter; this implementation ignores it and it may be NULL.',
                'Неиспользуемый параметр secret nonce; эта реализация его игнорирует, допустим NULL.', ''),
            'npub': size_role('Public nonce used for this authenticated-encryption operation.',
                'Public nonce для этой операции authenticated encryption.', base + '_NPUBBYTES'),
            'k': key,
            'clen_p': role('Optional output pointer for the total ciphertext-and-tag byte count.',
                'Необязательный output pointer для общего числа bytes ciphertext и tag.', 'out'),
            'mlen_p': role('Optional output pointer for the recovered plaintext byte count.',
                'Необязательный output pointer для числа восстановленных bytes plaintext.', 'out'),
            'maclen_p': role('Optional output pointer for the generated authentication-tag byte count.',
                'Необязательный output pointer для числа bytes созданного authentication tag.', 'out'),
        }
        return roles
    if kind == 'box' and suffix in {'_keypair', '_seed_keypair'}:
        return {
            'pk': size_role('Output buffer for the generated public key.', 'Output buffer для сгенерированного public key.', base + '_PUBLICKEYBYTES', 'out'),
            'sk': size_role('Output buffer for the generated secret key.', 'Output buffer для сгенерированного secret key.', base + '_SECRETKEYBYTES', 'out'),
            'seed': size_role('Seed from which the same key pair is deterministically derived.', 'Seed, из которого детерминированно выводится одна и та же key pair.', base + '_SEEDBYTES'),
        }
    if kind == 'box' and suffix == '_beforenm':
        return {
            'pk': size_role('Peer public key used to derive the shared key.', 'Public key другой стороны для вывода shared key.', base + '_PUBLICKEYBYTES'),
            'sk': size_role('Own secret key used to derive the shared key.', 'Собственный secret key для вывода shared key.', base + '_SECRETKEYBYTES'),
            'k': size_role('Output buffer for the precomputed shared key used by the afternm operations.', 'Output buffer для предварительно вычисленного shared key, используемого операциями afternm.', base + '_BEFORENMBYTES', 'out'),
        }
    if kind in {'box', 'secretbox'}:
        decrypt = suffix.startswith('_open')
        detached = 'detached' in suffix
        legacy = suffix in {'', '_open', '_afternm', '_open_afternm'}
        roles = {'n': nonce}
        if legacy:
            roles.update({
                'm': role('Output plaintext buffer with the leading ZEROBYTES zero padding preserved.' if decrypt else 'Input plaintext buffer with the required leading ZEROBYTES zero padding.',
                    'Output buffer plaintext с сохранённым начальным zero padding длиной ZEROBYTES.' if decrypt else 'Входной buffer plaintext с обязательным начальным zero padding длиной ZEROBYTES.', 'out' if decrypt else 'in'),
                'c': role('Input padded ciphertext buffer, including the leading BOXZEROBYTES zero bytes and authentication tag.' if decrypt else 'Output padded ciphertext buffer; the leading BOXZEROBYTES bytes are zero, followed by the authentication tag and encrypted data.',
                    'Входной buffer ciphertext с padding, включая начальные BOXZEROBYTES zero bytes и authentication tag.' if decrypt else 'Output buffer ciphertext с padding; сначала BOXZEROBYTES zero bytes, затем authentication tag и зашифрованные данные.', 'in' if decrypt else 'out'),
                'mlen': role('Total byte count of m, including its required leading zero padding.', 'Общее число bytes в m, включая обязательный начальный zero padding.'),
                'clen': role('Total byte count of the padded ciphertext buffer c.', 'Общее число bytes в buffer ciphertext c с padding.'),
            })
        else:
            roles.update({
                'm': role('Output buffer receiving the authenticated plaintext.' if decrypt else 'Input plaintext bytes to encrypt and authenticate.',
                    'Output buffer для plaintext после проверки authentication.' if decrypt else 'Входные bytes plaintext для encryption и authentication.', 'out' if decrypt else 'in'),
                'c': role(('Input ciphertext; the tag is supplied separately.' if detached else 'Input authentication tag followed by ciphertext.') if decrypt else
                    ('Output buffer for ciphertext; the tag is written separately.' if detached else 'Output buffer for the authentication tag followed by ciphertext.'),
                    ('Входной ciphertext; tag передаётся отдельно.' if detached else 'Входной authentication tag, за которым следует ciphertext.') if decrypt else
                    ('Output buffer для ciphertext; tag записывается отдельно.' if detached else 'Output buffer для authentication tag, за которым следует ciphertext.'), 'in' if decrypt else 'out'),
                'mlen': role('Number of plaintext bytes in m.', 'Число bytes plaintext в m.'),
                'clen': role('Number of ciphertext bytes, excluding the separate tag.' if detached else 'Total input byte count, including the authentication tag before the ciphertext.',
                    'Число bytes ciphertext без отдельного tag.' if detached else 'Общее число входных bytes, включая authentication tag перед ciphertext.'),
            })
        roles['mac'] = size_role('Separate authentication tag to verify.' if decrypt else 'Output buffer for the separate authentication tag.',
            'Отдельный authentication tag для проверки.' if decrypt else 'Output buffer для отдельного authentication tag.', base + '_MACBYTES', 'in' if decrypt else 'out')
        if kind == 'secretbox':
            roles['k'] = key
        else:
            roles['k'] = size_role('Shared key previously computed by the corresponding beforenm operation.',
                'Shared key, ранее вычисленный соответствующей операцией beforenm.', base + '_BEFORENMBYTES')
            roles['pk'] = size_role("Sender's public key used to authenticate the message." if decrypt else "Recipient's public key used to encrypt the message.",
                'Public key отправителя для authentication сообщения.' if decrypt else 'Public key получателя для encryption сообщения.', base + '_PUBLICKEYBYTES')
            roles['sk'] = size_role("Recipient's own secret key used to decrypt the message." if decrypt else "Sender's own secret key used to authenticate the message.",
                'Собственный secret key получателя для decryption сообщения.' if decrypt else 'Собственный secret key отправителя для authentication сообщения.', base + '_SECRETKEYBYTES')
        return roles
    return None


def sodium_parameter_vectors(header, symbol):
    vectors = []
    for match in re.finditer(r'\b' + re.escape(symbol) + r'\s*\(([^()]*)\)', header):
        vector = []
        for parameter in match[1].split(','):
            parameter = parameter.strip()
            if parameter in {'', 'void'}:
                continue
            formal = re.search(r'\b([A-Za-z_]\w*)\s*((?:\[[^]]*\]\s*)*)$', parameter)
            if formal is None or not parameter[:formal.start()].strip():
                break
            vector.append((formal[1], normalized_type(parameter[:formal.start()] + formal[2])))
        else:
            vectors.append(vector)
    return vectors


def collect_sodium_argument_semantics(project_root, records, source_revision):
    selected = [record for record in records.values() if record.get('component') == SODIUM
                and any(not arg.get('description') for arg in record.get('arguments', []))
                and sodium_family(record.get('symbol', ''))]
    if not selected:
        return {}
    sources = Sources(project_root, source_revision, SODIUM_ROOT, SODIUM_REVIEWED,
                      'reviewed_libsodium_argument_semantics')
    result = {}
    for record in selected:
        symbol = record['symbol']
        base, kind, suffix, header, implementations = sodium_family(symbol)
        actual = [(arg['c_name'], normalized_type(arg['c_type'])) for arg in record['arguments']]
        if actual not in sodium_parameter_vectors(sources.text(header), symbol):
            raise ValueError('Argument vector differs from reviewed libsodium header: ' + symbol)
        source = anchor = None
        for implementation in implementations:
            text = sources.text(implementation)
            found = re.search(r'\n(?:void\s+)?' + re.escape(symbol) + r'\s*\([^()]*\)\s*\{', text)
            if found:
                source, anchor = implementation, found[0].lstrip()
                break
        if source is None:
            raise ValueError('Reviewed libsodium implementation absent: ' + symbol)
        roles = sodium_roles(base, kind, suffix, source, anchor)
        meanings = {}
        for argument in record['arguments']:
            if argument.get('description'):
                continue
            if argument['c_name'] not in roles:
                raise ValueError('Incomplete reviewed libsodium argument roles: ' + symbol)
            role = roles[argument['c_name']]
            info = {'description': role.en, 'description_ru': role.ru,
                    'source': sources.evidence(role), 'meaning_kind': 'verified_family'}
            if role.direction:
                info['direction'] = role.direction
            meanings[argument['c_name']] = info
        if meanings:
            result[record['id']] = meanings
    return result


TINYFD = "extras:tinyfiledialogs"
TINYFD_ROOT = "third_party/lmx_c99_compact/vendor/tinyfiledialogs/"
TINYFD_REVIEWED = {
    "header": ("tinyfiledialogs.h", "3d906f43209c858fa41852a8d2e1424547ad5939993b923be82ead5d7b7dd2ac"),
    "implementation": ("tinyfiledialogs.c", "9a2113a00527333c2b4ad94d38c2b14f46e4180d982647b52c8ce0d89f608771"),
}
TINYFD_DIALOGS = {"messageBox", "notifyPopup", "inputBox", "saveFileDialog", "openFileDialog", "selectFolderDialog", "colorChooser"}
TINYFD_CONVERSIONS = {
    "tinyfd_utf8toMbcs": ("aUtf8string", "UTF-8", "Windows MBCS"),
    "tinyfd_utf16toMbcs": ("aUtf16string", "UTF-16", "Windows MBCS"),
    "tinyfd_mbcsTo16": ("aMbcsString", "Windows MBCS", "UTF-16"),
    "tinyfd_mbcsTo8": ("aMbcsString", "Windows MBCS", "UTF-8"),
    "tinyfd_utf8to16": ("aUtf8string", "UTF-8", "UTF-16"),
    "tinyfd_utf16to8": ("aUtf16string", "UTF-16", "UTF-8"),
}


def tinyfd_roles(symbol, anchor):
    def role(en, ru, direction="in"):
        return Role(en, ru, "implementation", anchor, direction)
    if symbol in TINYFD_CONVERSIONS:
        formal, source_encoding, target_encoding = TINYFD_CONVERSIONS[symbol]
        return {formal: role("Null-terminated source string in " + source_encoding + " to convert to " + target_encoding + ".",
            "Исходная string с нулевым завершением в " + source_encoding + " для преобразования в " + target_encoding + ".")}
    if symbol == "tinyfd_getGlobalChar":
        return {"aCharVariableName": role('Name of the global string to read: "tinyfd_version", "tinyfd_needs", or "tinyfd_response".',
            'Имя читаемой global string: "tinyfd_version", "tinyfd_needs" или "tinyfd_response".')}
    if symbol in {"tinyfd_getGlobalInt", "tinyfd_setGlobalInt"}:
        roles = {"aIntVariableName": role('Name of the global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole", or, on Windows, "tinyfd_winUtf8".',
            'Имя global integer setting: "tinyfd_verbose", "tinyfd_silent", "tinyfd_allowCursesDialogs", "tinyfd_forceConsole" или, на Windows, "tinyfd_winUtf8".')}
        if symbol == "tinyfd_setGlobalInt":
            roles["aValue"] = role("New integer value to store in the setting named by aIntVariableName.",
                "Новое integer значение для setting, указанного в aIntVariableName.")
        return roles
    wide = symbol.endswith("W")
    operation = symbol.removeprefix("tinyfd_").removesuffix("W")
    if operation not in TINYFD_DIALOGS:
        return None
    roles = {
        "aTitle": role('Dialog title; "tinyfd_query" requests information about the available dialog backend without displaying the dialog.',
            'Заголовок dialog; "tinyfd_query" запрашивает сведения о доступном dialog backend без показа dialog.'),
        "aMessage": role("Message or prompt text displayed to the user.", "Текст message или prompt, отображаемый пользователю."),
        "aDialogType": role('Button arrangement: "ok", "okcancel", "yesno", or "yesnocancel".',
            'Набор buttons: "ok", "okcancel", "yesno" или "yesnocancel".'),
        "aIconType": role('Notification icon: "info", "warning", or "error".' if operation == "notifyPopup" else 'Message icon: "info", "warning", "error", or "question".',
            'Icon уведомления: "info", "warning" или "error".' if operation == "notifyPopup" else 'Icon сообщения: "info", "warning", "error" или "question".'),
        "aDefaultButton": role("Initially selected button: 1 selects OK/Yes, 0 selects Cancel/No; in a yesnocancel dialog, 0 selects Cancel and 2 selects No.",
            "Изначально выбранный button: 1 выбирает OK/Yes, 0 — Cancel/No; в dialog yesnocancel значение 0 выбирает Cancel, а 2 — No."),
        "aDefaultInput": role("Initial input-field text. NULL selects a password field; an empty string selects an empty ordinary input field.",
            "Начальный текст input field. NULL выбирает password field; пустая string — пустой обычный input field."),
        "aDefaultPathAndOrFile": role("Initial directory and/or filename shown in the file dialog. A trailing / specifies only a directory.",
            "Начальные directory и/или filename в file dialog. Завершающий / задаёт только directory."),
        "aNumOfFilterPatterns": role("Number of filename patterns in aFilterPatterns; 0 means no supplied patterns.",
            "Число filename patterns в aFilterPatterns; 0 означает отсутствие заданных patterns."),
        "aFilterPatterns": role('Array of filename patterns used to filter the displayed files, for example "*.png" and "*.jpg".',
            'Array filename patterns для фильтрации отображаемых файлов, например "*.png" и "*.jpg".'),
        "aSingleFilterDescription": role("Human-readable label for the supplied group of filename patterns.",
            "Понятная пользователю подпись заданной группы filename patterns."),
        "aAllowMultipleSelects": role("Whether the user may select multiple files: 0 permits one file, 1 permits multiple files. Multiple returned paths are separated by |.",
            "Разрешает ли dialog выбор нескольких файлов: 0 — один файл, 1 — несколько. Несколько возвращаемых paths разделены |."),
        "aDefaultPath": role("Initial directory shown in the folder-selection dialog.",
            "Начальная directory в dialog выбора folder."),
        "aDefaultHexRGB": role('Initial color as a hexadecimal RGB string such as "#FF0000"; when absent, aDefaultRGB supplies the initial color.',
            'Начальный цвет в hexadecimal RGB string, например "#FF0000"; при её отсутствии начальный цвет задаёт aDefaultRGB.'),
        "aDefaultRGB": role("Three initial color bytes in red, green, blue order, used when aDefaultHexRGB is absent. This array may also be used as aoResultRGB.",
            "Три bytes начального цвета в порядке red, green, blue, используемые при отсутствии aDefaultHexRGB. Этот array может одновременно служить aoResultRGB."),
        "aoResultRGB": role("Output array of three bytes receiving the accepted color in red, green, blue order.",
            "Выходной array из трёх bytes для выбранного и подтверждённого цвета в порядке red, green, blue.", "out"),
    }
    if wide and operation == "colorChooser":
        roles["aTitle"] = role('Reserved dialog-title parameter; this Windows color dialog does not display it. "tinyfd_query" still requests backend information.',
            'Параметр заголовка dialog; этот Windows color dialog его не отображает. "tinyfd_query" по-прежнему запрашивает сведения о backend.')
    return roles


def collect_tinyfd_argument_semantics(project_root, records, source_revision):
    selected = [record for record in records.values() if record.get("component") == TINYFD
                and any(not arg.get("description") for arg in record.get("arguments", []))
                and tinyfd_roles(record.get("symbol", ""), "") is not None]
    if not selected:
        return {}
    sources = Sources(project_root, source_revision, TINYFD_ROOT, TINYFD_REVIEWED,
                      "reviewed_tinyfiledialogs_argument_semantics")
    header = re.sub(r"/\*.*?\*/", "", sources.text("header"), flags=re.S)
    implementation = sources.text("implementation")
    result = {}
    for record in selected:
        symbol = record["symbol"]
        actual = [(arg["c_name"], normalized_type(arg["c_type"])) for arg in record["arguments"]]
        if declared_parameters(header, symbol) != actual:
            raise ValueError("Argument vector differs from reviewed tinyfiledialogs header: " + symbol)
        definition = re.search(r"\b(?:int|char|wchar_t)\s*(?:const\s*)?\*?\s*" + re.escape(symbol) + r"\s*\(", implementation)
        if definition is None:
            raise ValueError("Reviewed tinyfiledialogs implementation absent: " + symbol)
        roles = tinyfd_roles(symbol, definition[0])
        meanings = {}
        for argument in record["arguments"]:
            if argument.get("description"):
                continue
            if argument["c_name"] not in roles:
                raise ValueError("Incomplete reviewed tinyfiledialogs roles: " + symbol)
            role = roles[argument["c_name"]]
            meanings[argument["c_name"]] = {"description": role.en, "description_ru": role.ru,
                "direction": role.direction, "source": sources.evidence(role), "meaning_kind": "verified_family"}
        if meanings:
            result[record["id"]] = meanings
    return result


def collect_argument_semantics(project_root, records, source_revision):
    """Return reviewed bilingual roles without changing the input records."""
    result = collect_pnetcdf_argument_semantics(project_root, records, source_revision)
    result.update(collect_sdl_argument_semantics(project_root, records, source_revision))
    result.update(collect_netcdf_argument_semantics(project_root, records, source_revision))
    result.update(collect_sodium_argument_semantics(project_root, records, source_revision))
    result.update(collect_tinyfd_argument_semantics(project_root, records, source_revision))
    return result
