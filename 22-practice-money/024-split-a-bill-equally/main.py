def split_a_bill_equally(total, people):
    return total / people

for total, people in [(1200, 4), (2550, 6), (999, 3)]:
    print(f"total={total}, people={people} -> {split_a_bill_equally(total, people):.2f}")
