"""Thin async client for OpenRouter's chat completions API.

OpenRouter is OpenAI-compatible, so we post to /chat/completions with a
`messages` array. Vision input is passed as an `image_url` content part whose
URL is a base64 data URI.
"""

from typing import Any, Optional

import httpx

from .config import Settings


class OpenRouterError(Exception):
    """Raised when OpenRouter returns a non-success response."""

    def __init__(self, status_code: int, detail: str):
        self.status_code = status_code
        self.detail = detail
        super().__init__(f"OpenRouter error {status_code}: {detail}")


def resolve_model(model: Optional[str], provider: Optional[str], default: str) -> str:
    """Combine an optional provider prefix with the model name.

    - provider + model  -> "provider/model"
    - model only        -> "model" (may already contain a "provider/" prefix)
    - neither           -> server default
    """
    name = (model or "").strip()
    prov = (provider or "").strip().strip("/")

    if not name:
        return default
    if prov and not name.startswith(f"{prov}/"):
        return f"{prov}/{name}"
    return name


def to_data_uri(image_base64: str, mime_type: str) -> str:
    """Wrap a raw base64 string in a data URI, passing existing URIs through."""
    if image_base64.startswith("data:"):
        return image_base64
    return f"data:{mime_type};base64,{image_base64}"


async def analyze_image(
    *,
    settings: Settings,
    model: str,
    system_prompt: str,
    image_data_uri: str,
    user_prompt: Optional[str] = None,
    temperature: Optional[float] = None,
) -> dict[str, Any]:
    """Call OpenRouter with a system prompt and a single image, return the JSON body."""
    if not settings.openrouter_api_key:
        raise OpenRouterError(500, "OPENROUTER_API_KEY is not configured on the server.")

    user_content: list[dict[str, Any]] = []
    if user_prompt:
        user_content.append({"type": "text", "text": user_prompt})
    user_content.append({"type": "image_url", "image_url": {"url": image_data_uri}})

    payload: dict[str, Any] = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content},
        ],
    }
    if temperature is not None:
        payload["temperature"] = temperature

    headers = {
        "Authorization": f"Bearer {settings.openrouter_api_key}",
        "Content-Type": "application/json",
        # Optional attribution headers recommended by OpenRouter.
        "HTTP-Referer": settings.app_url,
        "X-Title": settings.app_title,
    }

    url = f"{settings.openrouter_base_url}/chat/completions"

    async with httpx.AsyncClient(timeout=settings.request_timeout) as client:
        resp = await client.post(url, json=payload, headers=headers)

    if resp.status_code >= 400:
        detail = resp.text
        try:
            detail = resp.json().get("error", {}).get("message", detail)
        except Exception:
            pass
        raise OpenRouterError(resp.status_code, detail)

    return resp.json()
