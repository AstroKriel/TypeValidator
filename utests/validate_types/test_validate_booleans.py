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


class TestBooleans(unittest.TestCase):

    def test_accepts_python_and_numpy_booleans(
        self,
    ) -> None:
        validate_types.ensure_bool(False)
        validate_types.ensure_bool(numpy.bool_(False))

    def test_rejects_an_int(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_bool(1)

    def test_true_and_false_check_the_value(
        self,
    ) -> None:
        validate_types.ensure_true(True)
        validate_types.ensure_false(False)
        with self.assertRaises(ValueError):
            validate_types.ensure_true(False)
        with self.assertRaises(ValueError):
            validate_types.ensure_false(True)

    def test_not_bool_rejects_booleans(
        self,
    ) -> None:
        validate_types.ensure_not_bool(1)
        with self.assertRaises(TypeError):
            validate_types.ensure_not_bool(True)


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
