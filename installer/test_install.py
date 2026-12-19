"""Run against the extracted release and retail files without changing either."""
import json
from pathlib import Path
import shutil
import sys
import tempfile
from unittest.mock import patch

import installer


def verify_round_trip(release, retail):
    installer.DATA = release / "data"
    manifest = (installer.DATA / "manifest.json").read_bytes()
    if manifest != Path(__file__).with_name("manifest.json").read_bytes():
        raise ValueError("Manifest differs from this release")
    entries = json.loads(manifest)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "PS5 port" / "PPSA34501"
        for e in entries:
            path = root / e["path"]
            path.parent.mkdir(parents=True, exist_ok=True)
            if e["before"] is not None:
                shutil.copyfile(retail / e["path"], path)
        index = root / "ampr_emu.index"
        index.write_bytes(b"other build")
        try:
            installer.run(root, "install")
        except ValueError as exc:
            assert "Unrecognized" in str(exc)
        else:
            raise AssertionError("Accepted a foreign build")
        assert not Path(str(root) + installer.BACKUP).exists()
        shutil.copyfile(retail / index.name, index)
        installer.run(root, "install")
        installer.run(root, "install")
        real_replace = installer.os.replace

        def interrupt(src, dst):
            if src.name == index.name:
                raise OSError("simulated index failure")
            real_replace(src, dst)

        with patch.object(installer.os, "replace", interrupt):
            try:
                installer.run(root, "restore")
            except OSError as exc:
                assert str(exc) == "simulated index failure"
            else:
                raise AssertionError("Index was never replaced")
        for e in entries:
            assert installer.inspect(root, e) == e["after"]
        installer.run(root, "restore")
        for e in entries:
            if e["before"] is None:
                assert not (root / e["path"]).exists()
            else:
                assert (root / e["path"]).read_bytes() == (retail / e["path"]).read_bytes()


if __name__ == "__main__":
    verify_round_trip(*map(Path, sys.argv[1:]))
