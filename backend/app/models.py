from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl, field_validator


class CompanyBriefRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    company_name: str = Field(
        ...,
        alias="companyName",
        min_length=2,
        max_length=100,
        description="Company name to search recent news for.",
        examples=["Tesla"],
    )

    @field_validator("company_name")
    @classmethod
    def validate_company_name(cls, value: str) -> str:
        normalized = " ".join(value.strip().split())
        if not any(char.isalnum() for char in normalized):
            raise ValueError("Company name must contain letters or numbers.")
        return normalized


class NewsArticle(BaseModel):
    id: int
    title: str
    source: str
    url: HttpUrl
    published_at: datetime | None = None
    description: str | None = None
    relevance_score: float | None = None


class BriefSectionItem(BaseModel):
    title: str
    summary: str
    related_sources: list[int] = Field(default_factory=list)


class GeneratedBrief(BaseModel):
    company_name: str
    generated_at: datetime
    date_range_days: int
    article_count: int
    executive_summary: list[str]
    key_developments: list[BriefSectionItem]
    business_implications: list[BriefSectionItem]
    recommended_talking_points: list[str]
    sources: list[NewsArticle]
    warnings: list[str] = Field(default_factory=list)


class ErrorDetail(BaseModel):
    code: str
    message: str
    details: dict[str, str] = Field(default_factory=dict)


class ErrorResponse(BaseModel):
    error: ErrorDetail
