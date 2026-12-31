## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## local
from heimdall import layer_errors

##
## === TEST SUITES
##


class TestAddContext(unittest.TestCase):

    def test_puts_context_above_the_cause(
        self,
    ) -> None:
        message = layer_errors.add_context(
            context="cannot compute velocity.",
            caused_by=ValueError("`density` is zero in 1 cell."),
        )
        self.assertEqual(
            message,
            "cannot compute velocity.\ncaused by: `density` is zero in 1 cell.",
        )

    def test_each_level_adds_one_line_on_top(
        self,
    ) -> None:
        error = ValueError("`density` is zero in 1 cell.")
        for context in (
                "cannot compute velocity.",
                "cannot process the snapshot.",
                "cannot build the time series.",
        ):
            error = ValueError(
                layer_errors.add_context(
                    context=context,
                    caused_by=error,
                ),
            )
        self.assertEqual(
            str(error).splitlines(),
            [
                "cannot build the time series.",
                "caused by: cannot process the snapshot.",
                "caused by: cannot compute velocity.",
                "caused by: `density` is zero in 1 cell.",
            ],
        )

    def test_labels_only_the_first_line_of_a_cause(
        self,
    ) -> None:
        message = layer_errors.add_context(
            context="cannot read the file.",
            caused_by=ValueError("unexpected value\n  on line 2\n"),
        )
        self.assertEqual(
            message,
            "cannot read the file.\ncaused by: unexpected value\n  on line 2",
        )

    def test_names_the_type_of_a_cause_without_a_message(
        self,
    ) -> None:
        for error in (ValueError(), ValueError("  ")):
            with self.subTest(error=error):
                message = layer_errors.add_context(
                    context="cannot compute velocity.",
                    caused_by=error,
                )
                self.assertEqual(message, "cannot compute velocity.\ncaused by: ValueError")

    def test_shows_a_key_error_without_quotes(
        self,
    ) -> None:
        message = layer_errors.add_context(
            context="cannot compute pressure.",
            caused_by=KeyError("gamma"),
        )
        self.assertEqual(message, "cannot compute pressure.\ncaused by: KeyError: gamma")

    def test_keeps_the_layers_of_a_key_error(
        self,
    ) -> None:
        key_error = KeyError(
            layer_errors.add_context(
                context="`gamma` is missing.",
                caused_by=ValueError("the file is empty."),
            ),
        )
        message = layer_errors.add_context(
            context="cannot compute pressure.",
            caused_by=key_error,
        )
        self.assertEqual(
            message.splitlines(),
            [
                "cannot compute pressure.",
                "caused by: KeyError: `gamma` is missing.",
                "caused by: the file is empty.",
            ],
        )


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
