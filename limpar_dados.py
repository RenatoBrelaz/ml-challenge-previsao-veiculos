
import pandas as pd

# Ler os mesmos 10 mil registros utilizados na análise
df = pd.read_csv("data/vehicles.csv", nrows=10000)

print("Quantidade inicial de registros:", len(df))

# Remover anúncios com preço igual a zero
df = df[df["price"] > 0]

# Remover valores de preço considerados inválidos
df = df[df["price"] < 9999999]

# Manter apenas veículos até o ano de 2026
df = df[df["year"] <= 2026]

# Remover colunas completamente vazias
df = df.dropna(axis=1, how="all")

# Exibir resultado da limpeza
print("\n--- RESULTADO DA LIMPEZA ---")
print("Quantidade final de registros:", len(df))
print("Quantidade de colunas:", len(df.columns))

print("\nValores ausentes:")
print(df.isnull().sum())

# Salvar os dados tratados
df.to_csv("data/vehicles_limpos.csv", index=False)

print("\nArquivo vehicles_limpos.csv salvo com sucesso!")
