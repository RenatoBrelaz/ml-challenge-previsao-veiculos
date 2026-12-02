# Documentação dos dados

## Dataset

O projeto utiliza o dataset **Craigslist Cars and Trucks**, publicado por Austin Reese na plataforma Kaggle.

O conjunto de dados contém anúncios de veículos publicados no Craigslist, com informações como preço, ano, fabricante, modelo, quilometragem, combustível, transmissão e condição do veículo.

- **Autor:** Austin Reese
- **Plataforma:** Kaggle
- **Fonte:** https://www.kaggle.com/datasets/austinreese/craigslist-carstrucks-data
- **Licença informada no Kaggle:** CC0 1.0 – Domínio Público

## Objetivo

Utilizar características dos veículos para desenvolver um modelo de aprendizado de máquina capaz de estimar seus preços.

## Preparação dos dados

Foi utilizada uma amostra de 10.000 registros do arquivo original `vehicles.csv`.

Durante o tratamento:
- Foram removidos registros com preço igual a zero.
- Foram removidos registros com preços considerados inválidos.
- Foram removidos registros com ano posterior a 2026.
- Foram excluídas colunas totalmente vazias.

Após a limpeza, foram obtidos **9.529 registros e 39 colunas**.

O arquivo tratado foi salvo como `vehicles_limpos.csv`.

## Variáveis utilizadas

O modelo utiliza as seguintes características:
- Ano do veículo (`year`)
- Fabricante (`manufacturer`)
- Modelo (`model`)
- Condição (`condition`)
- Cilindros (`cylinders`)
- Combustível (`fuel`)
- Quilometragem (`odometer`)
- Transmissão (`transmission`)
- Tração (`drive`)
- Categoria do veículo (`type`)

A variável prevista pelo modelo é o preço (`price`).

## Arquivos

- `vehicles.csv`: arquivo original, não incluído no repositório devido ao tamanho.
- `vehicles_limpos.csv`: arquivo tratado, não incluído no repositório devido ao tamanho.
- `opcoes_veiculos.csv`: lista de fabricantes e modelos utilizada nos campos de seleção da aplicação.

## Observações

Os dados representam anúncios de veículos do mercado dos Estados Unidos. Portanto, as previsões do modelo não representam necessariamente os preços praticados no mercado brasileiro.