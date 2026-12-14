#!/usr/bin/env python3
"""Install portable RIKB Codex adapters. Preview by default; --apply writes missing files.

Existing differing files cause a preflight failure; merge upgrades manually.
This installs framework assets, not repository intelligence or analysis results.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import errno
import re
import subprocess
import sys
import uuid
from pathlib import Path


HOST_GUIDANCE = '''# RIKB agent integration

Use `.agents/skills/rikb-*/SKILL.md` for RIKB workflows and
`rikb/framework/skills/core-skills.yaml` for canonical aliases and routing.
Native Codex invocation uses `$rikb-health`, `$rikb-update`, `$rikb-query`, etc.
Natural requests such as "check RIKB health" can select the matching skill.
Use `$rikb-compare` to compare behavior across named targets and `$rikb-impact`
to trace the consumers of a proposed change. For the path of one request or event,
use `$rikb-query` and ask it to trace the flow.
Slash aliases are RIKB text conventions, not native command registration.
For ordinary repository questions, retrieve selectively from `rikb/index.yaml`
and `rikb/retrieval-policy.yaml`, then verify relevant source. Read-only questions
and health checks do not mutate knowledge. Requested knowledge updates preserve
IDs, evidence and snapshots and synchronize owning artifacts, index and manifest.
Read `rikb/framework/rikb-codex-skills.md` for tool commands and installation limits.
The framework is methodology; project facts belong in `rikb/` outside `framework/`.
Use $vault-sanitize before writing potentially sensitive evidence and $vault-review for human review.
Always exclude rikb/vault from normal retrieval, indexing, snapshots, and generated reports.
For Terraform style tasks, follow the extension registry linked from the core registry.
Use local instructions and applicable approved guidance for routine work. Load the
style-discovery skill only for explicit discovery or refresh.
For an operator runbook, follow the repository-make-runbook workflow and skill
listed in the same extension registry.
'''


def plan(source: Path, target: Path, upgrade: bool = False) -> tuple[dict[Path, bytes], dict[Path, str]]:
    if not target.is_dir():
        raise ValueError('Target must be an existing project directory')
    if source == target or source.is_relative_to(target) or target.is_relative_to(source):
        raise ValueError('Use a separate target project, not Golden or its ancestors/descendants')
    adapters = source / 'skills/adapters'
    required = [source / 'rikb-system-prompt.md', source / 'rikb', adapters / 'rikb-init/SKILL.md']
    if not all(p.is_file() for p in required):
        raise ValueError('Source must be a complete Golden RIKB template')
    baseline = {}
    if upgrade:
        record = target / 'rikb/framework/installation.json'
        if any(p.is_symlink() for p in [record, record.parent, record.parent.parent]):
            raise ValueError('Refusing symlinked installation record')
        if not record.is_file():
            raise ValueError('Upgrade requires an existing installation.json; initialize first')
        try:
            previous = json.loads(record.read_text())
            if previous['schema'] != 'rikb-codex-installation.v1':
                raise ValueError('Unsupported installation record schema')
            for item in previous['files']:
                name, digest = item['repo_relative_path'], item['sha256']
                if not isinstance(name, str) or Path(name).is_absolute() or '..' in Path(name).parts:
                    raise ValueError('Invalid installation record path')
                if not isinstance(digest, str) or len(digest) != 64:
                    raise ValueError('Invalid installation record hash')
                baseline[name] = digest
        except (KeyError, TypeError, json.JSONDecodeError) as exc:
            raise ValueError('Invalid installation record') from exc
    files: dict[Path, bytes] = {}
    retired: dict[Path, str] = {}
    assets = sorted(source.glob('*.md')) + sorted(source.glob('*.yaml'))
    for folder in ('prompts', 'schemas', 'skills', 'tools'):
        assets.extend(sorted(p for p in (source / folder).rglob('*')
                             if p.is_file() and p.suffix in {'.md', '.yaml', '.py'}))
    for path in assets:
        if path.name == 'AGENTS.md' or adapters in path.parents:
            continue  # Adapters are installed below; Golden authoring instructions stay local.
        files[Path('rikb/framework') / path.relative_to(source)] = path.read_bytes()
    for path in sorted(adapters.rglob('*')):
        if path.is_symlink():
            raise ValueError(f'Symlinked skill asset is unsupported: {path}')
        if not path.is_file() or path.name == '.DS_Store':
            continue
        folder, *resource = path.relative_to(adapters).parts
        if not resource or not (folder in {'vault-review', 'vault-sanitize'} or re.fullmatch(r'rikb-[a-z0-9]+(?:-[a-z0-9]+)*', folder)):
            raise ValueError(f'Unexpected skill asset: {path.relative_to(source)}')
        data = path.read_bytes()
        files[Path('rikb/framework') / path.relative_to(source)] = data
        files[Path('.agents/skills', folder, *resource)] = data
        # Only retire a previous adapter that the installation record owns.
        legacy = Path('rikb/framework/skills/adapters', folder.replace('-', '_'), *resource)
        if legacy.as_posix() in baseline:
            retired[legacy] = baseline[legacy.as_posix()]
    for folder in ('tools', 'schemas'):
        for path in sorted((source / folder).glob('*')):
            if path.is_file() and path.suffix in {'.py', '.yaml'} and path.name != Path(__file__).name:
                files[Path('rikb') / path.relative_to(source)] = path.read_bytes()
    # Ignore only private cases, including in a fresh clone.
    ignore_file = Path('rikb/.gitignore')
    if not (target / ignore_file).exists() or (target / ignore_file).read_bytes() == b'/vault/\n':
        files[ignore_file] = b'/vault/\n'
    elif b'/vault/' not in (target / ignore_file).read_bytes().splitlines():
        raise ValueError('Add /vault/ to the existing rikb/.gitignore before upgrading')
    for name in ('retrieval-policy.yaml', 'path-policy.yaml'):
        # Existing local policies are repository-owned, not installer-owned.
        if not (target / 'rikb' / name).exists():
            files[Path('rikb') / name] = (source / name).read_bytes()
    files[Path('.agents/rikb.md')] = HOST_GUIDANCE.encode()
    if not (target / 'AGENTS.md').exists():
        files[Path('AGENTS.md')] = HOST_GUIDANCE.encode()
    inventory = {'schema': 'rikb-codex-installation.v1', 'files': [
        {'repo_relative_path': p.as_posix(), 'sha256': hashlib.sha256(data).hexdigest()}
        for p, data in sorted(files.items()) if p not in {
            Path('AGENTS.md'), Path('rikb/retrieval-policy.yaml'), Path('rikb/path-policy.yaml')}]}
    files[Path('rikb/framework/installation.json')] = (json.dumps(inventory, indent=2)+'\n').encode()
    for relative in [*files, *retired]:
        destination = target / relative
        for ancestor in [destination, *destination.parents]:
            if ancestor == target:
                break
            if ancestor.is_symlink():
                raise ValueError(f'Refusing symlink destination: {relative}')
            if ancestor != destination and ancestor.exists() and not ancestor.is_dir():
                raise ValueError(f'Parent is not a directory: {relative}')
        if relative in retired:
            if destination.exists() and (not destination.is_file() or
                    hashlib.sha256(destination.read_bytes()).hexdigest() != retired[relative]):
                raise ValueError(f'Legacy adapter differs; preserve and merge manually: {relative}')
            continue
        if destination.exists() and (not destination.is_file() or destination.read_bytes() != files[relative]):
            owned = baseline.get(relative.as_posix())
            if not (upgrade and destination.is_file() and (
                    relative == Path('rikb/framework/installation.json') or
                    owned == hashlib.sha256(destination.read_bytes()).hexdigest())):
                raise ValueError(f'Existing file differs; preserve and merge manually: {relative}')
    return files, retired


def legacy_rikb_ignore(target: Path) -> tuple[bytes, bytes] | None:
    """Plan removal of the old project-wide rule while keeping host rules byte-for-byte."""
    path = target / '.gitignore'
    if path.is_symlink() or not path.is_file():
        return None
    original = path.read_bytes()
    legacy = {b'rikb', b'/rikb', b'rikb/', b'/rikb/', b'RIKB', b'/RIKB', b'RIKB/', b'/RIKB/'}
    updated = b''.join(line for line in original.splitlines(keepends=True)
                       if line.rstrip(b' \r\n') not in legacy)
    return (original, updated) if updated != original else None


def ensure_rollback_exclude(target: Path, *, apply: bool) -> bool:
    """Return whether the local Git rule needs adding (or was added on apply)."""
    target = target.resolve()
    root = next((p for p in (target, *target.parents) if (p / '.git').exists()), None)
    if root is None:
        return False  # Plain directories can host a RIKB before Git initialization.

    # Git resolves the shared info directory for linked worktrees and submodules.
    env = os.environ.copy()
    for name in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR'):
        env.pop(name, None)
    result = subprocess.run(['git', '-C', str(root), 'rev-parse', '--git-path', 'info/exclude'],
                            capture_output=True, env=env)
    if result.returncode:
        raise ValueError(f'Cannot locate Git excludes for {root}: {os.fsdecode(result.stderr).strip()}')
    exclude = root / os.fsdecode(result.stdout.rstrip(b'\r\n'))
    if exclude.is_symlink() or exclude.parent.is_symlink():
        raise ValueError(f'Refusing symlinked Git exclude destination: {exclude}')

    relative = (target / '.agents/rikb_upgrades').relative_to(root).as_posix()
    if '\n' in relative or '\r' in relative:
        raise ValueError('A Git exclude rule cannot represent a directory containing a newline')
    rule = os.fsencode('/' + re.sub(r'([\\*?\[\]])', r'\\\1', relative) + '/')
    existing = exclude.read_bytes() if exclude.exists() else b''
    if rule in existing.splitlines():
        return False
    if not apply:
        return True

    exclude.parent.mkdir(parents=True, exist_ok=True)
    lock = exclude.with_name('exclude.lock')
    # Serialize installers without replacing the user's exclude file or its permissions.
    lock.touch(exist_ok=False)
    try:
        with exclude.open('a+b') as stream:
            stream.seek(0)
            contents = stream.read()
            if rule in contents.splitlines():
                return False
            newline = b'\r\n' if b'\r\n' in contents else b'\n'
            separator = b'' if not contents or contents.endswith(b'\n') else newline
            stream.write(separator + rule + newline)
    finally:
        lock.unlink()
    return True


def log(level: str, message: str) -> None:
    """Match shell/common's labels; keep redirected output free of ANSI codes."""
    stream = sys.stderr if level in {'WARN', 'ERROR'} else sys.stdout
    colors = {'INFO': '36', 'OK': '32', 'WARN': '33', 'ERROR': '31'}
    label = level + ':'
    if stream.isatty() and os.environ.get('TERM') != 'dumb' and 'NO_COLOR' not in os.environ:
        label = f'\033[{colors[level]}m{label}\033[0m'
    print(f'{label}{" " * (8 - len(level) - 1)}{message}', file=stream, flush=True)


