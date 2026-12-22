import io
import json
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/spaced-review/scripts"))

import cards as c

TODAY = date(2026, 1, 1)
CARD = {"topic": "SQL", "front": "Why?", "back": "Because."}


class CardsTest(unittest.TestCase):
    def test_intervals_grow(self):
        deck = []
        card = c.add(deck, [CARD], TODAY)[0]
        day, seen = TODAY, []
        for _ in range(4):
            c.grade(deck, card["id"], "good", day)
            seen.append(card["interval"])
            day += timedelta(days=card["interval"])
        self.assertEqual(seen, [1, 2, 5, 12])

    def test_again_returns_today_and_counts_lapse(self):
        deck = []
        card = c.add(deck, [CARD], TODAY)[0]
        c.grade(deck, card["id"], "again", TODAY)
        self.assertEqual((card["due"], card["lapses"]), (TODAY.isoformat(), 1))

    def test_interval_is_capped(self):
        self.assertEqual(c.next_interval(300, "easy"), c.MAX_INTERVAL)

    def test_early_grade_is_refused(self):
        deck = []
        card = c.add(deck, [CARD], TODAY)[0]
        c.grade(deck, card["id"], "good", TODAY)
        with self.assertRaises(c.CardError):
            c.grade(deck, card["id"], "good", TODAY)

    def test_duplicates_are_skipped(self):
        deck = []
        c.add(deck, [CARD, CARD], TODAY)
        self.assertEqual(c.add(deck, [CARD], TODAY), [])
        self.assertEqual(len(deck), 1)

    def test_invalid_batch_adds_nothing(self):
        deck = []
        with self.assertRaises(c.CardError):
            c.add(deck, [CARD, {"topic": "x", "front": "y"}], TODAY)
        self.assertEqual(deck, [])

    def test_due_hides_answers_and_survives_reload(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "new" / "cards.json"
            stdin = io.StringIO(json.dumps([CARD]))
            c.run(c.parser().parse_args(["add"]), path, TODAY, stdin)
            listed = c.run(c.parser().parse_args(["due"]), path, TODAY, None)
            self.assertEqual(listed[0]["topic"], "sql")
            self.assertNotIn("back", listed[0])

    def test_corrupt_store_is_left_alone(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "cards.json"
            path.write_text("{broken")
            stdin = io.StringIO(json.dumps([CARD]))
            with self.assertRaises(c.CardError):
                c.run(c.parser().parse_args(["add"]), path, TODAY, stdin)
            self.assertEqual(path.read_text(), "{broken")


if __name__ == "__main__":
    unittest.main()
