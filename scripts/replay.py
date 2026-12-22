"""Build the Lean audit twice in new trees, compare exports and recheck all roots."""
import argparse
import concurrent.futures
import datetime
import hashlib
import json
import os
import pathlib
import re
import shutil
import subprocess
import time

Path = pathlib.Path
REPO = Path(__file__).resolve().parents[1]
SRC = REPO / "lean"
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]
GROUPS = [
    ["Kernel", "Fisher", "Student", "FisherLaw"],
    ["Angular", "Scores"], ["Paired"], ["Squares"], ["Sidak"], ["Witnesses"]
]
COMMANDS = [
    ["leanchecker", "--from-export", "audit.ndjson"],
    ["leanchecker-paranoid", "--from-export", "audit.ndjson"],
    ["lean4lean", "--import", "audit.ndjson"],
    ["nanoda_bin", "allowed.json"],
    ["con-ron", "--verified", "--jobs=6", "audit.ndjson"],
    ["con-leche", "--verified", "--jobs=6", "audit.ndjson"]
]


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def stamp():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def execute(cwd, env, command, target=None, expect_failure=False):
    started = time.monotonic()
    out = (cwd / target).open("wb") if target else subprocess.PIPE
    proc = subprocess.run(command, cwd=cwd, env=env, stdout=out, stderr=subprocess.PIPE)
    if target:
        out.close()
    output = ((proc.stdout or b"") + proc.stderr).decode("utf8", "replace")
    result = {"command": command, "exit": proc.returncode, "messages": output,
              "seconds": round(time.monotonic() - started, 2), "stdout_file": target}
    print(cwd.name, command[0], command[1], proc.returncode, flush=True)
    if not expect_failure:
        require(proc.returncode == 0, result)
    return result


def locations(directory):
    mapping = {}
    for file in sorted(directory.glob("*.lean")):
        code = file.read_text()
        require(not re.search(r"\b(sorry|admit|native_decide|axiom|unsafe|extern)\b", code),
                "Disallowed construct in " + file.name)
        for number, line in enumerate(code.splitlines(), 1):
            match = re.match(r"^theorem (\w+)\b", line)
            if match:
                name = "Audit." + match[1]
                require(name not in mapping, name)
                mapping[name] = (file.name, number)
    return mapping


def examine_export(path, roots, lock):
    names, axioms, targets, count = {0: ""}, [], set(), 0
    with path.open("rb") as raw:
        meta = json.loads(next(raw))["meta"]
        require(meta["lean"]["githash"] == lock["lean_commit"], "Lean commit mismatch")
        for line in raw:
            if line.startswith(b'{"in":'):
                r = json.loads(line)
                part = r.get("str") or r["num"]
                names[r["in"]] = (names[part["pre"]] + "." +
                                  str(part.get("str", part.get("i")))).lstrip(".")
            elif line.startswith(b'{"thm":'):
                count += 1
                key = names[json.loads(line)["thm"]["name"]]
                if key in roots:
                    targets.add(key)
            elif line.startswith(b'{"axiom":'):
                axioms.append(names[json.loads(line)["axiom"]["name"]])
    require(targets == set(roots), sorted(set(roots) - targets))
    require(set(axioms) <= set(AXIOMS), axioms)
    return {"meta": meta, "bytes": path.stat().st_size, "sha256": digest(path),
            "roots_checked_as_theorems": sorted(targets), "axioms": sorted(axioms),
            "theorem_records_in_closure": count}


def compile_tree(cwd, env, lock):
    cwd.mkdir()
    for file in SRC.glob("*.lean"):
        shutil.copyfile(file, cwd / file.name)
    mapping = locations(cwd)

    def chain(modules):
        return [execute(cwd, env, ["lean", "-j2", "-o", m + ".olean", m + ".lean"])
                for m in modules]

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        runs = list(pool.map(chain, GROUPS))
    logs = [item for chain_results in runs for item in chain_results]
    logs.extend(chain(["Recheck"]))
    logs.append(execute(cwd, env, ["lean", "Inventory.lean"], "inventory.ndjson"))
    rows = [json.loads(line) for line in (cwd / "inventory.ndjson").read_text().splitlines()]
    names = [row["name"] for row in rows]
    require(sorted(names) == sorted(mapping) and names, "Source and kernel disagree")
    for row in rows:
        require(set(row["axioms"]) <= set(AXIOMS), row["name"])
    logs.append(execute(cwd, env, ["leanexport", "Recheck", "--", *sorted(names)], "audit.ndjson"))
    report = {"commands": logs, "export": examine_export(cwd / "audit.ndjson", mapping, lock),
              "objects": {p.name: digest(p) for p in cwd.glob("*.olean")},
              "sources": {p.name: digest(p) for p in cwd.glob("*.lean")}}
    save(cwd / "build.json", report)
    return report, sorted(rows, key=lambda row: row["name"])