def header(upgrade: bool = False) -> None:
    heading = 'RIKB UPGRADE' if upgrade else 'RIKB INSTALLATION'
    title = '\n' + '=' * 60 + '\n' + heading + '\n' + '=' * 60
    if sys.stdout.isatty() and os.environ.get('TERM') != 'dumb' and 'NO_COLOR' not in os.environ:
        title = f'\033[1;37m{title}\033[0m'
    print(title, flush=True)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo_root', type=Path)
    parser.add_argument('--apply', action='store_true', help='write missing files after conflict preflight')
    parser.add_argument('--upgrade', action='store_true', help='update installed assets whose recorded hashes still match')
    parser.add_argument('-v', '--verbose', action='store_true', help='show individual planned or completed files')
    args = parser.parse_args(argv)
    source = Path(__file__).resolve().parents[1]
    created = []
    attempted = None
    header(args.upgrade)
    try:
        target = args.repo_root.resolve()
        log('INFO', f'Target: {target}')
        log('INFO', 'Mode: apply' if args.apply else 'Mode: preview (no files will be written)')
        files, retired = plan(source, target, upgrade=args.upgrade)
        missing = [p for p in files if not (target / p).exists() or (target / p).read_bytes() != files[p]]
        # Finish writing the new adapters before retiring old files. Record the new inventory last.
        record = Path('rikb/framework/installation.json')
        stale = [p for p in retired if (target / p).exists()]
        if stale:
            missing = [p for p in missing if p != record] + stale + [record]
        before = {p: (target / p).read_bytes() if (target / p).exists() else None for p in missing}
        ignore_edit = legacy_rikb_ignore(target)
        if ignore_edit is not None:
            relative = Path('.gitignore')
            before[relative], files[relative] = ignore_edit
            missing.insert(0, relative)  # Host-owned; never include it in the framework inventory.
            log('INFO', 'Remove legacy RIKB rule from project .gitignore.' if args.apply else
                'Would remove legacy RIKB rule from project .gitignore.')
        backup = None
        if args.apply and args.upgrade and missing:
            backup = target / '.agents/rikb_upgrades' / uuid.uuid4().hex
            if any(p.is_symlink() for p in [backup.parent, backup.parent.parent]):
                raise ValueError('Refusing symlinked upgrade backup directory')
        rule_changed = ensure_rollback_exclude(target, apply=args.apply)
        if rule_changed:
            log('OK' if args.apply else 'INFO', 'Added local Git exclusion for RIKB rollback backups.'
                if args.apply else 'Would add local Git exclusion for RIKB rollback backups.')
        if backup is not None:
            for relative in missing:
                if before[relative] is not None:
                    saved = backup / relative
                    saved.parent.mkdir(parents=True, exist_ok=True)
                    saved.write_bytes(before[relative])
            log('INFO', f'Upgrade backups: {backup}')
        if args.apply:
            for relative in missing:
                attempted = relative
                destination = target / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                if relative in retired:
                    if any(p.is_symlink() for p in (destination, *destination.parents) if p.is_relative_to(target)):
                        raise ValueError(f'Refusing symlink destination: {relative}')
                    if hashlib.sha256(destination.read_bytes()).hexdigest() != retired[relative]:
                        raise ValueError(f'Legacy adapter changed since preflight: {relative}')
                    destination.unlink()
                    directory = destination.parent
                    while directory != target / 'rikb/framework/skills/adapters':
                        try:
                            directory.rmdir()
                        except OSError as exc:
                            if exc.errno != errno.ENOTEMPTY:
                                raise
                            break  # Preserve additional, locally owned files.
                        directory = directory.parent
                elif before[relative] is not None:
                    if destination.is_symlink() or destination.read_bytes() != before[relative]:
                        raise ValueError(f'File changed since preflight: {relative}')
                    temporary = destination.with_name(destination.name + '.' + uuid.uuid4().hex + '.tmp')
                    try:
                        with temporary.open('xb') as stream:
                            stream.write(files[relative])
                        if relative == Path('.gitignore'):
                            temporary.chmod(destination.stat().st_mode & 0o777)
                        temporary.replace(destination)
                    finally:
                        temporary.unlink(missing_ok=True)
                else:
                    with destination.open('xb') as stream:
                        stream.write(files[relative])
                created.append(relative)
                if args.verbose:
                    action = 'Retired' if relative in retired else ('Updated' if before[relative] is not None else 'Created')
                    log('OK', f'{action} {relative.as_posix()}')
            if created:
                log('OK', f'Installed {len(created)} files.')
            elif rule_changed:
                log('OK', 'Framework files are already up to date.')
            else:
                log('OK', 'Installation is already up to date; no files changed.')
        else:
            if args.verbose:
                for relative in missing:
                    action = 'retire' if relative in retired else ('update' if before[relative] is not None else 'create')
                    log('INFO', f'Would {action} {relative.as_posix()}')
            log('OK', f'Preview complete: {len(missing)} files to install; no files changed.')
            if missing or rule_changed:
                log('INFO', 'Use --apply to install.')
        if Path('AGENTS.md') not in files:
            log('INFO', 'Existing AGENTS.md preserved; merge .agents/rikb.md guidance as needed after installation.')
        log('INFO', 'After installation, initialize or reconcile RIKB knowledge and metadata.')
        return 0
    except (ValueError, OSError) as exc:
        log('ERROR', f'Installation stopped: {exc}')
        if attempted is not None:
            log('WARN', f'{len(created)} files completed before failure; no rollback was performed.')
            for relative in created:
                log('WARN', f'Completed {relative.as_posix()}')
            log('WARN', f'Inspect {attempted.as_posix()} for partial output, then rerun preview.')
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
