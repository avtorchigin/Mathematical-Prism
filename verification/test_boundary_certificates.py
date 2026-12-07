"""Small diagnostic tests for the explicit trajectory verifier."""

import unittest
from verify_boundary_certificates import reject_duplicate_keys, verify


class CertificateTests(unittest.TestCase):
    def setUp(self):
        self.valid = {
            "prefix": 103, "suffix_bits": 0, "suffix": 0, "attractor": "A2",
            "trajectory": [103, 108, 54, 27, 31, 36, 18, 9, 11, 14, 7],
        }

    def test_valid(self):
        self.assertEqual(verify(self.valid)["steps"], 10)

    def test_invalid_step(self):
        self.valid["trajectory"][1] = 109
        with self.assertRaisesRegex(ValueError, "invalid transition"):
            verify(self.valid)

    def test_wrong_cycle(self):
        self.valid["attractor"] = "A1"
        with self.assertRaisesRegex(ValueError, "stated known cycle"):
            verify(self.valid)

    def test_incomplete_trajectory(self):
        self.valid["trajectory"] = [103]
        with self.assertRaisesRegex(ValueError, "stated known cycle"):
            verify(self.valid)

    def test_out_of_domain_and_interior(self):
        with self.assertRaisesRegex(ValueError, "outside"):
            verify({"prefix": 1, "suffix_bits": 0, "suffix": 1})
        with self.assertRaisesRegex(ValueError, "boundary"):
            verify({"prefix": 1, "suffix_bits": 5, "suffix": 2})

    def test_duplicate_keys(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            reject_duplicate_keys([("prefix", 1), ("prefix", 2)])


if __name__ == "__main__":
    unittest.main()
