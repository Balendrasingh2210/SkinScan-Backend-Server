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
    model: str = Field(description="The fully-resolved model slug that was called.")
    content: str = Field(description="The model's skin analysis response text.")
    raw: dict[str, Any] = Field(
        default_factory=dict,
        description="The raw OpenRouter completion response (usage, id, etc.).",
    )
