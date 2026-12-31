## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

from enum import Enum

## local
from heimdall import validate_enums

##
## === TEST ENUMS
##


class Corners(Enum):
    TopLeft = "upper left"
    TopRight = "upper right"
    BottomLeft = "lower left"
    BottomRight = "lower right"


class Sides(Enum):
    Left = "left"
    Right = "right"


##
## === TEST SUITES
##


class TestEnsureNonemptySequenceOfEnumTypes(unittest.TestCase):

    def test_accepts_tuple_and_list(
        self,
    ):
        validate_enums.ensure_nonempty_sequence_of_enum_types(
            param=(Corners, ),
            param_name="valid_enums",
        )
        validate_enums.ensure_nonempty_sequence_of_enum_types(
            param=[Corners, Sides],
            param_name="valid_enums",
        )

    def test_rejects_empty(
        self,
    ):
        with self.assertRaises(ValueError):
            validate_enums.ensure_nonempty_sequence_of_enum_types(
                param=(),
                param_name="valid_enums",
            )
        with self.assertRaises(ValueError):
            validate_enums.ensure_nonempty_sequence_of_enum_types(
                param=[],
                param_name="valid_enums",
            )

    def test_rejects_non_sequence(
        self,
    ):
        with self.assertRaises(TypeError):
            validate_enums.ensure_nonempty_sequence_of_enum_types(
                param=Corners,  # pyright: ignore[reportArgumentType]
                param_name="valid_enums",
            )

    def test_rejects_non_types(
        self,
    ):
        with self.assertRaises(TypeError):
            validate_enums.ensure_nonempty_sequence_of_enum_types(
                param=["Corners"],  # pyright: ignore[reportArgumentType]
                param_name="valid_enums",
            )
        with self.assertRaises(TypeError):
            validate_enums.ensure_nonempty_sequence_of_enum_types(
                param=[Corners, "Sides"],  # pyright: ignore[reportArgumentType]
                param_name="valid_enums",
            )

    def test_rejects_non_enum_types(
        self,
    ):
        with self.assertRaises(TypeError):
            validate_enums.ensure_nonempty_sequence_of_enum_types(
                param=[Corners, int],  # pyright: ignore[reportArgumentType]
                param_name="valid_enums",
            )
        with self.assertRaises(TypeError):
            validate_enums.ensure_nonempty_sequence_of_enum_types(
                param=(str, ),  # pyright: ignore[reportArgumentType]
                param_name="valid_enums",
            )


class TestResolveMember(unittest.TestCase):

    def test_accepts_enum_member(
        self,
    ):
        out = validate_enums.resolve_member(
            member=Corners.TopLeft,
            valid_enums=Corners,
        )
        self.assertIs(
            out,
            Corners.TopLeft,
        )

    def test_rejects_enum_member_from_wrong_enum(
        self,
    ):
        with self.assertRaises(ValueError):
            validate_enums.resolve_member(
                member=Sides.Left,
                valid_enums=Corners,
            )

    def test_accepts_name_case_insensitive(
        self,
    ):
        out = validate_enums.resolve_member(
            member="TopLeft",
            valid_enums=Corners,
        )
        self.assertIs(
            out,
            Corners.TopLeft,
        )
        out = validate_enums.resolve_member(
            member="topleft",
            valid_enums=Corners,
        )
        self.assertIs(
            out,
            Corners.TopLeft,
        )
        out = validate_enums.resolve_member(
            member=" TOPLEFT ",
            valid_enums=Corners,
        )
        self.assertIs(
            out,
            Corners.TopLeft,
        )

    def test_accepts_value_case_insensitive(
        self,
    ):
        out = validate_enums.resolve_member(
            member="upper left",
            valid_enums=Corners,
        )
        self.assertIs(
            out,
            Corners.TopLeft,
        )
        out = validate_enums.resolve_member(
            member=" UPPER LEFT ",
            valid_enums=Corners,
        )
        self.assertIs(
            out,
            Corners.TopLeft,
        )

    def test_with_multiple_valid_enums(
        self,
    ):
        out = validate_enums.resolve_member(
            member="Left",
            valid_enums=(Corners, Sides),
        )
        self.assertIs(
            out,
            Sides.Left,
        )
        out = validate_enums.resolve_member(
            member="TopRight",
            valid_enums=(Corners, Sides),
        )
        self.assertIs(
            out,
            Corners.TopRight,
        )

    def test_rejects_non_string_non_enum(
        self,
    ):
        with self.assertRaises(TypeError):
            validate_enums.resolve_member(
                member=123,  # pyright: ignore[reportArgumentType]
                valid_enums=Corners,
            )
        with self.assertRaises(TypeError):
            validate_enums.resolve_member(
                member=None,  # pyright: ignore[reportArgumentType]
                valid_enums=Corners,
            )

    def test_rejects_unknown_string(
        self,
    ):
        with self.assertRaises(ValueError):
            validate_enums.resolve_member(
                member="NotAThing",
                valid_enums=Corners,
            )

    def test_ambiguous_across_enums(
        self,
    ):

        class A(Enum):
            X = "shared"

        class B(Enum):
            X = "shared"

        with self.assertRaises(ValueError):
            validate_enums.resolve_member(
                member="shared",
                valid_enums=(A, B),
            )
        with self.assertRaises(ValueError):
            validate_enums.resolve_member(
                member="X",
                valid_enums=(A, B),
            )

    def test_rejects_a_name_that_is_also_the_value_of_another_member(
        self,
    ) -> None:

        class Swapped(Enum):
            A = "b"
            B = "a"

        with self.assertRaises(ValueError):
            validate_enums.resolve_member(
                member="b",
                valid_enums=Swapped,
            )


