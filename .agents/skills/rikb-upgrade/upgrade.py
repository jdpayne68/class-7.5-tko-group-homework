"""Forward to the installed standalone rikb-init package."""
import argparse
import os
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", nargs="?", default=".", type=Path)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    home = Path(os.environ.get("CODEX_HOME") or Path.home()/".codex")
    entry = home / "skills" / "rikb-init"
    launcher = entry / "assets" / "golden_rikb" / "rikb"
    if not launcher.is_file() and entry.is_symlink():
        adapter = entry.resolve()
        if adapter.parts[-3:] == ("skills", "adapters", "rikb-init"):
            golden = adapter.parents[2]
            if ((adapter / "SKILL.md").is_file()
                    and (golden / "rikb-system-prompt.md").is_file()
                    and (golden / "tools/rikb_install_codex_skills.py").is_file()):
                launcher = golden / "rikb"
    if not launcher.is_file():
        parser.exit(1, "Install the standalone rikb-init package or link rikb-init to Golden's skills/adapters/rikb-init.\n")
    if not (args.host/"rikb/framework/installation.json").is_file():
        parser.exit(1, "Missing installation.json; resolve legacy migration or initialize this host first.\n")
    command = [sys.executable, str(launcher), str(args.host.resolve()), "--upgrade"]
    if args.dry_run:
        command.append("--dry-run")
    return subprocess.call(command)


if __name__ == "__main__":
    sys.exit(main())
