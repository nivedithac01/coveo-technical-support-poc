"""Case queue management and lifecycle logic."""

from datetime import datetime


def get_open_cases(cases):
    """Return cases that are open or escalated."""
    return [c for c in cases if c["status"] in ("open", "escalated")]


def get_resolved_cases(cases):
    """Return resolved cases."""
    return [c for c in cases if c["status"] == "resolved"]


def sort_by_sla_urgency(cases):
    """Sort cases by SLA urgency (closest to breach first)."""
    now = datetime.now()

    def sla_remaining(case):
        created = datetime.fromisoformat(case["created_at"])
        target_hours = case["sla_target_hours"]
        deadline = created.replace(
            hour=created.hour + target_hours if created.hour + target_hours < 24 else 23
        )
        # Simple hours-remaining calculation
        elapsed = (now - created).total_seconds() / 3600
        return target_hours - elapsed

    return sorted(cases, key=sla_remaining)


def sort_by_severity(cases):
    """Sort cases by severity (P1 first)."""
    severity_order = {"P1": 0, "P2": 1, "P3": 2, "P4": 3}
    return sorted(cases, key=lambda c: severity_order.get(c["severity"], 99))


def add_case(cases, customer, subject, severity, channel="email"):
    """Add a new support case."""
    max_id = 0
    for c in cases:
        num = int(c["case_id"].split("-")[1])
        if num > max_id:
            max_id = num
    new_id = f"C-{max_id + 1}"
    new_case = {
        "case_id": new_id,
        "customer": customer,
        "subject": subject,
        "severity": severity,
        "status": "open",
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat(),
        "sla_target_hours": {"P1": 4, "P2": 8, "P3": 24, "P4": 48}.get(severity, 24),
        "assigned_to": "Niveditha",
        "channel": channel,
        "tags": [],
    }
    cases.append(new_case)
    return new_case


def resolve_case(cases, case_id, resolution):
    """Resolve a case with a resolution note."""
    for case in cases:
        if case["case_id"] == case_id:
            case["status"] = "resolved"
            case["resolution"] = resolution
            case["updated_at"] = datetime.now().isoformat()
            return case
    return None


def format_case_summary(case):
    """Format a single case for display."""
    sla_label = f"SLA: {case['sla_target_hours']}h"
    status_icon = {
        "open": "[OPEN]",
        "escalated": "[ESC]",
        "resolved": "[DONE]",
    }.get(case["status"], "[???]")
    return (
        f"  {status_icon} {case['case_id']}  {case['severity']}  "
        f"{case['customer']:<20s}  {sla_label}  {case['subject']}"
    )
