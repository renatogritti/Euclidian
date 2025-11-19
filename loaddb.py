# Import Libraries

import pandas as pd
import sqlite3
from config import DATABASE_CB
from typing import Dict

# Setup logging
import logging
logging.basicConfig(filename='loaddb.log', level= logging.ERROR)

def loaddatabase(source: str) -> Dict:
    """
    Carrega os dados do banco de dados SQLite e os transforma em um dicionário aninhado.

    A estrutura do dicionário pode ser baseada em 'pessoas' ou 'itens', dependendo
    do parâmetro de origem.

    Args:
        source (str): A fonte dos dados, pode ser 'people' ou 'item'.
                      Determina a chave principal do dicionário retornado.

    Returns:
        Dict: Um dicionário representando a base de dados em memória.
              Ex: {'Usuario1': {'FilmeA': 5.0, 'FilmeB': 3.0}}
              ou {'FilmeA': {'Usuario1': 5.0, 'Usuario2': 4.0}}
    """
    if source == 'item':
        sql = "SELECT item, people, like from data ORDER BY item"
    else:
        sql = "SELECT people, item, like from data ORDER BY people"

    base = {}
    sqliteConnection = None
    try:
        sqliteConnection = sqlite3.connect(DATABASE_CB)
        cursor = sqliteConnection.cursor()
        cursor.execute(sql)
        records = cursor.fetchall()

        if not records:
            logging.warning(f"Nenhum registro encontrado para a consulta com fonte '{source}'")
            return {}

        records_df = pd.DataFrame(records)

        if source == 'item':
            records_df.columns = ['item', 'people', 'like']
            for _, row in records_df.iterrows():
                base.setdefault(row['item'], {})
                base[row['item']][row['people']] = float(row['like'])
        else:
            records_df.columns = ['people', 'item', 'like']
            for _, row in records_df.iterrows():
                base.setdefault(row['people'], {})
                base[row['people']][row['item']] = float(row['like'])

    except sqlite3.Error as error:
        logging.error(f"Falha ao ler dados da tabela SQLite: {error}")
        return {}
    finally:
        if sqliteConnection:
            sqliteConnection.close()

    return base
