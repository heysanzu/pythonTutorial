def emi(principal, annual_rate, years):
    r = annual_rate / 12 / 100
    n = years * 12
    return principal * r * (1 + r) ** n / ((1 + r) ** n - 1)

loan, rate, years = 500000, 9.5, 5
monthly = emi(loan, rate, years)
print(f"EMI: {monthly:,.2f}")
print(f"total paid: {monthly * years * 12:,.2f}")
print(f"interest paid: {monthly * years * 12 - loan:,.2f}")
