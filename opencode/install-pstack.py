"""Install pstack skills for OpenCode 1 using Python 3.10+ and Git."""
from pathlib import Path
import os
import subprocess
import tempfile
import uuid

revision = "e7a33843782be4657b28b1207c24a51cb722d96e"
config = Path(os.getenv("XDG_CONFIG_HOME", Path.home() / ".config")) / "opencode"
skills = config / "skills"
skills.mkdir(parents=True, exist_ok=True)
target = skills / "pstack"
if target.is_symlink() or target.resolve() != skills.resolve() / "pstack":
    raise SystemExit(f"Check linked directory before installing: {target}")

with tempfile.TemporaryDirectory(dir=config) as tmp:
    repo = Path(tmp) / "source"
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subprocess.run(["git", "fetch", "-q", "--depth=1",
                    "https://github.com/michael-denyer/pstack-claude.git", revision],
                   cwd=repo, check=True)
    subprocess.run(["git", "checkout", "-q", "FETCH_HEAD", "--", "plugins/pstack/skills"],
                   cwd=repo, check=True)
    source = repo / "plugins/pstack/skills"
    entries = list(source.glob("*/SKILL.md"))
    if len(entries) != 69:
        raise SystemExit("Incomplete pstack checkout")
    for entry in entries:
        name = entry.parent.name
        body = entry.read_text(encoding="utf8")
        field = f"\nname: {name}\n"
        if field not in body:
            raise SystemExit(f"Unexpected skill name in {entry}")
        # Keep sibling directory names intact for relative links between skills.
        entry.write_text(body.replace(field, f"\nname: pstack-{name}\n", 1), encoding="utf8")
    backup = config / f"backup-pstack-{uuid.uuid4().hex}"
    if target.exists():
        target.rename(backup)
        print(f"Previous skills saved in {backup}")
    try:
        source.rename(target)
    except OSError:
        if backup.exists():
            backup.rename(target)
        raise
    print(f"Installed {len(entries)} skills in {target}")
