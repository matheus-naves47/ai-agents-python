# --------------------------------
# 0. Carregar pacotes
# --------------------------------

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from litellm import completion

# --------------------------------
# 1. Setup e teste da chave de API
# --------------------------------

# Carregar ambiente virtual e chave de API do Gemini presente em .env
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
api_key = os.getenv("GEMINI_API_KEY")

if api_key is None:
    raise ValueError("Chave de API não encontrada. Defina GEMINI_API_KEY no arquivo .env.")
else:
    client = genai.Client(api_key=api_key)
    print("Chave GEMINI_API_KEY carregada com sucesso!")


# --------------------------------
# 2. Funções do LLM
# --------------------------------

# Definir uma função para interagir com o modelo Gemini
def generate_response(prompt: str) -> str:
    """Perguntar ao LLM para obter uma resposta."""
    # Pedir ao modelo para gerar conteúdo baseado no prompt enviado.
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text

# Criar uma interação de texto para perguntar o que o usuário gostaria de perguntar para a IA.

prompt = input("\nOlá. Com o que você precisa de ajuda hoje?\n")

# Chamar a função de interação com o input do usuário para gerar e armazenar a resposta. 

response = generate_response(prompt)

# Exibe a resposta final do modelo Gemini no console.

print("\n", response)


