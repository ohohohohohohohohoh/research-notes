"""Offline integrity checks for the working drafts. Python 3.10+, standard library."""
import argparse
import hashlib
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def check_files():
    seen = set()
    errors = []
    manifest = (ROOT / "SHA256SUMS").read_text(encoding="utf-8")
    for number, line in enumerate(manifest.splitlines(), 1):
        digest, _, name = line.partition("  ")
        path = PurePosixPath(name)
        if (not re.fullmatch("[0-9a-f]{64}", digest) or not path.parts
                or path.is_absolute() or ".." in path.parts or name != path.as_posix()
                or ":" in name or chr(92) in name or name.casefold() in seen):
            raise SystemExit(f"Malformed checksum entry at line {number}")
        seen.add(name.casefold())
        file = ROOT.joinpath(*path.parts)
        if (not file.is_file() or file.is_symlink()
                or not file.resolve().is_relative_to(ROOT)):
            errors.append("missing or unsafe: " + name)
        elif hashlib.sha256(file.read_bytes()).hexdigest() != digest:
            errors.append("hash mismatch: " + name)
    if errors or not seen:
        raise SystemExit(chr(10).join(errors) or "Empty manifest")
    print(f"SHA-256 OK for {len(seen)} listed files.", flush=True)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--quick", action="store_true",
                     help="Also run a local certificate and offline unit tests.")
    args = cli.parse_args()
    check_files()
    if args.quick:
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
        env.pop("PYTHONOPTIMIZE", None)
        for folder, argv in [
            ("drafts/optics/beam_splitter_zeros", ["check_three_zero_bound.py"]),
            ("tools/garage_brief", ["-m", "unittest", "-v"]),
        ]:
            print(f"Running {folder}", flush=True)
            subprocess.run([sys.executable, "-B", "-X", "utf8", *argv],
                           cwd=ROOT / folder, env=env, check=True)


if __name__ == "__main__":
    main()
