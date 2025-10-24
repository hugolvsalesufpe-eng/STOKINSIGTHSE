import plotly.express as px

def plot_lucro_fornecedor(df, top_n=10):
    grouped = df.groupby("fornecedor")["lucro_liquido"].sum().sort_values(ascending=False).head(top_n)
    fig = px.bar(grouped, title=f"Top {top_n} Fornecedores por Lucro Líquido", labels={"value": "Lucro Líquido (R$)", "index": "Fornecedor"})
    fig.update_layout(yaxis_tickprefix="R$ ", yaxis_tickformat=",", title_font=dict(size=16))
    return fig

def plot_margem_top_produtos(df, top_n=10):
    grouped = df.groupby("descricao")["margem_percentual"].mean().sort_values(ascending=False).head(top_n)
    fig = px.bar(grouped, title=f"Top {top_n} Produtos por Margem Média (%)", labels={"value": "Margem Média (%)", "index": "Produto"})
    fig.update_layout(title_font=dict(size=16))
    return fig

def plot_evolucao_mensal_lucro(df):
    grouped = df.groupby("mes")["lucro_liquido"].sum().reset_index()
    fig = px.line(grouped, x="mes", y="lucro_liquido", title="Evolução Mensal do Lucro Líquido", labels={"mes": "Mês", "lucro_liquido": "Lucro Líquido (R$)"})
    fig.update_layout(yaxis_tickprefix="R$ ", yaxis_tickformat=",", title_font=dict(size=16))
    return fig

def plot_estoque_critico(df):
    grouped = df.groupby("estoque_critico")["descricao"].count().reset_index()
    grouped["estoque_critico"] = grouped["estoque_critico"].map({True: "Crítico", False: "Normal"})
    fig = px.pie(grouped, values="descricao", names="estoque_critico", title="Proporção de Itens em Estoque Crítico")
    fig.update_traces(textposition='inside', textinfo='percent+label')
    return fig

def plot_lucro_negativo_por_produto(df, top_n=10):
    negativos = df[df["lucro_negativo"]]
    grouped = negativos.groupby("descricao")["lucro_liquido"].sum().sort_values().head(top_n)
    fig = px.bar(grouped, title=f"Top {top_n} Produtos com Maior Prejuízo", labels={"value": "Lucro Líquido (R$)", "index": "Produto"})
    fig.update_layout(yaxis_tickprefix="R$ ", yaxis_tickformat=",", title_font=dict(size=16))
    return fig
