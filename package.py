"""Build a self-contained ZIP from the distribution allowlist (no git or network)."""
import argparse
import io
import os
from pathlib import Path
import re
import sys
import tempfile
import zipfile

sys.dont_write_bytecode = True
from install import LETTERS, RESOURCES, SOURCE

FILES = (
    "README.md", "README.ko.md", "CHAT.md", "CHAT.ko.md", "INSTALL.md", "INSTALL.ko.md",
    "docs/assets/cover.webp", "docs/assets/cover-ko.webp", "docs/assets/geist-LICENSE.txt",
    "AGENTS.md", "CLAUDE.md", "ROUTING.md", "install.py", "package.py",
)


def package_files():
    paths = list(FILES)
    for letter in LETTERS:
        paths.extend(letter + "/" + f for f in ("SKILL.md",) + RESOURCES.get(letter, ()))
    files = {}
    for name in paths:
        path = SOURCE / name
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"Expected a regular distribution file: {name}")
        files[name] = path.read_bytes()
    return files


def portable(files):
    intro = """---
name: alphabet
description: Use for standalone e, eee, n, d or g, a request ending in a separate r, d or g, or an L review suffix with a target score. Includes uppercase and Korean keyboard aliases ㄷ, ㄷㄷㄷ, ㅜ, ㄱ, ㅇ, ㅎ and ㅣ.
---

# Alphabet Skills

Use the routing table to select one section below. Treat explicit selection of this pack as loading its menu, not as an instruction to run all six. If no command was given, show one short example per letter. This file contains all six instructions, G references and their license notices. Read the matching bundled sections directly within this file. In this edition the bundled section replaces any external SKILL.md or reference lookup. In a chat without project files, N uses the visible conversation, D can draft a tree and documents, and G can record decisions in chat. L needs a real clock and genuine independent reviewers. State missing capabilities before acting.

"""
    sections = [intro, files["ROUTING.md"].decode()]
    for name, data in files.items():
        if name.split("/")[0] not in LETTERS or name.endswith(".yaml"):
            continue
        body = data.decode()
        if body.startswith("---\n"):
            body = body.split("\n---\n", 1)[1]
        # A standalone upload has no sibling files. Point G at its embedded sections.
        if name.startswith("g/"):
            body = re.sub(r"\[([^\]]+)\]\((?:references/|\./)([^/)]+)\)",
                          lambda m: f"{m[1]} (bundled file g/references/{m[2]})"
                          if "g/references/" + m[2] in files else m[0], body)
        sections.append("\n## Bundled file — " + name + "\n\n" + body)
    return "\n".join(sections).encode()


def write_zip(stream, files):
    with zipfile.ZipFile(stream, "w") as archive:
        for name, data in files.items():
            entry = zipfile.ZipInfo(name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="destination ZIP")
    args = parser.parse_args()
    files = package_files()
    skill = portable(files)
    files["portable/SKILL.md"] = skill
    files["Alphabet-Skills-Chat.txt"] = (
        "Alphabet Skills — Chat edition / 채팅용\n\n"
        "이 대화에서 첨부한 알파벳 스킬을 적용해줘. / Use the attached Alphabet Skills in this conversation.\n\n"
    ).encode() + skill
    with io.BytesIO() as stream:
        write_zip(stream, {"alphabet/SKILL.md": skill})
        files["Alphabet-Skill-Upload.zip"] = stream.getvalue()
    if args.output.suffix.lower() != ".zip":
        parser.error("Use a .zip destination.")
    tmp = tempfile.NamedTemporaryFile(dir=args.output.parent, delete=False)
    try:
        with tmp:
            write_zip(tmp, {"alphabet-skills/" + name: data for name, data in files.items()})
        os.replace(tmp.name, args.output)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


if __name__ == "__main__":
    main()
