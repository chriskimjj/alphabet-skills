"""Offline regression checks. Run: python3 -m unittest discover -s tests"""
import concurrent.futures
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
LETTERS = "enrdgl"


class InstallationTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        archive = self.root / "distribution.zip"
        subprocess.run([sys.executable, str(ROOT / "package.py"), str(archive)], check=True)
        with zipfile.ZipFile(archive) as z:
            self.members = z.namelist()
            z.extractall(self.root)
        self.src = self.root / "alphabet-skills"
        self.ws = self.root / "a project"
        self.ws.mkdir()

    def invoke(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(self.src / "install.py"), *map(str, args)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result

    def test_all_hosts_from_zip(self):
        for host, folder, rules in [
            ("claude", ".claude/skills", "CLAUDE.md"), ("codex", ".agents/skills", "AGENTS.md"),
            ("openclaw", "skills", "AGENTS.md"), ("aside", ".alphabet-skills", "AGENTS.md"),
            ("hermes", "profile/skills/alphabet", "HERMES.md"), ("custom", "library", "instructions.md"),
        ]:
            with self.subTest(host=host):
                opts = [host, "--workspace", self.ws]
                if host == "hermes":
                    opts += ["--profile-dir", self.ws / "profile"]
                if host == "custom":
                    opts += ["--skills-dir", self.ws / folder, "--rules-file", self.ws / rules]
                doc = self.ws / rules
                if not doc.exists():
                    doc.write_bytes(b"Keep my settings.\r\n")
                original = doc.read_bytes()
                self.invoke(*opts)
                self.assertIn(original, doc.read_bytes())
                self.assertEqual(doc.read_text().count(f"alphabet-skills:{host}:begin"), 1)
                self.invoke(*opts, "--check")
                self.assertIn("changed 0 files", self.invoke(*opts).stdout)
                for letter in LETTERS:
                    for f in (self.src / letter).rglob("*"):
                        if f.is_file():
                            self.assertEqual(f.read_bytes(), (self.ws / folder / letter / f.relative_to(self.src / letter)).read_bytes())
        portable = (self.src / "portable/SKILL.md").read_text()
        for letter in LETTERS:
            self.assertIn(letter + "/SKILL.md", portable)
        self.assertIn("Copyright (c) 2026 Matt Pocock", portable)
        self.assertTrue(all(n.startswith("alphabet-skills/") and "/." not in n for n in self.members))

    def test_collisions_updates_and_concurrent_install(self):
        opts = ["codex", "--workspace", self.ws]
        skills = self.ws / ".agents/skills"
        foreign = skills / "l/SKILL.md"
        foreign.parent.mkdir(parents=True)
        foreign.write_text("an unrelated L")
        self.invoke(*opts, ok=False)
        self.assertFalse((skills / "e").exists())
        self.assertEqual(foreign.read_text(), "an unrelated L")
        foreign.unlink()
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            list(pool.map(lambda _: self.invoke(*opts), range(2)))
        doc = self.ws / "AGENTS.md"
        self.assertEqual(doc.read_text().count("alphabet-skills:codex:begin"), 1)
        source = self.src / "r/SKILL.md"
        source.write_text(source.read_text() + "\nNew version.\n")
        self.invoke(*opts, "--check", ok=False)
        self.invoke(*opts)
        self.assertEqual((skills / "r/SKILL.md").read_bytes(), source.read_bytes())
        foreign.write_text("user modification")
        self.invoke(*opts, ok=False)
        self.assertEqual(foreign.read_text(), "user modification")
        receipt = json.loads((skills / ".alphabet-installed.json").read_text())
        self.assertIn("l/SKILL.md", receipt)

    def test_damaged_marker_stops_before_writes(self):
        doc = self.ws / "AGENTS.md"
        doc.write_text("keep\n<!-- alphabet-skills:codex:begin -->\n")
        self.invoke("codex", "--workspace", self.ws, ok=False)
        self.assertFalse((self.ws / ".agents/skills/e").exists())


if __name__ == "__main__":
    unittest.main()
