import pandas as pd
# reading
def read_csv(path):
    df = pd.read_csv(path)
    return df
def read_excel(path):
    df = pd.read_excel(path)
    return df
def read_json(path):
    df = pd.read_json(path)
    return df
def read_db(conn):
    df = pd.read_sql('SELECT * FROM customers',conn)
    return df
# saving

def save_to_csv(df : pd.DataFrame,path):
    df.to_csv(path,index=False)

def save_to_excel(df : pd.DataFrame,path):
    df.to_excel(path,index=False)

def save_to_json(df : pd.DataFrame,path):
    df.to_json(path, orient='records', indent=4)

def save_to_db(df : pd.DataFrame,conn,table_name):
    df.to_sql(table_name, conn, if_exists='replace')




