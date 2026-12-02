import streamlit as st
import pandas as pd
import joblib

# ==========================================
# CONFIGURAÇÃO
# ==========================================

st.set_page_config(
    page_title="AutoPredict | Inteligência Automotiva",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="collapsed"
)


@st.cache_resource
def carregar_modelo():
    try:
        return joblib.load("models/model.joblib")
    except Exception as e:
        st.error(f"Erro ao carregar o modelo de ML: {e}")
        return None


modelo = carregar_modelo()


@st.cache_data
def carregar_opcoes():
    return pd.read_csv("data/opcoes_veiculos.csv")


opcoes_veiculos = carregar_opcoes()


def formatar_nome(valor):
    return " ".join(
        palavra.capitalize() for palavra in valor.split()
    )


# Traduções para exibição na interface
traducoes = {
    "SUV": "SUV",
    "sedan": "Sedã",
    "truck": "Caminhão",
    "pickup": "Picape",
    "coupe": "Cupê",
    "hatchback": "Hatch",
    "wagon": "Perua",
    "other": "Outro",
    "excellent": "Excelente",
    "good": "Bom",
    "like new": "Como novo",
    "fair": "Regular",
    "new": "Novo",
    "salvage": "Para recuperação",
    "gas": "Gasolina",
    "diesel": "Diesel",
    "electric": "Elétrico",
    "hybrid": "Híbrido",
    "4 cylinders": "4 cilindros",
    "6 cylinders": "6 cilindros",
    "8 cylinders": "8 cilindros",
    "automatic": "Automática",
    "manual": "Manual",
    "4wd": "Tração nas quatro rodas",
    "fwd": "Tração dianteira",
    "rwd": "Tração traseira"
}


def traduzir_opcao(valor):
    return traducoes.get(valor, valor.capitalize())


# ==========================================
# ESTILO VISUAL
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --background: #0b1220;
    --surface: #131f31;
    --surface2: #19283d;
    --border: #293a52;
    --orange: #f97316;
    --text: #f8fafc;
    --muted: #94a3b8;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--background);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: var(--background);
}

[data-testid="stToolbar"] {
    right: 1rem;
}

