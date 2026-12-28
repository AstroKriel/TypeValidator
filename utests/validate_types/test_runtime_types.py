## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import subprocess
import sys
import textwrap
import unittest

##
## === TEST SUITES
##


class TestRuntimeTypes_WithoutNumpy(unittest.TestCase):

    def test_checks_work_when_numpy_is_missing(
        self,
    ) -> None:
        ## `None` in `sys.modules` makes Python treat a package as not installed
        program = """
        import sys
        sys.modules["numpy"] = None
        from heimdall import bounds_types, tolerance_types, validate_enums, validate_types
        assert validate_types.RuntimeTypes.Numerics.FloatLike == (float, )
        assert validate_types.RuntimeTypes.Containers.ArrayLike == ()
        validate_types.ensure_finite_float(1.0)
        validate_types.ensure_flat_tuple((1, 2))
        bounds_types.Bounds(lower=0.0, upper=1.0)
        tolerance_types.ensure_close_to(1.0, target_value=1.0)
        """
        completed_process = subprocess.run(
            args=[sys.executable, "-c", textwrap.dedent(program)],
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed_process.returncode, 0, completed_process.stderr)


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
