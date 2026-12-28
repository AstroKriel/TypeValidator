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


class TestStrings(unittest.TestCase):

    def test_nonempty_rejects_an_empty_string(
        self,
    ) -> None:
        validate_types.ensure_nonempty_string("a")
        with self.assertRaises(ValueError):
            validate_types.ensure_nonempty_string("")

    def test_nonempty_rejects_other_types(
        self,
    ) -> None:
        with self.assertRaises(TypeError):
            validate_types.ensure_nonempty_string(["a"])

    def test_char_needs_one_character(
        self,
    ) -> None:
        validate_types.ensure_char("a")
        with self.assertRaises(ValueError):
            validate_types.ensure_char("ab")

    def test_none_passes_only_when_allowed(
        self,
    ) -> None:
        validate_types.ensure_string(
            param=None,
            allow_none=True,
        )
        with self.assertRaises(TypeError):
            validate_types.ensure_string(None)

    def test_nonblank_rejects_text_without_visible_characters(
        self,
    ) -> None:
        validate_types.ensure_nonblank_string(" g cm^-3 ")
        for blank_text in ("", " ", "\t\n"):
            with self.subTest(blank_text=blank_text):
                with self.assertRaises(ValueError):
                    validate_types.ensure_nonblank_string(blank_text)
        with self.assertRaises(TypeError):
            validate_types.ensure_nonblank_string(1)


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
