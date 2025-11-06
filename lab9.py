import numpy as np

# Function 1: Read values from a file into an array
# This function reads numerical values from a text file and stores them.
def read_values_from_file(filename):
    with open(filename, 'r') as file:
        values = [float(line.strip()) for line in file]
    return np.array(values)

print(read_values_from_file(r"C:\Users\2482009\Downloads\test_values.txt"))

# Function 2: Read Oscillatory Wave Data and Compute Statistics
# This function reads a file containing wave data with length and amplitude values into a NumPy array.
# It also computes the mean and maximum amplitude.
def read_oscillatory_wave_data(filename):
    data = np.loadtxt(filename, delimiter=',') # Assuming CSV format
    lengths = data[:, 0]
    amplitudes = data[:, 1]
    mean_amplitude = np.mean(amplitudes)
    max_amplitude = np.max(amplitudes)
    return data, mean_amplitude, max_amplitude

print(read_oscillatory_wave_data(r"C:\Users\2482009\Downloads\test_oscillatory_wave.csv"))

# Function 3: Read Standing Wave Data and Compute Wave Speed
# This function reads a file containing standing wave data with length and tension values into a NumPy array.
# It also computes the wave speed using \( v = \text{sqrt}(T/\mu) \), where \( \mu = \text{mass per unit length} \) (assumed to be 1 for simplicity).
def read_standing_wave_data(filename):
    data = np.loadtxt(filename, delimiter=',') # Assuming CSV format
    lengths = data[:, 0]
    tensions = data[:, 1]
    wave_speeds = np.sqrt(tensions / 1) # Assuming mass per unit length = 1
    return data, wave_speeds

print(read_standing_wave_data(r"C:\Users\2482009\Downloads\test_standing_wave.csv"))