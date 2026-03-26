"""R&D escalation workflow logic."""

from datetime import datetime


def escalate_case(cases, case_id, repro_steps, logs=None, target_team="R&D"):
    """Escalate a case to R&D with structured context."""
    for case in cases:
        if case["case_id"] == case_id:
            case["status"] = "escalated"
            case["escalated_to"] = target_team
            case["repro_steps"] = repro_steps
            if logs:
                case["logs"] = logs
            case["escalated_at"] = datetime.now().isoformat()
            case["updated_at"] = datetime.now().isoformat()
            return case
    return None


def get_escalated_cases(cases):
    """Return all currently escalated cases."""
    return [c for c in cases if c["status"] == "escalated"]


def format_escalation_detail(case):
    """Format an escalated case with full R&D context."""
    lines = [
        f"  Case: {case['case_id']} | {case['severity']} | {case['customer']}",
        f"  Subject: {case['subject']}",
        f"  Escalated to: {case.get('escalated_to', 'N/A')}",
        f"  Reproduction Steps:",
    ]
    if "repro_steps" in case:
        for step in case["repro_steps"].split("\n"):
            lines.append(f"    {step}")
    if "logs" in case:
        lines.append(f"  Logs: {case['logs']}")
    return "\n".join(lines)
