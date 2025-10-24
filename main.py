import streamlit as st
import pandas as pd
from app.data_loader import load_and_enrich_data
from app.metrics import calculate_kpis
from app.visuals import (
    plot_lucro_fornecedor,
    plot_margem_top_produtos,
    plot_evolucao_mensal_lucro,
    plot_estoque_critico,
    plot_lucro_negativo_por_produto
)

st.set_page_config(
    page_title="Dashboard de Estoque e Rentabilidade",
    layout="wide",
    page_icon="📊"
)

# Logo no topo
st.image("assets/logo.png", width=180)
st.title("Dashboard de Estoque e Rentabilidade")
st.markdown("### Monitoramento completo de KPIs financeiros e operacionais")

# Carregar dados
df = load_and_enrich_data()

# Sidebar
with st.sidebar:
    st.markdown("## Filtros")
    
    fornecedores = sorted(df["fornecedor"].unique())
    fornecedor_selecionado = st.multiselect("Selecione fornecedores", fornecedores, default=fornecedores)

    data_min = df["data_entrada"].min()
    data_max = df["data_entrada"].max()
    data_inicio, data_fim = st.date_input("Período de entrada", [data_min, data_max], min_value=data_min, max_value=data_max)

    top_n = st.slider("Top N Produtos/Fornecedores", min_value=5, max_value=20, value=10)

    st.markdown("---")
    st.markdown("## Exportação de Dados")
    if st.button("📥 Baixar dados filtrados CSV"):
        dados_exportar = df[
            (df["fornecedor"].isin(fornecedor_selecionado)) &
            (df["data_entrada"] >= pd.to_datetime(data_inicio)) &
            (df["data_entrada"] <= pd.to_datetime(data_fim))
        ]
        csv = dados_exportar.to_csv(index=False).encode('utf-8')
        st.download_button(label="Clique para baixar CSV", data=csv, file_name="dados_filtrados.csv", mime="text/csv")

# Filtrar dados
df_filtrado = df[
    (df["fornecedor"].isin(fornecedor_selecionado)) &
    (df["data_entrada"] >= pd.to_datetime(data_inicio)) &
    (df["data_entrada"] <= pd.to_datetime(data_fim))
]

# KPIs
kpis = calculate_kpis(df_filtrado)

# Exibir KPIs em cards com design limpo
st.markdown("### Principais Indicadores")
kpi_cols = st.columns(4)
kpi_keys = list(kpis.keys())

for i, col in enumerate(kpi_cols):
    key = kpi_keys[i]
    valor = kpis[key]
    if "R$" in key:
        col.metric(label=key, value=f"R$ {valor:,.2f}")
    elif "%" in key:
        col.metric(label=key, value=f"{valor:.2f}%")
    else:
        col.metric(label=key, value=f"{valor:,}")

# Segunda linha de KPIs se houver mais
if len(kpi_keys) > 4:
    kpi_cols2 = st.columns(len(kpi_keys) - 4)
    for i, col in enumerate(kpi_cols2):
        key = kpi_keys[4 + i]
        valor = kpis[key]
        if "R$" in key:
            col.metric(label=key, value=f"R$ {valor:,.2f}")
        elif "%" in key:
            col.metric(label=key, value=f"{valor:.2f}%")
        else:
            col.metric(label=key, value=f"{valor:,}")

st.markdown("---")

# Gráficos Top 10 lado a lado
st.markdown("### Principais Produtos e Fornecedores")
col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(plot_lucro_fornecedor(df_filtrado, top_n=top_n), use_container_width=True)
with col2:
    st.plotly_chart(plot_margem_top_produtos(df_filtrado, top_n=top_n), use_container_width=True)

# Gráficos de storytelling
st.markdown("### Evolução e Análises de Estoque")
col3, col4 = st.columns(2)
with col3:
    st.plotly_chart(plot_evolucao_mensal_lucro(df_filtrado), use_container_width=True)
with col4:
    st.plotly_chart(plot_estoque_critico(df_filtrado), use_container_width=True)

st.plotly_chart(plot_lucro_negativo_por_produto(df_filtrado, top_n=top_n), use_container_width=True)

# Tabela detalhada
st.markdown("---")
st.markdown("### Detalhamento do Estoque")
st.dataframe(df_filtrado.reset_index(drop=True))
