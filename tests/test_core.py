import unittest
from career_core import Vacancy, canonical_url, deduplicate, evaluate

class CoreTests(unittest.TestCase):
    def test_tracking(self):
        self.assertEqual(canonical_url('https://EXAMPLE.org/jobs?id=42&utm_source=x#top'), 'https://example.org/jobs?id=42')
    def test_dedup(self):
        a = Vacancy('Lead', 'Example', 'https://example.org/jobs?id=42')
        b = Vacancy('Lead', 'Example', a.url + '&utm_campaign=demo')
        c = Vacancy('Lead', 'Example', 'https://example.org/jobs?id=43')
        self.assertEqual(deduplicate([a,b,c]), [a,c])
    def test_score(self):
        v = Vacancy('Growth Lead', 'Example', 'https://example.org/1', description='Partnerships')
        self.assertEqual(evaluate(v, ['growth', 'partnerships', 'finance'])['score'], 66.67)
        self.assertEqual(evaluate(v, ['growth'], [' EXAMPLE '])['eligible'], False)
    def test_invalid_url(self):
        with self.assertRaises(ValueError): canonical_url('file:///etc/passwd')
        with self.assertRaises(ValueError): canonical_url('https://user:pass@example.org')
    def test_empty_keywords(self):
        v = Vacancy('Lead','Example','https://example.org/1')
        self.assertEqual(evaluate(v, [])['score'], 0.0)

if __name__ == '__main__': unittest.main()
