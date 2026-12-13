import doctest
from unittest.mock import Mock

def transfer_money(amount, payment_gateway):
    response = payment_gateway.transfer(amount)

    if response["status"] == "success":
        return "Payment completed"

    return "Payment failed"


def test_transfer():
    fake_gateway = Mock()

    fake_gateway.transfer.return_value = {
        "status": "success"
    }

    result = transfer_money(1000, fake_gateway)

    assert result == "Payment completed"
    fake_gateway.transfer.assert_called_once_with(1000)


