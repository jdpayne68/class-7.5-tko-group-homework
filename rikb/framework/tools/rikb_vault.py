"""Local RIKB review workflow. Run from the project root."""
import argparse
import base64
import binascii
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import uuid

VAULT = Path("rikb/vault")
PUBLIC = Path("rikb/reports/reviewed")
CATEGORIES = ("credentials", "personal-data", "infrastructure", "security-findings", "unclassified")
FIELDS = ("summary", "next_action", "verification")
ID = re.compile(r"v-[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}")
RULES = {
    "credential": re.compile(r"AKIA[A-Z0-9]{16}|gh[pousr]_[\w]{30,}|-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|AIza[\w-]{35}|sk-proj-[\w-]{40,}"),
    "assigned-secret": re.compile(r'''(?i)\b(?:password|api[_-]?key|access[_-]?token|client[_-]?secret)["']?\s*[:=]\s*["']?[^\s"',}]{6,}'''),
    "home-path": re.compile(r"(?i)(?:/Users/|/home/|[A-Z]:\\Users\\)[^/\\\s]+"),
    "email": re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}"),
}


def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.DEVNULL)


def safe(path):
    if path.is_absolute() or ".." in path.parts or any(p.is_symlink() for p in (path, *path.parents)):
        raise ValueError("unsafe path")
    return path


def rules(line):
    found = {name for name, pattern in RULES.items() if pattern.search(line)}
    for token in re.findall(r"[A-Za-z0-9+/=_-]{16,}", line):
        try:
            decoded = base64.b64decode(token + "=" * (-len(token) % 4), altchars=b"-_" if "-" in token or "_" in token else None, validate=True).decode()
        except (ValueError, binascii.Error):
            continue
        found.update("encoded-" + name for name, pattern in RULES.items() if pattern.search(decoded))
    return sorted(found)


def validate(record):
    keys = {"schema_version", "case_id", "category", "evidence_visibility", *FIELDS}
    if (not isinstance(record, dict) or set(record) != keys or record["schema_version"] != 1
            or not ID.fullmatch(record["case_id"]) or record["category"] not in CATEGORIES
            or record["evidence_visibility"] != "local-only"):
        raise ValueError("invalid public record")
    for field in FIELDS:
        value = record[field]
        if not isinstance(value, str) or not value.strip() or not value.isprintable() or rules(value):
            raise ValueError("unsafe or empty public field")


