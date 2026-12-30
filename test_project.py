import unittest

from metrics import compare_run, evaluate_query


class MetricsTests(unittest.TestCase):
    def test_rank_two_hit_and_cutoff(self):
        measured = evaluate_query(["noise", "hit"], {"hit": 2, "miss": 1}, 3)
        self.assertAlmostEqual(measured["precision"], 1 / 3)
        self.assertAlmostEqual(measured["recall"], 1 / 2)
        self.assertAlmostEqual(measured["f1"], 0.4)
        self.assertEqual(measured["rr"], 0.5)
        self.assertEqual(measured["ap"], 0.25)
        self.assertLess(measured["ndcg"], 1)

    def test_missing_run_is_zero(self):
        result = compare_run({"a": ["x"]}, {"a": {"x": 1}, "b": {"y": 1}}, 1)
        self.assertEqual(result["macro"]["ndcg"], 0.5)

    def test_duplicate_documents_fail(self):
        with self.assertRaises(ValueError):
            evaluate_query(["hit", "hit"], {"hit": 1}, 2)
