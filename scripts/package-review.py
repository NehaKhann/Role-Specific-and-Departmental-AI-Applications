"""Package tracked review materials and the local PDF, with an archive allowlist."""

import re
import subprocess
from pathlib import Path, PurePosixPath
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DESTINATION = ROOT / "review" / "SupplyChain_IQ_Batch_01_Review.zip"
PDF = "presentation/output/Day_01_SupplyChain_IQ.pdf"
DENIED_DIRECTORIES = {".git", "node_modules", ".venv", ".next", ".cache", "__pycache__", "review"}
DENIED_EXTENSIONS = {".sqlite", ".sqlite3", ".db", ".gguf", ".safetensors", ".pem", ".key", ".log"}
CREDENTIAL = re.compile(
    rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    rb"|\bAKIA[A-Z0-9]{16}\b"
    rb"|\bgh[pousr]_[A-Za-z0-9]{30,}\b"
    rb"|\bsk-[A-Za-z0-9_-]{24,}\b"
    rb"|https?://[^ /@\r\n]+:[^ /@\r\n]+@"
)


def verify_name(name):
    member = PurePosixPath(name)
    if (member.is_absolute() or ".." in member.parts
            or DENIED_DIRECTORIES.intersection(member.parts)
            or member.suffix in DENIED_EXTENSIONS
            or (member.name.startswith(".env") and member.name != ".env.example")):
        raise ValueError(f"Restricted member: {name}")
    return member


def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    members = sorted({name.decode("utf-8") for name in tracked.split(b"\0") if name} | {PDF})
    DESTINATION.parent.mkdir(exist_ok=True)
    for name in members:
        member = verify_name(name)
        data = (ROOT / member).read_bytes()
        if member.suffix not in {".png", ".pdf", ".pptx"} and CREDENTIAL.search(data):
            raise ValueError(f"Possible credential in {name}")
    with ZipFile(DESTINATION, "w", ZIP_DEFLATED) as archive:
        for name in members:
            archive.write(ROOT / name, name)
    with ZipFile(DESTINATION) as archive:
        if archive.testzip() is not None or sorted(archive.namelist()) != members:
            raise ValueError("Archive integrity check failed.")
        for member in archive.namelist():
            verify_name(member)
    print(f"Verified {len(members)} files in {DESTINATION}")


if __name__ == "__main__":
    main()
