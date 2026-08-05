import os
import requests
from groq import Groq
from dotenv import load_dotenv

# 1. Carrega as variáveis de ambiente
load_dotenv()

# Configurações da IA (Groq com modelo Llama 3.1)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
client = Groq(api_key=GROQ_API_KEY)

# Configurações da Nuvemshop
STORE_ID = os.getenv("NUVEMSHOP_STORE_ID")
ACCESS_TOKEN = os.getenv("NUVEMSHOP_ACCESS_TOKEN")
USER_AGENT = os.getenv("NUVEMSHOP_USER_AGENT")

HEADERS = {
    "Authentication": f"bearer {ACCESS_TOKEN}",
    "User-Agent": USER_AGENT,
    "Content-Type": "application/json"
}

API_URL = f"https://api.nuvemshop.com.br/v1/{STORE_ID}/products"

def gerar_descricao_ia(nome_produto):
    """Usa a IA para gerar uma descrição otimizada para SEO."""
    print(f"🤖 Gerando descrição para: {nome_produto}...")
    
    prompt = f"""
    Atue como um copywriter especialista em moda masculina e SEO.
    Crie uma descrição de produto para um e-commerce chamado THEHOUT.
    A marca tem uma pegada minimalista, voltada para jovens, com peças limpas, versáteis e de alta qualidade.
    
    Produto: {nome_produto}
    
    A descrição deve conter:
    - Um parágrafo inicial atrativo focando no estilo minimalista.
    - Bullet points com dicas de uso (ex: combina com...).
    - Texto formatado em HTML básico (<p>, <ul>, <li>, <strong>) para ser inserido direto no site.
    Não adicione saudações, devolva apenas o código HTML.
    """
    
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant",
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        print(f"Erro ao gerar texto na IA: {e}")
        return None

def atualizar_produto_nuvemshop(produto_id, nova_descricao):
    """Envia a nova descrição gerada pela IA para a Nuvemshop."""
    print(f"☁️ Atualizando produto {produto_id} na Nuvemshop...")
    
    url = f"{API_URL}/{produto_id}"
    payload = {
        "description": nova_descricao
    }
    
    response = requests.put(url, json=payload, headers=HEADERS)
    
    if response.status_code == 200:
        print("✅ Produto atualizado com sucesso!")
    else:
        print(f"❌ Erro ao atualizar Nuvemshop: {response.status_code} - {response.text}")

def main():
    print("Iniciando automação THEHOUT...")
    
    # Buscar produtos na loja
    response = requests.get(API_URL, headers=HEADERS)
    
    if response.status_code != 200:
        print("Erro ao acessar Nuvemshop. Verifique seus Tokens.")
        return

    produtos = response.json()
    
    if not produtos:
        print("Nenhum produto encontrado na loja.")
        return

    # Pegar o primeiro produto
    produto_teste = produtos[0]
    produto_id = produto_teste['id']
    produto_nome = produto_teste['name']['pt'] 
    
    print(f"📦 Produto selecionado: {produto_nome} (ID: {produto_id})")
    
    # Gerar texto com IA e enviar para Nuvemshop
    descricao_html = gerar_descricao_ia(produto_nome)
    
    if descricao_html:
        atualizar_produto_nuvemshop(produto_id, descricao_html)
        print("\n✨ Fluxo finalizado!")

if __name__ == "__main__":
    main()