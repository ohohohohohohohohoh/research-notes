"""Check the original package, before running scripts that update the data folder."""
import hashlib
from pathlib import Path, PurePosixPath

base = Path(__file__).resolve().parent
rows = (base / 'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
seen = set()
for line in rows:
    want, name = line.split('  ', 1)
    file = (base / PurePosixPath(name)).resolve(strict=True)
    if base not in file.parents or file in seen or file.is_symlink():
        raise ValueError('Bad member path: ' + name)
    seen.add(file)
    with file.open('rb') as f:
        got = hashlib.file_digest(f, 'sha256').hexdigest()
    if got != want:
        raise ValueError('Hash mismatch: ' + name)
print('Verified SHA-256 for', len(seen), 'files.')
