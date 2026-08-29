# ==============================================
# MINI ERP - PASSO 2: Analisando os dados
# ==============================================

import pandas as pd

# Lendo e limpando (igual ao passo 1)
df = pd.read_excel("PRODUÇÃO_FILIAL_rev00.xlsx", sheet_name="PRODUÇÃO", header=1)
df = df.loc[:, ~df.columns.str.contains("Unnamed")]
df = df.dropna(how="all")

# ==============================================
# PERGUNTA 1: Quais clientes existem na base?
# ==============================================
print("===== CLIENTES ÚNICOS =====")
print(df["CLIENTE"].unique())

# ==============================================
# PERGUNTA 2: Quantas peças foram produzidas
#             por cliente?
# ==============================================
print("\n===== PRODUÇÃO TOTAL POR CLIENTE =====")
print(df.groupby("CLIENTE")["QTDE"].sum().sort_values(ascending=False))

# ==============================================
# PERGUNTA 3: Quais produtos existem?
# ==============================================
print("\n===== TIPOS DE PRODUTO =====")
print(df["PRODUTO"].unique())

# ==============================================
# PERGUNTA 4: Produção total por tipo de produto
# ==============================================
print("\n===== PRODUÇÃO TOTAL POR PRODUTO =====")
print(df.groupby("PRODUTO")["QTDE"].sum().sort_values(ascending=False))

# ==============================================
# PERGUNTA 5: Qual o período dos dados?
# ==============================================
print("\n===== PERÍODO DOS DADOS =====")
print(f"Data mais antiga: {df['DATA'].min()}")
print(f"Data mais recente: {df['DATA'].max()}")