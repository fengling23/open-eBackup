import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils import check_path_validity


class CheckPathValidityTest(unittest.TestCase):
    def test_valid_paths(self):
        for path in ("/", "/etc/passwd", "/a", "/a-b_c/D9", "/" + "a" * 256):
            self.assertTrue(check_path_validity(path), path)

    def test_traversal_and_injection_rejected(self):
        # Regression: re.match let the bare "/" alternative match any
        # absolute prefix, so all of these used to return True.
        for path in (
            "/../../etc/shadow",
            "/a/../b",
            "/a/./b",
            "/tmp/x;id",
            "/tmp/$(id)",
            "/tmp/x|id",
            "/tmp/x`id`",
            "/a/b c",
            "/a//b",
            "/a/b\nid",
            "/tmp/a\\b",
        ):
            self.assertFalse(check_path_validity(path), path)

    def test_other_invalid(self):
        for path in ("", "relative/path", "./a", "/-a", "/_a", "/" + "a" * 257,
                     "/a/", None, 123, b"/etc/passwd"):
            self.assertFalse(check_path_validity(path), repr(path))


if __name__ == "__main__":
    unittest.main()