def controls(root, env):
    samples = [
        ("Squares", "0.895 < viaF f a b", "0.901 < viaF f a b"),
        ("Sidak", "adj 2 (39/1000) > 5/100", "adj 2 (39/1000) < 5/100"),
        ("Scores", "78.755 ≤ (∑ i, y i)/10", "78.756 ≤ (∑ i, y i)/10"),
        ("Witnesses", "curve 10 22 = 808", "curve 10 22 = 809")
    ]

    def run(sample):
        module, old, new = sample
        d = root / ("mutation-" + module)
        d.mkdir()
        file = d / "Changed.lean"
        content = (SRC / (module + ".lean")).read_text()
        require(content.count(old) == 1, old)
        file.write_text(content.replace(old, new))
        test_env = dict(env, LEAN_PATH=str(root / "A") + os.pathsep + env["LEAN_PATH"])
        result = execute(d, test_env, ["lean", "-j2", "Changed.lean"], expect_failure=True)
        require(result["exit"] == 1 and "error:" in result["messages"] and
                re.search("linarith failed|unsolved goals|is false",
                          result["messages"]), result)
        return dict(result, module=module, original=old, alteration=new,
                    expected="Rejected by Lean", actual="Rejected by Lean")

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        return list(pool.map(run, samples))


def challenge(root, env):
    """Change only one proof value reference in an otherwise complete export."""
    target = "Audit.adjIncreases"
    d = root / "bad-proof"
    d.mkdir()
    names = {0: ""}
    path = d / "audit.ndjson"
    with (root / "A/audit.ndjson").open("rb") as src, path.open("wb") as out:
        for line in src:
            if line.startswith(b'{"in":'):
                r = json.loads(line)
                part = r.get("str") or r["num"]
                names[r["in"]] = (names[part["pre"]] + "." +
                                  str(part.get("str", part.get("i")))).lstrip(".")
            elif line.startswith(b'{"thm":'):
                row = json.loads(line)
                entry = row["thm"]
                if names[entry["name"]] == target:
                    old = entry["value"]
                    entry["value"] = entry["type"]
                    out.write(json.dumps(row, separators=(",", ":")).encode("utf8") + b"\n")
                    shutil.copyfileobj(src, out)
                    break
            out.write(line)
        else:
            raise RuntimeError("The checker challenge target was absent")
    reports = inspect(d, env)
    for check in reports:
        if check["command"][0] == "nanoda_bin":
            require(check["exit"] != 0 and "def_eq" in check["messages"], check)
            check["observation"] = "Definitional equality assertion failure during negative control"
        else:
            require(check["exit"] != 0 and target in check["messages"] and
                    "type mismatch" in check["messages"], check)
            if "PANIC" in check["messages"]:
                check["observation"] = "Reported target type mismatch with a diagnostic panic"
                check["messages"] = "\n".join(
                    line for line in check["messages"].splitlines() if "[0x" not in line)
                check["redaction"] = "Stack addresses omitted"
            else:
                check["observation"] = "Rejected the altered target"
    return {"name": target, "old_value": old, "new_value": entry["type"],
            "alteration": "Use theorem statement as its proof", "sha256": digest(path),
            "checks": reports}


def inspect(directory, env):
    cfg = {"export_file_path": "audit.ndjson", "num_threads": 6,
           "stack_size_bytes": 134217728, "permitted_axioms": AXIOMS,
           "unpermitted_axiom_hard_error": True, "nat_extension": True,
           "string_extension": True, "pp_declars": ["Audit.cncMaximaRau"],
           "pp_to_stdout": True, "print_success_message": True}
    save(directory / "allowed.json", cfg)

    def run(command):
        report = execute(directory, env, command, expect_failure=True)
        save(directory / (command[0] + ".json"), report)
        return report

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        return list(pool.map(run, COMMANDS))


