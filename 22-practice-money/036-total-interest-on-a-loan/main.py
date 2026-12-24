def total_interest_on_a_loan(monthly_payment, months, loan_amount):
    return monthly_payment * months - loan_amount

for monthly_payment, months, loan_amount in [(10624.1, 60, 500000), (4426.5, 24, 100000), (9000, 36, 300000)]:
    print(f"monthly_payment={monthly_payment}, months={months}, loan_amount={loan_amount} -> {total_interest_on_a_loan(monthly_payment, months, loan_amount):.2f}")
