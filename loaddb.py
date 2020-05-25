# Import Libraries

import pandas as pd
import sqlite3
from config import *

# Setup logging
import logging
logging.basicConfig(filename='loaddb.log', level= logging.ERROR)

def loaddatabase(peopleoritem):

    if peopleoritem=='item':
        sql = "SELECT item, people, like from data ORDER BY item"
    else:
        sql = "SELECT people, item, like from data ORDER BY people"    

    try:
        connection = PATH + DATABASE_CB
        sqliteConnection = sqlite3.connect(connection)
        cursor = sqliteConnection.cursor()
        cursor.execute(sql)
        records = cursor.fetchall()         

    except sqlite3.Error as error:
        logging.error( error + "Euclid " + "Failed to read data from sqlite table")

    sqliteConnection.close()

    records = pd.DataFrame(records)
    base = {}
    
    if peopleoritem=='item':
        records.columns = ['item', 'people', 'like']
        for i, r in records.iterrows():
            base.setdefault(r['item'], {})
            base[r['item']] [r['people']] = float(r['like'])
    else:
        records.columns = ['people', 'item', 'like']
        for i, r in records.iterrows():
            base.setdefault(r['people'], {})
            base[r['people']] [r['item']] = float(r['like'])

    return base
