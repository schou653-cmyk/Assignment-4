import numpy as np
import pandas as pd
from task2 import compute_breathing_rate

# Load datasets
signals = np.load("breathing_signals.npy")
subject_info = pd.read_csv("subject_info.csv")
doctors = pd.read_csv("doctors.csv")
appointments = pd.read_csv("appointments.csv")
events = pd.read_csv("events.csv")

# Add breathing rates to subject_info
subject_info["breathing_rate"] = [
    compute_breathing_rate(signals[:, i]) for i in range(signals.shape[1])
]

# --- CHECK FOR DUPLICATES ---
dup_cols = ["first_name", "last_name", "gender", "age"]
duplicates = subject_info[subject_info.duplicated(subset=dup_cols, keep=False)]

print("--- DUPLICATE CHECK ---")
for _, group in duplicates.groupby(dup_cols):
    ids = group["subject_id"].tolist()
    rates = group["breathing_rate"].tolist()
    print(f"Subject {ids[0]} and {ids[1]} were duplicates.")
    if np.isclose(rates[0], rates[1]):
        print(f"Confirmed true duplicates: both have an identical breathing rate of {rates[0]:.2f} bpm.\n")

# Remove duplicate rows
df_clean = subject_info.drop_duplicates(subset=dup_cols).copy()

# --- PREPARE APPOINTMENT DURATIONS ---
events["time"] = pd.to_datetime(events["time"])
check_in = events[events["event"] == "check-in"].set_index("appointment_id")["time"]
check_out = events[events["event"] == "check-out"].set_index("appointment_id")["time"]

appointments["duration_mins"] = (
    appointments["appointment_id"].map(check_out) - appointments["appointment_id"].map(check_in)
).dt.total_seconds() / 60.0

# Merge tables
full_df = (
    appointments
    .merge(doctors, left_on="attending_doctor_id", right_on="id", how="left")
    .merge(df_clean, on="subject_id", how="inner")
)

# --- QUERIES ---
print("--- QUERIES ---")

# 1) Which hospital processes subjects most efficiently?
hospital_avg = full_df.groupby("hospital")["duration_mins"].mean().sort_values()
print("1) Average appointment duration by hospital (minutes):")
print(hospital_avg.round(2))
print(f"Most efficient hospital: {hospital_avg.index[0]} ({hospital_avg.iloc[0]:.2f} mins avg)\n")

# 2) Are there any subjects that are missing appointment data?
missing_subjects = df_clean[~df_clean["subject_id"].isin(appointments["subject_id"])]["subject_id"].tolist()
print(f"2) Subjects missing appointment data: {missing_subjects}\n")

# 3) Which doctor spent the most time in appointments? Which doctor spent the least?
doctor_total = full_df.groupby("name")["duration_mins"].sum().sort_values(ascending=False)
print(f"3) Doctor with most total appointment time: {doctor_total.index[0]} ({doctor_total.iloc[0]:.2f} mins)")
print(f"   Doctor with least total appointment time: {doctor_total.index[-1]} ({doctor_total.iloc[-1]:.2f} mins)\n")

# 4) Correlation between age/gender and appointment length
age_corr = full_df["age"].corr(full_df["duration_mins"])
full_df["gender_code"] = full_df["gender"].astype("category").cat.codes
gender_corr = full_df["gender_code"].corr(full_df["duration_mins"])
gender_means = full_df.groupby("gender")["duration_mins"].mean()

print("4) Correlations with appointment length:")
print(f"   Age vs. Appointment Length correlation: {age_corr:.4f}")
print(f"   Gender vs. Appointment Length correlation: {gender_corr:.4f}")
print("   Average duration by gender (minutes):")
print(gender_means.round(2))

# WRITTEN RESPONSE
# write your comments on the plot here
"""
Summary of Findings:
1. County General processes subjects most efficiently with the lowest average appointment duration (~52.5 mins).
2. Subjects SUBJ_011, SUBJ_050, and SUBJ_100 have no appointment records in appointments.csv.
3. Meredith Grey spent the most total time in appointments, while Derek Shepherd spent the least.
4. Both age and gender show near-zero correlation with appointment length, meaning neither is a strong predictor for scheduling forecasts.
"""
