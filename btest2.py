import os

from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()



endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
key = os.getenv("AZURE_OPENAI_KEY")
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
api_version = os.getenv("AZURE_OPENAI_API_VERSION")

# Init client
client = AzureOpenAI(
    azure_endpoint=endpoint,
    api_key=key,
    api_version=api_version
)


# Make a simple chat completion call
response = client.chat.completions.create(
    model=deployment,   # deployment name, not the base model name
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Say hello from Azure OpenAI!"}
    ]
)

print(response.choices[0].message.content)