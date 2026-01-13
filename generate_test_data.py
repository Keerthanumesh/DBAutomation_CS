
import pandas as pd

def generate_data():
    return pd.DataFrame({
        'fund_id':['FUND-1','FUND-2'],
        'date': pd.to_datetime(['2024-02-29','2024-03-01']),
        'units':[100,150],
        'nav':[10.5,11.0]
    })
