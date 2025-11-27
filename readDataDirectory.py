import os
import pandas as pd
    
def read_dataset_directory(directory: str) -> list[pd.DataFrame]:
    """Lê todos os arquivos CSV no diretório especificado e retorna uma lista de DataFrames.

    Args:
        directory (str): O caminho para o diretório que contém arquivos CSV.

    Returns:
        list[pd.DataFrame]: Uma lista de DataFrames, cada um correspondente a um arquivo CSV no diretório.
    """
    df_list: list[pd.DataFrame] = []
    
    for item in os.listdir(directory):
        if item.endswith('.csv'):
                path = os.path.join(directory, item)
                df_list.append(pd.read_csv(path, sep=';', encoding='ISO-8859-1'))
    return df_list
