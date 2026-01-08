def fee_checking(fee_amount, balance):
    if balance >= fee_amount:
        return "Payment Successful"
    else:
        return "Insufficient Funds"
print(fee_checking(50, 100))  # Example usage
