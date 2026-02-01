import pandas as pd
import os # bibilotec igual a terminal
import glob

# Função de Extract que le e consolida json
def extrair_dados_e_consolidar(pasta: str) -> pd.DataFrame:
    arquivos_json=glob.glob(os.path.join(pasta, '*.json'))  #busca automática por todos os arquivos .json dentro de uma pasta e devolve uma lista com os caminhos desses arquivos.
    df_list=[pd.read_json(arquivo) for arquivo in arquivos_json]  #cria uma lista de DataFrames, lendo cada arquivo JSON 
    df_total=pd.concat(df_list, ignore_index=True)  # junta todos os DataFrames da lista df_list em um único DataFrame, formando uma tabela única.
    return df_total

#Função que transforma

def calcular_kpi_de_total_de_vendar(df: pd.DataFrame)  -> pd.DataFrame:
    df["Total"]=df["Quantidade"]* df["Venda"]
    return df

def carregar_dados(df: pd.DataFrame, format_saida: list):
    for formato in format_saida:
        if formato=='csv':
            df.to_csv("dados.csv", index=False)
        if formato=='parquet':
            df.to_parquet("dados.parquet")


def pipeline_calcula_kpi_vendas_consolidado(pasta: str,formato_de_saida: list):
    data_frame=extrair_dados_e_consolidar(pasta)
    data_frame_calculado=calcular_kpi_de_total_de_vendar(data_frame)
    carregar_dados(data_frame_calculado,formato_de_saida)

    

