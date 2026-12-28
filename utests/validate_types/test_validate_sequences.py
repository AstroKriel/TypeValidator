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


class TestEnsureSequence(unittest.TestCase):

    def test_accepts_lists_and_tuples(
        self,
    ) -> None:
        validate_types.ensure_sequence([1])
        validate_types.ensure_sequence(())

    def test_rejects_a_string(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_sequence("ab")

    def test_error_names_the_failing_indices(
        self,
    ) -> None:
        with self.assertRaises(TypeError) as assert_context:
            validate_types.ensure_sequence(
                param=[0, "a", 1, "b"],
                param_name="counts",
                valid_elem_types=int,
            )
        self.assertIn("`counts`", str(assert_context.exception))
        self.assertIn("[1, 3]", str(assert_context.exception))

    def test_error_previews_many_indices(
        self,
    ) -> None:
        with self.assertRaises(TypeError) as assert_context:
            validate_types.ensure_sequence(
                param=["a"] * 100,
                valid_elem_types=int,
            )
        self.assertIn("[0, 1, 2, 3, 4, ...]", str(assert_context.exception))


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
