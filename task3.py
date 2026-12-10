import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from task2 import compute_breathing_rate

# Load data
signals = np.load("breathing_signals.npy")
subject_info = pd.read_csv("subject_info.csv")

# Compute breathing rate for all 100 subjects
breathing_rates = [compute_breathing_rate(signals[:, i]) for i in range(signals.shape[1])]
subject_info["breathing_rate"] = breathing_rates

# Create scatter plot of Age vs. Breathing Rate
plt.figure(figsize=(8, 5))
plt.scatter(subject_info["age"], subject_info["breathing_rate"], color="teal", alpha=0.8, edgecolors="k")
plt.xlabel("Age (years)", fontsize=12)
plt.ylabel("Breathing rate (breaths per minute)", fontsize=12)
plt.title("Breathing Rate vs. Age", fontsize=14)
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# WRITTEN RESPONSE
# write your comments on the plot here
"""
There is a clear negative trend between age and breathing rate: as age increases, 
breathing rate tends to decrease. Younger subjects (under 20 years old) generally have 
higher breathing rates around 20 to 30 breaths per minute, whereas older adults 
(ages 50 to 70) stabilize at a lower rate around 12 to 16 breaths per minute.
"""
