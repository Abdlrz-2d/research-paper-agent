import unittest
import app as a


class Tests(unittest.TestCase):
    def test_budget(self):
        trace, hits = a.research("a b c d", lambda q: [])
        self.assertEqual((len(trace), hits), (3, []))

    def test_deduplication(self):
        row = dict(id="a", title="learning", summary="methods")
        self.assertEqual(a.research("learning methods", lambda q:[row,row])[1], [row])

    def test_atom(self):
        import io
        from unittest.mock import patch
        response = b'<feed xmlns="urn:test"><entry><title>A</title><id>1</id></entry></feed>'
        with patch("app.urlopen", return_value=io.BytesIO(response)):
            self.assertEqual(a.arxiv(["forecast"])[0]["title"], "A")
