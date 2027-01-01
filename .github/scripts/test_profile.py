"""Regression tests for links and the chart on the GitHub profile."""

import unittest
from pathlib import Path
from xml.etree import ElementTree

from check_profile import case_paths, check_figure, targets

SAMPLE = [{"slug": "first", "project": "A"}, {"slug": "second", "project": "B"}]


def section(slug, project):
    base = f"https://github.com/Dhruv-Anaylst/{project}"
    return f'<section id="{slug}" data-case="Example"><a href="{base}">Repo</a><a href="{base}/blob/main/example.csv">Data</a></section>'


class TestCases(unittest.TestCase):
    def test_resolve_by_slug_in_any_order(self):
        page = section("second", "B") + section("first", "A")
        self.assertEqual(
            dict(case_paths(page, SAMPLE)), {"A": {"example.csv"}, "B": {"example.csv"}}
        )

    def test_swapped_repositories_do_not_pass(self):
        page = section("first", "B") + section("second", "A")
        with self.assertRaises(ValueError):
            dict(case_paths(page, SAMPLE))

    def test_duplicate_id(self):
        with self.assertRaises(ValueError):
            dict(case_paths(section("first", "A") + section("first", "B"), SAMPLE))

    def test_reject_an_unlisted_owner(self):
        with self.assertRaises(ValueError):
            targets("[source](https://github.com/someone-else/repo)")

    def test_assets_are_present(self):
        paths = targets(Path("README.md").read_text("utf8"))["Dhruv-Anaylst"]
        self.assertTrue(
            {"portfolio/cover.svg", "portfolio/settlement.svg"}.issubset(paths)
        )
        self.assertTrue(all(Path(p).is_file() for p in paths))


class TestFigure(unittest.TestCase):
    def setUp(self):
        self.figure = ElementTree.parse("portfolio/settlement.svg")
        self.rows = [
            {
                "platform_ccy": "USD",
                "movement": f"C{i:02d}",
                "ledger_less_platform_minor": str(n),
            }
            for i, n in enumerate([0, -500, 500, 1800, -1800], 1)
        ]
        self.rows.append({"platform_ccy": "EUR"})

    def test_matching_chart(self):
        check_figure(self.rows, self.figure)

    def test_same_net_wrong_movements(self):
        self.rows[1]["ledger_less_platform_minor"] = "500"
        self.rows[2]["ledger_less_platform_minor"] = "-500"
        with self.assertRaises(ValueError):
            check_figure(self.rows, self.figure)

    def test_stale_bar(self):
        self.figure.find(".//*[@data-movement]/{http://www.w3.org/2000/svg}rect").set(
            "width", "0"
        )
        with self.assertRaises(ValueError):
            check_figure(self.rows, self.figure)
