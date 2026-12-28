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


class TestTuples_Elements(unittest.TestCase):

    def test_accepts_matching_elements(
        self,
    ) -> None:
        validate_types.ensure_tuple_of_ints((1, 2))
        validate_types.ensure_tuple_of_floats((1.0, 2.0))
        validate_types.ensure_tuple_of_numbers((1, 2.0))
        validate_types.ensure_tuple_of_strings(("a", "b"))
        validate_types.ensure_tuple_of_bools((True, False))

    def test_rejects_other_elements(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_tuple_of_ints((1, 2.0))
        with self.assertRaises(TypeError):
            validate_types.ensure_tuple_of_floats((1.0, 2))
        with self.assertRaises(TypeError):
            validate_types.ensure_tuple_of_strings(("a", 1))

    def test_rejects_booleans_as_numbers(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_tuple_of_ints((1, True))
        with self.assertRaises(TypeError):
            validate_types.ensure_tuple_of_numbers((1.0, False))

    def test_rejects_the_other_kind_of_sequence(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_tuple_of_ints([1, 2])

    def test_rejects_another_length(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_types.ensure_tuple_of_ints(
                param=(1, 2),
                seq_length=3,
            )


class TestTuples_Nesting(unittest.TestCase):

    def test_flat_rejects_nested_containers(
        self,
    ) -> None:
        validate_types.ensure_flat_tuple((1, "a"))
        with self.assertRaises(TypeError):
            validate_types.ensure_flat_tuple((1, [2]))
        with self.assertRaises(TypeError):
            validate_types.ensure_flat_tuple((1, {"b": 2}))

    def test_nested_names_the_failing_inner_tuple(
        self,
    ) -> None:
        with self.assertRaises(ValueError) as assert_context:
            validate_types.ensure_nested_tuple(
                param=((1, 2), (3, )),
                param_name="edges",
                inner_length=2,
            )
        self.assertIn("`edges[1]`", str(assert_context.exception))


class TestAsTuple(unittest.TestCase):

    def test_wraps_or_converts(
        self,
    ) -> None:
        self.assertEqual(validate_types.as_tuple((1, 2)), (1, 2))
        self.assertEqual(validate_types.as_tuple([1, 2]), (1, 2))
        self.assertEqual(validate_types.as_tuple("ab"), ("ab", ))

    def test_rejects_none(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_types.as_tuple(None)


class TestEnsureOrderedPair(unittest.TestCase):

    def test_allows_equal_values_unless_strict(
        self,
    ) -> None:
        validate_types.ensure_ordered_pair((1, 1.0))
        with self.assertRaises(ValueError):
            validate_types.ensure_ordered_pair(
                param=(1, 1.0),
                strict_ordering=True,
            )

    def test_rejects_a_decrease(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_types.ensure_ordered_pair((2, 1))


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
