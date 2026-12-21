"""Refresh the marked project list using only public GitHub metadata."""

import json
from pathlib import Path
from urllib.request import Request, urlopen

OWNER = "giraycoskun"
README = Path(__file__).resolve().parents[1] / "README.md"
START = "<!-- recent-projects:start -->"
END = "<!-- recent-projects:end -->"


def repositories():
    page = 1
    while True:
        url = (f"https://api.github.com/users/{OWNER}/repos"
               f"?type=owner&sort=pushed&direction=desc&per_page=100&page={page}")
        with urlopen(Request(url, headers={"User-Agent": "profile-refresh"}), timeout=20) as response:
            batch = json.load(response)
        yield from batch
        if len(batch) < 100:
            return
        page += 1


def refresh(markdown, repos):
    if markdown.count(START) != 1 or markdown.count(END) != 1 or markdown.index(START) > markdown.index(END):
        raise ValueError("Expected one ordered pair of recent-projects markers")

    links = []
    for repo in repos:
        name = repo["name"]
        if (repo["private"] or repo["fork"] or repo["archived"] or repo["disabled"]
                or name.lower() == OWNER or not repo["pushed_at"]
                or repo["owner"]["login"].lower() != OWNER):
            continue
        links.append(f"[{name}](https://github.com/{OWNER}/{name})")
        if len(links) == 5:
            break
    if not links:
        raise ValueError("No eligible projects returned. Keeping the existing README.")

    before, _, rest = markdown.partition(START)
    after = rest.partition(END)[2]
    return before + START + "\n\n" + " · ".join(links) + "\n\n" + END + after


if __name__ == "__main__":
    original = README.read_text(encoding="utf-8")
    updated = refresh(original, repositories())
    if updated != original:
        README.write_text(updated, encoding="utf-8")
