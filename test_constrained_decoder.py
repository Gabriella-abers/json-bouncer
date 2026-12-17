import unittest

from constrained_decoder import (
    VALID_OUTPUTS,
    is_valid_prefix,
    is_complete
)


class TestConstrainedDecoder(unittest.TestCase):

    def test_all_valid_outputs_are_complete(self):
        for output in VALID_OUTPUTS:
            with self.subTest(output=output):
                self.assertTrue(is_complete(output))

    def test_all_valid_outputs_have_valid_prefixes(self):
        for output in VALID_OUTPUTS:
            for i in range(len(output) + 1):
                with self.subTest(prefix=output[:i]):
                    self.assertTrue(is_valid_prefix(output[:i]))

    def test_invalid_intent(self):
        self.assertFalse(
            is_valid_prefix('{"intent":"shopping"')
        )

    def test_invalid_priority(self):
        self.assertFalse(
            is_valid_prefix(
                '{"intent":"billing","priority":"urgent"'
            )
        )

    def test_invalid_contact(self):
        self.assertFalse(
            is_valid_prefix(
                '{"intent":"billing","priority":"high",'
                '"contact":"text"}'
            )
        )

    def test_wrong_field_order(self):
        self.assertFalse(
            is_valid_prefix(
                '{"priority":"high"'
            )
        )

    def test_extra_field(self):
        self.assertFalse(
            is_valid_prefix(
                '{"intent":"billing","priority":"high",'
                '"contact":"email","extra":"yes"}'
            )
        )

    def test_missing_closing_brace(self):
        self.assertTrue(
            is_valid_prefix(
                '{"intent":"billing","priority":"high",'
                '"contact":"email"'
            )
        )

    def test_empty_string_is_prefix(self):
        self.assertTrue(is_valid_prefix(""))

    def test_complete_record_is_not_incomplete(self):
        self.assertTrue(
            is_complete(
                '{"intent":"billing","priority":"high",'
                '"contact":"email"}'
            )
        )


if __name__ == "__main__":
    unittest.main()
