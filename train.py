
import pandas as pd
import numpy as np
import joblib

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


# ==========================================
# 1. CARREGAMENTO DOS DADOS
# ==========================================

df = pd.read_csv("data/vehicles_limpos.csv")

colunas = [
    "year", "manufacturer", "model", "condition", "cylinders",
    "fuel", "odometer", "transmission", "drive", "type", "price"
]

df = df[colunas]

X = df.drop("price", axis=1)
y = df["price"]


# ==========================================
# 2. DIVISÃO ENTRE TREINO E TESTE
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# ==========================================
# 3. PREPARAÇÃO DOS DADOS
# ==========================================

colunas_numericas = ["year", "odometer"]

colunas_categoricas = [
    "manufacturer", "model", "condition", "cylinders",
    "fuel", "transmission", "drive", "type"
]

pipeline_numerico = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

pipeline_categorico = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessador = ColumnTransformer([
    ("numerico", pipeline_numerico, colunas_numericas),
    ("categorico", pipeline_categorico, colunas_categoricas)
])


# ==========================================
# 4. CRIAÇÃO DOS MODELOS
# ==========================================

modelos = {
    "Regressao Linear": LinearRegression(),
    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    )
}


# ==========================================
# 5. TREINAMENTO E AVALIAÇÃO
# ==========================================

resultados = {}
pipelines_treinados = {}

for nome, modelo in modelos.items():

    pipeline_modelo = Pipeline([
        ("preprocessamento", preprocessador),
        ("modelo", modelo)
    ])

    pipeline_modelo.fit(X_train, y_train)

    previsoes = pipeline_modelo.predict(X_test)

    mae = mean_absolute_error(y_test, previsoes)
    rmse = np.sqrt(mean_squared_error(y_test, previsoes))
    r2 = r2_score(y_test, previsoes)

    resultados[nome] = {
        "MAE": mae,
        "RMSE": rmse,
        "R2": r2
    }

    pipelines_treinados[nome] = pipeline_modelo

    print(f"\n--- {nome} ---")
    print(f"MAE: ${mae:,.2f}")
    print(f"RMSE: ${rmse:,.2f}")
    print(f"R²: {r2:.4f}")


# ==========================================
# 6. ESCOLHA E SALVAMENTO DO MELHOR MODELO
# ==========================================

melhor_modelo = min(
    pipelines_treinados,
    key=lambda nome: resultados[nome]["MAE"]
)

Path("models").mkdir(exist_ok=True)

joblib.dump(
    pipelines_treinados[melhor_modelo],
    "models/model.joblib"
)

print("\n===================================")
print("Melhor modelo:", melhor_modelo)
print("Modelo salvo em: models/model.joblib")
print("===================================")


# ==========================================
# 7. SALVAMENTO DAS MÉTRICAS
# ==========================================

Path("reports").mkdir(exist_ok=True)

pd.DataFrame(resultados).T.to_json(
    "reports/metricas.json",
    indent=4
)

print("Métricas salvas em reports/metricas.json")
