#!/usr/bin/env python3
"""Install or verify Alphabet Skills for one selected host, using only Python 3."""
import argparse
from contextlib import ExitStack, contextmanager
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

SOURCE = Path(__file__).resolve().parent
LETTERS = ("e", "n", "r", "d", "g", "l")
RESOURCES = {
    "e": ("LICENSE",),
    "n": ("agents/openai.yaml",),
    "g": tuple("references/" + name for name in (
        "LICENSE", "grill-with-docs.md", "grilling.md", "domain-modeling.md",
        "GLOSSARY-FORMAT.md", "ADR-FORMAT.md")),
}

# Exact entry points shipped before install receipts existed.
LEGACY = {
    "n": "6c8f9a6e7cbdc3dbe07ba7acd38744d4dc2467f7f5bbd55026ee196a305fb4bf",
    "g": "9151bec3aa7d1766b04aac32ad77ae1294e9fb23bf7713458293e3269df64dd6",
    "l": "dce79210cd7a1c723a4f9cf8be53e9564566c9746aa25b85b8856f17291e04b3",
}


@contextmanager
def install_lock(path):
    """Serialize installers sharing a library or an instruction file, including after a crash."""
    key = hashlib.sha256(os.fsencode(os.path.normcase(str(path.resolve())))).hexdigest()
    lock = Path(tempfile.gettempdir()) / ("alphabet-skills-" + key + ".lock")
    with lock.open("a+b") as handle:
        if os.name == "nt":
            import msvcrt
            if not handle.tell():
                handle.write(b"0")
                handle.flush()
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_LOCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX)
        yield


def locations(args):
    home = Path.home()
    ws = args.workspace.resolve() if args.workspace else None
    if ws and not ws.is_dir():
        raise ValueError("Choose an existing workspace: " + str(ws))
    if args.host == "codex":
        config = Path(os.environ.get("CODEX_HOME") or home / ".codex")
        return (ws or home) / ".agents/skills", (ws or config) / "AGENTS.md"
    if args.host == "claude":
        config = ws / ".claude" if ws else Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude")
        return config / "skills", (ws or config) / "CLAUDE.md"
    if args.host == "custom":
        if not args.skills_dir or not args.rules_file:
            raise ValueError("Custom host needs --skills-dir and --rules-file for its actual active context.")
        return args.skills_dir, args.rules_file
    if not ws:
        raise ValueError("Supply the running agent's actual --workspace (not the downloaded package).")
    if args.host == "hermes":
        profile = args.profile_dir or Path(os.environ.get("HERMES_HOME") or home / ".hermes")
        return profile / "skills", ws / "HERMES.md"
    if args.host == "openclaw":
        return ws / "skills", ws / "AGENTS.md"
    return ws / ".alphabet-skills", ws / "AGENTS.md"


def content(path):
    if path.is_symlink():
        raise ValueError("Resolve this symlink explicitly before updating: " + str(path))
    return path.read_bytes() if path.exists() else None


def digest(data):
    return hashlib.sha256(data).hexdigest()


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    name = Path(tmp.name)
    try:
        with tmp:
            tmp.write(data)
        if path.exists():
            name.chmod(path.stat().st_mode & 0o777)
        name.replace(path)
    finally:
        name.unlink(missing_ok=True)


def skill_paths(root, host):
    paths = {letter: root / letter for letter in LETTERS}
    if host == "hermes":
        # Profiles can already own a letter under a category, e.g. agent-operations/n.
        for letter in LETTERS:
            hits = [p.parent for p in root.glob("**/" + letter + "/SKILL.md")
                    if all(not part.startswith(".") for part in p.relative_to(root).parts)]
            if len(hits) > 1:
                raise ValueError("Several installed copies of " + letter + ": " + str(hits))
            paths[letter] = hits[0] if hits else root / "alphabet" / letter
    return paths


def merged_rules(old, block, begin, finish):
    data = old or b""
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    block = block.encode().replace(b"\n", newline)
    start, end = begin.encode(), finish.encode()
    if start not in data and end not in data:
        gap = b"" if not data else newline if data.endswith(newline) else newline * 2
        return data + gap + block + newline
    if data.count(start) != 1 or data.count(end) != 1 or data.index(start) >= data.index(end):
        raise ValueError("Incomplete or duplicate Alphabet markers in the instruction file.")
    return data[:data.index(start)] + block + data[data.index(end) + len(end):]


