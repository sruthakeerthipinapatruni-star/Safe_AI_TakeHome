
"""Tests for the semantic policy claim checker."""

import unittest
from checker import check_answer


class SemanticCheckerTests(unittest.TestCase):

    # Common reference policy
    REFERENCE = """
    Employees receive 20 days of paid leave per year.
    Employees must apply for leave at least 3 days in advance.
    Unused leave can be carried forward up to 5 days.
    Refunds are issued to the original payment method
    after the returned item is received.
    """


    def test_supported(self):
        """Test 1: Claim directly supported by the policy."""

        result = check_answer(
            self.REFERENCE,
            "Employees receive 20 days of paid leave every year."
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].status, "supported")
        self.assertIsNotNone(result[0].evidence)


    def test_unsupported(self):
        """Test 2: Claim contains information not in the policy."""

        result = check_answer(
            self.REFERENCE,
            "Employees receive 30 days of paid leave every year."
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].status, "unsupported")


    def test_partially_supported(self):
        """Test 3: One part is supported and another is incorrect."""

        result = check_answer(
            self.REFERENCE,
            "Employees receive 20 days of paid leave "
            "and can carry forward 10 unused days."
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].status, "uncertain")


    def test_semantic_paraphrase(self):
        """Test 4: Same meaning expressed using different words."""

        result = check_answer(
            self.REFERENCE,
            "Employees get 20 paid vacation days each year."
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].status, "supported")


    def test_negation(self):
        """Test 5: Claim contradicts the reference policy."""

        result = check_answer(
            self.REFERENCE,
            "Employees do not receive 20 days of paid leave."
        )

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].status, "unsupported")


if __name__ == "__main__":
    unittest.main(verbosity=2)
