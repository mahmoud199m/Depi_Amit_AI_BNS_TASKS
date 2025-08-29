import pandas as pd
#drop columns
def drop_columns(df : pd.DataFrame,cols :list):
    df.drop(cols,axis=1,inplace=True)
#check dtypes
def check_dtype(df : pd.DataFrame):
    dtypes = df.dtypes
    nunique = df.nunique()
    dtf = pd.DataFrame({"dtypes" : dtypes , "nunique" : nunique}).T
    return dtf
#chang dtypes
def convert_dtypes(df : pd.DataFrame,cols :list,type : str):
    df[cols] = df[cols].astype(type)
#check nulls
def check_nulls(df : pd.DataFrame):
    null = df.isnull().sum()
    ratio = round((null /df.shape[0])*100 , 2 ).astype('str') + '%'
    dnull = pd.DataFrame({'Ratio %' : ratio,'Null_sum' : null}).T
    return dnull
#handling null values
def handling_nulls(df : pd.DataFrame):
    # drop coulmn
    def drop_column(df : pd.DataFrame,cols :list):
        drop_columns(df,cols)
    # drop null rows
    def drop_null_rows(col_name : str):
        df.dropna(subset=col_name, inplace=True)
    def fill_nulls_median(col_name : str):
        median = df[col_name].median() 
        df[col_name].fillna(median,inplace=True)
    def fill_nulls_mean(col_name : str):
        mean = df[col_name].mean() 
        df[col_name].fillna(mean,inplace=True)
    def fill_nulls_mode(col_name : str):
        mode = df[col_name].mode() 
        df[col_name].fillna(mode,inplace=True)


