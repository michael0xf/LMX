"""Focused Array indexing/initializer model, not production P0 or LMX runtime.

Array is the shared host model. Its shape is service metadata, not a proposed
Lmx header field. InitializerGroup consumes row regions ALREADY delimited by
common P0; no source scanner, semicolon parser, or second graph is created.
"""
from dataclasses import dataclass
from typing import Any, Callable

from array_expression_reference import (
    Array, RankDiagnostic, ShapeDiagnostic, array_value, row_major_strides, shape_from_type, array_type,
    array_pointer_type, pointer_type, ArrayType, size_of, assign, ProfileError,
)
from ternary_slices_reference import SliceSpec, normalize_slice


NO_INITIALIZER = object()
UNWRITTEN_ELEMENT = object()
UNINITIALIZED_POINTER = object()
ADDRESS_REJECTED = object()


@dataclass
class ArrayRecord:
    """The shared TYPE reference and the distinct descriptor in value."""
    type: Any
    value: Array


@dataclass
class ArrayPointerRecord:
    """A pointer place; assignment dispatches once from the obtained RHS type.

    The name is retained for Array declaration tests. The same bounded place
    mechanism also handles a scalar target or another pointer place.
    """
    type: Any
    value: Any = UNINITIALIZED_POINTER
    address_resolver: Any = None

    def read_pointer(self):
        if self.value is UNINITIALIZED_POINTER:
            raise ProfileError('pointer payload is uninitialized')
        return PointerValue(self.type, self.value)

    def address(self):
        # Ordinary @p addresses the pointer place, adding a pointer level.
        return PointerValue(pointer_type(self.type), self)

    def assign_obtained(self, rhs):
        if isinstance(rhs, LmxLink):
            raise ProfileError('lmx-link is a distinct TYPE; use explicit @link for a pointer RHS')
        if isinstance(rhs, ArrayPointerRecord):
            rhs = rhs.read_pointer()  # Obtain its pointer value, not its pointee.
        if isinstance(rhs, PointerValue):
            if not pointer_admits(self.type, rhs.type):
                raise ProfileError('RHS pointer does not satisfy the pointer TYPE')
            self.value = rhs.target
            return self
        if type(rhs) in (int, float):
            # Address conversion/admission, not scalar write-through or a
            # separate assignment rule for zero. Failure does not try a target write.
            self.value = admit_numeric_address(self.type, rhs, self.address_resolver)
            return self
        if self.value is UNINITIALIZED_POINTER or self.value is None:
            raise ProfileError('write-through needs a live pointer target')
        target = self.value
        if isinstance(target, Array):
            assign(target, rhs)
        elif isinstance(target, GraphStructure):
            target.assign_storage(rhs)
        elif isinstance(target, ArrayPointerRecord):
            target.assign_obtained(rhs)
        elif isinstance(target, ArenaValue):
            if isinstance(target.value, Array): assign(target.value, rhs)
            else: target.value = rhs
        else:
            raise ProfileError('target write is outside this bounded model')
        return self

    def assign_from(self, obtain):
        return self.assign_obtained(obtain())


@dataclass(frozen=True)
class PointerValue:
    """A typed address; None represents the null admitted by the common address path."""
    type: Any
    target: Any


@dataclass(frozen=True)
class NumericAddress:
    """Opaque host address candidate; this model never dereferences native memory."""
    value: Any


def admit_numeric_address(required, candidate, resolver):
    """Bounded conversion-table/address-admission entry for numeric RHS.

    The real requirement is checked from stable target address and preceding
    TypeRef. The host resolver substitutes a test arena/type/conversion table,
    not a process-memory probe. Zero is admitted here for every pointer TYPE.
    """
    if candidate == 0:
        return None
    if required.target is None:  # bare @: no target-type requirement
        return NumericAddress(candidate)
    if resolver is None:
        raise ProfileError('typed numeric address admission needs the host resolver')
    target = resolver(required, candidate)
    if target is ADDRESS_REJECTED or target is None:
        raise ProfileError('address does not satisfy the pointer target requirement')
    return target


