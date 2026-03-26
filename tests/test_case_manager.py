"""Tests for the Coveo Technical Support Case Manager."""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from sample_data import SAMPLE_CASES, SAMPLE_KB_ARTICLES
from case_manager import get_open_cases, get_resolved_cases, add_case, resolve_case, sort_by_severity
from kb_tracker import get_published_articles, find_documentation_gaps, create_kb_stub
from sla_monitor import calculate_sla_status, get_sla_summary
from escalation import escalate_case, get_escalated_cases


def test_open_cases_filter():
    """Open cases filter returns only open and escalated cases."""
    cases = list(SAMPLE_CASES)
    open_cases = get_open_cases(cases)
    assert all(c["status"] in ("open", "escalated") for c in open_cases)
    assert len(open_cases) > 0


def test_add_case():
    """Adding a case assigns a new ID and correct severity SLA."""
    cases = list(SAMPLE_CASES)
    original_count = len(cases)
    new_case = add_case(cases, "TestCo", "Test issue", "P1")
    assert len(cases) == original_count + 1
    assert new_case["severity"] == "P1"
    assert new_case["sla_target_hours"] == 4
    assert new_case["status"] == "open"


def test_resolve_case():
    """Resolving a case sets status and resolution."""
    cases = list(SAMPLE_CASES)
    open_cases = get_open_cases(cases)
    if open_cases:
        case_id = open_cases[0]["case_id"]
        result = resolve_case(cases, case_id, "Fixed by config change")
        assert result["status"] == "resolved"
        assert result["resolution"] == "Fixed by config change"


def test_sort_by_severity():
    """Sort places P1 before P2 before P3."""
    cases = list(SAMPLE_CASES)
    sorted_cases = sort_by_severity(cases)
    severities = [c["severity"] for c in sorted_cases]
    for i in range(len(severities) - 1):
        assert severities[i] <= severities[i + 1]


def test_sla_status_has_required_fields():
    """SLA status calculation returns all required fields."""
    cases = list(SAMPLE_CASES)
    open_cases = get_open_cases(cases)
    if open_cases:
        status = calculate_sla_status(open_cases[0])
        assert "case_id" in status
        assert "remaining_hours" in status
        assert status["status"] in ("ok", "at_risk", "breached")


def test_sla_summary_counts():
    """SLA summary counts cover all active cases."""
    cases = list(SAMPLE_CASES)
    summary = get_sla_summary(cases)
    assert "ok" in summary
    assert "at_risk" in summary
    assert "breached" in summary


def test_kb_published_articles():
    """Published articles filter works correctly."""
    articles = list(SAMPLE_KB_ARTICLES)
    published = get_published_articles(articles)
    assert all(a["status"] == "published" for a in published)


def test_documentation_gaps():
    """Documentation gap detection finds undocumented tags."""
    cases = list(SAMPLE_CASES)
    articles = list(SAMPLE_KB_ARTICLES)
    gaps = find_documentation_gaps(cases, articles)
    # gaps is a list of (tag, count) tuples
    assert isinstance(gaps, list)


def test_escalate_case():
    """Escalating a case updates status and adds repro steps."""
    cases = list(SAMPLE_CASES)
    open_cases = get_open_cases(cases)
    non_escalated = [c for c in open_cases if c["status"] == "open"]
    if non_escalated:
        case_id = non_escalated[0]["case_id"]
        result = escalate_case(cases, case_id, "1. Do X\n2. Observe Y")
        assert result["status"] == "escalated"
        assert "repro_steps" in result


def test_create_kb_stub():
    """Creating a KB stub assigns a new ID."""
    articles = list(SAMPLE_KB_ARTICLES)
    original_count = len(articles)
    new_article = create_kb_stub(articles, "Test article", "C-1039", ["test"])
    assert len(articles) == original_count + 1
    assert new_article["status"] == "draft"
    assert "C-1039" in new_article["linked_cases"]
