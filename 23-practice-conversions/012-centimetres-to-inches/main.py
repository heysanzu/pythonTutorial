def centimetres_to_inches(cm):
    return cm / 2.54

for cm in [2.54, 30, 170, 180]:
    print(f"cm={cm} -> {centimetres_to_inches(cm):.2f}")
