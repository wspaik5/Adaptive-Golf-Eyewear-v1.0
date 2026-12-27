"""Check the original distribution against its included manifest."""
from pathlib import Path
from hashlib import sha256

root = Path(__file__).resolve().parent
failed = []
for line in (root/"SHA256SUMS").read_text(encoding="utf-8").splitlines():
    expected, name = line.split("  ", 1)
    file = (root/name).resolve()
    ok = (file.is_relative_to(root) and file.is_file()
          and sha256(file.read_bytes()).hexdigest() == expected)
    print("OK" if ok else "FAIL", name)
    if not ok:
        failed.append(name)
if failed:
    raise SystemExit(1)