class TestEnsureValidMember(unittest.TestCase):

    def test_passes_and_fails(
        self,
    ):
        validate_enums.ensure_valid_member(
            member="TopLeft",
            valid_enums=Corners,
            param_name="loc",
        )
        with self.assertRaises(ValueError):
            validate_enums.ensure_valid_member(
                member="Nope",
                valid_enums=Corners,
                param_name="loc",
            )
        with self.assertRaises(TypeError):
            validate_enums.ensure_valid_member(
                member=123,  # pyright: ignore[reportArgumentType]
                valid_enums=Corners,
                param_name="loc",
            )


class TestEnsureMemberIn(unittest.TestCase):

    def test_accepts_member_and_string(
        self,
    ):
        valid = (Corners.TopLeft, Corners.TopRight)
        validate_enums.ensure_member_in(
            member=Corners.TopLeft,
            valid_members=valid,
            param_name="corner",
        )
        validate_enums.ensure_member_in(
            member="TopRight",
            valid_members=valid,
            param_name="corner",
        )

    def test_rejects_outside_subset(
        self,
    ):
        valid = (Corners.TopLeft, Corners.TopRight)
        with self.assertRaises(ValueError):
            validate_enums.ensure_member_in(
                member="BottomLeft",
                valid_members=valid,
                param_name="corner",
            )

    def test_rejects_invalid_valid_members_inputs(
        self,
    ):
        with self.assertRaises(ValueError):
            validate_enums.ensure_member_in(
                member="TopLeft",
                valid_members=(),
                param_name="corner",
            )
        with self.assertRaises(TypeError):
            validate_enums.ensure_member_in(
                member="TopLeft",
                valid_members=[Corners],  # pyright: ignore[reportArgumentType]
                param_name="corner",
            )
        with self.assertRaises(TypeError):
            validate_enums.ensure_member_in(
                member="TopLeft",
                valid_members=["TopLeft"],  # pyright: ignore[reportArgumentType]
                param_name="corner",
            )


class TestErrors(unittest.TestCase):

    def test_name_the_param_and_the_valid_members(
        self,
    ) -> None:
        with self.assertRaises(ValueError) as assert_context:
            validate_enums.ensure_valid_member(
                member="middle",
                valid_enums=Sides,
                param_name="side",
            )
        self.assertIn("`side`", str(assert_context.exception))
        self.assertIn("`left`, `right`", str(assert_context.exception))
        with self.assertRaises(ValueError) as assert_context:
            validate_enums.ensure_member_in(
                member="middle",
                valid_members=(Sides.Left, ),
                param_name="side",
            )
        self.assertIn("`side`", str(assert_context.exception))

    def test_name_members_whose_value_is_not_a_string(
        self,
    ) -> None:

        class NumPoints(Enum):
            Few = 10
            Many = 1000

        with self.assertRaisesRegex(ValueError, "`Few`, `Many`"):
            validate_enums.ensure_valid_member(
                member="some",
                valid_enums=NumPoints,
            )


##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
