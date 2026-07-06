"""SkinScan FastAPI backend.

Exposes a single endpoint that takes a base64 face image plus a configurable
OpenRouter model/provider and returns a skin analysis produced by the LLM.
"""

import json
import re
import time

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .config import Settings, get_settings
from .openrouter import (
    OpenRouterError,
    analyze_image,
    resolve_model,
    to_data_uri,
)
from .prompts import SKIN_ANALYSIS_SYSTEM_PROMPT
from .schemas import SkinAnalysisRequest, SkinAnalysisResponse

app = FastAPI(
    title="SkinScan API",
    description="Skin analysis over OpenRouter-hosted vision models.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/skin-analysis", response_model=SkinAnalysisResponse)
async def skin_analysis(
    req: SkinAnalysisRequest,
    settings: Settings = Depends(get_settings),
) -> SkinAnalysisResponse:
    model = resolve_model(req.model, req.provider, settings.default_model)
    image_data_uri = to_data_uri(req.image_base64, req.image_mime_type)

    try:
        result = await analyze_image(
            settings=settings,
            model=model,
            system_prompt=SKIN_ANALYSIS_SYSTEM_PROMPT,
            image_data_uri=image_data_uri,
            user_prompt=req.prompt,
            temperature=req.temperature,
        )
    except OpenRouterError as exc:
        raise HTTPException(status_code=exc.status_code, detail=exc.detail)

    try:
        content = result["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError):
        raise HTTPException(
            status_code=502,
            detail="Unexpected response shape from OpenRouter.",
        )

    # Strip markdown code fences if present (```json ... ``` or ``` ... ```)
    clean = re.sub(r"^```(?:json)?\s*|\s*```$", "", content.strip())
    try:
        parsed = json.loads(clean)
    except json.JSONDecodeError:
        raise HTTPException(
            status_code=502,
            detail="Model returned non-JSON content.",
        )

    skin_report = parsed.get("skin_report", parsed)
    return SkinAnalysisResponse(
        skin_report=skin_report,
        timestamp=str(int(time.time())),
    )
