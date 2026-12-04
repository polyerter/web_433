import httpx

MODEL_NAME = "qwen-1.7b"
LM_STUDIO_URL = "http://localhost:1234"

async def llm(message: str) -> str:
    system_prompt = (
        "Ты эксперт в различных областях и помогаешь пользователю"
    )

    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": message},
        ],
        "temperature": 0.7,
        "max_tokens": 4086,
        "stream": False,
    }

    async with httpx.AsyncClient(timeout=120) as client:
        resp = await client.post(LM_STUDIO_URL, json=payload)
        resp.raise_for_status()
    
    data = resp.json()

    return data
