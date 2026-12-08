# This file is a part of the open-eBackup project.
# This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
"""Regression tests for Anonymity masking (both shipped copies).

Run with: python3 -m pytest test_anonymity.py  (or unittest)
No third-party deps required: pydantic/logger imports are stubbed.
"""
import importlib.util
import logging
import pathlib
import sys
import types
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[4]


def _load(name, path):
    pydantic = types.ModuleType("pydantic")

    class BaseModel:
        def dict(self):
            return {}

    pydantic.BaseModel = BaseModel
    sys.modules.setdefault("pydantic", pydantic)
    for mod in ("public_cbb", "public_cbb.log", "public_cbb.log.logger",
                "server", "server.common", "server.common.logger",
                "server.common.logger.logger"):
        sys.modules.setdefault(mod, types.ModuleType(mod))
    sys.modules["public_cbb.log.logger"].get_logger = (
        lambda: logging.getLogger("test"))
    sys.modules["server.common.logger.logger"].logger = logging.getLogger("test")
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


MODULES = [
    _load("anonymity_public", ROOT / "cbb_python/public_cbb/security"
          "/anonym_utils/anonymity.py"),
    _load("anonymity_dp", ROOT / "infrastructure/script/dp_deploy"
          "/server/common/anonymity.py"),
]


class TestAnonymity(unittest.TestCase):
    def check(self, fn):
        for module in MODULES:
            with self.subTest(module=module.__name__):
                fn(module.Anonymity)

    def test_sha512_and_verifycode_spellings_masked(self):
        def fn(a):
            out = a.process({"sha512_hash": "x", "verifycode": "y",
                             "name": "ok"})
            self.assertEqual(out, {"name": "ok"})
        self.check(fn)

    def test_legacy_misspellings_still_masked(self):
        def fn(a):
            self.assertEqual(a.process({"sha521": "x", "verfiycode": "y"}), {})
        self.check(fn)

    def test_bytes_payload_masked_and_type_preserved(self):
        def fn(a):
            out = a.process(b"password=hunter2")
            self.assertIsInstance(out, bytes)
            self.assertNotIn(b"hunter2", out)
            self.assertEqual(a.process(b"hello"), b"hello")
        self.check(fn)

    def test_non_string_key_does_not_abort_masking(self):
        def fn(a):
            out = a.process({123: "x", "password": "hunter2", None: "y"})
            self.assertEqual(out, {123: "x", None: "y"})
        self.check(fn)

    def test_nested_and_json_string(self):
        def fn(a):
            self.assertEqual(a.process({"a": [{"token": "t", "v": 1}]}),
                             {"a": [{"v": 1}]})
            self.assertNotIn("hunter2",
                             a.process('{"password": "hunter2", "v": 1}'))
        self.check(fn)

    def test_source_data_not_mutated_by_default(self):
        def fn(a):
            src = {"password": "hunter2", "v": 1}
            a.process(src)
            self.assertEqual(src, {"password": "hunter2", "v": 1})
        self.check(fn)

    def test_custom_word_with_regex_metachars(self):
        def fn(a):
            out = a.process_ext({"a.b": "x", "axb": "y"}, False, ["%a.b%"])
            self.assertEqual(out, {"axb": "y"})
        self.check(fn)

    def test_failure_is_fail_closed(self):
        def fn(a):
            class Boom:
                def __deepcopy__(self, memo):
                    raise RuntimeError("boom")
            self.assertEqual(a.process(Boom()), "******")
        self.check(fn)

    def test_exact_word_keys(self):
        def fn(a):
            self.assertEqual(a.process({"sk": "x", "skill": "y"}),
                             {"skill": "y"})
        self.check(fn)


if __name__ == "__main__":
    unittest.main()
