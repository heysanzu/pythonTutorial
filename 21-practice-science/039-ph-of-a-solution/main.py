import math

def ph_of_a_solution(hydrogen_ion_concentration):
    return -math.log10(hydrogen_ion_concentration)

for hydrogen_ion_concentration in [0.1, 0.001, 1e-07]:
    print(f"hydrogen_ion_concentration={hydrogen_ion_concentration} -> {ph_of_a_solution(hydrogen_ion_concentration):.2f}")
