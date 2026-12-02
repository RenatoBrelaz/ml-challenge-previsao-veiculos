import pandas as pd

# Ler uma amostra de 10 mil registros
caminho = "data/vehicles.csv"

df = pd.read_csv(caminho, nrows=10000)

# Mostrar informações das colunas
print("\n--- INFORMAÇÕES DO DATASET ---")
df.info()

# Mostrar estatísticas das colunas numéricas
print("\n--- ESTATÍSTICAS ---")
print(df.describe())

# Verificar valores ausentes
print("\n--- VALORES AUSENTES ---")
print(df.isnull().sum())

# Verificar duplicatas
print("\n--- DUPLICATAS ---")
print(df.duplicated().sum())

# Mostrar os primeiros registros
print("\n--- PRIMEIRAS LINHAS ---")
print(df.head())


print("\n--- ANÁLISE DOS PREÇOS ---")

print("Menor preço:", df["price"].min())
print("Maior preço:", df["price"].max())
print("Preço médio:", df["price"].mean())
print("Preço mediano:", df["price"].median())

print("\n--- VEÍCULOS MAIS FREQUENTES ---")
print(df["manufacturer"].value_counts().head(10))

print("\n--- ANOS DOS VEÍCULOS ---")
print(df["year"].describe())



import matplotlib.pyplot as plt
from pathlib import Path

# Criar pasta para salvar os gráficos
pasta_graficos = Path("reports/graficos")
pasta_graficos.mkdir(parents=True, exist_ok=True)

# Gráfico 1: distribuição dos preços até US$ 100 mil
precos_filtrados = df[
    (df["price"] > 0) &
    (df["price"] <= 100000)
]

plt.figure(figsize=(10, 5))
plt.hist(precos_filtrados["price"], bins=50)

plt.title("Distribuição dos preços dos veículos até US$ 100 mil")
plt.xlabel("Preço (US$)")
plt.ylabel("Quantidade de veículos")

plt.tight_layout()
plt.savefig(pasta_graficos / "distribuicao_precos.png", dpi=300)
plt.show()
plt.close()

# Gráfico 2: fabricantes com mais anúncios
top_fabricantes = df["manufacturer"].value_counts().head(10)

plt.figure(figsize=(10, 5))
top_fabricantes.plot(kind="bar")

plt.title("10 fabricantes com mais anúncios")
plt.xlabel("Fabricante")
plt.ylabel("Quantidade de veículos")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig(pasta_graficos / "top_fabricantes.png", dpi=300)
plt.show()
plt.close()

print("\nGráficos salvos em reports/graficos/")


maiores_precos = df.nlargest(
    10, "price"
)[["price", "year", "manufacturer", "model"]]

print(maiores_precos)

print("\n--- PREÇOS ACIMA DE US$ 100 MIL ---")

print(
    df[df["price"] > 100000][
        ["price", "year", "manufacturer", "model"]
    ].head(20)
)

print("\n--- ANOS SUSPEITOS ---")

print(
    df[(df["year"] < 1950) | (df["year"] > 2026)][
        ["price", "year", "manufacturer", "model"]
    ]
)

print("\n--- INVESTIGAÇÃO DOS DADOS ---")

print("Veículos com preço zero:")
print((df["price"] == 0).sum())

print("\nVeículos com preço acima de US$ 100 mil:")
print((df["price"] > 100000).sum())

print("\nVeículos com preço acima de US$ 500 mil:")
print((df["price"] > 500000).sum())

print("\nVeículos anteriores a 1950:")
print((df["year"] < 1950).sum())

print("\nVeículos posteriores a 2026:")
print((df["year"] > 2026).sum())


print("\n--- PREÇOS EXTREMOS ---")

print(
    df[df["price"] >= 500000][
        ["price", "year", "manufacturer", "model"]
    ].to_string(index=False)
)

print("\n--- VEÍCULOS POSTERIORES A 2026 ---")

print(
    df[df["year"] > 2026][
        ["price", "year", "manufacturer", "model"]
    ].head(20).to_string(index=False)
)

print("\n--- VEÍCULOS ANTERIORES A 1950 ---")

print(
    df[df["year"] < 1950][
        ["price", "year", "manufacturer", "model"]
    ].head(20).to_string(index=False)
)
