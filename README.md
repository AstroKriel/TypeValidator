# TypeValidator (`heimdall`; watchman of the gods)

A bad value that gets past the start of a function fails somewhere else later, or gives a result that looks valid and is not. `heimdall` is a library of checks that stop at the first bad value, with an error that names the parameter, what it must be, and what it got. It covers types, numbers, strings, sequences, dicts, Enums, and numpy arrays, along with two types that many projects share: bounds and tolerances. A check only raises; it never logs, and never repairs a value.

## Getting set up

To work on the package itself:

```bash
git clone git@github.com:AstroKriel/TypeValidator.git
cd TypeValidator
uv sync
```

To use it in another project, name it in that project's `pyproject.toml`, pinned to a commit:

```toml
dependencies = ["heimdall"]

[tool.uv.sources]
heimdall = { git = "https://github.com/AstroKriel/TypeValidator.git", rev = "<commit-hash>" }
```

`validate_arrays` needs numpy, which `heimdall[arrays]` installs. Everything else works without it, and accepts numpy numbers when it is there.

## Quick start

### Checking the fields of a class

```python
from dataclasses import dataclass

from heimdall import validate_types


@dataclass(frozen=True)
class Ball:
    radius: float

    def __post_init__(
        self,
    ) -> None:
        validate_types.ensure_finite_float(
            param=self.radius,
            param_name="radius",
            require_positive=True,
            allow_zero=False,
        )


Ball(radius=-1.0)
```

```text
ValueError: `radius` must be positive; got -1.0.
```

> **Note:** a float check rejects ints, and an int check rejects floats, even whole ones. `ensure_finite_scalar` takes both. None of the number checks takes a boolean, although Python counts `True` as an int.

### Checking an array

```python
import numpy

from heimdall import validate_arrays

validate_arrays.ensure_finite_array(
    array=numpy.array([[1.0, 2.0], [numpy.nan, 4.0]]),
    param_name="density",
)
```

```text
ValueError: `density` must not hold NaN or infinite values; found 1 of 4, first nan at index (1, 0).
```

### Writing a check of your own

A rule about one project's subject belongs in that project, built on the checks here:

```python
from heimdall import validate_types


def ensure_color(
    color: tuple[float, float, float],
    *,
    param_name: str = "<color>",
) -> None:
    """Ensure `color` holds a red, green, and blue value, each from 0 to 1."""
    validate_types.ensure_tuple_of_numbers(
        param=color,
        param_name=param_name,
        seq_length=3,
    )
    for channel_index, channel_value in enumerate(color):
        validate_types.ensure_in_bounds(
            param=channel_value,
            param_name=f"{param_name}[{channel_index}]",
            min_value=0.0,
            max_value=1.0,
        )
```

### Adding context to an error

A check knows which value is wrong, but not what it was needed for. Code that knows more catches the error, and raises it again with a line of its own on top:

```python
import numpy

from heimdall import layer_errors, validate_arrays

try:
    validate_arrays.ensure_finite_array(
        array=numpy.array([[1.0, 2.0], [numpy.nan, 4.0]]),
        param_name="density",
    )
except ValueError as error:
    raise ValueError(
        layer_errors.add_context(
            context="cannot compute velocity; it is momentum / density.",
            caused_by=error,
        ),
    ) from error
```

```text
ValueError: cannot compute velocity; it is momentum / density.
caused by: `density` must not hold NaN or infinite values; found 1 of 4, first nan at index (1, 0).
```

Each level above can do the same, and adds one more line.

## Running the test suite

```bash
uv run pytest
uv run basedpyright
```

## Project layout

```text
TypeValidator/
├── src/
│   └── heimdall/  # one module per kind of value
│       └── validate_types/  # checks on Python values, imported as one module
└── utests/  # unit tests
```

## License

This project is licensed under the MIT License; see the [LICENSE.md](./LICENSE.md) file for details.
