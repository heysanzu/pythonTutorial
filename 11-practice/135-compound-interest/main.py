def compound(principal, rate, years, times_per_year=1):
    return principal * (1 + rate / times_per_year) ** (times_per_year * years)

principal, rate = 10000, 0.08
for year in (1, 5, 10, 20):
    simple = principal * (1 + rate * year)
    print(f"{year:>2} years  simple {simple:>10,.0f}  compound {compound(principal, rate, year):>10,.0f}  monthly {compound(principal, rate, year, 12):>10,.0f}")
