import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import youtube_summarizer as m
class T(unittest.TestCase):
    def test_chapters(self):
        rows = m.chapters(["[0] Chapter: Intro", "[5] Hello there", "[9] Chapter: Demo"])
        self.assertEqual(rows[0]["title"], "Intro")
        self.assertEqual(rows[1]["start"], 9)
    def test_bad_line(self):
        with self.assertRaises(ValueError):
            m.chapters(["hello"])
    def test_no_chapter(self):
        with self.assertRaises(ValueError):
            m.chapters(["[0] just talking"])
