from __future__ import annotations


import importlib.util


import json


import tempfile


import unittest


from pathlib import Path


from xml.etree import ElementTree as ET


from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


installer = load("installer", "tools/install_skills.py")


class InstallationTests(unittest.TestCase):
    def test_skip_replace_backup_and_dry_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source" / "sample-skill"
            source.mkdir(parents=True)
            (source / "SKILL.md").write_text("original", encoding="utf-8")
            dest = root / "dest"
            self.assertEqual(installer.install(source, dest, dry_run=True)["action"], "would-install")
            self.assertFalse(dest.exists())
            installer.install(source, dest)
            (source / "SKILL.md").write_text("updated", encoding="utf-8")
            self.assertEqual(installer.install(source, dest)["action"], "skipped-existing")
            result = installer.install(source, dest, replace=True)
            self.assertEqual((Path(result["backup"]) / "SKILL.md").read_text(), "original")
            self.assertEqual((dest / source.name / "SKILL.md").read_text(), "updated")

    def test_overlap_rejected(self):
        source = ROOT / "skills/grant-proposal-workflow"
        with self.assertRaisesRegex(ValueError, "overlap"):
            installer.install(source, source)


if __name__ == "__main__":
    unittest.main()
