## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## third-party
import numpy

## local
from heimdall import tolerance_types

##
## === TEST SUITES
##


class TestTolerance(unittest.TestCase):

    def test_defaults_to_zero(
        self,
    ) -> None:
        tolerance = tolerance_types.Tolerance()
        self.assertEqual(tolerance.get_allowed_difference(reference_value=10.0), 0.0)

    def test_allowed_difference_adds_absolute_and_relative(
        self,
    ) -> None:
        tolerance = tolerance_types.Tolerance(
            absolute=0.5,
            relative=0.1,
        )
        self.assertAlmostEqual(tolerance.get_allowed_difference(reference_value=-10.0), 1.5)

    def test_rejects_negative_values(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            tolerance_types.Tolerance(relative=-1e-12)

    def test_rejects_non_finite_values(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            tolerance_types.Tolerance(absolute=float("inf"))


class TestEnsureCloseTo(unittest.TestCase):

    def test_accepts_value_within_tolerance(
        self,
    ) -> None:
        tolerance_types.ensure_close_to(
            param=1.0 + 1e-9,
            target_value=1.0,
        )

    def test_rejects_value_outside_tolerance(
        self,
    ) -> None:
        with self.assertRaises(ValueError) as assert_context:
            tolerance_types.ensure_close_to(
                param=1.1,
                target_value=1.0,
                param_name="total_probability",
            )
        self.assertIn(
            "total_probability",
            str(assert_context.exception),
        )

    def test_rejects_non_finite_target_value(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            tolerance_types.ensure_close_to(
                param=1.0,
                target_value=float("nan"),
            )

    def test_relative_tolerance_scales_with_target(
        self,
    ) -> None:
        ## the same absolute offset of 0.5 is within 1e-6 of 1e6 but not of 1
        tolerance_types.ensure_close_to(
            param=1e6 + 0.5,
            target_value=1e6,
        )
        with self.assertRaises(ValueError):
            tolerance_types.ensure_close_to(
                param=1.5,
                target_value=1.0,
            )

    def test_zero_target_relies_on_absolute_tolerance(
        self,
    ) -> None:
        tolerance_types.ensure_close_to(
            param=1e-13,
            target_value=0.0,
        )
        with self.assertRaises(ValueError):
            tolerance_types.ensure_close_to(
                param=1e-9,
                target_value=0.0,
            )

    def test_uses_the_given_tolerance(
        self,
    ) -> None:
        tolerance_types.ensure_close_to(
            param=1.5,
            target_value=1.0,
            tolerance=tolerance_types.Tolerance(absolute=0.5),
        )
        with self.assertRaises(ValueError):
            tolerance_types.ensure_close_to(
                param=1.0 + 1e-9,
                target_value=1.0,
                tolerance=tolerance_types.Tolerance(),
            )

    def test_rejects_an_int_too_large_for_a_float(
        self,
    ) -> None:
        for value in (10**400, -(10**400)):
            with self.subTest(is_positive=value > 0):
                with self.assertRaisesRegex(ValueError, "`total` must be within"):
                    tolerance_types.ensure_close_to(
                        param=value,
                        target_value=1.0,
                        param_name="total",
                    )

    def test_compares_large_ints_exactly(
        self,
    ) -> None:
        ## 2^53 + 1 becomes 2^53 as a float
        target_value = float(2**53)
        for value_type in (int, numpy.int64):
            with self.subTest(value_type=value_type):
                tolerance_types.ensure_close_to(
                    param=value_type(2**53 + 1),
                    target_value=target_value,
                    tolerance=tolerance_types.Tolerance(absolute=1.0),
                )
                with self.assertRaises(ValueError):
                    tolerance_types.ensure_close_to(
                        param=value_type(2**53 + 1),
                        target_value=target_value,
                        tolerance=tolerance_types.Tolerance(),
                    )

    def test_rounds_the_difference_of_small_ints_as_floats_do(
        self,
    ) -> None:
        ## the exact difference is just above the float 1.9
        tolerance_types.ensure_close_to(
            param=2,
            target_value=0.1,
            tolerance=tolerance_types.Tolerance(absolute=1.9),
        )

    def test_rejects_non_finite_param(
        self,
    ) -> None:
        with self.assertRaises((TypeError, ValueError)):
            tolerance_types.ensure_close_to(
                param=float("nan"),
                target_value=1.0,
            )

    def test_rejects_a_tolerance_of_the_wrong_type(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            tolerance_types.ensure_close_to(
                param=1.0,
                target_value=1.0,
                tolerance=1e-6,  # pyright: ignore[reportArgumentType]
            )


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
