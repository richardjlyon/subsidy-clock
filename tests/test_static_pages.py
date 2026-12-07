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


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.name)
def test_no_page_names_ref_as_a_source(page):
    """REF left the model at 1.5.0 and the Clock at 1.7.0 (22 Nov 2026):
    wind constraint payments are National Grid's record for 2010-2015 and
    Elexon's from 2016 (Richard, 7 Dec 2026: "deploy REF fix")."""
    import re
    html = page.read_text(encoding="utf-8")
    assert "ref.org.uk" not in html
    assert "Renewable Energy Foundation" not in html
    assert not re.search(r"\bREF\b", html)


CONTACT_FILES = sorted(SITE.glob("*.html")) + sorted(SITE.glob("*.js"))


@pytest.mark.parametrize("path", CONTACT_FILES, ids=lambda p: p.name)
def test_no_page_gives_the_old_fastmail_address(path):
    # Richard, 7 Dec 2026: every contact address is richard@richardlyon.net.
    assert "fastmail" not in path.read_text(encoding="utf-8")


def test_contact_and_error_reports_use_richardlyon_net():
    for name in ("about.html", "share.js"):
        text = (SITE / name).read_text(encoding="utf-8")
        assert "var u = 'richard';" in text
        assert "['richardlyon', 'net'].join('.')" in text


def test_turver_thanks_names_only_what_the_clock_still_uses():
    # Richard, 7 Dec 2026: grid charges come from Ofgem and NESO since 1 Nov 2026;
    # Turver's data gives the named RO stations and the CfD station groupings.
    html = (SITE / "about.html").read_text(encoding="utf-8")
    assert "transmission-charge series" not in html
    assert ("The named-station Renewables Obligation figures and the grouping of contract "
            "phases into stations build on public datasets he reconstructed; each is cited "
            "where it is used.") in html
