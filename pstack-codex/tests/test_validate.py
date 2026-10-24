import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("adapter_validate", ROOT / "scripts/validate.py")
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class PackageValidation(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "adapter"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__"))

    def test_current_package(self):
        self.assertEqual(validator.validate(self.root), [])

    def test_source_tampering(self):
        path = self.root / "upstream/pstack/LICENSE.txt"
        path.write_text(path.read_text().replace("Lauren Tan", "Someone Else"))
        errors = validator.validate(self.root)
        self.assertTrue(any("Git blob mismatch" in e for e in errors))
        self.assertTrue(any("root license differs" in e for e in errors))

    def test_missing_metadata(self):
        path = self.root / ".agents/skills/pstack-plan/SKILL.md"
        path.write_text("# Plan\n")
        self.assertTrue(any("missing frontmatter" in e for e in validator.validate(self.root)))

    def test_broken_reference(self):
        path = self.root / "README.md"
        path.write_text(path.read_text() + "\n[missing](docs/absent.md)\n")
        self.assertTrue(any("broken local link" in e for e in validator.validate(self.root)))

    def test_reference_escape(self):
        path = self.root / "README.md"
        path.write_text(path.read_text() + "\n[escape](../private.txt)\n")
        self.assertTrue(any("escaping local link" in e for e in validator.validate(self.root)))

    def test_snapshot_path_escape(self):
        path = self.root / "upstream-lock.json"
        lock = json.loads(path.read_text())
        lock["files"][0]["snapshot_path"] = "../private.txt"
        path.write_text(json.dumps(lock))
        self.assertTrue(any("path escapes package" in e for e in validator.validate(self.root)))

    def test_executable_upstream(self):
        path = self.root / "upstream/pstack/plugin.json.txt"
        path.chmod(0o755)
        self.assertTrue(any("active/executable" in e for e in validator.validate(self.root)))

    def test_active_integration(self):
        (self.root / "mcp.json").write_text("{}")
        self.assertTrue(any("active integration" in e for e in validator.validate(self.root)))


if __name__ == "__main__":
    unittest.main()
