import os
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI
from langchain.prompts import ChatPromptTemplate

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# --- Configuração da LangChain com o Azure OpenAI ---

# NOTA: O LangChain pode ser um pouco rigoroso com os nomes das variáveis.
# Aqui, usamos o nome 'AZURE_OPENAI_KEY' que você usou com sucesso antes,
# para preencher o parâmetro 'api_key'.
llm = AzureChatOpenAI(
    deployment_name=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    openai_api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    # CORREÇÃO: Usamos o nome da variável de ambiente que contém a sua chave.
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    # Se quiser que LangChain carregue a chave automaticamente, renomeie
    # 'AZURE_OPENAI_KEY' para 'AZURE_OPENAI_API_KEY' no seu arquivo .env
)

# Prompt
template = ChatPromptTemplate.from_template(
    "Refactor the following Python code into modern style with type hints:\n{code}"
)

# Encadear Prompt → LLM
chain = template | llm

# Exemplo de execução
print("Invocando a LangChain para refatorar o código...")
result = chain.invoke({"code": "def soma(a,b): return a+b"})

print("\n--- Resultado da Refatoração ---")
print(result.content)
print("-------------------------------\n")
