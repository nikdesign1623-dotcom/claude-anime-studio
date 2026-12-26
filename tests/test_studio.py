import json
import tempfile
import unittest
from pathlib import Path
from scripts.studio import init, validate, ROOT

class StudioTests(unittest.TestCase):
    def test_validate(self):
        self.assertEqual(validate(), 0)

    def test_init(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "project"
            init(p)
            self.assertEqual(json.loads((p / "manifest.json").read_text())["schema_version"], 1)
            with self.assertRaises(FileExistsError):
                init(p)

    def test_private_path(self):
        with self.assertRaises(ValueError):
            init(ROOT / "private-test")
