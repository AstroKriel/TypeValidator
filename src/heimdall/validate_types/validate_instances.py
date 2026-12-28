## { MODULE

##
## === DESCRIBE TYPES
##


def _get_type_name(
    described_type: type,
) -> str:
    """Return the name of a type; numpy names lead with `numpy`, since some match a builtin name."""
    if described_type.__module__ == "numpy":
        return f"numpy.{described_type.__name__}"
    else:
        return described_type.__name__


def describe_types(
    described_types: tuple[type, ...],
) -> str:
    """Return the names of the types for an error message, e.g. "`int` or `float`"."""
    return " or ".join(f"`{_get_type_name(described_type)}`" for described_type in described_types)


def describe_type_of(
    param: object,
) -> str:
    """Return the name of the type of `param` for an error message."""
    return describe_types((type(param), ))


##
## === TYPE CHECKS
##


def as_type_tuple(
    valid_types: type | tuple[type, ...] | list[type],
) -> tuple[type, ...]:
    """Return a type, or a sequence of types, as a non-empty tuple of types."""
    if isinstance(valid_types, type):
        return (valid_types, )
    if not isinstance(valid_types, (tuple, list)):
        raise TypeError(
            f"`valid_types` must be a type, or a tuple or list of types; got {describe_type_of(valid_types)}.",
        )
    if not valid_types:
        raise ValueError("`valid_types` must hold at least one type.")
    if not all(isinstance(valid_type, type) for valid_type in valid_types):
        raise TypeError("`valid_types` must hold only types.")
    return tuple(valid_types)


def ensure_type(
    param: object,
    *,
    valid_types: type | tuple[type, ...] | list[type],
    param_name: str = "<param>",
    allow_none: bool = False,
) -> None:
    """Ensure `param` is an instance of at least one of `valid_types`."""
    if (param is None) and allow_none:
        return
    valid_types = as_type_tuple(valid_types)
    if not isinstance(param, valid_types):
        raise TypeError(
            f"`{param_name}` must be of type {describe_types(valid_types)}; got {describe_type_of(param)}.",
        )


def ensure_not_none(
    param: object,
    *,
    param_name: str = "<param>",
) -> None:
    """Ensure `param` is not `None`."""
    if param is None:
        raise ValueError(f"`{param_name}` must not be `None`.")


## } MODULE
