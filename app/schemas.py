"""Request/response models for the skin analysis API."""

from typing import Any, Optional

from pydantic import BaseModel, Field


class SkinAnalysisRequest(BaseModel):
    image_base64: str = Field(
        ...,
        description=(
            "The user's face image as a base64-encoded string. May be a raw "
            "base64 string or a full data URI (data:image/...;base64,...)."
        ),
    )
    model: Optional[str] = Field(
        default=None,
        description=(
            "Model to route through OpenRouter, e.g. 'openai/gpt-4o'. If "
            "`provider` is also given it is combined as '{provider}/{model}'. "
            "Falls back to the server default when omitted."
        ),
    )
    provider: Optional[str] = Field(
        default=None,
        description=(
            "Optional OpenRouter provider/namespace prefix, e.g. 'openai', "
            "'anthropic', 'google'. Combined with `model` as '{provider}/{model}'."
        ),
    )
    image_mime_type: str = Field(
        default="image/jpeg",
        description="MIME type used when wrapping a raw base64 string into a data URI.",
    )
    prompt: Optional[str] = Field(
        default=None,
        description=(
            "Optional extra user-side instructions sent alongside the image. "
            "The system prompt drives the core behaviour; use this to specify "
            "the exact response format you want."
        ),
    )
    temperature: Optional[float] = Field(
        default=None,
        description="Optional sampling temperature forwarded to the model.",
    )


class SkinAnalysisResponse(BaseModel):
    skin_report: dict[str, Any] = Field(description="The parsed skin analysis report.")
    timestamp: str = Field(description="Unix timestamp (seconds) when the analysis was produced.")


class UserReportsResponse(BaseModel):
    user_id: str = Field(description="The user whose reports were fetched.")
    reports: list[dict[str, Any]] = Field(description="List of report documents from the reports collection.")
