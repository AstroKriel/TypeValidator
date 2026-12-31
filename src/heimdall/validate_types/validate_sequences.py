## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from collections.abc import Sequence
from typing import Any, cast

## local
from heimdall.validate_types import runtime_types, validate_instances

##
## === FIND ELEMENTS
##


def _find_elems_of_type(
    *,
    elems: Sequence[Any],
    elem_types: tuple[type, ...],
) -> list[int]:
    return [elem_index for elem_index, elem in enumerate(elems) if isinstance(elem, elem_types)]


def _find_elems_not_of_type(
    *,
    elems: Sequence[Any],
    elem_types: tuple[type, ...],
) -> list[int]:
    return [elem_index for elem_index, elem in enumerate(elems) if not isinstance(elem, elem_types)]


def _preview_indices(
    indices: list[int],
) -> str:
    """Return the first few of `indices` for an error message."""
    max_shown = 5
    shown_indices = [str(index) for index in indices[:max_shown]]
    if len(indices) > max_shown:
        shown_indices.append("...")
    return "[" + ", ".join(shown_indices) + "]"


##
## === SEQUENCE CHECKS
##


def ensure_sequence(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
    seq_length: int | None = None,
    valid_seq_types: type | tuple[type, ...] | list[type] = runtime_types.RuntimeTypes.Sequences.SequenceLike,
    valid_elem_types: type | tuple[type, ...] | list[type] | None = None,
) -> None:
    """
    Ensure `param` is a sequence, and that its length and elements are as asked for.

    Parameters
    ---
    - `seq_length`:
        The exact number of elements; `None` allows any number, including zero.

    - `valid_elem_types`:
        The types an element may have; `None` allows any. Python counts booleans as ints, so `int` lets them in.
    """
    if (param is None) and allow_none:
        return
    validate_instances.ensure_type(
        param=param,
        param_name=param_name,
        valid_types=valid_seq_types,
    )
    elems = cast(Sequence[Any], param)
    num_elems = len(elems)
    if (seq_length is not None) and (num_elems != seq_length):
        raise ValueError(f"`{param_name}` must have length {seq_length}; got {num_elems}.")
    if valid_elem_types is None:
        return
    valid_elem_types = validate_instances.as_type_tuple(valid_elem_types)
    bad_indices = _find_elems_not_of_type(
        elems=elems,
        elem_types=valid_elem_types,
    )
    if bad_indices:
        first_bad_type = validate_instances.describe_type_of(elems[bad_indices[0]])
        raise TypeError(
            f"`{param_name}` must hold elements of type {validate_instances.describe_types(valid_elem_types)};"
            f" got {first_bad_type} first, failing at indices {_preview_indices(bad_indices)}.",
        )


def ensure_nested_sequence(
    param: object,
    *,
    param_name: str = "<param>",
    outer_length: int | None = None,
    inner_length: int | None = None,
    valid_outer_types: type | tuple[type, ...]
    | list[type] = runtime_types.RuntimeTypes.Sequences.SequenceLike,
    valid_inner_types: type | tuple[type, ...]
    | list[type] = runtime_types.RuntimeTypes.Sequences.SequenceLike,
    valid_elem_types: type | tuple[type, ...] | list[type] | None = None,
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a sequence of sequences; an error in an inner one names its index."""
    if (param is None) and allow_none:
        return
    ensure_sequence(
        param=param,
        param_name=param_name,
        seq_length=outer_length,
        valid_seq_types=valid_outer_types,
        valid_elem_types=valid_inner_types,
    )
    for inner_index, inner_seq in enumerate(cast(
            Sequence[Any],
            param,
    ), ):
        ensure_sequence(
            param=inner_seq,
            param_name=f"{param_name}[{inner_index}]",
            seq_length=inner_length,
            valid_seq_types=valid_inner_types,
            valid_elem_types=valid_elem_types,
        )


##
## === SHARED CHECKS
## used by the checks on tuples and on lists.
##


def ensure_flat_sequence(
    param: object,
    *,
    param_name: str,
    seq_length: int | None,
    valid_seq_types: tuple[type, ...],
    valid_elem_types: type | tuple[type, ...] | list[type] | None,
    allow_none: bool,
) -> None:
    """Ensure `param` is a sequence that holds no lists, tuples, sets, dicts, or arrays."""
    if (param is None) and allow_none:
        return
    ensure_sequence(
        param=param,
        param_name=param_name,
        seq_length=seq_length,
        valid_seq_types=valid_seq_types,
        valid_elem_types=valid_elem_types,
    )
    nested_indices = _find_elems_of_type(
        elems=cast(Sequence[Any], param),
        elem_types=(
            *runtime_types.RuntimeTypes.Sequences.SequenceLike,
            *runtime_types.RuntimeTypes.Containers.ContainerLike,
        ),
    )
    if nested_indices:
        raise TypeError(
            f"`{param_name}` must be flat; found nested containers at indices {_preview_indices(nested_indices)}.",
        )


def ensure_sequence_of_numbers(
    param: object,
    *,
    param_name: str,
    seq_length: int | None,
    valid_seq_types: tuple[type, ...],
    valid_elem_types: tuple[type, ...],
    allow_none: bool,
) -> None:
    """Ensure `param` is a sequence of numbers; booleans do not pass, although Python counts them as ints."""
    if (param is None) and allow_none:
        return
    ensure_sequence(
        param=param,
        param_name=param_name,
        seq_length=seq_length,
        valid_seq_types=valid_seq_types,
        valid_elem_types=valid_elem_types,
    )
    boolean_indices = _find_elems_of_type(
        elems=cast(Sequence[Any], param),
        elem_types=runtime_types.RuntimeTypes.Booleans.BooleanLike,
    )
    if boolean_indices:
        raise TypeError(
            f"`{param_name}` must hold numbers; found booleans at indices {_preview_indices(boolean_indices)}.",
        )


## } MODULE
