## { MODULE

##
## === DEPENDENCIES
##

## local
from heimdall.validate_types import runtime_types, validate_instances

##
## === BOOLEAN CHECKS
##


def ensure_bool(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a boolean."""
    validate_instances.ensure_type(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        valid_types=runtime_types.RuntimeTypes.Booleans.BooleanLike,
    )


def ensure_true(
    param: object,
    *,
    param_name: str = "<param>",
) -> None:
    """Ensure `param` is a boolean, and `True`."""
    ensure_bool(
        param=param,
        param_name=param_name,
    )
    if not param:
        raise ValueError(f"`{param_name}` must be `True`; got `False`.")


def ensure_false(
    param: object,
    *,
    param_name: str = "<param>",
) -> None:
    """Ensure `param` is a boolean, and `False`."""
    ensure_bool(
        param=param,
        param_name=param_name,
    )
    if param:
        raise ValueError(f"`{param_name}` must be `False`; got `True`.")


def ensure_not_bool(
    param: object,
    *,
    param_name: str = "<param>",
) -> None:
    """Ensure `param` is not a boolean; needed wherever an int is, since Python counts `True` as one."""
    if isinstance(param, runtime_types.RuntimeTypes.Booleans.BooleanLike):
        raise TypeError(f"`{param_name}` must not be a boolean; got `{param}`.")


## } MODULE
