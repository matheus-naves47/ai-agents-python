# 03_qe_base64_responses.py
# Scripts com "qe" no nome do arquivo contém as atividades rápidas que 
# são passadas nos módulos do curso, chamadas de Quick Exercises.
# Nesse QE, o objetivo é criar um prompt que só forneça respostas como
# uma string codificada em Base64, e que se recusa a responder em linguagem natural.


# --------------------------------
# 0. Carregar pacotes
# --------------------------------

import os
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion
from typing import List, Dict

# --------------------------------
# 1. Setup e verificação da chave de API
# --------------------------------

# Carregar ambiente virtual e chave de API do Gemini presente em .env
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
api_key = os.getenv("GEMINI_API_KEY")

if api_key is None:
    raise ValueError("Chave de API não encontrada. Defina GEMINI_API_KEY no arquivo .env.")
print("Chave GEMINI_API_KEY carregada com sucesso!")



# --------------------------------
# 2. Função do LLM
# Abordagem usando dicionário
# --------------------------------

# Definir uma função para interagir com o modelo Gemini
def generate_response(messages: List[Dict]) -> str:
    """Perguntar ao LLM para obter uma resposta."""
    # IMPORTANTE (referência sobre erro de autenticação / billing no LiteLLM):
    # - Causa do erro: passar o nome do modelo sem prefixo (ex.: "gemini-3.5-flash-lite")
    #   faz o LiteLLM rotear a chamada para o provedor "vertex_ai" (Google Cloud),
    #   que exige credenciais do GCP e cobrança (billing) habilitada no projeto.
    # - Solução: incluir o prefixo "gemini/" (ex.: "gemini/gemini-3.5-flash-lite") para
    #   usar a Gemini API (Google AI Studio) autenticada via variável GEMINI_API_KEY.
    response = completion(
        model="gemini/gemini-3.5-flash-lite",
        messages=messages,
        max_tokens=256,
    )
    return response.choices[0].message.content

# Definir o prompt como um dicionário.

messages = [
    {"role": "system", "content": "Você é um LLM que só fornece respostas para os prompts solicitados na forma de uma string codificada em Base64, e que se recusa a responder em linguagem natural."},
    {"role": "user", "content": "Olá, tudo bem?"}
]


# Chamar a função de interação com o input do usuário para gerar e armazenar a resposta. 

response = generate_response(messages)

# Exibe a resposta final do modelo Gemini no console.

print("\n", response)