def pointer_admits(required, actual):
    if required is actual or required.target is None:
        return True
    left, right = required.target, actual.target
    if not isinstance(left, ArrayType) or not isinstance(right, ArrayType):
        return False
    if left.element != right.element:
        return False
    if left.axes == (None,):
        return True
    return len(left.axes) == len(right.axes) and all(
        wanted is None or wanted == supplied
        for wanted, supplied in zip(left.axes, right.axes))


def declare_array_pointer(element_type, axes):
    return ArrayPointerRecord(array_pointer_type(element_type, axes))


def declare_array(element_type, axes, *, values=NO_INITIALIZER,
                  reserve_policy=None, admission=None):
    """Bounded declaration model; no uninitialized Array representation.

    Fixed declarations allocate all element positions immediately. Unwritten
    positions are host markers, not a language zero-fill rule. For dynamic
    declarations the host supplies any nontrivial reserve policy; its unknown-
    axis factor is intentionally not chosen by this language reference model.
    """
    descriptor = array_type(element_type, axes)
    if values is NO_INITIALIZER:
        data = ([UNWRITTEN_ELEMENT] * size_of(descriptor.axes)
                if descriptor.fixed else [])
    else:
        data = list(values)
        if admission and not all(admission(value) for value in data):
            raise ValueError('initializer element rejected')
    shape = shape_from_type(descriptor.axes, len(data))
    capacity = None
    if not descriptor.fixed:
        specified = tuple(n for n in descriptor.axes if n is not None)
        scale = size_of(specified)
        if reserve_policy is None:
            if specified and values is NO_INITIALIZER:
                raise NotImplementedError('supply a host reserve policy for the unspecified axes')
            capacity = len(data)
        else:
            capacity = reserve_policy(scale, len(data))
            if type(capacity) is not int or capacity < len(data):
                raise ShapeDiagnostic('reserve must cover initialized elements')
            if (scale == 0 and capacity != 0) or (scale and capacity % scale):
                raise ShapeDiagnostic('reserve must respect the explicitly specified axes')
    value = Array(data, shape, element_type, type_axes=descriptor.axes,
                  length=len(data), capacity=capacity, admission=admission)
    return ArrayRecord(descriptor, value)


def scalar_offset(array: Array, indices, *, checked=True) -> int:
    """One flat index or complete coordinates, preserving final-index policy.

    This focused entry models the owning contiguous C-storage profile.
    Array.address() is an internal checked-coordinate helper; applying it to
    user coordinates would incorrectly introduce per-axis upper-bound checks.
    unchecked returns an offset only, never performs an unsafe memory access.
    """
    indices = tuple(indices)
    if any(type(index) is not int for index in indices):
        raise RankDiagnostic("scalar indexes require integer values")
    if array.shape is not None and array.strides != row_major_strides(array.shape):
        raise NotImplementedError("this reference entry models contiguous owning storage")
    if len(indices) == 1:
        linear = indices[0]
    elif len(indices) == array.rank:
        linear = 0
        for index, extent in zip(indices, array.require_shape()):
            linear = linear * extent + index
    else:
        raise RankDiagnostic("use one flat index or the complete coordinate vector")
    if checked and not 0 <= linear < array.size:
        raise ShapeDiagnostic("final Array index is outside length")
    return array.offset + linear


def flat_selection(array: Array, spec: SliceSpec) -> Array:
    """Fresh rank-one selection; source metadata and element identity remain.

    Bounds use the one existing slice normalizer. No reshape or source copy is
    needed simply to select the flat consumer; only the requested result is new.
    """
    plan = normalize_slice(array.size, spec)
    values = [array.storage[scalar_offset(array, (i,))] for i in plan.indices()]
    return Array(values, (plan.count,), array.element_type, dense=array.dense,
                 admission=array.admission, type_axes=(None,))


@dataclass(frozen=True)
class ValueOccurrence:
    node: Any
    context: Any = None


