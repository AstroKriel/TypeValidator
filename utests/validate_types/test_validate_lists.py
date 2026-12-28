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


class TestLists_Elements(unittest.TestCase):

    def test_accepts_matching_elements(
        self,
    ) -> None:
        validate_types.ensure_list_of_ints([1, 2])
        validate_types.ensure_list_of_floats([1.0, 2.0])
        validate_types.ensure_list_of_numbers([1, 2.0])
        validate_types.ensure_list_of_strings(["a", "b"])
        validate_types.ensure_list_of_bools([True, False])

    def test_rejects_other_elements(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_list_of_ints([1, 2.0])
        with self.assertRaises(TypeError):
            validate_types.ensure_list_of_floats([1.0, 2])
        with self.assertRaises(TypeError):
            validate_types.ensure_list_of_strings(["a", 1])

    def test_rejects_booleans_as_numbers(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_list_of_ints([1, True])
        with self.assertRaises(TypeError):
            validate_types.ensure_list_of_numbers([1.0, False])

    def test_rejects_the_other_kind_of_sequence(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_list_of_ints((1, 2))

    def test_rejects_another_length(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_types.ensure_list_of_ints(
                param=[1, 2],
                seq_length=3,
            )


class TestLists_Nesting(unittest.TestCase):

    def test_flat_rejects_nested_containers(
        self,
    ) -> None:
        validate_types.ensure_flat_list([1, "a"])
        with self.assertRaises(TypeError):
            validate_types.ensure_flat_list([1, [2]])
        with self.assertRaises(TypeError):
            validate_types.ensure_flat_list([1, {"b": 2}])


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
