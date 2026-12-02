# 🚗 Previsão de Preços de Veículos

## Sobre o projeto

Este projeto foi desenvolvido como parte de um ML Challenge individual, com o objetivo de aplicar técnicas de Machine Learning para prever preços de veículos com base em suas características.

O problema foi tratado como uma tarefa de **regressão**.

## Objetivo

Desenvolver um modelo capaz de estimar o preço de um veículo considerando informações como ano, fabricante, modelo, condição, combustível, quilometragem, transmissão e outras características.

## Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib

## Origem dos dados

O conjunto de dados utilizado é o **Craigslist Cars & Trucks**, publicado por Austin Reese na plataforma Kaggle.

- **Autor:** Austin Reese
- **Fonte:** https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data
- **Licença informada no Kaggle:** CC0 1.0 – Domínio Público.

Os dados contêm anúncios de veículos dos Estados Unidos. Mais informações sobre a origem e a preparação estão disponíveis em `data/README.md`.

## Análise exploratória dos dados (EDA)

Foi realizada uma análise inicial de uma amostra de 10.000 registros.

Principais observações:

- Foram identificados valores ausentes em diversas colunas.
- Foram encontrados preços extremos, incluindo registros provavelmente inválidos.
- Ford, Toyota e Honda apareceram entre os fabricantes mais frequentes.
- O preço médio da amostra foi de US$ 19.919,81.
- A mediana dos preços foi de US$ 13.350,00.

Foram criados gráficos para visualizar a distribuição dos preços e os dez fabricantes mais frequentes.

Os gráficos estão disponíveis em `reports/graficos/`.

## Tratamento e preparação dos dados

Foram realizadas as seguintes etapas:

- Remoção de registros com preços iguais a zero.
- Remoção de registros com preços considerados inválidos.
- Remoção de veículos com ano posterior a 2026.
- Exclusão de colunas completamente vazias.
- Seleção das variáveis utilizadas no treinamento.

Após a limpeza, foram obtidos 9.529 registros e 39 colunas.

O modelo utiliza as seguintes características:

- Ano (`year`)
- Fabricante (`manufacturer`)
- Modelo (`model`)
- Condição (`condition`)
- Cilindros (`cylinders`)
- Combustível (`fuel`)
- Quilometragem (`odometer`)
- Transmissão (`transmission`)
- Tração (`drive`)
- Categoria (`type`)

A variável-alvo é o preço (`price`).

Os valores ausentes foram tratados por imputação, e as variáveis categóricas foram transformadas utilizando `OneHotEncoder`, dentro de pipelines de pré-processamento.

A divisão entre treino e teste foi realizada antes do ajuste do pré-processamento, evitando vazamento de dados.

## Modelos utilizados

Foram treinados e comparados dois algoritmos:

- Regressão Linear
- Random Forest Regressor

## Resultados e avaliação

As métricas foram calculadas utilizando o conjunto de teste.

| Métrica | Regressão Linear | Random Forest |
|---|---:|---:|
| MAE | US$ 9.353,42 | US$ 4.664,83 |
| RMSE | US$ 17.672,63 | US$ 11.385,24 |
| R² | 0,2024 | 0,6690 |

O Random Forest apresentou melhor desempenho nas três métricas e foi selecionado para a aplicação.

**Interpretação das métricas:**

- **MAE:** representa a média dos erros absolutos das previsões.
- **RMSE:** penaliza mais intensamente os erros elevados.
- **R²:** indica a proporção da variação dos preços explicada pelo modelo.

Os resultados demonstram que o Random Forest apresentou melhor capacidade de previsão em comparação à Regressão Linear neste conjunto de dados.

As métricas completas também estão disponíveis em `reports/metricas.json`.

## Aplicação Streamlit

A aplicação permite informar as características de um veículo e obter uma estimativa de preço utilizando o modelo treinado.

A interface apresenta campos de seleção para fabricante, modelo, ano, condição e características técnicas do veículo.

O modelo salvo em `models/model.joblib` é carregado pela aplicação para realizar as previsões.

