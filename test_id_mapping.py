
from src.id_mapping import normalize_fund_id

def test_id_mapping():
    assert normalize_fund_id('FUND-123') == '123'
