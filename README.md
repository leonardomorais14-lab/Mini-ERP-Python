# Mini-ERP-Python

Este projeto é um **Mini ERP (Enterprise Resource Planning)** desenvolvido em Python, focado no processamento, limpeza, análise e armazenamento de dados de produção. Ele simula um fluxo de trabalho comum em análise de dados, desde a leitura de uma planilha Excel até o envio dos dados tratados para um banco de dados PostgreSQL.

## 🚀 Funcionalidades

*   **Leitura de Dados:** Importa dados de produção de uma planilha Excel (`.xlsx`).
*   **Limpeza e Transformação:** Realiza a limpeza e padronização dos dados, tratando valores ausentes, padronizando textos e garantindo tipos de dados corretos.
*   **Análise Exploratória:** Executa análises básicas para entender a distribuição dos dados, como clientes únicos, produção por cliente e produto, e o período dos dados.
*   **Armazenamento em Banco de Dados:** Envia os dados limpos e transformados para um banco de dados PostgreSQL, utilizando `SQLAlchemy` para a conexão e `Pandas` para a manipulação.
*   **Padronização de Colunas:** Renomeia as colunas para um formato amigável (minúsculas, sem acentos e sem espaços) antes de enviar ao banco.

## 🛠️ Tecnologias Utilizadas

*   **Python:** Linguagem de programação principal.
*   **Pandas:** Biblioteca para manipulação e análise de dados.
*   **SQLAlchemy:** Toolkit SQL e Object-Relational Mapper (ORM) para interagir com bancos de dados.
*   **PostgreSQL:** Sistema de gerenciamento de banco de dados relacional.
*   **VS Code:** Ambiente de desenvolvimento integrado (IDE) utilizado.
*   **Git/GitHub:** Controle de versão e hospedagem do código.

## 📂 Estrutura do Projeto

O projeto é dividido em etapas sequenciais, cada uma com um script Python dedicado:

*   `01_leitura.py`: Responsável pela leitura inicial da planilha Excel e primeiras explorações dos dados.
*   `02_analise.py`: Realiza análises exploratórias básicas para entender o conteúdo da base de dados.
*   `03_limpeza.py`: Executa a limpeza e padronização dos dados, salvando o resultado em `producao_limpa.csv`.
*   `04_banco.py`: Conecta-se ao PostgreSQL e envia os dados limpos para a tabela `producao`.
*   `05_banco_corrigido.py`: Versão corrigida do script de banco, renomeando as colunas para um formato padronizado antes do envio.
*   `producao_limpa.csv`: Arquivo CSV gerado após a etapa de limpeza.
*   `PRODUÇÃO_FILIAL_rev00.xlsx`: Planilha Excel original com os dados de produção (não incluída neste repositório por ser um dado de exemplo).

## ▶️ Como Executar o Projeto

Para rodar este projeto em sua máquina, siga os passos abaixo:

1.  **Clone o repositório:**
    ```bash
    git clone https://github.com/leonardomorais14-lab/Mini-ERP-Python.git
    cd Mini-ERP-Python
    ```

2.  **Crie um ambiente virtual (recomendado):**
    ```bash
    python -m venv venv
    # No Windows
    .\venv\Scripts\activate
    # No macOS/Linux
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install pandas sqlalchemy openpyxl psycopg2-binary
    ```
    *(`openpyxl` é necessário para ler arquivos `.xlsx` com Pandas, e `psycopg2-binary` para a conexão com PostgreSQL via SQLAlchemy).*

4.  **Configure o PostgreSQL:**
    *   Certifique-se de ter um servidor PostgreSQL instalado e rodando.
    *   Crie um banco de dados chamado `mini_erp`.
    *   **Importante:** No arquivo `05_banco_corrigido.py`, altere a senha `8914` na linha `engine = create_engine("postgresql://postgres:8914@localhost:5432/mini_erp")` para a senha do seu usuário `postgres` no PostgreSQL.

5.  **Obtenha o arquivo de dados:**
    *   Este projeto espera um arquivo Excel chamado `PRODUÇÃO_FILIAL_rev00.xlsx` na mesma pasta dos scripts. Você precisará fornecer um arquivo de dados similar ou criar um para testar.

6.  **Execute os scripts em ordem:**
    ```bash
    python 01_leitura.py
    python 02_analise.py
    python 03_limpeza.py
    python 05_banco_corrigido.py
    ```
    *   O script `03_limpeza.py` gerará o arquivo `producao_limpa.csv`.
    *   O script `05_banco_corrigido.py` enviará os dados para o seu banco de dados PostgreSQL.

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.