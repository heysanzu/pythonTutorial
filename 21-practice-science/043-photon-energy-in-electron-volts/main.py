def photon_energy_in_electron_volts(wavelength_nm):
    return 1240 / wavelength_nm

for wavelength_nm in [400, 550, 700]:
    print(f"wavelength_nm={wavelength_nm} -> {photon_energy_in_electron_volts(wavelength_nm):.2f}")
