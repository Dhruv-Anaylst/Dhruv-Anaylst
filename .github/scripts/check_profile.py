"""Verify project links as an anonymous reader. Never use a private GitHub token."""

import csv
import json
import re
from html.parser import HTMLParser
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


class Cases(HTMLParser):
    """Associate each interactive link with the project that contains it."""

    def __init__(self):
        super().__init__()
        self.current = None
        self.links = {}

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == "section" and "data-case" in fields:
            key = fields.get("id")
            if not key or key in self.links or self.current is not None:
                raise ValueError("Missing, duplicate or nested project ID")
            self.current = key
            self.links[key] = []
        if tag == "a" and self.current:
            url = fields.get("href", "")
            if url.startswith("https://github.com/"):
                self.links[self.current].append(url)

    def handle_endtag(self, tag):
        if tag == "section":
            self.current = None


def case_paths(html, entries):
    parser = Cases()
    parser.feed(html)
    parser.close()
    expected = {entry["slug"]: entry["project"] for entry in entries}
    if len(expected) != len(entries) or parser.links.keys() != expected.keys():
        raise ValueError("Check the published project IDs")
    for slug, repo in expected.items():
        links = parser.links[slug]
        root = f"https://github.com/Dhruv-Anaylst/{repo}"
        if links.count(root) != 1 or any(
            link != root and not link.startswith(root + "/") for link in links
        ):
            raise ValueError(f"Check repository links for {slug}")
        yield repo, targets(" ".join(f"[link]({url})" for url in links))[repo]


def check_figure(records, graphic):
    expected = {}
    for row in records:
        if row["platform_ccy"] != "USD":
            continue
        amount = int(row["ledger_less_platform_minor"])
        if amount:
            if row["movement"] in expected:
                raise ValueError("Duplicate movement")
            expected[row["movement"]] = amount
    drawn = list(graphic.iterfind(".//*[@data-movement]"))
    actual = {row.get("data-movement"): int(row.get("data-usd")) * 100 for row in drawn}
    if (
        expected != actual
        or len(drawn) != len(actual)
        or sum(actual.values()) != 0
        or sum(map(abs, actual.values())) != 4600
    ):
        raise ValueError("Recheck the USD reconciliation figure")
    for row in drawn:
        value = int(row.get("data-usd"))
        label = ("+" if value > 0 else "−") + f"${abs(value)}"
        bar = row.find("{http://www.w3.org/2000/svg}rect")
        if (
            label not in list(row.itertext())
            or bar is None
            or int(bar.get("width")) != abs(value) * 14
        ):
            raise ValueError("Recheck the amount label and bar length")


def check_showcase(entries, book):
    address = "https://dhruvagnihotri.cv/projects/"
    if address not in Path("README.md").read_text(encoding="utf8"):
        raise ValueError("Missing live portfolio link")
    html = fetch(address).decode("utf8")
    if f'<link rel="canonical" href="{address}">' not in html:
        raise ValueError("The projects route returned an unexpected page")
    live_paths = dict(case_paths(html, entries))
    if fetch(address + book.name) != book.read_bytes():
        raise ValueError("The live download differs from the GitHub casebook")
    if not fetch("https://dhruvagnihotri.cv/resume.pdf").startswith(b"%PDF-"):
        raise ValueError("Check the resume download")
    print("Verified the public portfolio, casebook and resume.")
    return live_paths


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
    live_paths = check_showcase(entries, book)
    ledger = "https://raw.githubusercontent.com/Dhruv-Anaylst/Cybersecurity-Audit-Portfolio/main/14-Payment-Reconciliation/results.csv"
    records = csv.DictReader(fetch(ledger).decode("utf-8-sig").splitlines())
    check_figure(records, ElementTree.parse("portfolio/settlement.svg"))
    for repo, paths in projects.items():
        paths.update(sources[repo])
        paths.update(live_paths[repo])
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
