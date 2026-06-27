from datetime import UTC, datetime
from typing import Any

from pydantic import ValidationError

from app.models import BriefSectionItem, GeneratedBrief, NewsArticle
from app.news_client import NewsClient, NewsClientError


DEFAULT_ARTICLE_LIMIT = 10
DEFAULT_DATE_RANGE_DAYS = 30


class BriefServiceError(Exception):
    pass


def generate_company_brief(
    company_name: str,
    news_client: NewsClient | None = None,
) -> GeneratedBrief:
    client = news_client or NewsClient()

    try:
        raw_articles = client.search_company_news(
            company_name,
            date_range_days=DEFAULT_DATE_RANGE_DAYS,
            article_limit=DEFAULT_ARTICLE_LIMIT,
        )
    except NewsClientError as error:
        raise BriefServiceError(str(error)) from error

    articles = _prepare_articles(raw_articles, company_name)
    warnings = _build_warnings(articles)

    if not articles:
        return GeneratedBrief(
            company_name=company_name,
            generated_at=datetime.now(UTC),
            date_range_days=DEFAULT_DATE_RANGE_DAYS,
            article_count=0,
            executive_summary=[],
            key_developments=[],
            business_implications=[],
            recommended_talking_points=[],
            sources=[],
            warnings=warnings,
        )

    key_developments = _build_key_developments(articles)

    return GeneratedBrief(
        company_name=company_name,
        generated_at=datetime.now(UTC),
        date_range_days=DEFAULT_DATE_RANGE_DAYS,
        article_count=len(articles),
        executive_summary=_build_executive_summary(company_name, articles),
        key_developments=key_developments,
        business_implications=_build_business_implications(company_name, key_developments),
        recommended_talking_points=_build_talking_points(company_name),
        sources=articles,
        warnings=warnings,
    )


def _prepare_articles(
    raw_articles: list[dict[str, Any]],
    company_name: str,
) -> list[NewsArticle]:
    articles: list[NewsArticle] = []
    seen_urls: set[str] = set()

    for raw_article in raw_articles:
        normalized = _normalize_article(raw_article, len(articles), company_name)
        if normalized is None or str(normalized.url) in seen_urls:
            continue

        seen_urls.add(str(normalized.url))
        articles.append(normalized)

    return sorted(
        articles,
        key=lambda article: article.relevance_score or 0,
        reverse=True,
    )[:DEFAULT_ARTICLE_LIMIT]


def _normalize_article(
    raw_article: dict[str, Any],
    article_id: int,
    company_name: str,
) -> NewsArticle | None:
    title = _clean_text(raw_article.get("title"))
    url = _clean_text(raw_article.get("url"))
    source = raw_article.get("source") or {}
    source_name = _clean_text(source.get("name")) or "Unknown source"

    if not title or not url:
        return None

    description = _clean_text(raw_article.get("description"))
    published_at = _parse_datetime(raw_article.get("publishedAt"))

    try:
        return NewsArticle(
            id=article_id,
            title=title,
            source=source_name,
            url=url,
            published_at=published_at,
            description=description,
            relevance_score=_score_article(company_name, title, description, published_at),
        )
    except ValidationError:
        return None


def _score_article(
    company_name: str,
    title: str,
    description: str | None,
    published_at: datetime | None,
) -> float:
    company = company_name.lower()
    title_lower = title.lower()
    description_lower = (description or "").lower()

    score = 0.0
    if company in title_lower:
        score += 4.0
    if company in description_lower:
        score += 2.0
    if description:
        score += 1.0
    if published_at:
        score += 1.0

    return score


def _build_executive_summary(
    company_name: str,
    articles: list[NewsArticle],
) -> list[str]:
    top_sources = ", ".join(article.source for article in articles[:3])
    return [
        (
            f"Recent public news coverage for {company_name} points to "
            f"{len(articles)} relevant development(s) across sources including {top_sources}."
        ),
        (
            "The strongest client conversation themes are the latest reported developments, "
            "their business implications, and how leadership may respond."
        ),
    ]


def _build_key_developments(articles: list[NewsArticle]) -> list[BriefSectionItem]:
    return [
        BriefSectionItem(
            title=article.title,
            summary=article.description or "No article summary was provided by the news source.",
            related_sources=[article.id],
        )
        for article in articles[:3]
    ]


def _build_business_implications(
    company_name: str,
    developments: list[BriefSectionItem],
) -> list[BriefSectionItem]:
    implications: list[BriefSectionItem] = []
    for development in developments:
        implications.append(
            BriefSectionItem(
                title=f"What this may mean for {company_name}",
                summary=(
                    "This development may create a useful opening to discuss strategic priorities, "
                    "operational risks, market positioning, or leadership response."
                ),
                related_sources=development.related_sources,
            )
        )
    return implications


def _build_talking_points(company_name: str) -> list[str]:
    return [
        f"What recent developments are most likely to affect {company_name}'s near-term priorities?",
        "Where could leadership face the biggest execution risks or trade-offs?",
        "Which opportunities could Bain help the client evaluate more deeply?",
    ]


def _build_warnings(articles: list[NewsArticle]) -> list[str]:
    if not articles:
        return ["No recent relevant news articles were found for this company."]
    if len(articles) < 3:
        return ["Only a small number of relevant articles were found, so the brief may be less complete."]
    return []


def _clean_text(value: Any) -> str | None:
    if not isinstance(value, str):
        return None

    normalized = " ".join(value.strip().split())
    return normalized or None


def _parse_datetime(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value:
        return None

    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
