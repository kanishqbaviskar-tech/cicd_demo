from app import calculate_bill,customer


def test_calculate_bill():
    assert calculate_bill(43,6) == 258

def test_calculate_age():
    assert customer(34) == "Eligible"

def test_calculate_minor_age():
    assert customer(10) == "Not Eligible"