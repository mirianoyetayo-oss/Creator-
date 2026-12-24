"""Small checks that the planner does what it should.

Run them:  python -m unittest
"""

import unittest
from datetime import date

from planner import find_unplanned, make_schedule, next_monday


def idea(channel, video_type, title):
    return {"channel": channel, "type": video_type, "title": title}


class PlannerTests(unittest.TestCase):

    def test_next_monday_from_a_thursday(self):
        self.assertEqual(next_monday(date(2026, 12, 24)), date(2026, 12, 28))

    def test_next_monday_on_a_monday_is_the_same_day(self):
        self.assertEqual(next_monday(date(2026, 12, 28)), date(2026, 12, 28))

    def test_long_videos_go_on_tuesday_and_friday_then_next_week(self):
        ideas = [idea("Coin Chapters", "long", t) for t in ["A", "B", "C"]]
        schedule = make_schedule(ideas, date(2027, 1, 4))
        dates = [d for d, _ in schedule]
        self.assertEqual(dates, [date(2027, 1, 5), date(2027, 1, 8), date(2027, 1, 12)])

    def test_ideas_keep_their_order(self):
        ideas = [idea("History's Bad Day", "long", t) for t in ["First", "Second"]]
        schedule = make_schedule(ideas, date(2027, 1, 4))
        self.assertEqual([i["title"] for _, i in schedule], ["First", "Second"])

    def test_unknown_channel_is_reported(self):
        ideas = [idea("Some Other Channel", "long", "X"), idea("Coin Chapters", "short", "Y")]
        self.assertEqual([i["title"] for i in find_unplanned(ideas)], ["X"])


if __name__ == "__main__":
    unittest.main()
