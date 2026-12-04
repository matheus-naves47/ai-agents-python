# Pacotes
import os
from dotenv import load_dotenv
from google import genai

# Carregar ambiente virtual e chave de API do Gemini em .env
load_dotenv('../.env')
api_key = os.getenv('GEMINI_API_KEY')

# Configurar o cliente Gemini
if api_key is None:
    print('Chave de API não encontrada. Coloque a chave em .env.')
else:
    client = genai.Client(api_key=api_key)
    print('Cliente Gemini configurado com sucesso!\n')

    # Listar os modelos disponíveis
    list_models = input("Deseja listar os modelos disponíveis? (s/n): ")

    
    print("\nModelos disponíveis:")
    print("-" * 40)

try:
    # Lista os modelos
    for model in client.models.list():
        print(model.name)
except Exception as e:
    print(f"Erro ao acessar a API: {e}")