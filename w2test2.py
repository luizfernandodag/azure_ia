import os

from dotenv import load_dotenv
from langchain.prompts import ChatPromptTemplate
from langchain_openai import AzureChatOpenAI

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()


llm = AzureChatOpenAI(
    deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    # CORREÇÃO: Usamos o nome da variável de ambiente que contém a sua chave.
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    # Se quiser que LangChain carregue a chave automaticamente, renomeie
    # 'AZURE_OPENAI_KEY' para 'AZURE_OPENAI_API_KEY' no seu arquivo .env
)

# Prompt para refatoração
template = ChatPromptTemplate.from_template("""
Refactor this Python function:
- Add type hints
- Use dataclasses if applicable
- Improve variable names
- Add docstrings
- Keep functionality unchanged

Code:
{code}
""")

chain = template | llm

with open("w2_old_script.py", "r") as f:
    old_code = f.read()

result = chain.invoke({"code": old_code})

# Salvar o código refatorado
with open("refactored_script.py", "w") as f:
    f.write(result.content)

print("✅ Refactored code saved to refactored_script.py")