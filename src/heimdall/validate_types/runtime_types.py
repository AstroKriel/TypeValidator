## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from importlib import import_module
from importlib.util import find_spec

##
## === NUMPY TYPES
##


def _get_numpy_types(
    type_name: str,
) -> tuple[type, ...]:
    """Return a numpy type in a tuple; empty without numpy, since no value can then be of that type."""
    numpy_is_missing = find_spec("numpy") is None
    if numpy_is_missing:
        return ()
    else:
        return (getattr(import_module("numpy"), type_name), )


##
## === DATA TYPES
##


class RuntimeTypes:
    """Groups of types that count as one kind of value; each is a tuple, as `isinstance` takes."""

    class Strings:
        StringLike: tuple[type, ...] = (str, )

    class Booleans:
        BooleanLike: tuple[type, ...] = (bool, *_get_numpy_types("bool_"))

    class Numerics:
        IntLike: tuple[type, ...] = (int, *_get_numpy_types("integer"))
        FloatLike: tuple[type, ...] = (float, *_get_numpy_types("floating"))
        NumericLike: tuple[type, ...] = (*IntLike, *FloatLike)

    class Containers:
        SetLike: tuple[type, ...] = (set, )
        DictLike: tuple[type, ...] = (dict, )
        ArrayLike: tuple[type, ...] = _get_numpy_types("ndarray")
        ContainerLike: tuple[type, ...] = (*SetLike, *DictLike, *ArrayLike)

    class Sequences:
        ListLike: tuple[type, ...] = (list, )
        TupleLike: tuple[type, ...] = (tuple, )
        SequenceLike: tuple[type, ...] = (*ListLike, *TupleLike)


## } MODULE