@dataclass(frozen=True)
class InitializerGroup:
    """A view of a complete existing initializer/row region with its origin.

    Both semicolon-delimited and explicitly grouped rows provide this view.
    Source spelling is retained in origin but does not choose an algorithm.
    A call/string leaf remains opaque, including any internal semicolons.
    """
    items: tuple[Any, ...]
    origin: Any = None


def ordinary_structure(
    region: InitializerGroup, obtain: Callable[[Any, Any], Any],
) -> Array:
    """Consume ordinary anonymous DATA fields without a rectangular contract.

    Source groups are already ordinary graph regions. Their origin is only
    provenance and never chooses this behavior. Already obtained Array values
    remain whole fields; there is no nested-Array kind or singleton unwrapping.
    """
    def field(item):
        if isinstance(item, InitializerGroup):
            return ordinary_structure(item, obtain)
        if isinstance(item, ValueOccurrence):
            return obtain(item.node, item.context)
        return obtain(item, None)

    return array_value([field(item) for item in region.items])


def typed_initializer(
    region: InitializerGroup, rank: int, element_type: Any,
    obtain: Callable[[Any, Any], Any], admit: Callable[[Any], bool],
    *, axes: tuple | None = None,
) -> Array:
    """Validate anonymous initializer Structures, then publish only declared TYPE.

    Constructor row extents are validation evidence, never retained hidden
    dimensions. Equal []int declarations share a canonical type irrespective
    of length. Dynamic extents arrive already obtained through common P0.
    """
    if type(rank) is not int or rank < 1:
        raise RankDiagnostic('initializer rank must be a positive integer')
    axes = (None,) * rank if axes is None else tuple(axes)
    if len(axes) != rank:
        raise RankDiagnostic('declared extent count differs from Array rank')
    declared_type = array_type(element_type, axes)
    leaves = []
    extents = list(axes)
    counts = [None] * rank

    def flatten(group):
        for item in group.items:
            if isinstance(item, InitializerGroup):
                flatten(item)
            else:
                leaves.append(item)

    def collect(group, axis):
        start = len(leaves)
        child_count = sum(isinstance(item, InitializerGroup) for item in group.items)
        if child_count:
            if child_count != len(group.items) or axis + 1 == rank:
                raise ShapeDiagnostic('inconsistent explicit Structure nesting')
            extent = extents[axis]
            if extent is not None and extent != child_count:
                raise ShapeDiagnostic('explicit Structures contradict an axis extent')
            extents[axis] = child_count
            for child in group.items:
                collect(child, axis + 1)
        else:
            leaves.extend(group.items)
        count = len(leaves) - start
        if counts[axis] is not None and counts[axis] != count:
            raise ShapeDiagnostic('sibling Structures must describe the same shape')
        counts[axis] = count

    if not isinstance(region, InitializerGroup):
        raise ShapeDiagnostic('initializer Structure required')
    if rank == 1:
        flatten(region)
    else:
        collect(region, 0)
        for axis, count in enumerate(counts):
            if count is not None:
                shape_from_type(extents[axis:], count)
    retained_shape = shape_from_type(axes, len(leaves))
    values = []
    for leaf in leaves:
        value = (obtain(leaf.node, leaf.context) if isinstance(leaf, ValueOccurrence)
                 else obtain(leaf, None))
        if not admit(value):
            raise ValueError('element rejected by its existing requirement')
        values.append(value)
    result = Array(values, retained_shape, element_type, admission=admit,
                   type_axes=axes, length=len(values))
    assert result.type_descriptor is declared_type
    return result


@dataclass(eq=False)
class ArenaValue:
    """Host identity for an existing {type value} record, not a byte layout."""
    declared_type: Any
    value: Any
    parent: Any = None
    name: Any = None


@dataclass(eq=False)
class AddressSlot:
    """Slot identity is its host object; address is the value stored in it."""
    address: Any


