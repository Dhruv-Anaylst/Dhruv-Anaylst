"""Verify project links as an anonymous reader. Never use a private GitHub token."""
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse


def public_json(path):
    req = Request("https://api.github.com/repos/Dhruv-Anaylst/" + path,
                  headers={"User-Agent": "portfolio-link-check"})
    with urlopen(req, timeout=25) as response:
        return json.load(response)


def targets(text):
    found = {}
    for link in re.findall(r"\]\((https://[^\s)]+)\)", text):
        url = urlparse(link)
        if url.hostname not in ("github.com", "raw.githubusercontent.com"):
            continue
        owner, repo, *rest = url.path.strip("/").split("/")
        if owner != "Dhruv-Anaylst" or not re.fullmatch("[a-zA-Z0-9_.-]+", repo):
            raise ValueError("Review project ownership")
        paths = found.setdefault(repo, set())
        if url.hostname == "raw.githubusercontent.com":
            rest = ["blob", *rest]
        if rest[:2] in (["tree", "main"], ["blob", "main"]):
            paths.add("/".join(rest[2:]))
        elif rest[:2] == ["actions", "workflows"]:
            paths.add(".github/workflows/" + rest[-1])
        elif rest and rest != ["releases", "latest"]:
            raise ValueError("Unrecognized project link")
    return found


def main():
    projects = targets(Path("README.md").read_text(encoding="utf8"))
    if not projects:
        raise ValueError("No project links found")
    for repo, paths in projects.items():
        result = public_json(f"{repo}/git/trees/main?recursive=1")
        if result["truncated"] or paths - {item["path"] for item in result["tree"]}:
            raise ValueError(f"Check the README paths for {repo}")
    print(f"Verified {len(projects)} public projects and {sum(map(len, projects.values()))} paths.")


if __name__ == "__main__":
    main()
