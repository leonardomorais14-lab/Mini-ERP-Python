# ==============================================
# MINI ERP - PASSO 5: Corrigindo nomes das colunas
# ==============================================

import pandas as pd
from sqlalchemy import create_engine

# Lendo o arquivo limpo
df = pd.read_csv("producao_limpa.csv", encoding="utf-8-sig")
df["DATA"] = pd.to_datetime(df["DATA"])

# ==============================================
# RENOMEANDO AS COLUNAS
# Minúsculo + sem acento + sem espaço
# ==============================================
df = df.rename(columns={
    "DATA"                  : "data",
    "QTDE"                  : "qtde",
    "CÓDIGO"                : "codigo",
    "CLIENTE"               : "cliente",
    "PRODUTO"               : "produto",
    "TIPO"                  : "tipo",
    "DIMENSÕES"             : "dimensoes",
    "INFORMAÇÕES ADICIONAIS": "info_adicional"
})

print("✅ Colunas renomeadas:")
print(df.columns.tolist())
print(df.head(3))

# Conectando no banco
engine = create_engine("postgresql://postgres:suasenha@localhost:5432/mini_erp")

# Enviando — agora substituindo a tabela antiga
df.to_sql("producao", engine, if_exists="replace", index=False)

print(f"\n✅ Tabela atualizada com {len(df)} linhas!")
print("✅ Agora as colunas estão sem acento e em minúsculo!")