import os
from datetime import UTC, datetime, timedelta
from typing import Any

import httpx


class NewsClientError(Exception):
    pass


class NewsClient:
    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout_seconds: float = 10.0,
    ) -> None:
        self.api_key = api_key or os.getenv("NEWS_API_KEY")
        self.base_url = base_url or os.getenv(
            "NEWS_API_BASE_URL",
            "https://newsapi.org/v2/everything",
        )
        self.timeout_seconds = timeout_seconds

    def search_company_news(
        self,
        company_name: str,
        *,
        date_range_days: int = 30,
        article_limit: int = 10,
    ) -> list[dict[str, Any]]:
        if not self.api_key:
            raise NewsClientError("NEWS_API_KEY is not configured.")

        from_date = datetime.now(UTC) - timedelta(days=date_range_days)
        params = {
            "q": company_name,
            "language": "en",
            "sortBy": "relevancy",
            "from": from_date.date().isoformat(),
            "pageSize": article_limit,
            "apiKey": self.api_key,
        }

        try:
            response = httpx.get(
                self.base_url,
                params=params,
                timeout=self.timeout_seconds,
            )
            response.raise_for_status()
        except httpx.HTTPStatusError as error:
            raise NewsClientError(
                f"News provider returned HTTP {error.response.status_code}."
            ) from error
        except httpx.HTTPError as error:
            raise NewsClientError("News provider request failed.") from error

        payload = response.json()
        if payload.get("status") != "ok":
            message = payload.get("message", "News provider returned an error.")
            raise NewsClientError(message)

        articles = payload.get("articles", [])
        if not isinstance(articles, list):
            raise NewsClientError("News provider returned an invalid article list.")

        return articles