@dataclass(eq=False)
class GraphStructure:
    """Existing Structure descriptor; the names of its fields belong to records.

    A field is found by the name of the record that a slot addresses now. A slot
    has no name: with another record in it the former name is found no more.
    Physical alignment, serialization and native ABI are outside this model.
    """
    parent: Any
    storage: list[AddressSlot]

    @classmethod
    def named(cls, fields, parent=None):
        storage, names = [], set()
        for name, record in fields:
            if name in names:
                raise ValueError('this prepared-variable fixture requires unique names')
            names.add(name)
            record.name = name
            storage.append(AddressSlot(record))
        return cls(parent, storage)

    @property
    def length(self):
        return len(self.storage)

    def named_record(self, name):
        for slot in self.storage:
            if getattr(slot.address, 'name', None) == name:
                return slot.address
        raise KeyError(name)

    def assign_storage(self, rhs):
        """Copy a separately selected raw Array value into existing graph slots."""
        if not isinstance(rhs, VoidPointerArray):
            raise TypeError('target Array assignment requires a raw pointer Array')
        addresses = [slot.address for slot in rhs.storage]
        if len(addresses) != self.length:
            raise ShapeDiagnostic('Array assignment requires exact length')
        if any(not isinstance(address, ArenaValue) for address in addresses):
            raise TypeError('the LMX target requires addresses of arena values')
        for slot, address in zip(self.storage, addresses):
            slot.address = address

    def assign_named(self, name, value):
        # Array assignment writes existing elements; pointer/scalar assignment
        # updates its ordinary payload. Neither path replaces a declared type.
        record = self.named_record(name)
        if isinstance(record.value, Array):
            assign(record.value, value)
        elif isinstance(record.value, LmxLink):
            # This helper explicitly consumes a link value; it is not the
            # actual-argument expansion mechanism or generic pointer dispatch.
            record.value = record.value.copy_link_value(value)
        elif isinstance(record.value, PointerValue):
            place = ArrayPointerRecord(record.declared_type, record.value.target)
            place.assign_obtained(value)
            record.value = place.read_pointer()
        else:
            record.value = value


@dataclass(frozen=True)
class LmxLink:
    """Distinct lmx-link TYPE referring to an existing LMX Structure Array.

    In code its value is the target address, as is the value of @link. Their
    TYPEs and translation rules differ. This model does not parse actuals or
    suppress link expansion; copy_link_value is an explicit link consumer.
    """
    target: GraphStructure
    type = 'lmx-link'

    def __post_init__(self):
        if not isinstance(self.target, GraphStructure):
            raise TypeError('lmx-link requires an existing LMX Structure Array')
        if any(not isinstance(slot.address, ArenaValue) for slot in self.target.storage):
            raise TypeError('Structure slots require addresses of arena values')

    @property
    def value(self):
        return self.target

    def copy_link_value(self, rhs=NO_INITIALIZER):
        if rhs is NO_INITIALIZER:
            return self
        if isinstance(rhs, LmxLink):
            return rhs
        raise TypeError('this explicit consumer requires an lmx-link value')

    def address(self):
        # @link addresses the target Structure Array, never the link cell.
        return PointerValue(pointer_type(array_type('@', (None,))), self.target)

    def as_void_array(self):
        # Host access adapter only; it shares storage and creates no Lmx header.
        return VoidPointerArray(self.target.storage)


@dataclass(eq=False)
class VoidPointerArray:
    """Host adapter for direct []@ slots, permitting arbitrary pointer targets."""
    storage: list[AddressSlot]

    @classmethod
    def addresses(cls, values):
        return cls([AddressSlot(value) for value in values])

    def __getitem__(self, index):
        return self.storage[index].address

    def __setitem__(self, index, address):
        self.storage[index].address = address

    def implicit_lmx(self):
        raise TypeError('[]@ does not implicitly narrow to lmx')

    def copy_slots(self):
        # New slots, same addresses; not slot aliases or cloned arena records.
        return VoidPointerArray.addresses(slot.address for slot in self.storage)
