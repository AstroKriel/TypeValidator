## { MODULE

##
## === DEPENDENCIES
##

## stdlib
import types

from collections.abc import Iterable
from enum import Enum
from typing import (
    TypeAlias,
    cast,
    get_args,
)

## local
from heimdall import validate_types

##
## === TYPE ALIASES
##

EnumType: TypeAlias = type[Enum]
EnumTypesLike: TypeAlias = EnumType | tuple[EnumType, ...] | list[EnumType]
EnumMemberLike: TypeAlias = Enum | str

##
## === INTERNAL HELPERS
##


def _normalise_string(
    string: str,
) -> str:
    return string.strip().lower()


def _find_matches(
    *,
    member_key: str,
    valid_enums: tuple[EnumType, ...],
) -> list[Enum]:
    """Return every member whose name or value is `member_key`."""
    matched_members: list[Enum] = []
    ## a type that is given twice is searched once
    for enum_type in dict.fromkeys(valid_enums):
        for member in enum_type:
            member_keys = (
                _normalise_string(member.name),
                _normalise_string(str(member.value)),
            )
            if member_key in member_keys:
                matched_members.append(member)
    return matched_members


def _describe_member(
    member: Enum,
) -> str:
    """Return the value of `member` if it is a string, since that is what a user types, and otherwise its name."""
    if isinstance(member.value, str):
        return f"`{member.value}`"
    else:
        return f"`{member.name}`"


def _describe_members(
    members: Iterable[Enum],
) -> str:
    """Return a description of each of `members` for an error message, sorted and without repeats."""
    return ", ".join(sorted({_describe_member(member) for member in members}))


##
## === ENUM TYPES
##


def as_enum_type_tuple(
    type_hint: type[Enum] | types.UnionType,
) -> tuple[type[Enum], ...]:
    """Return an Enum class, or a union of them, as a tuple of Enum classes."""
    enum_types = get_args(type_hint) or (type_hint, )
    for enum_type in enum_types:
        is_enum_type = isinstance(enum_type, type) and issubclass(enum_type, Enum)
        if not is_enum_type:
            raise TypeError(f"`type_hint` must be an Enum type, or a union of them; got `{type_hint}`.")
    return cast(tuple[type[Enum], ...], enum_types)


def ensure_nonempty_sequence_of_enum_types(
    *,
    param: tuple[EnumType, ...] | list[EnumType],
    param_name: str = "<param>",
) -> None:
    """Ensure `param` is a tuple or list with at least one element, all of them Enum types."""
    validate_types.ensure_sequence(
        param=param,
        param_name=param_name,
        valid_elem_types=type,
    )
    if not param:
        raise ValueError(f"`{param_name}` must be non-empty.")
    if not all(issubclass(enum_type, Enum) for enum_type in param):
        raise TypeError(f"`{param_name}` must hold only Enum types.")


##
## === ENUM MEMBERS
##


def resolve_member(
    *,
    member: EnumMemberLike,
    valid_enums: EnumTypesLike,
) -> Enum:
    """
    Return `member` as an Enum member from one of `valid_enums`.

    A string is matched against the name and the value of each member, ignoring case and outer spaces;
    one that matches several members raises.
    """
    valid_enums = validate_types.as_tuple(
        param=valid_enums,
        param_name="valid_enums",
    )
    ensure_nonempty_sequence_of_enum_types(
        param=valid_enums,
        param_name="valid_enums",
    )
    if isinstance(member, valid_enums):
        return member
    if isinstance(member, Enum):
        enum_names = ", ".join(f"`{enum_type.__name__}`" for enum_type in valid_enums)
        raise ValueError(f"enum member must belong to one of {enum_names}; got `{member}`.")
    validate_types.ensure_string(
        param=member,
        param_name="member",
    )
    matched_members = _find_matches(
        member_key=_normalise_string(member),
        valid_enums=valid_enums,
    )
    num_matches = len(matched_members)
    if num_matches == 0:
        valid_members = [valid_member for enum_type in valid_enums for valid_member in enum_type]
        raise ValueError(f"enum member must be one of {_describe_members(valid_members)}; got `{member}`.")
    if num_matches > 1:
        matched_members_text = ", ".join(f"`{matched_member}`" for matched_member in matched_members)
        raise ValueError(f"enum member `{member}` is ambiguous; it matches {matched_members_text}.")
    return matched_members[0]


def as_valid_member(
    *,
    member: EnumMemberLike,
    valid_enums: EnumTypesLike,
    param_name: str = "<param>",
) -> Enum:
    """Return `member` as an Enum member from one of `valid_enums`; a failure names `param_name`."""
    try:
        return resolve_member(
            member=member,
            valid_enums=valid_enums,
        )
    except (TypeError, ValueError) as error:
        raise type(error)(f"`{param_name}` is invalid: {error}") from error


def ensure_valid_member(
    *,
    member: EnumMemberLike,
    valid_enums: EnumTypesLike,
    param_name: str = "<param>",
) -> None:
    """Ensure `member` is, or names, an Enum member from one of `valid_enums`."""
    as_valid_member(
        member=member,
        valid_enums=valid_enums,
        param_name=param_name,
    )


def as_member_in(
    *,
    member: EnumMemberLike,
    valid_members: tuple[Enum, ...] | list[Enum],
    param_name: str = "<param>",
) -> Enum:
    """Return `member` as an Enum member, which must be one of `valid_members`."""
    validate_types.ensure_sequence(
        param=valid_members,
        param_name="valid_members",
        valid_elem_types=Enum,
    )
    if not valid_members:
        raise ValueError("`valid_members` must be non-empty.")
    resolved_member = as_valid_member(
        member=member,
        valid_enums=tuple({type(valid_member)
                           for valid_member in valid_members}),
        param_name=param_name,
    )
    if resolved_member not in valid_members:
        raise ValueError(
            f"`{param_name}` must be one of {_describe_members(valid_members)}; got {_describe_member(resolved_member)}.",
        )
    return resolved_member


def ensure_member_in(
    *,
    member: EnumMemberLike,
    valid_members: tuple[Enum, ...] | list[Enum],
    param_name: str = "<param>",
) -> None:
    """Ensure `member` is, or names, one of `valid_members`."""
    as_member_in(
        member=member,
        valid_members=valid_members,
        param_name=param_name,
    )


## } MODULE
