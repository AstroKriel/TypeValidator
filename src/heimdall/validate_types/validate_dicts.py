## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from typing import Any

## local
from heimdall.validate_types import runtime_types, validate_instances

##
## === DICT CHECKS
##


def ensure_dict(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a dict."""
    validate_instances.ensure_type(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        valid_types=runtime_types.RuntimeTypes.Containers.DictLike,
    )


def ensure_dict_has_keys(
    param: dict[str, Any],
    *,
    required_keys: set[str],
    param_name: str = "<param>",
) -> None:
    """Ensure `param` is a dict that holds all of `required_keys`; other keys are allowed."""
    ensure_dict(
        param=param,
        param_name=param_name,
    )
    missing_keys = sorted(required_keys - param.keys())
    if missing_keys:
        missing_keys_text = ", ".join(f"`{missing_key}`" for missing_key in missing_keys)
        raise ValueError(f"`{param_name}` is missing required keys: {missing_keys_text}.")


## } MODULE
