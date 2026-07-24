from __future__ import annotations

import unittest

from utils.helpers import recommend_difficulty, summarize_attempts


class HelperTests(unittest.TestCase):
    def test_recommend_difficulty_moves_up_and_down_based_on_accuracy(self) -> None:
        self.assertEqual(recommend_difficulty(accuracy=85, attempts=4, current_difficulty="Medium"), "Hard")
        self.assertEqual(recommend_difficulty(accuracy=40, attempts=4, current_difficulty="Medium"), "Easy")
        self.assertEqual(recommend_difficulty(accuracy=70, attempts=4, current_difficulty="Medium"), "Medium")

    def test_summarize_attempts_builds_topic_accuracy(self) -> None:
        attempts = [
            {"topic": "Probability", "difficulty": "Medium", "is_correct": True, "time_taken_seconds": 40},
            {"topic": "Probability", "difficulty": "Medium", "is_correct": False, "time_taken_seconds": 60},
            {"topic": "Averages", "difficulty": "Easy", "is_correct": True, "time_taken_seconds": 30},
        ]
        summary = summarize_attempts(attempts)

        self.assertEqual(summary["attempts"], 3)
        self.assertEqual(summary["correct"], 2)
        self.assertAlmostEqual(summary["accuracy"], 66.67, places=2)
        self.assertEqual(summary["topic_rows"][0]["topic"], "Averages")


if __name__ == "__main__":
    unittest.main()
