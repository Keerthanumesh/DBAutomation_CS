
import pandas as pd
from src.calculations import calculate_aum

def test_aum_calculation():
    df = pd.DataFrame({'units':[100,200],'nav':[10,20]})
    result = calculate_aum(df)
    assert result['aum'].tolist() == [1000,4000]
