# Agente de Análise de Dados com RAG e PostgreSQL

Este projeto é um protótipo de um agente de Inteligência Artificial em Python que se conecta a um banco de dados PostgreSQL para responder perguntas de negócio. Ele utiliza um padrão RAG (Retrieval-Augmented Generation) para fornecer análises inteligentes e resumidas, baseadas em dados consultados em tempo real.

---

## 🎯 Sobre o Projeto

A ideia central é demonstrar como conectar uma fonte de dados tradicional e estruturada (um banco de dados SQL) a um modelo de linguagem moderno (LLM via API da OpenAI). O agente funciona como uma interface de linguagem natural para consultas de negócio, permitindo que um usuário faça perguntas como "qual o produto mais vendido?" e receba não apenas os dados brutos, mas uma análise concisa gerada pela IA.

## ✨ Como Funciona

O fluxo de execução é simples e poderoso:

1.  **Entrada do Usuário:** O script roda em um loop interativo, aguardando uma pergunta do usuário via linha de comando.
2.  **Identificação da Intenção:** Uma lógica simples de `if/elif` analisa a pergunta em busca de palavras-chave ("produto mais vendido", "estoque", "melhor cliente").
3.  **Busca de Dados (Retrieval):** Com base na intenção, o agente executa uma função específica no banco de dados PostgreSQL para buscar os dados relevantes.
4.  **Aumento da Geração (Augmentation):** Os dados retornados pelo banco são injetados em um prompt dinâmico, que serve de contexto para a IA.
5.  **Geração da Resposta (Generation):** O prompt completo é enviado para a API da OpenAI, que gera uma análise em linguagem natural dos dados fornecidos.
6.  **Saída Dupla:** O script exibe tanto os dados brutos extraídos do banco quanto a análise humanizada da IA.

## 🛠️ Tecnologias Utilizadas

* **Linguagem:** Python 3
* **Banco de Dados:** PostgreSQL
* **Inteligência Artificial:** OpenAI API
* **Bibliotecas Python:**
    * `psycopg2`: Para a conexão com o PostgreSQL.
    * `openai`: Para a interação com a API da OpenAI.
    * `python-dotenv`: Para gerenciamento seguro de variáveis de ambiente.

## 🚀 Como Executar

Siga os passos abaixo para configurar e rodar o projeto localmente.

### 1. Pré-requisitos

* Python 3.8 ou superior instalado.
* Um servidor PostgreSQL ativo e acessível.
* Uma chave de API válida da OpenAI.

### 2. Configuração do Banco de Dados

-   Conecte-se ao seu banco de dados PostgreSQL.
-   Certifique-se de que a base de dados (neste exemplo, `VendaCerta`) existe.
-   Crie as funções SQL que o agente utiliza. Exemplo: `top_3_produtos_mais_vendidos()`, `situacao_estoque()`, `top_3_melhores_clientes()`.

### 3. Instalação

1.  Clone este repositório:
    ```bash
    git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
    cd seu-repositorio
    ```

2.  Instale as dependências Python:
    ```bash
    pip install psycopg2 openai python-dotenv
    ```

### 4. Variáveis de Ambiente (IMPORTANTE)

Por segurança, **nunca coloque suas senhas e chaves de API diretamente no código**.

1.  Crie um arquivo chamado `.env` na raiz do projeto.
2.  Adicione suas credenciais a este arquivo, como no exemplo abaixo:

    ```env
    DB_HOST=localhost
    DB_NAME=VendaCerta
    DB_USER=postgres
    DB_PASS=ceub123456
    OPENAI_API_KEY=sk-proj-sua-chave-aqui
    ```

3.  **Ajuste o código Python** para carregar essas variáveis de forma segura. Adicione no início do seu script:

    ```python
    import os
    from dotenv import load_dotenv

    load_dotenv() # Carrega as variáveis do arquivo .env

    # Configurações da conexão com PostgreSQL
    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS")
    )

    # Configuração do Cliente OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    ```

### 5. Execução

Com tudo configurado, execute o script a partir do seu terminal:

```bash
python nome_do_seu_arquivo.py
