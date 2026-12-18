from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent
lines=(root/'SHA256SUMS.txt').read_text(encoding='utf8').splitlines()
for pair in lines:
    value,name=pair.split('  ',1)
    file=(root/name).resolve()
    if root not in file.parents or not file.is_file():raise RuntimeError(name)
    if hashlib.sha256(file.read_bytes()).hexdigest()!=value:raise RuntimeError('hash mismatch: '+name)
print('Checked',len(lines),'files. All SHA-256 digests match.')
