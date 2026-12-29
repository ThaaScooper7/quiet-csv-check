import io
import unittest
from contextlib import redirect_stderr, redirect_stdout

from csvcheck import check


class CheckTests(unittest.TestCase):
    def run_check(self, text, delimiter=","):
        output = io.StringIO()
        with redirect_stdout(output), redirect_stderr(output):
            status = check(io.StringIO(text, newline=""), delimiter)
        return status, output.getvalue()

    def test_multiline_and_quoted_delimiter(self):
        self.assertEqual(self.run_check('a,b\r\n"1,2","3\n4"\r\n')[0], 0)

    def test_duplicate_and_blank(self):
        status, message = self.run_check("Key, key ,  \n1,2,3")
        self.assertEqual(status, 1)
        self.assertIn("Issues: 2", message)

    def test_width_without_values(self):
        status, message = self.run_check("a;b\nprivate\n1;2;3\n", ";")
        self.assertEqual(status, 1)
        self.assertIn("Issues: 2", message)
        self.assertNotIn("private", message)

    def test_missing_header(self):
        self.assertEqual(self.run_check("")[0], 1)

    def test_unclosed_quote(self):
        self.assertEqual(self.run_check('a,b\n1,"2')[0], 1)

    def test_diagnostic_limit(self):
        status, message = self.run_check("a,b\n" + "1\n" * 25)
        self.assertEqual(status, 1)
        self.assertEqual(message.count("Data row"), 10)
        self.assertIn("Issues: 25", message)
