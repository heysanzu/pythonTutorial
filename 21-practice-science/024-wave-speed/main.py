def wave_speed(frequency, wavelength):
    return frequency * wavelength

for frequency, wavelength in [(50, 2), (440, 0.78), (100, 3.4)]:
    print(f"frequency={frequency}, wavelength={wavelength} -> {wave_speed(frequency, wavelength):.2f}")
