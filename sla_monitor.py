"""SLA compliance monitoring and breach detection."""

from datetime import datetime


def calculate_sla_status(case):
    """Calculate SLA status for a single case.

    Returns a dict with:
      - elapsed_hours: hours since case was created
      - target_hours: SLA target
      - remaining_hours: hours until SLA breach (negative = breached)
      - status: 'ok', 'at_risk', or 'breached'
    """
    now = datetime.now()
    created = datetime.fromisoformat(case["created_at"])
    elapsed = (now - created).total_seconds() / 3600
    target = case["sla_target_hours"]
    remaining = target - elapsed

    if remaining < 0:
        status = "breached"
    elif remaining < target * 0.25:
        status = "at_risk"
    else:
        status = "ok"

    return {
        "case_id": case["case_id"],
        "severity": case["severity"],
        "customer": case["customer"],
        "elapsed_hours": round(elapsed, 1),
        "target_hours": target,
        "remaining_hours": round(remaining, 1),
        "status": status,
    }


def get_sla_dashboard(cases):
    """Generate SLA dashboard for all open/escalated cases."""
    active = [c for c in cases if c["status"] in ("open", "escalated")]
    return [calculate_sla_status(c) for c in active]


def format_sla_line(sla_info):
    """Format a single SLA entry for display."""
    icon = {
        "ok": "[OK]",
        "at_risk": "[RISK]",
        "breached": "[BREACH]",
    }.get(sla_info["status"], "[???]")

    remaining = sla_info["remaining_hours"]
    remaining_str = f"{remaining:+.1f}h" if remaining < 0 else f"{remaining:.1f}h left"

    return (
        f"  {icon} {sla_info['case_id']}  {sla_info['severity']}  "
        f"{sla_info['customer']:<20s}  {remaining_str}  "
        f"(target: {sla_info['target_hours']}h)"
    )


def get_sla_summary(cases):
    """Return summary counts: ok, at_risk, breached."""
    dashboard = get_sla_dashboard(cases)
    counts = {"ok": 0, "at_risk": 0, "breached": 0}
    for entry in dashboard:
        counts[entry["status"]] = counts.get(entry["status"], 0) + 1
    return counts