[data-testid="stMain"] {
    background: var(--background);
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, p, label {
    color: var(--text) !important;
    font-family: 'Inter', sans-serif;
}

p, .stCaption {
    color: var(--muted) !important;
}

.hero {
    background: linear-gradient(120deg, #17263b, #243a53);
    border: 1px solid var(--border);
    border-left: 5px solid var(--orange);
    border-radius: 20px;
    padding: 30px 34px;
    margin-bottom: 28px;
}

.hero h1 {
    font-size: 36px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    font-size: 15px;
    margin-top: 10px;
    margin-bottom: 0;
}

.hero-tag {
    color: #fb923c;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    margin-bottom: 5px;
}

.section-description {
    color: var(--muted);
    font-size: 13px;
    margin-bottom: 22px;
}

[data-testid="stForm"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 24px;
}

[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input {
    background: #0d1929 !important;
    color: white !important;
    border: 1px solid var(--border) !important;
    border-radius: 9px !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background: #0d1929 !important;
    color: white !important;
    border-color: var(--border) !important;
    border-radius: 9px !important;
}

[data-testid="stNumberInput"] button {
    background: #19283d !important;
    color: white !important;
    border-color: var(--border) !important;
}

[data-testid="stWidgetLabel"] p {
    color: #cbd5e1 !important;
    font-weight: 600;
    font-size: 13px;
}

.form-heading {
    color: #fb923c;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin: 10px 0 15px 0;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #ea580c, #f97316);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 14px 20px;
    font-weight: 800;
    letter-spacing: .5px;
    width: 100%;
    min-height: 48px;
    transition: .2s;
}

.stFormSubmitButton > button:hover {
    background: #fb923c;
    transform: translateY(-2px);
}

.result-card {
    background: linear-gradient(130deg, #172b40, #243b53);
    border: 1px solid #f97316;
    border-radius: 18px;
    padding: 30px;
    text-align: center;
    margin-top: 25px;
}

.result-label {
    color: #fdba74;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
}

.result-price {
    color: white;
    font-size: clamp(30px, 5vw, 46px);
    font-weight: 800;
    margin: 12px 0;
}

.result-note {
    color: #cbd5e1;
    font-size: 13px;
}

.info-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 18px;
    height: 100%;
}

.info-card strong {
    color: #fb923c;
    font-size: 20px;
}

.info-card span {
    display: block;
    color: var(--muted);
    font-size: 12px;
    margin-top: 6px;
}

.footer {
    border-top: 1px solid var(--border);
    margin-top: 45px;
    padding-top: 18px;
    text-align: center;
    color: var(--muted);
    font-size: 12px;
}

#MainMenu, footer {
    visibility: hidden;
}

@media (max-width: 700px) {
    .hero {
        padding: 23px;
    }
    .hero h1 {
        font-size: 28px;
    }
    [data-testid="stForm"] {
        padding: 15px;
    }
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# CABEÇALHO
# ==========================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">PLATAFORMA DE INTELIGÊNCIA AUTOMOTIVA</div>
    <h1>🚗 AutoPredict</h1>
    <p>Descubra o valor estimado de um veículo utilizando inteligência artificial.</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# APRESENTAÇÃO
# ==========================================

st.markdown('<div class="section-title">Simulador de preços</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-description">Informe os dados do veículo para calcular uma estimativa de mercado.</div>',
    unsafe_allow_html=True
)

# ==========================================
# FORMULÁRIO
# ==========================================


st.markdown(
    '<div class="form-heading">01 — Identificação do veículo</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    fabricantes_originais = sorted(
        opcoes_veiculos["manufacturer"].dropna().unique().tolist()
    )

    fabricantes_exibidos = [
        formatar_nome(nome) for nome in fabricantes_originais
    ]

    fabricante_exibido = st.selectbox(
        "Fabricante", fabricantes_exibidos
    )

    fabricante = fabricantes_originais[
        fabricantes_exibidos.index(fabricante_exibido)
    ]

    ano = st.number_input(
        "Ano de fabricação",
        min_value=1900,
        max_value=2026,
        value=2020
    )

    tipo = st.selectbox(
        "Categoria do veículo",
        ["SUV", "sedan", "truck", "pickup", "coupe",
         "hatchback", "wagon", "other"],
        format_func=traduzir_opcao
    )

with col2:
    modelos_originais = sorted(
        opcoes_veiculos.loc[
            opcoes_veiculos["manufacturer"] == fabricante,
            "model"
        ].dropna().unique().tolist()
    )

    modelos_exibidos = [
        formatar_nome(nome) for nome in modelos_originais
    ]

    if modelos_originais:
        modelo_exibido = st.selectbox(
            "Modelo", modelos_exibidos
        )

        modelo_veiculo = modelos_originais[
            modelos_exibidos.index(modelo_exibido)
        ]
    else:
        st.warning("Nenhum modelo encontrado para este fabricante.")
        modelo_veiculo = ""

    condicao = st.selectbox(
        "Estado de conservação",
        ["excellent", "good", "like new", "fair", "new", "salvage"],
        format_func=traduzir_opcao
    )

    odometro = st.number_input(
        "Quilometragem",
        min_value=0,
        value=50000,
        step=1000
    )

st.markdown("---")

st.markdown(
    '<div class="form-heading">02 — Características técnicas</div>',
    unsafe_allow_html=True
)

col3, col4 = st.columns(2)

with col3:
    combustivel = st.selectbox(
        "Combustível",
        ["gas", "diesel", "electric", "hybrid", "other"],
        format_func=traduzir_opcao
    )

    cilindros = st.selectbox(
        "Motor / cilindros",
        ["4 cylinders", "6 cylinders", "8 cylinders", "other"],
        format_func=traduzir_opcao
    )

with col4:
    transmissao = st.selectbox(
        "Transmissão",
        ["automatic", "manual", "other"],
        format_func=traduzir_opcao
    )

    tracao = st.selectbox(
        "Tração",
        ["4wd", "fwd", "rwd"],
        format_func=traduzir_opcao
    )

st.markdown("---")

enviar = st.button(
    "✦  CALCULAR PREÇO DO VEÍCULO",
    use_container_width=True
)


# ==========================================
# PREVISÃO
# ==========================================

if enviar:
    if not modelo:
        st.error("O modelo de inteligência artificial não está disponível no servidor.")
    elif not fabricante.strip() or not modelo_veiculo.strip():
        st.warning("Por favor, preencha o fabricante e o modelo do veículo.")
    else:
        dados = pd.DataFrame([{
            "year": int(ano),
            "manufacturer": fabricante.strip(),
            "model": modelo_veiculo.strip(),
            "condition": condicao,
            "cylinders": cilindros,
            "fuel": combustivel,
            "odometer": float(odometro),
            "transmission": transmissao,
            "drive": tracao,
            "type": tipo
        }])

        try:
            previsao_bruta = modelo.predict(dados)[0]

            # Garante que não haja preços negativos
            previsao = max(0.0, float(previsao_bruta))

            # Conversão de dólar para real
            cotacao_dolar = 5.56
            previsao_reais = previsao * cotacao_dolar

            # Formatação em reais brasileiros
            preco_formatado = (
                f"R$ {previsao_reais:,.2f}"
                .replace(",", "X")
                .replace(".", ",")
                .replace("X", ".")
            )

            st.markdown(f"""
            <div class="result-card">
                <div class="result-label">VALOR ESTIMADO DO VEÍCULO</div>
                <div class="result-price">{preco_formatado}</div>
                <div class="result-note">
                    Estimativa convertida para reais (BRL), utilizando
                    a cotação de R$ 5,56 por dólar.
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("")

            a, b, c = st.columns(3)

            with a:
                st.markdown("""
                <div class="info-card">
                    <strong>IA</strong>
                    <span>Modelo preditivo ativo</span>
                </div>
                """, unsafe_allow_html=True)

            with b:
                st.markdown("""
                <div class="info-card">
                    <strong>10</strong>
                    <span>Características analisadas</span>
                </div>
                """, unsafe_allow_html=True)

            with c:
                st.markdown("""
                <div class="info-card">
                    <strong>ML</strong>
                    <span>Aprendizado de máquina</span>
                </div>
                """, unsafe_allow_html=True)

            st.caption(
                "Atenção: o valor apresentado é uma estimativa estatística. "
                "O preço real pode variar conforme região, conservação, "
                "oferta e demanda do mercado."
            )
        except Exception as e:
            st.error(f"Erro ao processar a estimativa. Verifique se os dados digitados coincidem com os esperados pelo modelo. Detalhe: {e}")

# ==========================================
# RODAPÉ
# ==========================================

st.markdown("""
<div class="footer">
    <strong>AutoPredict</strong> · Projeto de Machine Learning<br>
    Previsão de preços de veículos · Modelo de Regressão
</div>
""", unsafe_allow_html=True)