import importlib.util
import unittest
from pathlib import Path


SPEC = importlib.util.spec_from_file_location(
    "check_plugin_check",
    Path(__file__).resolve().parents[1] / "scripts" / "check_plugin_check.py",
)
plugin_check = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(plugin_check)


class PluginCheckTests(unittest.TestCase):
    def test_clean_and_warning_only_results_pass(self):
        plugin_check.check("Success: Checks complete. No errors found.\n")
        plugin_check.check('[{"type":"WARNING","message":"Review this."}]')

    def test_errors_fail(self):
        with self.assertRaisesRegex(ValueError, "reported errors"):
            plugin_check.check('[{"type":"WARNING"},{"type":"ERROR"}]')

    def test_unknown_or_malformed_results_fail(self):
        for output in ("", "[]", "not json", "{}", '[{}]', '[{"type":"OTHER"}]'):
            with self.subTest(output=output), self.assertRaises(ValueError):
                plugin_check.check(output)
