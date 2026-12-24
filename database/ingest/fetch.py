#!/usr/bin/env python3
"""
Clone each source in sources.toml into .cache/sources/<name> at its pinned SHA.

Usage:
    python fetch.py            # fetch anything missing or at the wrong SHA
    python fetch.py --check    # report only; exit 1 if anything is off

Pure stdlib (Python 3.10 has no tomllib); sources.toml is deliberately simple:
[[source]] tables with key = "value" lines.
"""
import os, re, subprocess, sys

HERE  = os.path.dirname(os.path.abspath(__file__))
ROOT  = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(ROOT, ".cache", "sources")
TOML  = os.path.join(HERE, "sources.toml")


def read_sources(path=TOML):
    sources, cur = [], None
    for line in open(path, encoding="utf-8"):
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        if line == "[[source]]":
            cur = {}
            sources.append(cur)
            continue
        m = re.match(r'^(\w+)\s*=\s*"(.*)"$', line)
        if not m or cur is None:
            raise ValueError(f"unexpected line in sources.toml: {line!r}")
        cur[m.group(1)] = m.group(2)
    for s in sources:
        for k in ("name", "repo", "sha"):
            if k not in s:
                raise ValueError(f"source missing {k}: {s}")
    return sources


def git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True,
                          capture_output=True, text=True).stdout.strip()


def head_sha(path):
    try:
        return git("rev-parse", "HEAD", cwd=path)
    except Exception:
        return None


def fetch(source, check_only=False):
    dest = os.path.join(CACHE, source["name"])
    have = head_sha(dest) if os.path.isdir(dest) else None
    if have == source["sha"]:
        print(f"ok       {source['name']} @ {have[:12]}")
        return True
    if check_only:
        print(f"MISMATCH {source['name']}: have {have and have[:12]}, want {source['sha'][:12]}")
        return False
    os.makedirs(CACHE, exist_ok=True)
    if not os.path.isdir(dest):
        print(f"clone    {source['name']}")
        git("clone", "--quiet", "--filter=blob:none", source["repo"], dest)
    print(f"checkout {source['name']} @ {source['sha'][:12]}")
    try:
        git("checkout", "--quiet", source["sha"], cwd=dest)
    except subprocess.CalledProcessError:
        git("fetch", "--quiet", "origin", source["sha"], cwd=dest)
        git("checkout", "--quiet", source["sha"], cwd=dest)
    return head_sha(dest) == source["sha"]


def main(argv):
    check = "--check" in argv
    ok = all([fetch(s, check) for s in read_sources()])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main(sys.argv[1:])
