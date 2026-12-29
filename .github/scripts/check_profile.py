"""Verify project links as an anonymous reader. Never use a private GitHub token."""

import json
import re
from pathlib import Path
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from xml.etree import ElementTree


def fetch(url):
    req = Request(
        url,
        headers={"User-Agent": "portfolio-link-check"},
    )
    for attempt in range(3):
        try:
            with urlopen(req, timeout=25) as response:
                return response.read()
        except (HTTPError, URLError, TimeoutError) as exc:
            if attempt == 2 or (isinstance(exc, HTTPError) and exc.code < 500):
                raise
            sleep(2**attempt)


def public_json(path):
    return json.loads(fetch("https://api.github.com/repos/Dhruv-Anaylst/" + path))


def check_showcase(projects, book):
    address = "https://dhruvagnihotri.cv/projects/"
    if address not in Path("README.md").read_text(encoding="utf8"):
        raise ValueError("Missing live portfolio link")
    html = fetch(address).decode("utf8")
    if f'<link rel="canonical" href="{address}">' not in html:
        raise ValueError("The projects route returned an unexpected page")
    linked = set(
        re.findall(r'href="https://github.com/Dhruv-Anaylst/([a-zA-Z0-9_.-]+)"', html)
    )
    if linked != projects or html.count("<section data-case=") != len(projects):
        raise ValueError("The live case studies and GitHub project index differ")
    if fetch(address + book.name) != book.read_bytes():
        raise ValueError("The live download differs from the GitHub casebook")
    print("Verified the public portfolio and its downloadable PDF.")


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
        elif rest and rest != ["archive", "refs", "heads", "main.zip"]:
            raise ValueError("Unrecognized project link")
    return found


def main():
    projects = targets(Path("README.md").read_text(encoding="utf8"))
    local = projects.pop("Dhruv-Anaylst", set())
    book = Path("portfolio/Dhruv-Agnihotri-Projects.pdf")
    if book.as_posix() not in local or any(not Path(name).is_file() for name in local):
        raise ValueError("Check the links to the PDF casebook and cover")
    if not book.read_bytes().startswith(b"%PDF-"):
        raise ValueError("Invalid casebook")
    ElementTree.parse("portfolio/cover.svg")
    entries = json.loads(Path("portfolio/sources.json").read_text(encoding="utf8"))
    sources = {case["project"]: case["sources"] for case in entries}
    if not projects or len(sources) != len(entries) or set(sources) != set(projects):
        raise ValueError("Check that the public project list and the casebook agree")
    check_showcase(set(projects), book)
    for repo, paths in projects.items():
        paths.update(sources[repo])
        result = public_json(f"{repo}/git/trees/main?recursive=1")
        tree = {item["path"]: item["sha"] for item in result["tree"]}
        if result["truncated"] or paths - tree.keys():
            raise ValueError(f"Check the project paths for {repo}")
        for name, expected in sources[repo].items():
            if expected and tree[name] != expected:
                raise ValueError(
                    f"Review the published case against the updated {repo}/{name}"
                )
    print(
        f"Verified {len(projects)} public projects and {sum(map(len, projects.values()))} project paths."
    )


if __name__ == "__main__":
    main()
