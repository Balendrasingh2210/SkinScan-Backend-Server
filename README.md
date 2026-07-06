# SkinScan Backend

Minimal FastAPI backend with a single skin-analysis endpoint that proxies to a
**configurable OpenRouter model**. The caller picks the model/provider per
request; the server holds the OpenRouter API key and the system prompt.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env   # then add your OPENROUTER_API_KEY
```

## Run

```bash
uvicorn app.main:app --reload
```

Interactive docs at http://localhost:8000/docs

## Endpoint

`POST /api/skin-analysis`

Request body:

| field            | type   | required | notes                                                                 |
| ---------------- | ------ | -------- | --------------------------------------------------------------------- |
| `image_base64`   | string | yes      | Face image as base64, or a full `data:image/...;base64,...` data URI. |
| `model`          | string | no       | e.g. `openai/gpt-4o`. Defaults to server `DEFAULT_MODEL`.             |
| `provider`       | string | no       | Prefix combined as `{provider}/{model}`, e.g. `anthropic`.            |
| `image_mime_type`| string | no       | Used when wrapping a raw base64 string. Default `image/jpeg`.         |
| `prompt`         | string | no       | Extra user-side instructions (e.g. the exact response format).        |
| `temperature`    | number | no       | Forwarded to the model.                                               |

The core behaviour comes from the system prompt in
[app/prompts.py](app/prompts.py) — currently a placeholder to fill in later.

### Example

```bash
curl -X POST http://localhost:8000/api/skin-analysis \
  -H "Content-Type: application/json" \
  -d '{
        "provider": "openai",
        "model": "gpt-4o",
        "image_base64": "<BASE64_JPEG>",
        "prompt": "Return JSON with keys: skin_type, concerns[], recommendations[]"
      }'
```

Response:

```json
{
  "model": "openai/gpt-4o",
  "content": "…skin analysis text…",
  "raw": { "id": "…", "usage": { … } }
}
```

## Model / provider resolution

- `provider` + `model` → `"{provider}/{model}"`
- `model` only → used as-is (may already be a `provider/model` slug)
- neither → server `DEFAULT_MODEL`

## Layout

```
app/
  main.py        # FastAPI app + /api/skin-analysis route
  openrouter.py  # async OpenRouter client + helpers
  schemas.py     # request/response models
  prompts.py     # system prompt (placeholder)
  config.py      # env-based settings
```
