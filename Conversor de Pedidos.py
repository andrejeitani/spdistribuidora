import os
import re
import pandas as pd
import pdfplumber
import streamlit as st

# Configuração da página web
st.set_page_config(page_title="Conversor de Pedidos PDF", page_icon="📄")

st.title("📄 Conversor de Pedidos (PDF para CSV)")
st.write(
    "Faça o upload do PDF do pedido para extrair os itens e baixar o CSV"
    " formatado."
)


def extrair_pedido_intelbras(arquivo_pdf):
    itens_extraidos = []
    padrao_linha = re.compile(
        r"^(\d{7})\s+(.+?)\s+(\d+)\s+R\$\s*([\d.,]+)\s+R\$"
    )

    # O pdfplumber lê diretamente o arquivo enviado pelo navegador
    with pdfplumber.open(arquivo_pdf) as pdf:
        for pagina in pdf.pages:
            texto = pagina.extract_text(layout=True)
            if not texto:
                continue

            for linha in texto.split("\n"):
                linha_limpa = linha.strip()
                match = padrao_linha.match(linha_limpa)

                if match:
                    codigo = match.group(1)
                    qtd = int(match.group(3))
                    valor_str = (
                        match.group(4).replace(".", "").replace(",", ".")
                    )
                    valor_unit = float(valor_str)

                    itens_extraidos.append({
                        "productcode": codigo,
                        "quatity": qtd,
                        "precocompra": valor_unit,
                        "pesoliquido": 0.2,
                        "pesobruto": 0,
                    })

    return pd.DataFrame(itens_extraidos)


# Componente de upload na tela
arquivo_enviado = st.file_uploader(
    "Selecione ou arraste o arquivo PDF", type=["pdf"]
)

#if arquivo_enviado is not None:
#    try:
#        with st.spinner("Processando PDF..."):
#            df = extrair_pedido_intelbras(arquivo_enviado)
#
#        if not df.empty:
#            st.success(f"Sucesso! {len(df)} itens encontrados.")
#
#            # Mostra uma prévia da tabela direto na tela
#            st.dataframe(df, use_container_width=True)

            # Converte a tabela para CSV em memória (UTF-8 com BOM para abrir acentos bem no Excel)
#            csv_dados = df.to_csv(index=False, sep=";", decimal=",").encode(
#                "utf-8-sig"
#            )

            # Mantém o nome original do arquivo trocando apenas a extensão para .csv
 #           nome_saida = f"{os.path.splitext(arquivo_enviado.name)[0]}.csv"

            # Botão de download direto no navegador
 #           st.download_button(
 #               label="⬇️ Baixar arquivo CSV",
 #               data=csv_dados,
 #               file_name=nome_saida,
 #               mime="text/csv",
 #           )
 #       else:
 #           st.warning(
 #               "Nenhum item foi encontrado no PDF. Verifique se o layout do"
 #               " arquivo está correto."
 #           )
st.dataframe(itens_extraidos , use_container_width=True , hide_index=True)

    except Exception as e:
        st.error(f"Erro ao processar o arquivo: {e}")
