import pandas as pd

def fillna_text(dataframe):
    text_columns = dataframe.select_dtypes(include="object").columns
    dataframe[text_columns] = dataframe[text_columns].fillna("Unknown")
    return dataframe

def to_numeric(dataframe, columns):
    for col in columns:    
        dataframe[col] = pd.to_numeric(dataframe[col], errors="coerce")
    return dataframe

def strip_whitespace(dataframe):
    columns = dataframe.select_dtypes(include="object").columns
    for col in columns:
        dataframe[col] = dataframe[col].str.strip()
    return dataframe