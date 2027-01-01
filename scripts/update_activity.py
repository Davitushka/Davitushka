#!/usr/bin/env python3
"""Rewrites the <!--START_SECTION:activity--> block in README.md
with the latest public commits of Davitushka."""

import json
import os
import re
import urllib.request

USER = "Davitushka"
README = "README.md"
START = "<!--START_SECTION:activity-->"
END = "<!--END_SECTION:activity-->"
LIMIT = 5
REPO_LIMIT = 6


def api(url):
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "neko-activity-bot",
        },
    )
    token = os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def collect_lines():
    repos = api(f"https://api.github.com/users/{USER}/repos?per_page=100&sort=pushed")
    entries, seen = [], set()
    for repo in repos[:REPO_LIMIT]:
        name, full = repo["name"], repo["full_name"]
        default_branch = repo.get("default_branch") or "master"
        try:
            commits = api(
                f"https://api.github.com/repos/{full}/commits"
                f"?author={USER}&per_page=5&sha={default_branch}"
            )
        except Exception as exc:
            print(f"skip {full}: {exc}")
            continue
        for item in commits:
            sha = item.get("sha", "")[:7]
            if not sha or sha in seen:
                continue
            date = (item.get("commit", {}).get("committer", {}) or {}).get("date", "")
            message = (item.get("commit", {}).get("message") or "").strip().splitlines()
            title = (message[0] if message else "")[:72]
            seen.add(sha)
            entries.append((date, sha, name, full, title))
    entries.sort(reverse=True)
    return [
        f"- `{sha}` — [{name}](https://github.com/{full}) · {title}"
        for _, sha, name, full, title in entries[:LIMIT]
    ]


lines = collect_lines()
if not lines:
    lines = ["- _история пишется… / the story is being written…_"]

block = START + "\n" + "\n".join(lines) + "\n" + END

with open(README, encoding="utf-8") as f:
    text = f.read()

pattern = re.compile(re.escape(START) + r"\n.*?\n" + re.escape(END), re.DOTALL)
if not pattern.search(text):
    print("Markers not found in README.md — nothing to update")
    raise SystemExit(0)

new_text = pattern.sub(lambda _: block, text, count=1)
if new_text == text:
    print("Activity section already up to date")
    raise SystemExit(0)

with open(README, "w", encoding="utf-8") as f:
    f.write(new_text)
print(f"Updated activity section with {len(lines)} commit(s)")
