
import pandas as pd

def calculate_aum(df):
    df = df.copy()
    df['aum'] = df['units'] * df['nav']
    return df

def calculate_ytd(df):
    df = df.copy()
    df['year'] = df['date'].dt.year
    df['ytd_aum'] = df.groupby(['fund_id','year'])['aum'].cumsum()
    return df
