# This file is a part of the open-eBackup project.
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
import importlib.util
import sys
import types
import unittest
from pathlib import Path


def load_decorator():
    for name in [
        "public_cbb", "public_cbb.log", "public_cbb.log.logger",
        "public_cbb.security", "public_cbb.security.anonym_utils",
        "public_cbb.security.anonym_utils.anonymity",
    ]:
        sys.modules.setdefault(name, types.ModuleType(name))
    sys.modules["public_cbb.log.logger"].get_logger = (
        lambda: types.SimpleNamespace(warn=lambda *a: None))
    sys.modules["public_cbb.security.anonym_utils.anonymity"].Anonymity = (
        types.SimpleNamespace(process=lambda s: s))
    path = (Path(__file__).resolve().parents[1]
            / "public_cbb" / "utils" / "decorator.py")
    spec = importlib.util.spec_from_file_location("decorator_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class RetryDecoratorTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.retry = staticmethod(load_decorator().retry)

    def test_tries_is_total_attempts(self):
        calls = []

        @self.retry(ValueError, tries=3, delay=0)
        def fail():
            calls.append(1)
            raise ValueError("boom")

        with self.assertRaises(ValueError):
            fail()
        self.assertEqual(len(calls), 3)

    def test_success_after_retries(self):
        calls = []

        @self.retry(ValueError, tries=3, delay=0)
        def flaky():
            calls.append(1)
            if len(calls) < 3:
                raise ValueError("boom")
            return "ok"

        self.assertEqual(flaky(), "ok")
        self.assertEqual(len(calls), 3)

    def test_non_matching_exception_not_retried(self):
        calls = []

        @self.retry(ValueError, tries=3, delay=0)
        def fail():
            calls.append(1)
            raise KeyError("boom")

        with self.assertRaises(KeyError):
            fail()
        self.assertEqual(len(calls), 1)

    def test_invalid_tries_rejected_without_calling(self):
        calls = []

        @self.retry(ValueError, tries=0, delay=0)
        def never():
            calls.append(1)

        with self.assertRaises(ValueError):
            never()
        self.assertEqual(calls, [])


if __name__ == "__main__":
    unittest.main()