Para executar:

```bash
streamlit run app.py
```

## Conversão monetária

O modelo foi treinado com preços de anúncios dos Estados Unidos, originalmente expressos em dólares americanos (USD).

Para facilitar a visualização, a aplicação converte o resultado da previsão para reais brasileiros (BRL).

- **Moeda de origem:** Dólar americano (USD).
- **Moeda de destino:** Real brasileiro (BRL).
- **Cotação de referência utilizada:** US$ 1,00 = R$ 5,56.

A conversão é realizada após a previsão do modelo, utilizando uma cotação fixa definida no código.

**Importante:** essa conversão é exclusivamente monetária. Ela não representa uma estimativa real do preço de venda do veículo no mercado brasileiro.

## Testes realizados

Foram realizados três testes na aplicação Streamlit para verificar o funcionamento do modelo e a apresentação das previsões em reais.

| Veículo | Ano | Preço estimado |
|---|---:|---:|
| Toyota Corolla | 2020 | R$ 126.856,24 |
| Honda Civic | 2010 | R$ 31.903,63 |
| BMW X5 | 2023 | R$ 79.809,35 |

Os testes demonstraram que a aplicação recebe as características dos veículos, processa as informações pelo modelo treinado e apresenta as estimativas convertidas para reais brasileiros.

As capturas de tela da interface estão disponíveis na pasta `screenshots/`.

## Estrutura do projeto

```text
ml-challenge-previsao-veiculos/
├── app.py
├── train.py
├── analisar_dados.py
├── limpar_dados.py
├── preparar_dados.py
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── README.md
│   └── opcoes_veiculos.csv
├── models/
│   └── model.joblib
├── reports/
│   ├── metricas.json
│   └── graficos/
│       ├── distribuicao_precos.png
│       └── top_fabricantes.png
└── screenshots/
    ├── interface.png
    └── interface2.png
```

Os arquivos originais e tratados do dataset não são incluídos no repositório devido ao tamanho. Consulte `data/README.md` para obter as orientações sobre os dados.

## Limitações do projeto

- O treinamento foi realizado utilizando uma amostra de 10.000 registros.
- Os dados representam anúncios de veículos dos Estados Unidos, não o mercado brasileiro.
- Os preços previstos refletem padrões encontrados no conjunto de dados utilizado no treinamento.
- A conversão para reais não considera impostos, taxas de importação, diferenças regionais ou condições específicas do mercado automotivo brasileiro.
- A cotação utilizada é fixa e pode não representar a taxa de câmbio atual.
- Os resultados são estimativas estatísticas e não substituem uma avaliação profissional do veículo.
- A qualidade das previsões depende da qualidade e da representatividade dos dados utilizados.

## Melhorias futuras

- Utilizar uma base de dados de veículos do mercado brasileiro.
- Implementar atualização automática da cotação cambial.
- Comparar outros algoritmos de Machine Learning.
- Ampliar a quantidade de dados utilizados no treinamento.
- Aprimorar a seleção de variáveis.
- Investigar outras técnicas para melhorar a precisão das previsões.

## Como executar o projeto

1. Clone o repositório:

```bash
git clone URL_DO_REPOSITORIO
```

2. Acesse a pasta do projeto:

```bash
cd ml-challenge-previsao-veiculos
```

3. Crie um ambiente virtual:

```bash
python -m venv .venv
```

4. Ative o ambiente virtual.

No Windows:

```powershell
.venv\Scripts\Activate.ps1
```

5. Instale as dependências:

```bash
pip install -r requirements.txt
```

6. Disponibilize o dataset conforme as instruções de `data/README.md`.

7. Treine o modelo:

```bash
python train.py
```

8. Execute a aplicação:

```bash
streamlit run app.py
```

## Considerações finais

O projeto permitiu aplicar etapas importantes de um fluxo de Machine Learning, incluindo análise exploratória, limpeza e preparação dos dados, treinamento, comparação de algoritmos, avaliação de métricas e desenvolvimento de uma interface interativa para disponibilizar previsões.