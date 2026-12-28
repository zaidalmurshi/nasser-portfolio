import re
import sys
from pathlib import Path

SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", "node_modules"}
SENSITIVE_NAMES = {".env", ".env.local", "secrets.json", "credentials.json"}
SENSITIVE_EXTS = {
    ".pem", ".key", ".p12", ".pfx", ".jks", ".keystore",
    ".db", ".sqlite", ".sqlite3", ".apk",
}

PATTERNS = [
    ("private_key", re.compile(r"BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY")),
    ("github_token", re.compile(r"gh[pousr]_[A-Za-z0-9_]{20,}")),
    ("aws_key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("generic_secret", re.compile(r"(?i)(api_key|secret_key|password|access_token)\s*[:=]\s*['\"][^'\"]{8,}['\"]")),
]


def scan(root: Path) -> list[str]:
    findings = []
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue

        rel = path.relative_to(root)
        if path.name in SENSITIVE_NAMES or path.suffix.lower() in SENSITIVE_EXTS:
            findings.append(f"[FILE] {rel}")
            continue

        if path.stat().st_size > 200_000:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        for line_no, line in enumerate(text.splitlines(), 1):
            for label, pattern in PATTERNS:
                if pattern.search(line):
                    findings.append(f"[{label.upper()}] {rel}:{line_no}")
    return findings


def main() -> None:
    target = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    findings = scan(target)
    print(f"Scanned {target} -> {len(findings)} finding(s)")
    for item in findings:
        print(" -", item)


if __name__ == "__main__":
    main()
