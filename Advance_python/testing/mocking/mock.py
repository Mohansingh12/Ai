"""we use a mock object to replace a real object in our code. This is useful when we want to isolate the code we are testing from external
 dependencies, such as databases or APIs. By using a mock object, we can simulate the behavior of the real object and control its responses
   allowing us to test our code in a controlled environment."""

def payment_status(payment_gateway,transaction_id):
    response = payment_gateway.get_payment_status(transaction_id)
    if response == "success":
        return True
    else:
        return False
    