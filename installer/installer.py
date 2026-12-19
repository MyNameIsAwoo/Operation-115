"""Operation 115 offline folder patcher. Requires Python 3.11+."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import shutil
import struct
import sys
import tempfile
import zlib

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
BACKUP = ".operation115-1.0-backup"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def normalize(blob):
    # Keep the native archive header. Diff the unpacked blocks so unchanged
    # map content comes from the player's own installation.
    pos = 20 + int.from_bytes(blob[16:20], "little")
    raw = bytearray(blob[:pos])
    while True:
        size, = struct.unpack_from("<I", blob, pos)
        if not size:
            return raw
        pos += 4
        raw.extend(zlib.decompress(blob[pos:pos + size], -15))
        pos += size


def repack(raw, size):
    pos = 20 + int.from_bytes(raw[16:20], "little")
    out = bytearray(raw[:pos])
    for i in range(pos, len(raw), 49088):
        block = zlib.compress(raw[i:i + 49088], 9, -15)
        out.extend(struct.pack("<I", len(block)))
        out.extend(block)
    if len(out) + 4 > size:
        raise ValueError("Unexpected compression size. Use standard CPython 3.12.")
    out.extend(bytes(size - len(out)))
    return out


def apply(source, entry):
    delta = (DATA / entry["delta"]).read_bytes()
    if digest(delta) != entry["checksum"]:
        raise ValueError("Damaged delta for " + entry["path"])
    delta = zlib.decompress(delta)
    if entry["path"].endswith(".ff"):
        source = normalize(source)
    result = bytearray()
    i = 0
    while i < len(delta):
        offset, count = struct.unpack_from("<II", delta, i)
        i += 8
        if offset == 0xffffffff:
            result.extend(delta[i:i + count])
            i += count
        else:
            result.extend(source[offset:offset + count])
    if entry["path"].endswith(".ff"):
        result = repack(result, entry["size"])
    if digest(result) != entry["after"]:
        raise ValueError("Output verification failed for " + entry["path"] +
                         ". Use standard CPython 3.12 with zlib 1.3.1.")
    return result


def inspect(root, entry):
    rel = entry["path"]
    file = root / rel
    if entry["before"] is None and not file.exists() and not file.is_symlink():
        if not file.parent.is_dir():
            raise ValueError("Missing video directory " + str(file.parent))
        return None
    if not file.is_file() or file.resolve() != file:
        raise ValueError("Missing or linked file " + rel)
    h = digest(file.read_bytes())
    if h not in (entry["before"], entry["after"]):
        raise ValueError("Unrecognized file " + rel + ". Use a clean PPSA34501 01.008.000 folder.")
    return h


def run(root, mode):
    root = root.resolve()
    entries = json.loads((DATA / "manifest.json").read_text())
    backup = root.parent / (root.name + BACKUP)
    if backup.is_symlink():
        raise ValueError("Backup path is a link")
    states = []
    for e in entries:
        path = root / e["path"]
        if not path.resolve().is_relative_to(root) or Path(e["delta"]).name != e["delta"]:
            raise ValueError("Invalid manifest")
        states.append(inspect(root, e))
    stock = all(h == e["before"] for e, h in zip(entries, states))
    installed = all(h == e["after"] for e, h in zip(entries, states))
    print("Folder status:", "retail" if stock else "1.0" if installed else "mixed")
    if mode == "check":
        if not (stock or installed):
            raise ValueError("Mixed folder. Run Restore with the original backup.")
        return
    restoring = mode == "restore"
    if (restoring and stock) or (not restoring and installed):
        print("Already in the requested state.")
        return
    if not restoring and not stock:
        raise ValueError("Restore the mixed folder before installing.")
    if restoring and not backup.is_dir():
        raise ValueError("Original backup missing: " + str(backup))
    target = "before" if restoring else "after"
    jobs = []
    with tempfile.TemporaryDirectory(prefix=".o115-stage-", dir=root.parent) as tmp:
        for e, current in zip(entries, states):
            rel = e["path"]
            path, copy = root / rel, backup / rel
            if copy.resolve() != copy:
                raise ValueError("Linked backup path " + rel)
            added = e["before"] is None
            if not added and (copy.exists() or restoring):
                if digest(copy.read_bytes()) != e["before"]:
                    raise ValueError("Backup mismatch " + rel)
            if current == e[target]:
                continue
            print("Preparing", rel, flush=True)
            if added and restoring:
                jobs.append((e, path, current, None))
                continue
            original = path.read_bytes() if current is not None else b""
            if current is not None and digest(original) != current:
                raise ValueError("File changed during staging " + rel)
            if not added and not restoring and not copy.exists():
                copy.parent.mkdir(exist_ok=True, parents=True)
                with copy.open("xb") as f:
                    f.write(original)
                if digest(copy.read_bytes()) != current:
                    raise ValueError("Backup failed " + rel)
            stage = Path(tmp) / rel
            stage.parent.mkdir(exist_ok=True, parents=True)
            stage.write_bytes(copy.read_bytes() if restoring else apply(original, e))
            if current is not None:
                os.chmod(stage, path.stat().st_mode)
            if digest(stage.read_bytes()) != e[target]:
                raise ValueError("Verification failed " + rel)
            jobs.append((e, path, current, stage))
        moved = []
        try:
            for e, path, current, stage in jobs:
                if inspect(root, e) != current:
                    raise ValueError("Folder changed during patching")
                if current is None:
                    # Exclusive creation protects an intro added during staging.
                    with path.open("xb") as output:
                        moved.append((path, None))
                        output.write(stage.read_bytes())
                    continue
                old = (Path(tmp) / e["path"]).with_suffix(".previous")
                old.parent.mkdir(exist_ok=True, parents=True)
                if stage is None:
                    os.replace(path, old)
                else:
                    shutil.copy2(path, old)
                    os.replace(stage, path)
                moved.append((path, old))
            for e in entries:
                if inspect(root, e) != e[target]:
                    raise ValueError("Final verification failed " + e["path"])
        except BaseException:
            for path, old in reversed(moved):
                if old is None:
                    path.unlink(missing_ok=True)
                else:
                    os.replace(old, path)
            raise
    print("Verified", len(entries), "files. Backup:", backup)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Operation 115 1.0 for PPSA34501 01.008.000")
    parser.add_argument("mode", choices=["install", "restore", "check"])
    parser.add_argument("folder", nargs="?")
    args = parser.parse_args()
    folder = args.folder or input("Drop the folder containing eboot.bin here and press Enter: ").strip().strip('"')
    if not folder:
        sys.exit("No folder selected.")
    try:
        run(Path(folder), args.mode)
    except Exception as exc:
        sys.exit("Stopped: " + str(exc))
