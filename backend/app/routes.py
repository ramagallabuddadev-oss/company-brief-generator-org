from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.models import CompanyBriefRequest, ErrorDetail, ErrorResponse, GeneratedBrief
from app.services import BriefServiceError, generate_company_brief


router = APIRouter()


@router.get("/health")
def health_check() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "company-brief-api",
    }


@router.post(
    "/api/brief",
    response_model=GeneratedBrief,
    responses={
        502: {"model": ErrorResponse},
    },
)
def create_company_brief(request: CompanyBriefRequest) -> GeneratedBrief | JSONResponse:
    try:
        return generate_company_brief(request.company_name)
    except BriefServiceError as error:
        error_response = ErrorResponse(
            error=ErrorDetail(
                code="NEWS_PROVIDER_UNAVAILABLE",
                message="News sources are temporarily unavailable. Please try again.",
                details={"reason": str(error)},
            )
        )
        return JSONResponse(
            status_code=status.HTTP_502_BAD_GATEWAY,
            content=error_response.model_dump(),
        )
