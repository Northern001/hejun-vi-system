# -*- coding: utf-8 -*-
"""Publish the VI package to GitHub (Northern001) via the Git Data API."""
import base64
import json
import os
import subprocess
import sys
import urllib.request
import urllib.error

TOKEN = None
out = subprocess.run(["git", "credential", "fill"],
                     input="protocol=https\nhost=github.com\n\n",
                     capture_output=True, text=True)
for line in out.stdout.splitlines():
    if line.startswith("password="):
        TOKEN = line.split("=", 1)[1].strip()
assert TOKEN, "no token from git credential fill"

OWNER = "Northern001"
REPO = sys.argv[1] if len(sys.argv) > 1 else "hejun-vi-system"
ROOT = sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(os.path.abspath(__file__))
DESC = ("Corporate brand VI system for Hejun Consulting: two logo directions, 6-item basic "
        "system, 8-item application system, 16-page PDF guidelines manual, SVG/PNG/PSD "
        "sources, fully parametric and regenerable.")
API = "https://api.github.com"
SKIP = ('_tmp', '.venv', '__pycache__', 'probe_out')


def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header("Authorization", "Bearer " + TOKEN)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("User-Agent", "Qoder-Publisher")
    if data:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode() or "{}")


def main():
    s, d = call("POST", "/user/repos", {"name": REPO, "public": True,
                                        "auto_init": False, "description": DESC})
    print("create repo:", s, d.get("full_name") if s == 201 else d.get("message"))
    if s not in (201, 422):
        sys.exit(1)

    s, d = call("GET", "/repos/%s/%s/git/ref/heads/main" % (OWNER, REPO))
    if s in (404, 409):
        s, d = call("PUT", "/repos/%s/%s/contents/README.md" % (OWNER, REPO), {
            "message": "init", "content": base64.b64encode(b"# init\n").decode()})
        print("init:", s, d.get("message", ""))
        s, d = call("GET", "/repos/%s/%s/git/ref/heads/main" % (OWNER, REPO))
    if s == 404:
        s, d = call("GET", "/repos/%s/%s/git/ref/heads/master" % (OWNER, REPO))
    if "object" not in d:
        print("ref lookup failed:", s, json.dumps(d)[:400])
        sys.exit(1)
    base_sha = d["object"]["sha"]
    s, base_commit = call("GET", "/repos/%s/%s/git/commits/%s" % (OWNER, REPO, base_sha))
    base_tree = base_commit.get("tree", {}).get("sha")
    print("base commit:", base_sha[:10], "tree:", base_tree[:10] if base_tree else None)

    entries = []
    n = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [x for x in dirnames if x not in SKIP]
        for fn in sorted(filenames):
            if fn.startswith('_tmp'):
                continue
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, ROOT).replace(os.sep, '/')
            with open(full, 'rb') as fh:
                blob = base64.b64encode(fh.read()).decode()
            s, bd = call("POST", "/repos/%s/%s/git/blobs" % (OWNER, REPO),
                         {"content": blob, "encoding": "base64"})
            if s != 201:
                print("blob FAIL", rel, s, bd.get("message"))
                continue
            entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": bd["sha"]})
            n += 1
    print("blobs uploaded:", n)

    s, td = call("POST", "/repos/%s/%s/git/trees" % (OWNER, REPO),
                 {"base_tree": base_tree, "tree": entries})
    if s != 201:
        print("tree FAIL", s, td.get("message"))
        sys.exit(1)
    s, cd = call("POST", "/repos/%s/%s/git/commits" % (OWNER, REPO), {
        "message": "Hejun VI system v1.0: logos, basic + application systems, manual, sources",
        "tree": td["sha"], "parents": [base_sha]})
    if s != 201:
        print("commit FAIL", s, cd.get("message"))
        sys.exit(1)
    s, rd = call("PATCH", "/repos/%s/%s/git/refs/heads/main" % (OWNER, REPO),
                 {"sha": cd["sha"]})
    print("ref update:", s)
    print("URL: https://github.com/%s/%s" % (OWNER, REPO))


if __name__ == '__main__':
    main()
