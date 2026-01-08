def fee_checking(fee_amount, balance):
    if balance >= fee_amount:
        return "Payment Successful"
    else:
        return "Insufficient Funds"
# Capture user input
fee_amount = float(input("Enter the fee amount: "))
balance = float(input("Enter your account balance: "))

# Call the function
result = fee_checking(fee_amount, balance)
print(result)
