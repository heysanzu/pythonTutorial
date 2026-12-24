def efficiency_of_a_machine(output_energy, input_energy):
    return output_energy / input_energy * 100

for output_energy, input_energy in [(80, 100), (450, 600), (30, 120)]:
    print(f"output_energy={output_energy}, input_energy={input_energy} -> {efficiency_of_a_machine(output_energy, input_energy):.2f}")
