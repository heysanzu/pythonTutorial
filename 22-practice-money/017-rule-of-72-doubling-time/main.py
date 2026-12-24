def rule_of_72_doubling_time(annual_rate):
    return 72 / annual_rate

for annual_rate in [6, 8, 12]:
    print(f"annual_rate={annual_rate} -> {rule_of_72_doubling_time(annual_rate):.2f}")
