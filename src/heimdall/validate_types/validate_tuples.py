## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from typing import Any, cast

## local
from heimdall.validate_types import (
    runtime_types,
    validate_instances,
    validate_sequences,
)

##
## === TUPLE CONVERSION
##


def as_tuple(
    param: object,
    *,
    param_name: str = "<param>",
) -> tuple[Any, ...]:
    """Return a tuple as it is, a list as a tuple, and any other value as a tuple of one."""
    validate_instances.ensure_not_none(
        param=param,
        param_name=param_name,
    )
    if isinstance(param, (tuple, list)):
        return tuple(
            cast(
                tuple[Any, ...] | list[Any],
                param,
            ),
        )
    else:
        return (param, )


##
## === TUPLE CHECKS
##


def ensure_flat_tuple(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    valid_elem_types: type | tuple[type, ...] | list[type] | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a tuple that holds no other containers."""
    validate_sequences.ensure_flat_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.TupleLike,
        valid_elem_types=valid_elem_types,
    )


def ensure_nested_tuple(
    param: object,
    *,
    param_name: str = "<param>",
    outer_length: int | None = None,
    inner_length: int | None = None,
    valid_elem_types: type | tuple[type, ...] | list[type] | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a tuple of tuples."""
    validate_sequences.ensure_nested_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        outer_length=outer_length,
        inner_length=inner_length,
        valid_outer_types=runtime_types.RuntimeTypes.Sequences.TupleLike,
        valid_inner_types=runtime_types.RuntimeTypes.Sequences.TupleLike,
        valid_elem_types=valid_elem_types,
    )


def ensure_tuple_of_strings(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a tuple of strings."""
    validate_sequences.ensure_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.TupleLike,
        valid_elem_types=runtime_types.RuntimeTypes.Strings.StringLike,
    )


def ensure_tuple_of_bools(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a tuple of booleans."""
    validate_sequences.ensure_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.TupleLike,
        valid_elem_types=runtime_types.RuntimeTypes.Booleans.BooleanLike,
    )


def ensure_tuple_of_numbers(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a tuple of ints and floats; booleans do not pass."""
    validate_sequences.ensure_sequence_of_numbers(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.TupleLike,
        valid_elem_types=runtime_types.RuntimeTypes.Numerics.NumericLike,
    )


def ensure_tuple_of_floats(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a tuple of floats."""
    validate_sequences.ensure_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.TupleLike,
        valid_elem_types=runtime_types.RuntimeTypes.Numerics.FloatLike,
    )


def ensure_tuple_of_ints(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a tuple of ints; booleans do not pass."""
    validate_sequences.ensure_sequence_of_numbers(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.TupleLike,
        valid_elem_types=runtime_types.RuntimeTypes.Numerics.IntLike,
    )


def ensure_ordered_pair(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
    strict_ordering: bool = False,
) -> None:
    """Ensure `param` is a tuple of two numbers in increasing order; they may be equal unless `strict_ordering`."""
    if (param is None) and allow_none:
        return
    ensure_tuple_of_numbers(
        param=param,
        param_name=param_name,
        seq_length=2,
    )
    first_value, second_value = cast(tuple[float, float], param)
    if strict_ordering:
        is_ordered = first_value < second_value
        required_order = "increase"
    else:
        is_ordered = first_value <= second_value
        required_order = "not decrease"
    if not is_ordered:
        raise ValueError(f"`{param_name}` must {required_order}; got {param}.")


## } MODULE
