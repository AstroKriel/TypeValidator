## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from dataclasses import dataclass
from typing import cast

## local
from heimdall import validate_types

##
## === DATA TYPES
##


@dataclass(frozen=True)
class Tolerance:
    """
    How far apart two values may be and still count as equal.

    Fields
    ---
    - `absolute`:
        A fixed difference, in the units of the values; at least zero.

    - `relative`:
        A fraction of the size of the reference value; at least zero.
    """

    absolute: float = 0.0
    relative: float = 0.0

    def __post_init__(
        self,
    ) -> None:
        validate_types.ensure_finite_float(
            param=self.absolute,
            param_name="absolute",
            require_positive=True,
        )
        validate_types.ensure_finite_float(
            param=self.relative,
            param_name="relative",
            require_positive=True,
        )

    def get_allowed_difference(
        self,
        *,
        reference_value: float,
    ) -> float:
        """Return the largest difference from `reference_value` that still counts as equal to it."""
        return self.absolute + self.relative * abs(reference_value)


##
## === CONSTANTS
##

DEFAULT_TOLERANCE: Tolerance = Tolerance(
    absolute=1e-12,
    relative=1e-6,
)

## values whose spread is within this tolerance count as one value
DEFAULT_VALUE_TOLERANCE: Tolerance = Tolerance(relative=1e-12)

##
## === CLOSENESS CHECKS
##


def ensure_close_to(
    param: object,
    *,
    target_value: float,
    param_name: str = "<param>",
    tolerance: Tolerance = DEFAULT_TOLERANCE,
) -> None:
    """Ensure `param` is a finite scalar within the difference `tolerance` allows around `target_value`."""
    validate_types.ensure_type(
        param=tolerance,
        valid_types=Tolerance,
        param_name="tolerance",
    )
    validate_types.ensure_finite_float(
        param=target_value,
        param_name="target_value",
    )
    validate_types.ensure_finite_scalar(
        param=param,
        param_name=param_name,
    )
    value = float(cast(float, param))
    difference = abs(value - target_value)
    allowed_difference = tolerance.get_allowed_difference(reference_value=target_value)
    if difference > allowed_difference:
        raise ValueError(
            f"`{param_name}` must be within {allowed_difference} of {target_value}; got {param}.",
        )


## } MODULE
