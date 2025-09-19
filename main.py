import numpy as np
import matplotlib.pyplot as plt

# Generate synthetic stellar spectra data
wavelengths = np.linspace(3000, 7000, 1000)  # Wavelengths in Angstroms
star1_flux = np.exp(-((wavelengths - 5000) / 500)**2) + 0.1 * np.random.randn(1000)
star2_flux = np.exp(-((wavelengths - 6000) / 600)**2) + 0.1 * np.random.randn(1000)
star3_flux = 0.8 * np.exp(-((wavelengths - 4000) / 400)**2) + 0.1 * np.random.randn(1000)


# Stack the spectra for easier processing
spectra = np.vstack((star1_flux, star2_flux, star3_flux))

# Perform a simple analysis: Calculate the mean flux for each star
mean_fluxes = np.mean(spectra, axis=1)
print("Mean fluxes:", mean_fluxes)

#Example of more sophisticated analysis: Find the peak wavelength
peak_wavelengths = wavelengths[np.argmax(spectra, axis=1)]
print("Peak wavelengths:", peak_wavelengths)


#Plot the spectra
plt.figure(figsize=(10, 6))
plt.plot(wavelengths, star1_flux, label='Star 1')
plt.plot(wavelengths, star2_flux, label='Star 2')
plt.plot(wavelengths, star3_flux, label='Star 3')
plt.xlabel('Wavelength (Angstroms)')
plt.ylabel('Flux')
plt.title('Synthetic Stellar Spectra')
plt.legend()
plt.grid(True)
plt.savefig('stellar_spectra.png') #Save the plot to a file.  No need for plt.show() in a script.

#Further analysis could involve fitting models, calculating spectral indices, etc.  This is a basic example.

#Error Handling (Illustrative)
try:
    #Some potentially problematic operation
    invalid_operation = 1/0
except ZeroDivisionError as e:
    print(f"An error occurred: {e}")
    #Handle the error appropriately, e.g., log it, use default values, etc.