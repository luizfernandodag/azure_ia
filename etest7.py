import os
import asyncio
from fastapi import FastAPI
from pydantic import BaseModel
from openai import AsyncAzureOpenAI
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

# Config vars
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
key = os.getenv("AZURE_OPENAI_KEY")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2023-05-15")

# Async client
client = AsyncAzureOpenAI(
    azure_endpoint=endpoint,
    api_key=key,
    api_version=api_version
)

app = FastAPI()

class CodeRequest(BaseModel):
    prompts: list[str]

@app.post("/batch-generate")
async def batch_generate(req: CodeRequest):
    """Processa múltiplos prompts em paralelo"""
    async def call_model(prompt: str):
        resp = await client.chat.completions.create(
            model=deployment,
            messages=[{"role": "user", "content": prompt}]
        )
        return resp.choices[0].message.content

    tasks = [asyncio.create_task(call_model(p)) for p in req.prompts]
    results = await asyncio.gather(*tasks)
    return {"responses": results}
