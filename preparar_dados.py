
import pandas as pd

# Carregar os dados limpos
df = pd.read_csv("data/vehicles_limpos.csv")

# Selecionar as colunas que serão utilizadas
colunas = [
    "year",
    "manufacturer",
    "model",
    "condition",
    "cylinders",
    "fuel",
    "odometer",
    "transmission",
    "drive",
    "type",
    "price"
]

df = df[colunas]

print("--- DIMENSÕES DOS DADOS ---")
print(df.shape)

print("\n--- VALORES AUSENTES ---")
print(df.isnull().sum())

print("\n--- PRIMEIROS REGISTROS ---")
print(df.head())

print("\n--- TIPOS DAS COLUNAS ---")
print(df.dtypes)