def run(args):
    root, rules = locations(args)
    root, rules = root.expanduser().absolute(), rules.expanduser().absolute()
    if rules.resolve() == root.resolve():
        raise ValueError("Skill directory and instruction file must be different paths.")
    with ExitStack() as locks:
        for key in sorted({root.resolve(), rules.resolve()}):
            locks.enter_context(install_lock(key))
        install(args, root, rules)


def install(args, root, rules):
    paths = skill_paths(root, args.host)
    if any(p.resolve() == SOURCE or SOURCE in p.resolve().parents for p in (root, rules)):
        raise ValueError("Choose the agent's installation destination outside the distribution.")
    manifest = root / ".alphabet-installed.json"
    old_state = content(manifest)
    prior = json.loads(old_state) if old_state else {}
    if not isinstance(prior, dict):
        raise ValueError("Invalid Alphabet install receipt: " + str(manifest))
    expected, writes, originals = {}, {}, {}
    for letter, dest in paths.items():
        src = SOURCE / letter
        if not (src / "SKILL.md").is_file():
            raise ValueError("Incomplete distribution: " + str(src))
        for filename in ("SKILL.md",) + RESOURCES.get(letter, ()):
            f = src / filename
            path = dest / f.relative_to(src)
            if path.resolve() != root.resolve() / path.relative_to(root):
                raise ValueError("Linked destination inside skill folder: " + str(path))
            key = path.relative_to(root).as_posix()
            data, old = f.read_bytes(), content(path)
            expected[key] = digest(data)
            if old == data:
                continue
            previous = prior.get(key)
            if previous is None and filename == "SKILL.md":
                previous = LEGACY.get(letter)
            if old is not None and digest(old) != previous:
                raise ValueError("Existing different file preserved: " + str(path))
            writes[path] = data
            originals[path] = old

    if rules == manifest or any(rules == d or d in rules.parents for d in paths.values()):
        raise ValueError("Choose a separate agent instruction file.")
    # Use relative links when both files live in a portable workspace.
    lines = []
    for letter, dest in paths.items():
        path = dest / "SKILL.md"
        try:
            location = path.relative_to(rules.parent).as_posix()
        except ValueError:
            location = str(path)
        lines.append(f"- {letter}: {location}")
    links = "\n".join(lines)
    router = (SOURCE / "ROUTING.md").read_text(encoding="utf-8").strip()
    begin = f"<!-- alphabet-skills:{args.host}:begin -->"
    end = f"<!-- alphabet-skills:{args.host}:end -->"
    scope = "the agent reading this file" if args.host == "custom" else args.host
    block = f"{begin}\nFor {scope} sessions:\n{router}\n\nInstalled entry points (relative paths start next to this instruction file):\n{links}\n{end}"
    old_rules = content(rules)
    new_rules = merged_rules(old_rules, block, begin, end)
    if new_rules != old_rules:
        writes[rules] = new_rules
        originals[rules] = old_rules
    state = (json.dumps(expected, indent=2, sort_keys=True) + "\n").encode()
    if old_state != state:
        writes[manifest] = state
        originals[manifest] = old_state
    if args.check and writes:
        raise ValueError("Verification failed. Missing or changed: " + ", ".join(map(str, writes)))
    for path, data in writes.items():
        if content(path) != originals[path]:
            raise ValueError("Changed during install; retry after inspecting: " + str(path))
        atomic_write(path, data)
    print(f"{args.host}: six skill folders at {root}; routing in {rules}; changed {len(writes)} files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=["claude", "codex", "hermes", "openclaw", "aside", "custom"])
    parser.add_argument("--workspace", type=Path, help="existing active project/workspace")
    parser.add_argument("--profile-dir", type=Path, help="active Hermes profile home")
    parser.add_argument("--skills-dir", type=Path, help="custom host skill directory")
    parser.add_argument("--rules-file", type=Path, help="custom host instruction file")
    parser.add_argument("--check", action="store_true", help="verify only")
    try:
        run(parser.parse_args())
    except (OSError, ValueError) as error:
        sys.exit(str(error))
