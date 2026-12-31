## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from typing import cast

## local
from heimdall.validate_types import runtime_types, validate_instances

##
## === STRING CHECKS
##


def ensure_string(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a string."""
    validate_instances.ensure_type(
        param=param,
        param_name=param_name,
        allow_none=allow_none,
        valid_types=runtime_types.RuntimeTypes.Strings.StringLike,
    )


def ensure_nonempty_string(
    param: object,
    *,
    param_name: str = "<param>",
) -> None:
    """Ensure `param` is a string with at least one character; spaces count."""
    ensure_string(
        param=param,
        param_name=param_name,
    )
    if param == "":
        raise ValueError(f"`{param_name}` must be a non-empty string.")


def ensure_nonblank_string(
    param: object,
    *,
    param_name: str = "<param>",
) -> None:
    """Ensure `param` is a string that holds more than spaces, tabs, and line breaks."""
    ensure_string(
        param=param,
        param_name=param_name,
    )
    visible_text = cast(str, param).strip()
    if visible_text == "":
        raise ValueError(f"`{param_name}` must not be blank.")


def ensure_char(
    param: object,
    *,
    param_name: str = "<param>",
    allow_none: bool = False,
) -> None:
    """Ensure `param` is a string of one character."""
    if (param is None) and allow_none:
        return
    ensure_string(
        param=param,
        param_name=param_name,
    )
    num_chars = len(
        cast(
            str,
            param,
        ),
    )
    if num_chars != 1:
        raise ValueError(f"`{param_name}` must be a single character; got {num_chars} characters.")


## } MODULE
