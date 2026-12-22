"""Compare the local Mathlib sources to a previously obtained Git archive."""
from pathlib import Path
import hashlib
import json
import sys
import tarfile


def sha(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def inventory(directory, suffix):
    records = {}
    for p in directory.rglob("*" + suffix):
        rel = p.relative_to(directory)
        if rel.parts[0] not in (".git", ".lake"):
            records[rel.as_posix()] = sha(p)
    return records


def summary(files):
    index = "".join(f"{files[name]}  {name}\n" for name in sorted(files))
    return {"count": len(files), "index_sha256": hashlib.sha256(index.encode()).hexdigest()}


def main(root, archive):
    lock = json.loads((Path(__file__).resolve().parents[1] / "lean/dependencies.json").read_text())
    library = root / "mathlib4-4.37.1"
    official = {}
    with tarfile.open(archive, "r:gz") as tar:
        if tar.pax_headers.get("comment") != lock["mathlib_commit"]:
            raise ValueError("Archive header commit mismatch")
        for member in tar:
            if member.isfile() and member.name.endswith(".lean"):
                name = member.name.split("/", 1)[1]
                official[name] = hashlib.file_digest(tar.extractfile(member), "sha256").hexdigest()
    local = inventory(library, ".lean")
    if local != official or not local:
        raise ValueError("Archive and local source inventory differ")
    extra = {}
    for package in lock["packages"]:
        directory = root / "packages" / package["name"]
        extra[package["name"]] = summary(inventory(directory, ".lean"))
    binaries = root / "lean-4.37.1-linux/lib/lean"
    shared = {p.name: sha(p) for p in binaries.glob("*.so")}
    result = {"mathlib_git_archive": lock["mathlib_commit"], "archive_sha256": sha(archive),
              "local_mathlib_sources_matching_archive": summary(local),
              "package_source_fingerprints": extra, "shared_libraries": shared,
              "coverage": "Source comparison only for Mathlib. Other packages are local fingerprints. No independent compiler or dependency rebuild."}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
