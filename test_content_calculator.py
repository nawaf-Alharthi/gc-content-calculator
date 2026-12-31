import unittest
from Content_Calculator import analyze_sequence


class DNAAnalyzerTests(unittest.TestCase):
    def test_counts(self):
        result = analyze_sequence("ATGCGC")
        self.assertEqual(result["length"], 6)
        self.assertEqual(result["counts"], {"A": 1, "T": 1, "G": 2, "C": 2})
        self.assertAlmostEqual(result["gc_content"], 66.6666666667)

    def test_whitespace(self):
        self.assertEqual(analyze_sequence(" at\ngc ")["gc_content"], 50.0)

    def test_gc_extremes(self):
        self.assertEqual(analyze_sequence("ATAT")["gc_content"], 0.0)
        self.assertEqual(analyze_sequence("GCGC")["gc_content"], 100.0)

    def test_invalid(self):
        for sequence in ("", "  ", "ATGN", "GC123"):
            with self.subTest(sequence=sequence):
                with self.assertRaises(ValueError):
                    analyze_sequence(sequence)


if __name__ == "__main__":
    unittest.main()
