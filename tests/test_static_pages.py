"""The hand-written pages say what the Clock now counts.

Since 22 Nov 2026 the Clock counts every line as The Price of Climate Policy
(Report No. 2) does, which includes carbon charges and grid costs, so the
tagline is climate policy through the electricity bill, not renewable support,
and the About page says the Clock is the live edition of that report
(Richard, 6 Dec 2026).
"""
from pathlib import Path

import pytest

SITE = Path(__file__).resolve().parent.parent / "site"
PAGES = sorted(SITE.glob("*.html"))


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.name)
def test_no_page_calls_the_clock_renewable_support(page):
    assert "renewable electricity support" not in page.read_text(encoding="utf-8")


def test_about_page_names_report_no_2_and_its_series():
    html = (SITE / "about.html").read_text(encoding="utf-8")
    assert "richardlyon.net/research/price-of-climate-policy/" in html
    assert "Report No.&nbsp;2" in html
    assert "richardlyon.net/programmes/affordable-energy/" in html
