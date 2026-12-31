## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## third-party
import numpy

## local
from heimdall import validate_arrays

##
## === TEST SUITES
##


class TestErrors(unittest.TestCase):

    def test_nan_is_reported_as_nan(
        self,
    ) -> None:
        array = numpy.array([0.0, numpy.nan, 1.0])
        checks = {
            "nonnegative": lambda: validate_arrays.ensure_nonnegative_array(array),
            "in_bounds": lambda: validate_arrays.ensure_in_bounds_array(
                array,
                min_value=0.0,
                max_value=1.0,
            ),
            "strictly_increasing": lambda: validate_arrays.ensure_strictly_increasing_array(array),
        }
        for check_name, run_check in checks.items():
            with self.subTest(check_name=check_name):
                with self.assertRaisesRegex(ValueError, "NaN; found 1 of 3"):
                    run_check()

    def test_says_how_many_values_fail_and_where(
        self,
    ) -> None:
        array = numpy.zeros((2, 3))
        array[1, 0] = numpy.inf
        array[1, 2] = numpy.nan
        with self.assertRaises(ValueError) as assert_context:
            validate_arrays.ensure_finite_array(
                array,
                param_name="density",
            )
        message = str(assert_context.exception)
        self.assertIn("`density`", message)
        self.assertIn("2 of 6", message)
        self.assertIn("inf at index (1, 0)", message)


class TestEnsureNonnegativeArray(unittest.TestCase):

    def test_accepts_zeros_and_positives(
        self,
    ) -> None:
        validate_arrays.ensure_nonnegative_array(
            array=numpy.array([0.0, 1.0, 2.0]),
        )

    def test_rejects_a_negative_value(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_nonnegative_array(
                array=numpy.array([0.0, -1e-12, 2.0]),
            )

    def test_rejects_nan(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_nonnegative_array(
                array=numpy.array([0.0, numpy.nan, 2.0]),
            )


class TestEnsureInBoundsArray(unittest.TestCase):

    def test_accepts_values_on_and_between_the_bounds(
        self,
    ) -> None:
        validate_arrays.ensure_in_bounds_array(
            array=numpy.array([0.0, 0.5, 1.0]),
            min_value=0.0,
            max_value=1.0,
        )

    def test_rejects_a_value_below_the_lower_bound(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_in_bounds_array(
                array=numpy.array([-1e-12, 0.5, 1.0]),
                min_value=0.0,
                max_value=1.0,
            )

    def test_rejects_a_value_above_the_upper_bound(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_in_bounds_array(
                array=numpy.array([0.0, 0.5, 1.0 + 1e-12]),
                min_value=0.0,
                max_value=1.0,
            )

    def test_rejects_nan(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_in_bounds_array(
                array=numpy.array([0.0, numpy.nan, 1.0]),
                min_value=0.0,
                max_value=1.0,
            )


class TestEnsureStrictlyIncreasingArray(unittest.TestCase):

    def test_accepts_an_increasing_array(
        self,
    ) -> None:
        validate_arrays.ensure_strictly_increasing_array(
            array=numpy.array([0.0, 1e-12, 2.0]),
        )

    def test_rejects_a_repeated_value(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_strictly_increasing_array(
                array=numpy.array([0.0, 1.0, 1.0]),
            )

    def test_rejects_a_decrease(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_strictly_increasing_array(
                array=numpy.array([0.0, 2.0, 1.0]),
            )

    def test_rejects_nan(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_strictly_increasing_array(
                array=numpy.array([0.0, numpy.nan, 1.0]),
            )

    def test_rejects_a_decrease_in_unsigned_ints(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_strictly_increasing_array(
                array=numpy.array(
                    [3, 1],
                    dtype=numpy.uint8,
                ),
            )

    def test_rejects_a_non_1d_array(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_arrays.ensure_strictly_increasing_array(
                array=numpy.ones((2, 2)),
            )


class TestAs1dFloat64Array(unittest.TestCase):

    def test_converts_ints_and_floats(
        self,
    ) -> None:
        for array_like in ([1, 2], (1.0, 2), numpy.array([1, 2], dtype=numpy.float32)):
            with self.subTest(array_like=array_like):
                array = validate_arrays.as_1d_float64_array(array_like)
                self.assertEqual(array.dtype, numpy.float64)
                self.assertEqual(array.tolist(), [1.0, 2.0])

    def test_rejects_values_that_are_not_real_numbers(
        self,
    ) -> None:
        for array_like in ([1.0, None], [1.0 + 2.0j], ["1.5"], [True]):
            with self.subTest(array_like=array_like):
                with self.assertRaises(TypeError):
                    validate_arrays.as_1d_float64_array(
                        array_like,
                        check_finite=False,
                    )

    def test_rejects_empty_and_non_1d_input(
        self,
    ) -> None:
        for array_like in ([], [[1.0, 2.0]]):
            with self.subTest(array_like=array_like):
                with self.assertRaises(ValueError):
                    validate_arrays.as_1d_float64_array(array_like)

    def test_non_finite_values_pass_only_when_not_checked(
        self,
    ) -> None:
        validate_arrays.as_1d_float64_array(
            [1.0, numpy.nan],
            check_finite=False,
        )
        with self.assertRaises(ValueError):
            validate_arrays.as_1d_float64_array([1.0, numpy.nan])


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
