import numpy as np
import pandas as pd

def compute_breathing_rate(signal, fs=40):
    """
    Compute breathing rate (breaths per minute) from a single breathing signal.
    Uses NumPy only.
    
    Parameters:
        signal : 1D NumPy array
        fs     : sampling frequency (default = 40 Hz)
    
    Returns:
        breathing_rate : float
    """

    mask = (signal[1:-1] > signal[:-2]) & (signal[1:-1] > signal[2:])
    peaks = np.where(mask)[0] + 1

    intervals = np.diff(peaks)
    interval_seconds = intervals / fs
    avg_duration = interval_seconds.mean()
    breathing_rate = 60 / avg_duration
    return breathing_rate

    

    # --- 1. Find local maxima -----------------------------------------
    # A point i is a maximum if:
    # signal[i] > signal[i-1] AND signal[i] > signal[i+1]
    # TODO: write code to detect peaks
    # peaks = ...

    # --- 2. Compute intervals between consecutive peaks ---------------
    # intervals = np.diff(peaks)
    # TODO: compute intervals

    # --- 3. Convert to seconds ----------------------------------------
    # interval_seconds = intervals / fs

    # --- 4. Average breath duration -----------------------------------
    # avg_duration = interval_seconds.mean()

    # --- 5. Convert to breaths per minute ------------------------------
    # breathing_rate = 60 / avg_duration

    # return breathing_rate


breathing_signals = np.load("breathing_signals.npy")
subject_info = pd.read_csv("subject_info.csv")


breathing_rates = []

for i in range(breathing_signals.shape[1]):

    rates = compute_breathing_rate(breathing_signals[:, i])
    breathing_rates.append(rates)

subject_info["breathing_rate"] = breathing_rates


print(subject_info.head())
print(subject_info.shape)
print(len(breathing_rates))


