
import pandas as pd
from src.reconciliation import reconcile_counts

def test_missing_funds():
    src = pd.DataFrame({'fund_id':['1','2','3']})
    tgt = pd.DataFrame({'fund_id':['1','2']})
    missing = reconcile_counts(src, tgt, 'fund_id')
    assert missing == {'3'}
