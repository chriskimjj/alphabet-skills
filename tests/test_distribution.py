"""Check the public docs and all three release formats without network access."""
import io
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import urlsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]


def build(folder, destination):
    return subprocess.run(
        [sys.executable, str(folder / "package.py"), str(destination)],
        capture_output=True, text=True,
    )


class DistributionTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.archive = self.base / "release.zip"
        result = build(ROOT, self.archive)
        self.assertEqual(0, result.returncode, result.stderr)
        with zipfile.ZipFile(self.archive) as package:
            self.assertIsNone(package.testzip())
            self.assertEqual(len(package.namelist()), len(set(package.namelist())))
            package.extractall(self.base)
        self.src = self.base / "alphabet-skills"

    def test_all_formats_have_the_same_commands(self):
        portable = (self.src / "portable/SKILL.md").read_bytes()
        self.assertTrue(portable.startswith(b"---\nname: alphabet\n"))
        self.assertTrue((self.src / "Alphabet-Skills-Chat.txt").read_bytes().endswith(portable))
        with zipfile.ZipFile(io.BytesIO((self.src / "Alphabet-Skill-Upload.zip").read_bytes())) as upload:
            self.assertEqual(upload.namelist(), ["alphabet/SKILL.md"])
            self.assertEqual(upload.read("alphabet/SKILL.md"), portable)
        text = portable.decode("utf-8")
        for key in "rendgl":
            self.assertEqual(text.count("## Bundled file — " + key + "/SKILL.md"), 1)
        for alias in "ㄱㄷㅜㅇㅎㅣ":
            self.assertIn(alias, text)
        self.assertNotIn("](references/", text)
        self.assertIn("](./src/ordering/GLOSSARY.md)", text)
        for link in re.findall(r"\(bundled file (g/references/[^)]+)\)", text):
            self.assertIn("## Bundled file — " + link, text)
        self.assertIn("Copyright (c) 2026 Matt Pocock", text)
        self.assertIn("Copyright (c) 2026 Chris A. Kim", text)

    def test_offline_rebuild_ignores_unlisted_files(self):
        (self.src / ".env").write_bytes(b"local only")
        (self.src / "r/notes.txt").write_bytes(b"local only")
        (self.src / "docs/assets/test.webp").write_bytes(b"local only")
        second = self.base / "rebuilt.zip"
        result = build(self.src, second)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertEqual(self.archive.read_bytes(), second.read_bytes())

    def test_linked_source_is_not_published(self):
        source = self.src / "n/SKILL.md"
        local = self.base / "local.md"
        source.rename(local)
        try:
            source.symlink_to(local)
        except (OSError, NotImplementedError):
            self.skipTest("symlink support unavailable")
        rejected = self.base / "rejected.zip"
        self.assertNotEqual(0, build(self.src, rejected).returncode)
        self.assertFalse(rejected.exists())

    def test_local_guide_links_work_in_zip(self):
        for name in ("README", "INSTALL", "CHAT"):
            for suffix in (".md", ".ko.md"):
                guide = self.src / (name + suffix)
                text = guide.read_text(encoding="utf-8")
                for link in re.findall(r'(?:\]\(|href=")([^\s")]+)', text):
                    url = urlsplit(link)
                    if not url.scheme and url.path:
                        self.assertTrue((self.src / url.path).is_file(), (guide, link))

    def test_demo_languages_and_key_destinations_match(self):
        for language, path, name in (("en", "index.html", "README.md"),
                                     ("ko", "ko/index.html", "README.ko.md")):
            html = (ROOT / "docs" / path).read_text(encoding="utf-8")
            readme = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn('<html lang="' + language + '">', html)
            self.assertEqual(re.findall(r'data-key="(\w)"', html), list("rendgl"))
            ids = re.findall(r'\bid="([^"]+)"', html)
            self.assertEqual(len(ids), len(set(ids)))
            for target in re.findall(r'(?:data-copy|aria-controls|aria-labelledby)="([^"]+)"', html):
                self.assertIn(target, ids)
            for key in "rendgl":
                self.assertIn("?key=" + key, readme)
                self.assertIn("sample-" + key, ids)
                self.assertTrue((ROOT / "docs/assets" / ("key-" + key + ".webp")).is_file())


if __name__ == "__main__":
    unittest.main()
