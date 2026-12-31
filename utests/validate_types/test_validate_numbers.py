## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## third-party
import numpy

## local
from heimdall import validate_types

##
## === TEST SUITES
##


class TestFiniteNumbers_Types(unittest.TestCase):

    def test_float_rejects_an_int(
        self,
    ) -> None:
        validate_types.ensure_finite_float(1.0)
        with self.assertRaises(TypeError):
            validate_types.ensure_finite_float(1)

    def test_int_rejects_a_whole_float(
        self,
    ) -> None:
        validate_types.ensure_finite_int(1)
        with self.assertRaises(TypeError):
            validate_types.ensure_finite_int(1.0)

    def test_accepts_numpy_scalars(
        self,
    ) -> None:
        validate_types.ensure_finite_float(numpy.float32(1.0))
        validate_types.ensure_finite_int(numpy.uint8(1))
        validate_types.ensure_finite_scalar(numpy.int64(-1))

    def test_rejects_booleans(
        self,
    ) -> None:
        for boolean in (True, numpy.bool_(True)):
            with self.subTest(boolean_type=type(boolean)):
                with self.assertRaises(TypeError):
                    validate_types.ensure_finite_scalar(boolean)

    def test_rejects_text(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_finite_scalar("1.0")

    def test_none_passes_only_when_allowed(
        self,
    ) -> None:
        validate_types.ensure_finite_float(
            param=None,
            allow_none=True,
        )
        with self.assertRaises(ValueError):
            validate_types.ensure_finite_float(None)


class TestFiniteNumbers_Values(unittest.TestCase):

    def test_rejects_nan_and_infinite_values(
        self,
    ) -> None:
        for value in (float("nan"), float("inf"), -float("inf"), numpy.float32("nan")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    validate_types.ensure_finite_float(value)

    def test_accepts_an_int_too_large_for_a_float(
        self,
    ) -> None:
        validate_types.ensure_finite_int(10**400)

    def test_zero_passes_only_when_allowed(
        self,
    ) -> None:
        validate_types.ensure_finite_scalar(
            param=0,
            require_positive=True,
        )
        with self.assertRaises(ValueError):
            validate_types.ensure_finite_scalar(
                param=0,
                require_positive=True,
                allow_zero=False,
            )

    def test_require_positive_rejects_negative_values(
        self,
    ) -> None:
        validate_types.ensure_finite_scalar(-1)
        with self.assertRaises(ValueError):
            validate_types.ensure_finite_scalar(
                param=-1,
                require_positive=True,
            )


class TestEnsureInBounds(unittest.TestCase):

    def test_accepts_the_bounds(
        self,
    ) -> None:
        validate_types.ensure_in_bounds(
            param=0,
            min_value=0,
            max_value=1,
        )
        validate_types.ensure_in_bounds(
            param=1.0,
            min_value=0,
            max_value=1,
        )

    def test_rejects_values_outside(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            validate_types.ensure_in_bounds(
                param=-1e-12,
                min_value=0,
                max_value=1,
            )
        with self.assertRaises(ValueError):
            validate_types.ensure_in_bounds(
                param=1.1,
                min_value=0,
                max_value=1,
            )

    def test_compares_at_full_precision(
        self,
    ) -> None:
        ## float32 stores 0.1 as 0.100000001...
        with self.assertRaises(ValueError):
            validate_types.ensure_in_bounds(
                param=numpy.float32(0.1),
                min_value=0.0,
                max_value=0.1,
            )

    def test_rejects_an_int_too_large_for_a_float(
        self,
    ) -> None:
        for value in (10**400, -(10**400)):
            for bound_type in (int, float, numpy.float64):
                with self.subTest(
                        is_positive=value > 0,
                        bound_type=bound_type,
                ):
                    with self.assertRaisesRegex(ValueError, "`port` must lie in"):
                        validate_types.ensure_in_bounds(
                            param=value,
                            min_value=bound_type(1),
                            max_value=bound_type(65535),
                            param_name="port",
                        )

    def test_accepts_an_int_too_large_for_a_float(
        self,
    ) -> None:
        validate_types.ensure_in_bounds(
            param=10**400,
            min_value=0,
            max_value=float("inf"),
        )

    def test_compares_large_ints_exactly(
        self,
    ) -> None:
        ## 2^53 + 1 becomes 2^53 as a float
        limit = 2**53
        for value_type in (int, numpy.int64):
            for bound_type in (int, float, numpy.float64):
                with self.subTest(
                        value_type=value_type,
                        bound_type=bound_type,
                ):
                    validate_types.ensure_in_bounds(
                        param=value_type(limit),
                        min_value=0,
                        max_value=bound_type(limit),
                    )
                    with self.assertRaises(ValueError):
                        validate_types.ensure_in_bounds(
                            param=value_type(limit + 1),
                            min_value=0,
                            max_value=bound_type(limit),
                        )
                    with self.assertRaises(ValueError):
                        validate_types.ensure_in_bounds(
                            param=value_type(-limit - 1),
                            min_value=bound_type(-limit),
                            max_value=0,
                        )

    def test_a_bound_can_be_excluded(
        self,
    ) -> None:
        validate_types.ensure_in_bounds(
            param=1.0,
            min_value=0.0,
            max_value=1.0,
            include_min=False,
        )
        with self.assertRaisesRegex(ValueError, r"\(0\.0, 1\.0\]"):
            validate_types.ensure_in_bounds(
                param=0.0,
                min_value=0.0,
                max_value=1.0,
                include_min=False,
            )
        with self.assertRaisesRegex(ValueError, r"\[0\.0, 1\.0\)"):
            validate_types.ensure_in_bounds(
                param=1.0,
                min_value=0.0,
                max_value=1.0,
                include_max=False,
            )


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
