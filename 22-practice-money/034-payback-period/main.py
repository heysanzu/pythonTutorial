def payback_period(investment, yearly_profit):
    return investment / yearly_profit

for investment, yearly_profit in [(100000, 25000), (50000, 8000), (12000, 6000)]:
    print(f"investment={investment}, yearly_profit={yearly_profit} -> {payback_period(investment, yearly_profit):.2f}")
