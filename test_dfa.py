import unittest
from dfa import (
    ACCEPTING, ALPHABET, Q0, Q1, Q2, Q3, QDEAD, STATES,
    TRANSITIONS, is_valid, run_dfa
)

class TestJsonBouncer(unittest.TestCase):
    def test_accept_booking_normal_email(self):
        self.assertTrue(is_valid("I_B P_N C_E"))

    def test_accept_support_high_phone(self):
        self.assertTrue(is_valid("I_S P_H C_P"))

    def test_accept_booking_high_phone(self):
        self.assertTrue(is_valid(["I_B", "P_H", "C_P"]))

    def test_accept_support_normal_email(self):
        self.assertTrue(is_valid("I_S P_N C_E"))

    def test_reject_wrong_order(self):
        self.assertFalse(is_valid("P_N I_B C_E"))

    def test_reject_missing_contact(self):
        self.assertFalse(is_valid("I_B P_N"))

    def test_reject_missing_priority(self):
        self.assertFalse(is_valid("I_B C_E"))

    def test_reject_extra_contact(self):
        self.assertFalse(is_valid("I_B P_N C_E C_P"))

    def test_reject_repeated_intent(self):
        self.assertFalse(is_valid("I_B I_S P_N C_E"))

    def test_reject_repeated_priority(self):
        self.assertFalse(is_valid("I_B P_N P_H C_E"))

    def test_reject_unknown_symbol(self):
        self.assertFalse(is_valid("I_B P_N JSON"))

    def test_reject_empty_input(self):
        self.assertFalse(is_valid(""))

    def test_reject_priority_only(self):
        self.assertFalse(is_valid("P_H"))

    def test_valid_input_finishes_in_accepting_state(self):
        self.assertEqual(run_dfa("I_S P_H C_P"), (True, Q3))

    def test_invalid_input_finishes_in_trap_state(self):
        self.assertEqual(run_dfa("P_N I_B C_E"), (False, QDEAD))

    def test_trap_state_loops_for_every_symbol(self):
        for symbol in ALPHABET:
            self.assertEqual(TRANSITIONS[(QDEAD, symbol)], QDEAD)

    def test_transition_function_is_total(self):
        self.assertEqual(len(TRANSITIONS), len(STATES) * len(ALPHABET))

    def test_only_q3_is_accepting(self):
        self.assertEqual(ACCEPTING, {Q3})

    def test_reject_symbol_after_complete_record(self):
        self.assertFalse(is_valid("I_B P_N C_E I_S"))

    def test_accept_with_extra_whitespace(self):
        self.assertTrue(is_valid("  I_B   P_N  C_E  "))

if __name__ == "__main__":
    unittest.main()
