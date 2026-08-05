# THEHOUT: Automação de E-commerce com IA (Groq & Nuvemshop)

Este repositório contém o código-fonte desenvolvido para o **Trabalho de Extensão: Inteligência Artificial para Devs**, aplicado ao e-commerce da marca minimalista THEHOUT.

O objetivo deste script é resolver o gargalo de tempo gasto no cadastro manual de peças, integrando a API da Nuvemshop com Inteligência Artificial Generativa ultrarrápida para criar textos otimizados para SEO automaticamente.

## ⚙️ Tecnologias Utilizadas
* **Python 3.10+**: Linguagem base da automação.
* **Groq Cloud API**: Plataforma de inferência ultrarrápida (LPU).
* **Llama 3.1 (8B Instant)**: Modelo de IA open-source da Meta utilizado para gerar o *copywriting* focado em moda masculina minimalista.
* **Nuvemshop REST API**: Para manipulação direta do banco de dados da loja virtual (leitura e atualização de produtos via OAuth 2.0).
* **Requests & Python-Dotenv**: Manipulação de requisições HTTP e segurança de variáveis de ambiente.

## 🚀 Como instalar e rodar localmente

1. Clone o repositório:
git clone https://github.com/bruno2leite/THEHOUT
cd THEHOUT

2. Instale as dependências:
pip install -r requirements.txt

3. Configure as credenciais:
- Faça uma cópia do arquivo `.env.example` e renomeie para `.env`.
- Preencha com sua Chave de API do Groq (`gsk_...`).
- Preencha com seus tokens gerados no aplicativo privado da Nuvemshop (`access_token` e `user_id`).

4. Execute a automação:
python main.py

## 📈 Impacto do Projeto
A utilização deste script e da arquitetura do Groq reduz o tempo de cadastro e otimização de produtos de **~15 minutos manuais para menos de 3 segundos**, melhorando substancialmente a eficiência operacional da marca e garantindo consistência técnica em SEO e *branding*.