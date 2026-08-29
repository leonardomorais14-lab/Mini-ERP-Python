# ==============================================
# MINI ERP - PASSO 4: Enviando dados ao banco
# ==============================================

import pandas as pd
from sqlalchemy import create_engine

# ==============================================
# LENDO O ARQUIVO LIMPO QUE SALVAMOS
# ==============================================
df = pd.read_csv("producao_limpa.csv", encoding="utf-8-sig")

# Garante que a coluna DATA está no formato correto
df["DATA"] = pd.to_datetime(df["DATA"])

print(f"✅ Dados carregados: {len(df)} linhas")
print(df.head(3))

# ==============================================
# CONECTANDO NO POSTGRESQL
# ==============================================
# Formato: postgresql://usuário:senha@host:porta/banco
# Troca "suasenha" pela senha que você criou no PostgreSQL

engine = create_engine("postgresql://postgres:suasenha@localhost:5432/mini_erp")

print("\n⏳ Enviando dados para o banco...")

# ==============================================
# ENVIANDO OS DADOS
# ==============================================
# if_exists="replace" → se a tabela já existir, recria ela
# index=False → não salva o índice do pandas como coluna

df.to_sql("producao", engine, if_exists="replace", index=False)

print("✅ Tabela 'producao' criada no banco mini_erp!")
print(f"✅ {len(df)} linhas inseridas com sucesso!")