## { MODULE

##
## === DEPENDENCIES
##

## local
from heimdall.validate_types import runtime_types, validate_sequences

##
## === LIST CHECKS
##


def ensure_flat_list(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    valid_elem_types: type | tuple[type, ...] | list[type] | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a list that holds no other containers."""
    validate_sequences.ensure_flat_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.ListLike,
        valid_elem_types=valid_elem_types,
    )


def ensure_list_of_strings(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a list of strings."""
    validate_sequences.ensure_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.ListLike,
        valid_elem_types=runtime_types.RuntimeTypes.Strings.StringLike,
    )


def ensure_list_of_bools(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a list of booleans."""
    validate_sequences.ensure_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.ListLike,
        valid_elem_types=runtime_types.RuntimeTypes.Booleans.BooleanLike,
    )


def ensure_list_of_numbers(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a list of ints and floats; booleans do not pass."""
    validate_sequences.ensure_sequence_of_numbers(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.ListLike,
        valid_elem_types=runtime_types.RuntimeTypes.Numerics.NumericLike,
    )


def ensure_list_of_floats(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a list of floats."""
    validate_sequences.ensure_sequence(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.ListLike,
        valid_elem_types=runtime_types.RuntimeTypes.Numerics.FloatLike,
    )


def ensure_list_of_ints(
    param: object,
    *,
    param_name: str = "<param>",
    seq_length: int | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a list of ints; booleans do not pass."""
    validate_sequences.ensure_sequence_of_numbers(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        seq_length=seq_length,
        valid_seq_types=runtime_types.RuntimeTypes.Sequences.ListLike,
        valid_elem_types=runtime_types.RuntimeTypes.Numerics.IntLike,
    )


## } MODULE