def dump(obj):
    return (json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode()


def save(path, obj):
    safe(path).parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    tmp = path.with_name("." + uuid.uuid4().hex)
    with tmp.open("xb") as out:
        out.write(dump(obj))
    tmp.replace(path)


def check(staged):
    files = git("diff", "--cached", "--relative", "--name-only", "--no-renames", "--diff-filter=ACMT", "-z","--",".") if staged else git("ls-files", "-z")
    bad = False
    for raw in sorted(set(files.split(b"\0")) - {b""}):
        path = Path(os.fsdecode(raw))
        prefixes = [parent for parent in path.parents if parent.name == "rikb"]
        if any(prefix/"vault" in path.parents for prefix in prefixes):
            print("blocked: indexed vault path")
            bad = True
        elif any(prefix/folder in path.parents for prefix in prefixes for folder in ("reports","evidence")):
            entry = git("ls-files","--stage","-z","--",":(literal)"+str(path))
            if not entry.startswith((b"100644 ",b"100755 ")):
                print("blocked: unsupported indexed entry in reports or evidence")
                bad = True
                continue
            blob = git("show", ":./" + str(path))
            display = json.dumps(str(path)) if not rules(str(path)) else "[masked filename]"
            try:
                content = blob.decode()
                if b"\0" in blob:
                    raise ValueError()
                public_dir = next((prefix/"reports/reviewed" for prefix in prefixes if prefix/"reports/reviewed" in path.parents),None)
                if public_dir:
                    record = json.loads(content)
                    validate(record)
                    if path != public_dir / (record["case_id"] + ".json"):
                        raise ValueError()
            except (ValueError, TypeError, KeyError):
                print(display, "unsupported format or invalid public record")
                bad = True
                continue
            for i, line in enumerate(content.splitlines(), 1):
                for rule in rules(line):
                    print(display, i, rule)
                    bad = True
            if rules(str(path)):
                print("[masked filename] sensitive path")
                bad = True
    return int(bad)


def locate(case_id):
    if not ID.fullmatch(case_id):
        raise ValueError("invalid ID")
    matches = list(VAULT.glob("*/" + case_id + ".json")) + list(VAULT.glob("inbox/*/" + case_id + ".json"))
    if len(matches) != 1:
        raise ValueError("Private evidence unavailable in this checkout")
    path = safe(matches[0])
    return path, json.loads(path.read_bytes())


def release(case):
    draft = case["draft"]
    validate(draft)
    target = PUBLIC / (case["id"] + ".json")
    fingerprint = hashlib.sha256(str(target).encode() + b"\0" + dump(draft)).hexdigest()
    return target, fingerprint


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cmds = cli.add_subparsers(dest="op", required=True)
    for op in ("staged", "baseline", "list"):
        cmds.add_parser(op)
    preview = cmds.add_parser("preview-link")
    preview.add_argument("report", type=Path)
    preview.add_argument("target", type=Path)
    new = cmds.add_parser("intake")
    new.add_argument("source", type=Path)
    new.add_argument("--locator", required=True, help="Stable private locator within the source")
    new.add_argument("--category", choices=CATEGORIES, required=True)
    new.add_argument("--confidence", choices=("low", "medium", "high"), required=True)
    for field in ("reason", "impact", "audience", "format", "rule", "detector"):
        new.add_argument("--" + field, required=True)
    for op in ("draft", "review", "approve", "defer", "retain", "private"):
        cmd = cmds.add_parser(op)
        cmd.add_argument("id")
        if op == "draft":
            for field in FIELDS:
                cmd.add_argument("--" + field.replace("_", "-"), required=True)
        if op == "approve":
            cmd.add_argument("digest")
    a = cli.parse_args()
    git("rev-parse", "--is-inside-work-tree")
    if not Path("rikb").is_dir() and a.op not in ("baseline","staged","intake","preview-link"):
        raise ValueError("run at RIKB host root")
    if a.op in ("staged", "baseline"):
        return check(a.op == "staged")
    if a.op == "preview-link":
        report = safe(a.report)
        resolved = a.target.resolve(strict=True)
        local = resolved.relative_to(Path.cwd())
        if rules(str(local)) or not local.parts or local.parts[:2] == ("rikb", "vault"):
            raise ValueError("cannot disclose this link")
        relative = os.path.relpath(resolved, report.parent)
        if (report.parent / relative).resolve() != resolved or not relative.isprintable():
            raise ValueError("invalid relative link")
        print(relative)
        return
    if a.op == "list":
        for p in sorted(VAULT.glob("inbox/*/v-*.json")):
            if ID.fullmatch(p.stem) and p.parent.name in CATEGORIES:
                print(p.stem, p.parent.name)
        return
    if a.op == "review":
        _, case = locate(a.id)
        print(case["id"], case["category"], case["confidence"], case["status"])
        for field in ("reason","impact","audience","format"):
            value=case[field]
            print(field, value if value.isprintable() and not rules(value) else "[masked]")
        if case.get("draft"):
            target, fingerprint = release(case)
            print(dump(case["draft"]).decode(), target, fingerprint)
        return
    if subprocess.run(["git","check-ignore","-q","--no-index","rikb/vault/probe"]).returncode or git("ls-files","--","rikb/vault"):
        raise ValueError("vault must be ignored and untracked")
    os.umask(0o077)
    safe(VAULT).mkdir(parents=True, mode=0o700, exist_ok=True)
    with safe(VAULT/".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if a.op == "intake":
            safe(a.source)
            if not a.source.is_file() or VAULT in a.source.parents:
                raise ValueError("expected repository source file outside vault")
            key = hashlib.sha256(dump([str(a.source), a.locator, a.rule])).hexdigest()
            for p in VAULT.rglob("v-*.json"):
                earlier = json.loads(safe(p).read_bytes())
                if earlier.get("source_key") == key:
                    current = hashlib.sha256(a.source.read_bytes()).hexdigest()
                    if earlier["source_digest"] != current:
                        earlier.update(source_digest=current, status="inbox", confidence=a.confidence,
                                       reason=a.reason, impact=a.impact, audience=a.audience, format=a.format)
                        revision = subprocess.run(["git","rev-parse","--verify","HEAD"],capture_output=True,text=True)
                        earlier["source_revision"] = revision.stdout.strip() or "uncommitted"
                        earlier.pop("draft",None)
                        earlier.pop("approved_digest",None)
                        save(p,earlier)
                        dest = safe(VAULT/"inbox"/earlier["category"]/p.name)
                        dest.parent.mkdir(parents=True,exist_ok=True)
                        p.replace(dest)
                    print(p.stem, "existing case")
                    return
            case_id = "v-" + str(uuid.uuid4())
            case = {k:v for k,v in vars(a).items() if k not in ("op","source")}
            revision = subprocess.run(["git","rev-parse","--verify","HEAD"],capture_output=True,text=True)
            case.update(source_revision=revision.stdout.strip() or "uncommitted",schema_version=1,id=case_id, source=str(a.source), source_key=key, detected_at=datetime.now(timezone.utc).isoformat(),
                        source_digest=hashlib.sha256(a.source.read_bytes()).hexdigest(),status="inbox")
            save(VAULT/"inbox"/a.category/(case_id+".json"),case)
            print(case_id)
            return
        path,case = locate(a.id)
        if a.op == "draft":
            draft = {k:getattr(a,k) for k in FIELDS}
            draft.update(schema_version=1,case_id=a.id,category=case["category"],evidence_visibility="local-only")
            validate(draft)
            case["draft"] = draft
            save(path,case)
            pending=safe(VAULT/"in-review"/path.name)
            pending.parent.mkdir(parents=True,exist_ok=True)
            path.replace(pending)
            print("Draft saved; review before release")
            return
        if a.op == "approve":
            target, digest = release(case)
            source = safe(Path(case["source"]))
            if hashlib.sha256(source.read_bytes()).hexdigest() != case["source_digest"]:
                raise ValueError("source changed; refresh intake before approval")
            if digest != a.digest:
                raise ValueError("draft or destination changed")
            if safe(target).exists() and target.read_bytes()!=dump(case["draft"]):
                raise ValueError("destination differs; preserve existing publication")
            save(target,case["draft"])
            case["approved_digest"] = digest
        status = {"approve":"decisions","defer":"inbox","retain":"retained-private","private":"decisions"}[a.op]
        case["status"] = a.op
        case["reviewed_at"] = datetime.now(timezone.utc).isoformat()
        case.setdefault("history",[]).append({"decision":a.op, "at":case["reviewed_at"],
                                              "release":case.get("approved_digest") if a.op=="approve" else None})
        save(path,case)
        directory = VAULT/status
        if status=="inbox":
            directory/=case["category"]
        dest=safe(directory/path.name)
        dest.parent.mkdir(parents=True,exist_ok=True)
        path.replace(dest)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError) as error:
        print(str(error) if type(error) is ValueError and str(error) in
              ("Private evidence unavailable in this checkout","vault must be ignored and untracked","draft or destination changed") else
              "RIKB operation blocked; check inputs, repository state and file permissions.", file=sys.stderr)
        sys.exit(1)
