from pathlib import Path

import pandas as pd
import streamlit as st


st.set_page_config(
    page_title="Visualização de resultados",
    layout="wide",
)

st.title("Gerência de Categorias de Produtos")
st.write("Painel com os resultados da análise por categoria.")


PASTA_PROJETO = Path(__file__).resolve().parent
ARQUIVO_RESULTANTE = PASTA_PROJETO / "indicadores_por_categoria.csv"

if not ARQUIVO_RESULTANTE.exists():
    st.error(
        "O arquivo indicadores_por_categoria.csv não foi encontrado."
    "Rode as frente na seguencia correta"
    )
    st.stop()

df = pd.read_csv(ARQUIVO_RESULTANTE)


# Navegação entre as páginas
pagina = st.sidebar.radio(
    "Navegação",
    [
        "Visão geral",
        "Análise de problemas",
        "Detalhamento",
    ],
)

st.sidebar.subheader("Filtros")

volume_maximo = int(df["quantidade_itens"].max())
volume_minimo = st.sidebar.slider(
    "Volume mínimo de itens",
    min_value=0,
    max_value=volume_maximo,
    value=0,
    step=10,
)

lista_categorias = sorted(df["product_category_name"].dropna().unique())
categorias_selecionadas = st.sidebar.multiselect(
    "Categorias",
    options=lista_categorias,
    default=lista_categorias,
)

df_filtrado = df[
    (df["quantidade_itens"] >= volume_minimo)
    & df["product_category_name"].isin(categorias_selecionadas)
]


if df_filtrado.empty:
    st.info("Nenhuma categoria corresponde aos filtros selecionados.")

elif pagina == "Visão geral":
    st.header("Visão geral")

    total_itens = int(df_filtrado["quantidade_itens"].sum())
    total_categorias = df_filtrado["product_category_name"].nunique()

    coluna1, coluna2 = st.columns(2)
    coluna1.metric("Itens nas categorias selecionadas", total_itens)
    coluna2.metric("Categorias selecionadas", total_categorias)

    st.subheader("Categorias com mais itens")
    categorias_com_mais_itens = df_filtrado.nlargest(
        10,
        "quantidade_itens",
    )
    st.bar_chart(
        categorias_com_mais_itens,
        x="product_category_name",
        y="quantidade_itens",
    )

    st.subheader("Volume e indicadores dessas categorias")
    st.dataframe(
        categorias_com_mais_itens[
            [
                "product_category_name",
                "quantidade_itens",
                "percentual_atrasos",
                "percentual_avaliacoes_baixas",
                "percentual_frete_medio",
            ]
        ],
        hide_index=True,
        width="stretch",
    )

elif pagina == "Análise de problemas":
    st.header("Análise de problemas")
    st.write(
        "A página destaca as categorias com os maiores valores observados. "
        "O volume de itens ajuda a entender o tamanho de cada grupo."
    )

    st.subheader("Categorias com maiores taxas de atraso")
    maiores_atrasos = df_filtrado.nlargest(10, "percentual_atrasos")
    st.bar_chart(
        maiores_atrasos,
        x="product_category_name",
        y="percentual_atrasos",
    )
    st.dataframe(
        maiores_atrasos[
            [
                "product_category_name",
                "quantidade_itens",
                "percentual_atrasos",
            ]
        ],
        hide_index=True,
        width="stretch",
    )

    st.subheader("Categorias com maiores taxas de avaliações baixas")
    maiores_avaliacoes_baixas = df_filtrado.nlargest(
        10,
        "percentual_avaliacoes_baixas",
    )
    st.bar_chart(
        maiores_avaliacoes_baixas,
        x="product_category_name",
        y="percentual_avaliacoes_baixas",
    )
    st.dataframe(
        maiores_avaliacoes_baixas[
            [
                "product_category_name",
                "quantidade_itens",
                "percentual_avaliacoes_baixas",
            ]
        ],
        hide_index=True,
        width="stretch",
    )

    st.subheader("Categorias com maiores médias de frete")
    maiores_fretes = df_filtrado.nlargest(10, "percentual_frete_medio")
    st.bar_chart(
        maiores_fretes,
        x="product_category_name",
        y="percentual_frete_medio",
    )
    st.dataframe(
        maiores_fretes[
            [
                "product_category_name",
                "quantidade_itens",
                "percentual_frete_medio",
            ]
        ],
        hide_index=True,
        width="stretch",
    )

    st.caption(
        "Os gráficos mostram as maiores taxas observadas. Não foi definido "
        "um limite fixo para chamar uma categoria de problemática."
    )

else:
    st.header("Detalhamento das categorias")
    st.write("Use os filtros da barra lateral para explorar os resultados.")

    st.dataframe(
        df_filtrado[
            [
                "product_category_name",
                "quantidade_itens",
                "percentual_atrasos",
                "percentual_avaliacoes_baixas",
                "percentual_frete_medio",
            ]
        ].sort_values("quantidade_itens", ascending=False),
        hide_index=True,
        width="stretch",
    )
