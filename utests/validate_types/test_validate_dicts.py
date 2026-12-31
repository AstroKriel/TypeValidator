## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## local
from heimdall import validate_types

##
## === TEST SUITES
##


class TestEnsureDictHasKeys(unittest.TestCase):

    def test_allows_other_keys(
        self,
    ) -> None:
        validate_types.ensure_dict_has_keys(
            param={
                "a": 1,
                "b": 2,
            },
            required_keys={"a"},
        )

    def test_names_the_missing_keys(
        self,
    ) -> None:
        with self.assertRaises(ValueError) as assert_context:
            validate_types.ensure_dict_has_keys(
                param={"a": 1},
                required_keys={"a", "c", "b"},
            )
        self.assertIn("`b`, `c`", str(assert_context.exception))

    def test_rejects_other_types(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_dict_has_keys(
                param=["a"],  # pyright: ignore[reportArgumentType]
                required_keys={"a"},
            )


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
