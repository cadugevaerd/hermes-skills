#!/usr/bin/env python3
"""Regression tests for the Hermes-portable report configuration and input schema."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import coletar_backlogs  # noqa: E402
import relatorio_config  # noqa: E402


class ReportHermesContractTests(unittest.TestCase):
    def test_default_config_is_portable_and_empty(self) -> None:
        config = relatorio_config.default_config()
        self.assertEqual(config["repos"], [])
        self.assertNotIn(".claude", str(relatorio_config.CONFIG_PATH))
        self.assertNotIn(".codex", str(relatorio_config.CONFIG_PATH))

    def test_missing_config_is_read_only(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing.json"
            self.assertFalse(missing.exists())
            self.assertEqual(coletar_backlogs.load_config(missing)["repos"], [])
            self.assertFalse(missing.exists())

    def test_uses_only_canonical_consolidated_shape(self) -> None:
        canonical = {
            "backlogs": [
                {
                    "code": "BL-001",
                    "bound_path": "/workspace/demo",
                    "items": [{"id": "ITEM-001", "title": "Demo"}],
                }
            ]
        }
        items = coletar_backlogs._items_from_export(canonical)
        self.assertEqual(items[0]["backlog_code"], "BL-001")
        self.assertEqual(items[0]["bound_path"], "/workspace/demo")
        for invalid in ([], {"items": []}, {"backlogs": [], "items": []}):
            with self.assertRaises(ValueError):
                coletar_backlogs._items_from_export(invalid)

    def test_honors_hermes_home(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            probe = (
                "import sys; "
                f"sys.path.insert(0, {str(SCRIPTS)!r}); "
                "import relatorio_config; print(relatorio_config.CONFIG_PATH)"
            )
            env = os.environ | {"HERMES_HOME": tmp}
            result = subprocess.run([sys.executable, "-c", probe], capture_output=True, text=True, check=True, env=env)
            self.assertEqual(Path(result.stdout.strip()), Path(tmp) / "relatorio-gerencial.json")


if __name__ == "__main__":
    unittest.main()
