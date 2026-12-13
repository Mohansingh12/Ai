import calculator

def test_basic():
    assert calculator.sum(1,2) == 3
    assert calculator.subtract(2,1) == 1
    assert calculator.multiply(2,3) == 6
    assert calculator.divide(6,2) == 3
    