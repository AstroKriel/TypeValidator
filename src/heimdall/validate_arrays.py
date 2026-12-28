## { MODULE

##
## === DEPENDENCIES
## needs numpy, which the `arrays` extra installs.
##

## stdlib
from typing import Any

## third-party
import numpy
from numpy.typing import NDArray

## local
from heimdall import validate_types

##
## === ARRAY CHECKS
##


def ensure_array(
    array: NDArray[Any],
    *,
    param_name: str = "<array>",
) -> None:
    """Ensure `array` is an ndarray."""
    validate_types.ensure_type(
        param=array,
        param_name=param_name,
        valid_types=validate_types.RuntimeTypes.Containers.ArrayLike,
    )


def ensure_nonempty_array(
    array: NDArray[Any],
    *,
    param_name: str = "<array>",
) -> None:
    """Ensure `array` is an ndarray with at least one element."""
    ensure_array(
        array=array,
        param_name=param_name,
    )
    if array.size == 0:
        raise ValueError(f"`{param_name}` must be non-empty.")


def ensure_finite_array(
    array: NDArray[Any],
    *,
    param_name: str = "<array>",
) -> None:
    """Ensure `array` holds no NaN or infinite values."""
    ensure_array(
        array=array,
        param_name=param_name,
    )
    if not numpy.isfinite(array).all():
        raise ValueError(f"`{param_name}` must be finite; it holds NaN or infinite values.")


def ensure_nonnegative_array(
    array: NDArray[Any],
    *,
    param_name: str = "<array>",
) -> None:
    """Ensure every element of `array` is zero or greater."""
    ensure_array(
        array=array,
        param_name=param_name,
    )
    is_nonnegative = (array >= 0)
    if not is_nonnegative.all():
        raise ValueError(f"`{param_name}` must be non-negative; got a minimum of {array.min()}.")


def ensure_in_bounds_array(
    array: NDArray[Any],
    *,
    min_value: float,
    max_value: float,
    param_name: str = "<array>",
) -> None:
    """Ensure every element of `array` lies in [min_value, max_value]."""
    ensure_array(
        array=array,
        param_name=param_name,
    )
    is_in_bounds = (array >= min_value) & (array <= max_value)
    if not is_in_bounds.all():
        raise ValueError(
            f"`{param_name}` must lie in [{min_value}, {max_value}];"
            f" got a range of [{array.min()}, {array.max()}].",
        )


def ensure_strictly_increasing_array(
    array: NDArray[Any],
    *,
    param_name: str = "<array>",
) -> None:
    """Ensure each element of a 1D `array` is greater than the one before it."""
    ensure_1d(
        array=array,
        param_name=param_name,
    )
    ## compares neighbours, since a difference of unsigned ints wraps around instead of going below zero
    is_increasing = (array[1:] > array[:-1])
    if not is_increasing.all():
        failing_index = int(is_increasing.argmin())
        raise ValueError(
            f"`{param_name}` must strictly increase;"
            f" got {array[failing_index]} then {array[failing_index + 1]} at index {failing_index}.",
        )


def ensure_shape(
    array: NDArray[Any],
    *,
    expected_shape: tuple[int, ...],
    param_name: str = "<array>",
) -> None:
    """Ensure `array` has the given `expected_shape`."""
    ensure_array(
        array=array,
        param_name=param_name,
    )
    validate_types.ensure_tuple_of_ints(
        param=expected_shape,
        param_name="expected_shape",
    )
    if array.shape != expected_shape:
        raise ValueError(
            f"`{param_name}` must have shape {expected_shape}; got {array.shape}.",
        )


def ensure_same_shape(
    *,
    array_a: NDArray[Any],
    array_b: NDArray[Any],
    param_name_a: str = "<array_a>",
    param_name_b: str = "<array_b>",
) -> None:
    """Ensure `array_a` and `array_b` have the same shape."""
    ensure_array(
        array=array_a,
        param_name=param_name_a,
    )
    ensure_array(
        array=array_b,
        param_name=param_name_b,
    )
    if array_a.shape != array_b.shape:
        raise ValueError(
            f"`{param_name_a}` and `{param_name_b}` must have the same shape;"
            f" got {array_a.shape} and {array_b.shape}.",
        )


def ensure_dims(
    *,
    array: NDArray[Any],
    num_dims: int,
    param_name: str = "<array>",
) -> None:
    """Ensure `array` has `num_dims` dimensions."""
    ensure_array(
        array=array,
        param_name=param_name,
    )
    validate_types.ensure_finite_int(
        param=num_dims,
        param_name="num_dims",
        require_positive=True,
    )
    if array.ndim != num_dims:
        raise ValueError(
            f"`{param_name}` must be {num_dims}-dimensional; got {array.ndim} dimensions.",
        )


def ensure_1d(
    array: NDArray[Any],
    *,
    param_name: str = "<array>",
) -> None:
    """Ensure `array` is a 1D ndarray."""
    ensure_dims(
        array=array,
        num_dims=1,
        param_name=param_name,
    )


##
## === ARRAY CONVERSIONS
##


def as_1d_float64_array(
    array_like: tuple[Any, ...] | list[Any] | NDArray[Any],
    *,
    param_name: str = "<array_like>",
    check_finite: bool = True,
) -> NDArray[Any]:
    """Convert `array_like` to a 1D ndarray[float64]."""
    validate_types.ensure_not_none(
        param=array_like,
        param_name=param_name,
    )
    array = numpy.asarray(array_like, numpy.float64)
    ensure_nonempty_array(
        array=array,
        param_name=param_name,
    )
    if check_finite:
        ensure_finite_array(
            array=array,
            param_name=param_name,
        )
    ensure_1d(
        array=array,
        param_name=param_name,
    )
    return array


## } MODULE
