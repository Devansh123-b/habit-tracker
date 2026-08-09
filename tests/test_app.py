import unittest

from app import get_habit_summary
from habit_tracker import Habit


class AppFrontendTests(unittest.TestCase):
    def test_habit_summary_formatting(self) -> None:
        habit = Habit(name="Read 20 minutes", times_done=3)
        self.assertEqual(get_habit_summary(habit), "Read 20 minutes — done 3 times")


if __name__ == "__main__":
    unittest.main()
