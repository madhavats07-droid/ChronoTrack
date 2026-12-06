import unittest
from backend.task_manager import add_task
from backend.schedule_manager import add_schedule

class ValidationTests(unittest.TestCase):
    def test_empty_task_rejected(self):
        with self.assertRaises(ValueError):
            add_task("   ")
    def test_invalid_schedule_time_rejected(self):
        with self.assertRaises(ValueError):
            add_schedule("Study", "2026-12-06", "15:00", "14:00")
if __name__ == "__main__":
    unittest.main()
