"""Sample data for the Coveo Technical Support Case Manager POC."""

from datetime import datetime, timedelta

NOW = datetime.now()


def _hours_ago(h):
    return (NOW - timedelta(hours=h)).isoformat()


def _days_ago(d):
    return (NOW - timedelta(days=d)).isoformat()


SAMPLE_CASES = [
    {
        "case_id": "C-1038",
        "customer": "Acme Corp",
        "subject": "Search index rebuild times out after 30 minutes",
        "severity": "P2",
        "status": "resolved",
        "created_at": _days_ago(5),
        "updated_at": _days_ago(1),
        "sla_target_hours": 8,
        "assigned_to": "Niveditha",
        "channel": "email",
        "tags": ["search", "indexing", "timeout"],
        "resolution": "Increased index rebuild timeout config; documented in KB-204.",
    },
    {
        "case_id": "C-1039",
        "customer": "TechStart Ltd",
        "subject": "JavaScript snippet not rendering recommendations widget",
        "severity": "P2",
        "status": "open",
        "created_at": _hours_ago(6),
        "updated_at": _hours_ago(2),
        "sla_target_hours": 8,
        "assigned_to": "Niveditha",
        "channel": "portal",
        "tags": ["javascript", "recommendations", "widget", "CSS"],
    },
    {
        "case_id": "C-1040",
        "customer": "GlobalRetail Inc",
        "subject": "REST API /search endpoint returns 500 on empty query",
        "severity": "P1",
        "status": "escalated",
        "created_at": _hours_ago(3),
        "updated_at": _hours_ago(1),
        "sla_target_hours": 4,
        "assigned_to": "Niveditha",
        "channel": "phone",
        "tags": ["REST API", "search", "500 error", "Python"],
        "escalated_to": "R&D - Search Team",
        "repro_steps": "1. Send POST /search with empty query body\n2. Observe HTTP 500\n3. Logs show NullPointerException in QueryParser",
    },
    {
        "case_id": "C-1041",
        "customer": "FinServ Partners",
        "subject": "CSS styling conflict with Coveo search box in customer portal",
        "severity": "P3",
        "status": "open",
        "created_at": _days_ago(2),
        "updated_at": _days_ago(1),
        "sla_target_hours": 24,
        "assigned_to": "Niveditha",
        "channel": "email",
        "tags": ["CSS", "HTML", "search box", "styling"],
    },
    {
        "case_id": "C-1042",
        "customer": "MedTech Solutions",
        "subject": "Python SDK returns authentication error after token refresh",
        "severity": "P2",
        "status": "open",
        "created_at": _hours_ago(5),
        "updated_at": _hours_ago(3),
        "sla_target_hours": 8,
        "assigned_to": "Niveditha",
        "channel": "portal",
        "tags": ["Python", "SDK", "authentication", "token"],
    },
    {
        "case_id": "C-1043",
        "customer": "EduPlatform Co",
        "subject": "Recommendation model not updating after content push",
        "severity": "P3",
        "status": "open",
        "created_at": _days_ago(1),
        "updated_at": _hours_ago(12),
        "sla_target_hours": 24,
        "assigned_to": "Niveditha",
        "channel": "email",
        "tags": ["AI", "recommendations", "machine learning", "content"],
    },
]

SAMPLE_KB_ARTICLES = [
    {
        "kb_id": "KB-201",
        "title": "Troubleshooting JavaScript widget rendering issues",
        "status": "published",
        "linked_cases": ["C-1022", "C-1031"],
        "created_at": _days_ago(30),
        "tags": ["javascript", "widget", "rendering", "browser"],
    },
    {
        "kb_id": "KB-202",
        "title": "REST API authentication best practices",
        "status": "published",
        "linked_cases": ["C-1015"],
        "created_at": _days_ago(21),
        "tags": ["REST API", "authentication", "Python", "token"],
    },
    {
        "kb_id": "KB-203",
        "title": "CSS integration guide for Coveo search components",
        "status": "draft",
        "linked_cases": [],
        "created_at": _days_ago(3),
        "tags": ["CSS", "HTML", "search", "styling"],
    },
    {
        "kb_id": "KB-204",
        "title": "Fixing search index rebuild timeout",
        "status": "published",
        "linked_cases": ["C-1038"],
        "created_at": _days_ago(1),
        "tags": ["search", "indexing", "timeout", "configuration"],
    },
]
