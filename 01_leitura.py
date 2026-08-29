# ==============================================
# MINI ERP - PASSO 1: Lendo a planilha
# ==============================================

# Aqui estamos importando a biblioteca Pandas
# Pensa no Pandas como uma "ferramenta" que sabe
# ler planilhas Excel e trabalhar com tabelas
import pandas as pd

# ==============================================
# LENDO O ARQUIVO EXCEL
# ==============================================

# Aqui dizemos ao Python:
# - qual arquivo ler (coloca o caminho completo do seu arquivo)
# - qual aba da planilha queremos (sheet_name="PRODUÇÃO")
df = pd.read_excel("PRODUÇÃO_FILIAL_rev00.xlsx", sheet_name="PRODUÇÃO", header=1)

# Remove colunas que tem "Unnamed" no nome (são colunas vazias)
# O ~ significa "NOT" — ou seja, mantém tudo que NÃO tem "Unnamed"
df = df.loc[:, ~df.columns.str.contains("Unnamed")]

# Remove linhas onde TODOS os valores são vazios
df = df.dropna(how="all")

# ==============================================
# PRIMEIRAS EXPLORAÇÕES
# ==============================================

# Mostra as 5 primeiras linhas da planilha
print("===== PRIMEIRAS 5 LINHAS =====")
print(df.head())

# Mostra quantas linhas e colunas tem
print("\n===== TAMANHO DA PLANILHA =====")
print(f"Linhas: {df.shape[0]}")
print(f"Colunas: {df.shape[1]}")

# Mostra os nomes das colunas
print("\n===== NOMES DAS COLUNAS =====")
print(df.columns.tolist())

# Mostra o tipo de cada coluna
print("\n===== TIPO DE CADA COLUNA =====")
print(df.dtypes)