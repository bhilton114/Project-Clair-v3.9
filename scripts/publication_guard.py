from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SELF = Path(__file__).resolve()

FORBIDDEN_TOP_LEVEL = {
    "core",
    "server",
    "private",
    "backups",
    "reports",
    "runtime",
    "vault",
    "user_data",
    "internal",
    "proprietary",
}

SENSITIVE_PATTERNS = [
    ("Windows user path", re.compile(r"C:\\\\Users\\\\", re.IGNORECASE)),
    ("private key", re.compile(r"BEGIN [A-Z ]*PRIVATE KEY")),
    ("generic API key assignment", re.compile(r"\\bapi[_-]?key\\b\\s*[:=]\\s*[\\\"'][^\\\"']+", re.IGNORECASE)),
    ("generic secret assignment", re.compile(r"\\bsecret\\b\\s*[:=]\\s*[\\\"'][^\\\"']+", re.IGNORECASE)),
    ("generic password assignment", re.compile(r"\\bpassword\\b\\s*[:=]\\s*[\\\"'][^\\\"']+", re.IGNORECASE)),
    ("generic token assignment", re.compile(r"\\btoken\\b\\s*[:=]\\s*[\\\"'][^\\\"']+", re.IGNORECASE)),
]

ALLOWED_SOURCE_FILES = {
    Path("scripts/publication_guard.py"),
}


def tracked_files() -> list[Path]:
    try:
        output = subprocess.check_output(
            ["git", "ls-files"],
            cwd=ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except Exception:
        return [
            path.relative_to(ROOT)
            for path in ROOT.rglob("*")
            if path.is_file() and ".git" not in path.parts
        ]

    tracked = [
        Path(line.strip())
        for line in output.splitlines()
        if line.strip()
    ]
    if tracked:
        return tracked

    return [
        path.relative_to(ROOT)
        for path in ROOT.rglob("*")
        if path.is_file() and ".git" not in path.parts
    ]


def is_binary(data: bytes) -> bool:
    return b"\\x00" in data[:4096]


def main() -> int:
    failures: list[str] = []

    for relative in tracked_files():
        normalized = Path(*relative.parts)

        if normalized.parts and normalized.parts[0].lower() in FORBIDDEN_TOP_LEVEL:
            failures.append(
                f"forbidden private/reconstruction-sensitive path: {relative}"
            )
            continue

        absolute = ROOT / relative
        if not absolute.is_file():
            continue

        if absolute.name.startswith(".env"):
            failures.append(f"environment file must not be published: {relative}")
            continue

        if absolute.suffix.lower() == ".py" and normalized not in ALLOWED_SOURCE_FILES:
            failures.append(
                f"unexpected Python source file in public documentation repo: {relative}"
            )

        data = absolute.read_bytes()
        if is_binary(data):
            continue

        if absolute.resolve() == SELF:
            continue

        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            continue

        for label, pattern in SENSITIVE_PATTERNS:
            if pattern.search(text):
                failures.append(f"{label} detected in {relative}")

    if failures:
        print("PUBLICATION GUARD: FAIL")
        for failure in failures:
            print(f" - {failure}")
        return 1

    print("PUBLICATION GUARD: PASS")
    print("No blocked private paths or obvious secret patterns detected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
