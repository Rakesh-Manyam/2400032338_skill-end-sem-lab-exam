import unittest
from src.features.event_calendar import EventCalendar

class TestEventCalendar(unittest.TestCase):

    def setUp(self):
        self.calendar = EventCalendar()

    def test_add_event(self):
        self.calendar.add_event("Meeting", "2023-10-01", "10:00 AM")
        self.assertIn("Meeting", self.calendar.events)

    def test_remove_event(self):
        self.calendar.add_event("Meeting", "2023-10-01", "10:00 AM")
        self.calendar.remove_event("Meeting")
        self.assertNotIn("Meeting", self.calendar.events)

    def test_get_events(self):
        self.calendar.add_event("Meeting", "2023-10-01", "10:00 AM")
        events = self.calendar.get_events()
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]['title'], "Meeting")

if __name__ == '__main__':
    unittest.main()