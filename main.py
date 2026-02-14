
import streamlit as st
import pandas as pd

# Configuração da página
st.set_page_config(page_title="Finanças", page_icon="💰", layout="centered")

# Título da página
st.markdown("""
            ## Boas Vindas ao meu projeto de finanças!
            Este projeto tem como objetivo ajudar as pessoas a entenderem melhor suas finanças pessoais e a tomarem decisões financeiras mais informadas.
            Aqui, você encontrará dicas, ferramentas e recursos para gerenciar seu dinheiro de forma eficaz.
            Vamos começar a explorar o mundo das finanças juntos!)
            """)

# Upload de arquivo CSV
file_upload = st.file_uploader(label="Faça o upload do seu arquivo CSV", type=["csv"])

# Verificação se um arquivo foi carregado
if file_upload is not None:

    # Leitura do arquivo CSV usando pandas
    df = pd.read_csv(file_upload)
    df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y").dt.date

    # Criação de um expander para mostrar os dados financeiros brutos
    exp1 = st.expander("Dados Financeiros Brutos")
    columns_fmt = st.column_config.NumberColumn("Valor", format="R$ %f")
    exp1.dataframe(df, hide_index=True, column_config={df.columns[-1]: columns_fmt})

    # Criação de um expander para mostrar os dados financeiros por instituição
    exp2 = st.expander("Instituições Financeiras")
    df_instituicao = df.pivot_table(index="Data", columns="Instituição", values="Valor")
    
    # Criação de abas para mostrar os dados, histórico e última transação
    tab_data, tab_history, tab_share = exp2.tabs(["Dados", "Histórico", "Última Transação"])

    tab_data.dataframe(df_instituicao)
    
    with tab_history:
        st.line_chart(df_instituicao)

    with tab_share:
        date = st.date_input("Data para Análise", value=df_instituicao.index.max(),
                      min_value=df_instituicao.index.min(),
                      max_value=df_instituicao.index.max())
        
        if date not in df_instituicao.index:
            st.warning("Data selecionada não encontrada. Por favor, escolha uma data válida.")
        else:
            st.bar_chart(df_instituicao.loc[date])