import os
from dotenv import load_dotenv # Adicionado: Importa a função para carregar .env

from fastapi import FastAPI
from pydantic import BaseModel
from openai import AzureOpenAI
load_dotenv() # Adicionado: Carrega as variáveis de ambiente do arquivo .env
# Load env vars
endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
key = os.getenv("AZURE_OPENAI_KEY")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2023-05-15")

# Init Azure OpenAI client
client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=key,
    api_version=api_version
)

# FastAPI app
app = FastAPI()

# Request body schema
class CodeRequest(BaseModel):
    prompt: str

@app.post("/generate")
async def generate_code(req: CodeRequest):
    """Call Azure OpenAI and return code suggestion."""
    response = client.chat.completions.create(
        model=deployment,
        messages=[
            {"role": "system", "content": "You are a coding assistant that generates clean, working code."},
            {"role": "user", "content": req.prompt}
        ]
    )
    return {"result": response.choices[0].message.content}
