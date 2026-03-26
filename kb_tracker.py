"""Knowledge base article tracking and gap detection."""


def get_published_articles(articles):
    """Return published KB articles."""
    return [a for a in articles if a["status"] == "published"]


def get_draft_articles(articles):
    """Return draft KB articles."""
    return [a for a in articles if a["status"] == "draft"]


def find_documentation_gaps(cases, articles):
    """Find case tags that have no corresponding KB article."""
    documented_tags = set()
    for article in articles:
        for tag in article.get("tags", []):
            documented_tags.add(tag.lower())

    gap_tags = {}
    for case in cases:
        for tag in case.get("tags", []):
            if tag.lower() not in documented_tags:
                gap_tags[tag] = gap_tags.get(tag, 0) + 1

    return sorted(gap_tags.items(), key=lambda x: x[1], reverse=True)


def create_kb_stub(articles, title, linked_case_id=None, tags=None):
    """Create a new KB article stub."""
    from datetime import datetime

    max_id = 0
    for a in articles:
        num = int(a["kb_id"].split("-")[1])
        if num > max_id:
            max_id = num
    new_id = f"KB-{max_id + 1}"
    new_article = {
        "kb_id": new_id,
        "title": title,
        "status": "draft",
        "linked_cases": [linked_case_id] if linked_case_id else [],
        "created_at": datetime.now().isoformat(),
        "tags": tags or [],
    }
    articles.append(new_article)
    return new_article


def format_article_summary(article):
    """Format a single KB article for display."""
    status_icon = "[PUB]" if article["status"] == "published" else "[DFT]"
    linked = len(article.get("linked_cases", []))
    return f"  {status_icon} {article['kb_id']}  {article['title']}  (linked cases: {linked})"
