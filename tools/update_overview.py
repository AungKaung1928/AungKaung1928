"""Rewrite the README block between the overview markers from a public-repo list.

usage: gh api --paginate "users/<owner>/repos?per_page=100&type=owner" | jq -s 'add' \
         | python3 tools/update_overview.py README.md
Input: JSON list of GitHub repo objects. Forks and private repos are left out (same count as the site's repos.json);
the profile repo counts but is not linked.
Exit 0 and no write when the block is already current.
"""
import json
import sys

START, END = "<!-- overview:start -->", "<!-- overview:end -->"
SHOWN = 6


def block(repos, owner):
    repos = [r for r in repos if not r["fork"] and not r["private"]]
    stars = sum(r["stargazers_count"] for r in repos)
    projects = [r for r in repos if r["name"] != owner]  # the profile repo itself is not a project
    recent = sorted(projects, key=lambda r: r["pushed_at"], reverse=True)[:SHOWN]
    links = " · ".join(f"[{r['name']}]({r['html_url']})" for r in recent)
    return f"{START}\n{len(repos)} public repositories, {stars} stars in total. Most recently pushed: {links}\n{END}"


def main(path):
    repos = json.load(sys.stdin)
    if not repos:
        sys.exit("empty repo list")
    owner = repos[0]["owner"]["login"]
    text = open(path, encoding="utf-8").read()
    i, j = text.index(START), text.index(END) + len(END)
    new = text[:i] + block(repos, owner) + text[j:]
    if new != text:
        open(path, "w", encoding="utf-8").write(new)
        print("updated")


if __name__ == "__main__":
    main(sys.argv[1])
