import pandas as pd

def load_data(file_path):
    df = pd.read_csv(file_path)
    df['Date'] = pd.to_datetime(df['Date'])
    return df

def total_sales_by_store(df):
    return df.groupby('Store')['Sales'].sum().sort_values(ascending=False)

def average_sales(df):
    return df['Sales'].mean()

def best_store(df):
    totals = total_sales_by_store(df)
    return totals.idxmax(), totals.max()

def sales_trend(df):
    return df.groupby('Date')['Sales'].sum()