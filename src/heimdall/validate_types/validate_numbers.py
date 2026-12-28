## { MODULE

##
## === DEPENDENCIES
##

## stdlib
import math

from typing import cast

## local
from heimdall.validate_types import (
    runtime_types,
    validate_booleans,
    validate_instances,
)

##
## === SHARED CHECKS
##


def ensure_numeric(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a number; NaN and infinite values pass, and booleans do not."""
    if (param is None) and allow_none:
        return
    validate_booleans.ensure_not_bool(
        param=param,
        param_name=param_name,
    )
    validate_instances.ensure_type(
        param=param,
        param_name=param_name,
        valid_types=runtime_types.RuntimeTypes.Numerics.NumericLike,
    )


def ensure_finite_numeric(
    param: object,
    *,
    param_name: str = "<param>",
    valid_types: tuple[type, ...],
    allow_none: bool,
    require_positive: bool,
    allow_zero: bool,
) -> None:
    """
    Ensure `param` is a finite number of one of `valid_types`; booleans do not pass.

    With `require_positive`, `param` must be above zero, or at least zero if `allow_zero` is set.
    `allow_zero` has no effect without `require_positive`.
    """
    if (param is None) and allow_none:
        return
    validate_instances.ensure_not_none(
        param=param,
        param_name=param_name,
    )
    validate_booleans.ensure_not_bool(
        param=param,
        param_name=param_name,
    )
    validate_instances.ensure_type(
        param=param,
        param_name=param_name,
        valid_types=valid_types,
    )
    number = cast(float, param)
    ## false for NaN; also holds for ints that are too large to become a float
    is_finite = -math.inf < number < math.inf
    if not is_finite:
        raise ValueError(f"`{param_name}` must be finite; got {number}.")
    if require_positive and allow_zero and (number < 0):
        raise ValueError(f"`{param_name}` must be non-negative; got {number}.")
    if require_positive and (not allow_zero) and (number <= 0):
        raise ValueError(f"`{param_name}` must be positive; got {number}.")


##
## === NUMBER CHECKS
##


def ensure_finite_float(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
    require_positive: bool = False,
    allow_zero: bool = True,
) -> None:
    """Ensure `param` is a finite float; an int does not pass."""
    ensure_finite_numeric(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        valid_types=runtime_types.RuntimeTypes.Numerics.FloatLike,
        require_positive=require_positive,
        allow_zero=allow_zero,
    )


def ensure_finite_int(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
    require_positive: bool = False,
    allow_zero: bool = True,
) -> None:
    """Ensure `param` is an int; a float does not pass, even if it is whole."""
    ensure_finite_numeric(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        valid_types=runtime_types.RuntimeTypes.Numerics.IntLike,
        require_positive=require_positive,
        allow_zero=allow_zero,
    )


def ensure_finite_scalar(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
    require_positive: bool = False,
    allow_zero: bool = True,
) -> None:
    """Ensure `param` is a finite int or float."""
    ensure_finite_numeric(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        valid_types=runtime_types.RuntimeTypes.Numerics.NumericLike,
        require_positive=require_positive,
        allow_zero=allow_zero,
    )


def ensure_in_bounds(
    param: object,
    *,
    min_value: float,
    max_value: float,
    include_min: bool = True,
    include_max: bool = True,
    param_name: str = "<param>",
    allow_none: bool = False,
) -> None:
    """
    Ensure `param` is a finite int or float from `min_value` to `max_value`.

    Each bound is allowed itself, unless `include_min` or `include_max` is `False`.
    """
    if (param is None) and allow_none:
        return
    ensure_finite_scalar(
        param=param,
        param_name=param_name,
    )
    ## as a Python float, since numpy would round the bounds to the precision of `param`
    value = float(cast(float, param))
    if include_min:
        is_above_min = value >= min_value
        opening_bracket = "["
    else:
        is_above_min = value > min_value
        opening_bracket = "("
    if include_max:
        is_below_max = value <= max_value
        closing_bracket = "]"
    else:
        is_below_max = value < max_value
        closing_bracket = ")"
    if not (is_above_min and is_below_max):
        allowed_interval = f"{opening_bracket}{min_value}, {max_value}{closing_bracket}"
        raise ValueError(f"`{param_name}` must lie in {allowed_interval}; got {param}.")


## } MODULE
