import streamlit as st
import pandas as pd

# Função para formatar valores em Real (pt-BR)
def formatar_real(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# Função para calcular taxas
def calcular_taxas(valor_venda, tipo_venda, qtd_parcelas, antecipar, taxa_antecipacao):
    # Definir taxa da maquininha conforme tipo de venda
    if tipo_venda == "Recorrente / 1x":
        taxa_maquininha = 0.0249
    elif tipo_venda == "Parcelado (2 até 6x)":
        taxa_maquininha = 0.0269
    else:  # Parcelado (7 até 12x)
        taxa_maquininha = 0.0299

    # Calcular valor com taxa da maquininha
    valor_taxa = valor_venda * taxa_maquininha
    valor_liquido = valor_venda - valor_taxa

    desconto_antecipacao_v = 0
    if antecipar == "Sim":
        # taxa_antecipacao é % ao mês → proporcional ao número de parcelas
        desconto_antecipacao_v = valor_liquido * (taxa_antecipacao / 100) * qtd_parcelas
        valor_liquido -= desconto_antecipacao_v

    return {
        "valor_venda": valor_venda,
        "tipo_venda": tipo_venda,
        "qtd_parcelas": qtd_parcelas,
        "antecipar": antecipar,
        "taxa": valor_taxa,
        "desconto_antecipacao_v": desconto_antecipacao_v,
        "valor_liquido": valor_liquido,
    }

# ---------------------- INTERFACE STREAMLIT ----------------------
st.title("💳 Calculadora de Taxas - Maquininha")

# Inputs
valor_venda = st.number_input("💰 Valor da venda (R$)", min_value=0.0, format="%.2f")

tipo_venda = st.radio(
    "📌 Tipo de venda",
    ["Recorrente / 1x", "Parcelado (2 até 6x)", "Parcelado (7 até 12x)"]
)

qtd_parcelas = st.number_input("🔢 Quantidade de parcelas", min_value=1, max_value=12, value=1)

antecipar = st.radio("⏩ Vai antecipar?", ["Não", "Sim"])

taxa_antecipacao = 0.0
if antecipar == "Sim":
    taxa_antecipacao = st.number_input("📉 Taxa de antecipação (% ao mês)", min_value=0.0, format="%.2f")

# Botão de cálculo
if st.button("Calcular"):
    resultado = calcular_taxas(valor_venda, tipo_venda, qtd_parcelas, antecipar, taxa_antecipacao)

    resumo = {
        "Valor da Venda": formatar_real(resultado['valor_venda']),
        "Tipo de Venda": resultado['tipo_venda'],
        "Quantidade de Parcelas": resultado['qtd_parcelas'],
        "Vai Antecipar": resultado['antecipar'],
        "Taxa da Maquininha": formatar_real(resultado['taxa']),
        "Desconto Antecipação": formatar_real(resultado['desconto_antecipacao_v']),
        "Valor a Receber Líquido": formatar_real(resultado['valor_liquido']),
    }

    df_resumo = pd.DataFrame(resumo.items(), columns=["Descrição", "Valor"])
    st.table(df_resumo)
