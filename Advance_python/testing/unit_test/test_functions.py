import functions

def test_sum():
    assert functions.sum(1,2) == 3
def test_subtract():
    assert functions.subtract(2,1) == 1
def test_multiply():
    assert functions.multiply(2,3) == 6
def test_divide():
    assert functions.divide(6,2) == 3
def test_is_valid_amount():
    assert functions.is_valid_amount(10) == True
    assert functions.is_valid_amount(-5) == False