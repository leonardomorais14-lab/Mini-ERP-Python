# ==============================================
# MINI ERP - PASSO 3: Limpeza dos dados
# ==============================================

import pandas as pd

# Lendo o arquivo
df = pd.read_excel("PRODUÇÃO_FILIAL_rev00.xlsx", sheet_name="PRODUÇÃO", header=1)
df = df.loc[:, ~df.columns.str.contains("Unnamed")]
df = df.dropna(how="all")

print(f"Linhas antes da limpeza: {len(df)}")

# ==============================================
# LIMPEZA 1: Padronizar textos
# Tira espaços do início e fim, deixa tudo
# em maiúsculo para evitar duplicatas
# ==============================================
df["CLIENTE"] = df["CLIENTE"].str.strip().str.upper()
df["PRODUTO"] = df["PRODUTO"].str.strip().str.upper()
df["TIPO"]    = df["TIPO"].str.strip().str.upper()
df["CÓDIGO"]  = df["CÓDIGO"].str.strip().str.upper()

# ==============================================
# LIMPEZA 2: Remover linhas sem data ou
# sem quantidade
# ==============================================
df = df.dropna(subset=["DATA", "QTDE"])

# ==============================================
# LIMPEZA 3: Garantir que QTDE é número inteiro
# ==============================================
df["QTDE"] = pd.to_numeric(df["QTDE"], errors="coerce")
df = df.dropna(subset=["QTDE"])
df["QTDE"] = df["QTDE"].astype(int)

print(f"Linhas depois da limpeza: {len(df)}")

# ==============================================
# VERIFICANDO O RESULTADO
# ==============================================
print("\n===== CLIENTES ÚNICOS APÓS LIMPEZA =====")
print(f"Total de clientes: {df['CLIENTE'].nunique()}")

print("\n===== PRODUÇÃO POR CLIENTE (TOP 10) =====")
print(df.groupby("CLIENTE")["QTDE"].sum().sort_values(ascending=False).head(10))

print("\n===== PRODUÇÃO POR PRODUTO =====")
print(df.groupby("PRODUTO")["QTDE"].sum().sort_values(ascending=False))

# ==============================================
# SALVANDO OS DADOS LIMPOS
# ==============================================
df.to_csv("producao_limpa.csv", index=False, encoding="utf-8-sig")
print("\n✅ Arquivo 'producao_limpa.csv' salvo com sucesso!")