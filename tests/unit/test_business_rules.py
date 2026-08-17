from decimal import Decimal
from lakehouse_lab.business_rules import normalize_country, net_amount, valid_order_status

def test_normalize_country():
    assert normalize_country(' France ') == 'FR'
    assert normalize_country('DE') == 'DE'
    assert normalize_country(None) == 'UNKNOWN'

def test_net_amount():
    assert net_amount('100.00','10.00') == Decimal('90.00')

def test_status():
    assert valid_order_status('PAID')
    assert not valid_order_status('BROKEN')
