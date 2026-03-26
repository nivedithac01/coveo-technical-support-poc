#!/usr/bin/env python3
"""Coveo Technical Support Case Manager — CLI entry point.

A Python CLI tool for managing technical support operations:
case queue management, knowledge base tracking, R&D escalation,
SLA monitoring, and daily Scrum-ready reports.
"""

import argparse
import sys

from sample_data import SAMPLE_CASES, SAMPLE_KB_ARTICLES
from case_manager import (
    get_open_cases,
    get_resolved_cases,
    sort_by_severity,
    add_case,
    resolve_case,
    format_case_summary,
)
from kb_tracker import (
    get_published_articles,
    get_draft_articles,
    find_documentation_gaps,
    create_kb_stub,
    format_article_summary,
)
from escalation import (
    escalate_case,
    get_escalated_cases,
    format_escalation_detail,
)
from sla_monitor import (
    get_sla_dashboard,
    format_sla_line,
    get_sla_summary,
)


def cmd_queue(args):
    """Display the support case queue."""
    cases = list(SAMPLE_CASES)
    if args.status == "open":
        filtered = get_open_cases(cases)
    elif args.status == "resolved":
        filtered = get_resolved_cases(cases)
    else:
        filtered = cases

    if args.sort == "severity":
        filtered = sort_by_severity(filtered)

    print(f"\n{'='*80}")
    print(f"  SUPPORT CASE QUEUE  ({len(filtered)} cases)")
    print(f"{'='*80}")
    for case in filtered:
        print(format_case_summary(case))
    print()


def cmd_add(args):
    """Add a new support case."""
    cases = list(SAMPLE_CASES)
    new_case = add_case(cases, args.customer, args.subject, args.severity, args.channel)
    print(f"\n  Created case: {new_case['case_id']}")
    print(f"  Customer: {new_case['customer']}")
    print(f"  Subject: {new_case['subject']}")
    print(f"  Severity: {new_case['severity']} (SLA: {new_case['sla_target_hours']}h)")
    print()


def cmd_escalate(args):
    """Escalate a case to R&D."""
    cases = list(SAMPLE_CASES)
    result = escalate_case(cases, args.case_id, args.repro_steps, args.logs)
    if result:
        print(f"\n  Escalated {args.case_id} to R&D")
        print(format_escalation_detail(result))
    else:
        print(f"\n  Case {args.case_id} not found.")
    print()


def cmd_sla(args):
    """Display SLA compliance dashboard."""
    cases = list(SAMPLE_CASES)
    dashboard = get_sla_dashboard(cases)
    summary = get_sla_summary(cases)

    print(f"\n{'='*80}")
    print(f"  SLA COMPLIANCE DASHBOARD")
    print(f"  OK: {summary['ok']}  |  At Risk: {summary['at_risk']}  |  Breached: {summary['breached']}")
    print(f"{'='*80}")
    for entry in dashboard:
        print(format_sla_line(entry))
    print()


def cmd_kb(args):
    """Knowledge base article operations."""
    articles = list(SAMPLE_KB_ARTICLES)
    cases = list(SAMPLE_CASES)

    if args.action == "list":
        published = get_published_articles(articles)
        drafts = get_draft_articles(articles)
        print(f"\n{'='*80}")
        print(f"  KNOWLEDGE BASE  ({len(published)} published, {len(drafts)} drafts)")
        print(f"{'='*80}")
        for a in published:
            print(format_article_summary(a))
        if drafts:
            print("\n  --- Drafts ---")
            for a in drafts:
                print(format_article_summary(a))
        print()

    elif args.action == "gaps":
        gaps = find_documentation_gaps(cases, articles)
        print(f"\n{'='*80}")
        print(f"  DOCUMENTATION GAPS  ({len(gaps)} undocumented tags)")
        print(f"{'='*80}")
        for tag, count in gaps:
            print(f"  - {tag} ({count} cases)")
        print()

    elif args.action == "create":
        new_article = create_kb_stub(articles, args.title, args.case_id, [])
        print(f"\n  Created KB stub: {new_article['kb_id']} — {new_article['title']}")
        print()


def cmd_scrum_report(args):
    """Generate daily Scrum-ready support report."""
    cases = list(SAMPLE_CASES)
    articles = list(SAMPLE_KB_ARTICLES)

    open_cases = get_open_cases(cases)
    escalated = get_escalated_cases(cases)
    resolved = get_resolved_cases(cases)
    sla_summary = get_sla_summary(cases)
    gaps = find_documentation_gaps(cases, articles)

    print(f"\n{'='*80}")
    print(f"  DAILY SCRUM REPORT — Technical Support")
    print(f"{'='*80}")
    print(f"\n  Open Cases: {len(open_cases)}")
    print(f"  Escalated to R&D: {len(escalated)}")
    print(f"  Resolved: {len(resolved)}")
    print(f"\n  SLA Status: {sla_summary['ok']} OK | {sla_summary['at_risk']} At Risk | {sla_summary['breached']} Breached")

    if escalated:
        print(f"\n  --- Active Escalations ---")
        for case in escalated:
            print(f"    {case['case_id']} ({case['severity']}) — {case['subject']}")
            print(f"      Escalated to: {case.get('escalated_to', 'N/A')}")

    if gaps:
        print(f"\n  --- KB Gaps (top 3) ---")
        for tag, count in gaps[:3]:
            print(f"    - {tag} ({count} open cases)")

    print(f"\n  --- Priority Queue ---")
    for case in sort_by_severity(open_cases)[:5]:
        print(format_case_summary(case))
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Coveo Technical Support Case Manager"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # queue
    queue_parser = subparsers.add_parser("queue", help="View support case queue")
    queue_parser.add_argument("--sort", choices=["severity", "sla"], default="severity")
    queue_parser.add_argument("--status", choices=["open", "resolved", "all"], default="open")

    # add
    add_parser = subparsers.add_parser("add", help="Add a new support case")
    add_parser.add_argument("--customer", required=True)
    add_parser.add_argument("--subject", required=True)
    add_parser.add_argument("--severity", choices=["P1", "P2", "P3", "P4"], default="P3")
    add_parser.add_argument("--channel", default="email")

    # escalate
    esc_parser = subparsers.add_parser("escalate", help="Escalate case to R&D")
    esc_parser.add_argument("--case-id", required=True)
    esc_parser.add_argument("--repro-steps", required=True)
    esc_parser.add_argument("--logs", default=None)

    # sla
    subparsers.add_parser("sla", help="SLA compliance dashboard")

    # kb
    kb_parser = subparsers.add_parser("kb", help="Knowledge base operations")
    kb_parser.add_argument("--action", choices=["list", "gaps", "create"], default="list")
    kb_parser.add_argument("--title", default=None)
    kb_parser.add_argument("--case-id", default=None)

    # scrum-report
    subparsers.add_parser("scrum-report", help="Daily Scrum support report")

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    commands = {
        "queue": cmd_queue,
        "add": cmd_add,
        "escalate": cmd_escalate,
        "sla": cmd_sla,
        "kb": cmd_kb,
        "scrum-report": cmd_scrum_report,
    }
    commands[args.command](args)


if __name__ == "__main__":
    main()
