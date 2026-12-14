"""Config writes must never truncate a working configuration."""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

script = Path(__file__).resolve().parents[1] / "scripts" / "agent_memory.py"
spec = importlib.util.spec_from_file_location("agent_memory", script)
memory = importlib.util.module_from_spec(spec)
spec.loader.exec_module(memory)


class SaveConfigTests(unittest.TestCase):
    def test_save_preserves_symlink_and_permissions(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "config"
            target.write_text("{}")
            target.chmod(0o600)
            link = target.with_name("profile")
            link.symlink_to(target)
            memory.save_config({"key": "值"}, link)
            self.assertTrue(link.is_symlink())
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")), {"key": "值"})
            self.assertEqual(target.stat().st_mode & 0o777, 0o600)

    def test_failed_replacement_preserves_previous_config(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "config"
            target.write_text("{}")
            with patch.object(memory, "RUNTIME_CONFIG", target), patch.object(
                memory.os, "replace", side_effect=OSError("disk full")
            ):
                with self.assertRaisesRegex(SystemExit, "Cannot save"):
                    memory.save_runtime_config({"new": True})
            self.assertEqual(target.read_text(), "{}")
            self.assertEqual(list(target.parent.iterdir()), [target])
