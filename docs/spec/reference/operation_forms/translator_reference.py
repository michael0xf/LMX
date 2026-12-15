"""Executable specification model; consumes views of ALREADY parsed LMX.

The dataclasses are test views, not additions to the P0 graph format.
Canonical names, operation resolution and role consumption already exist.
"""

from dataclasses import dataclass
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from operand_depth_reference import ABSENT, admit_depth
from operation_call_reference import (
    Actual, AttachedUpdate, FormError, OperationUse, invoke_method,
    normalizeUse, prepareInvocation,
)


def translateOperation(use, core):
    site = normalizeUse(use)
    selected = core.resolveExistingOperation(site)
    # The existing lowering owns roles, argument admission, effects and scope.
    # There is no eager VALUE conversion or additional call activation here.
    return core.lowerExistingOperation(selected, site)


@dataclass(frozen=True)
class UpdateRule:
    direction: int
    returnPrevious: bool


# Reference descriptions of the four declared variants. In production these
# are properties of the selected operation, NOT a second runtime registry.
UPDATE_RULES = {
    "++var": UpdateRule(+1, False),
    "var++": UpdateRule(+1, True),
    "--var": UpdateRule(-1, False),
    "var--": UpdateRule(-1, True),
}


def lowerUpdate(rule, site, backend):
    # The scalar leaf body, called after operation/PLACE selection.
    # Shared Map prepares scalar places before invoking this body.
    if site.depth is not ABSENT:
        admit_depth(site.depth)
    if len(site.actuals) != 1:
        raise FormError("update expects one PLACE argument")
    place = backend.resolvePlace(site.actuals[0], site.context)
    previous = backend.readValue(place)
    following = backend.stepValue(previous, rule.direction)
    stored = backend.storeValue(place, following)
    return previous if rule.returnPrevious else stored


# The real interpreter/native backend provides the four operations above.
# readValue saves a value, not a live alias of the place. stepValue uses the
# selected numeric/type profile. storeValue preserves admission and returns
# the stored typed value without reading the place again. Exceptions propagate.