def inventory(rows, build, scripts, statuses):
    context = json.loads((SRC / "scope.json").read_text())
    source = locations(SRC)
    result = []
    for row in rows:
        name = row["name"]
        file, line = source[name]
        notes = context.get(name, context[file[:-5]])
        deps = sorted(row["uses"])
        result.append({"name": name, "type": row["type"], "parameters_and_hypotheses": row["binders"],
                       "dependencies": deps, "transitive_axioms": sorted(row["axioms"]),
                       "source": "lean/" + file, "line": line, "paper_scope": notes[0],
                       "outside_proof": notes[1], "status": "Formally Verified"})
    return {"theorems": result, "count": len(result), "allowed_axioms": AXIOMS,
            "source_sha256": build["sources"], "export_sha256": build["export"]["sha256"],
            "checker_exit": {test["command"][0]: test["exit"] for test in statuses},
            "scope_sha256": digest(SRC / "scope.json"),
            "lock_sha256": digest(SRC / "dependencies.json"),
            "replay_script_sha256": scripts, "builds_with_identical_export": 2}


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("output", type=Path, help="Fresh directory outside the repository")
    args.add_argument("--toolchain", type=Path, required=True, help="See PROOF_STATUS.md")
    p = args.parse_args()
    root, tools = p.output.resolve(), p.toolchain.resolve()
    require(not root.is_relative_to(REPO), "Choose an output directory outside the repository")
    root.mkdir(parents=True)
    binaries = tools / "lean-4.37.1-linux/bin"
    mathlib = tools / "mathlib4-4.37.1"
    lock = json.loads((SRC / "dependencies.json").read_text())
    require(digest(mathlib / "lake-manifest.json") == lock["mathlib_manifest_sha256"],
            "Mathlib lock mismatch")
    libs = [mathlib / ".lake/build/lib/lean"]
    libs.extend(tools / "packages" / name["name"] / ".lake/build/lib/lean"
                for name in lock["packages"])
    env = dict(os.environ, LEAN_PATH=os.pathsep.join([".", *map(str, libs)]),
               PATH=str(binaries) + os.pathsep + os.environ["PATH"])
    metadata = {"start_utc": stamp(), "system": list(os.uname())[0:1] + [os.uname().machine],
                "toolchain": lock, "binary_sha256": {},
                "lean_version": execute(root, env, ["lean", "--version"])["messages"].strip()}
    require(lock["lean_commit"] in metadata["lean_version"], metadata["lean_version"])
    for tool in ["lean", "lake", "leanexport", *(c[0] for c in COMMANDS)]:
        metadata["binary_sha256"][tool] = digest(binaries / tool)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        launches = [pool.submit(compile_tree, root / label, env, lock) for label in "AB"]
        (a, rows), (b, again) = [task.result() for task in launches]
        require(a["export"] == b["export"] and rows == again and a["sources"] == b["sources"],
                "Clean trees disagree")
        checks = pool.submit(inspect, root / "A", env)
        altered = pool.submit(challenge, root, env)
        mutants = pool.submit(controls, root, env)
        checks = checks.result()
        mutants = mutants.result()
        altered = altered.result()
    metadata.update({"end_utc": stamp(), "builds": {"A": a, "B": b},
                     "checker_input": "A/audit.ndjson", "checks": checks, "controls": mutants,
                     "altered_export": altered})
    save(root / "replay.json", metadata)
    require(all(test["exit"] == 0 for test in checks), "Checker failure. Inspect replay.json")
    status = inventory(rows, a, digest(Path(__file__)), checks)
    save(root / "proof_status.json", status)
    if (REPO / "proof_status.json").is_file():
        require(status == json.loads((REPO / "proof_status.json").read_text()),
                "Proof inventory differs from the supplied record")
    print(f"Verified {len(rows)} theorem roots in two builds, six positive checks, four source mutations and a six-tool proof challenge.")


if __name__ == "__main__":
    main()
