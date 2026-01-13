
import pandas as pd

def test_deduplication():
    df = pd.DataFrame({'fund_id':['1','1','2'], 'value':[10,10,20]})
    deduped = df.drop_duplicates()
    assert len(deduped) == 2
