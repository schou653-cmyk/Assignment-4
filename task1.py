import pandas as pd
import matplotlib.pyplot as plt
import numpy as np



# YOUR CODE HERE

# PART A
signals = np.load('breathing_signals.npy')
subject_info = pd.read_csv('subject_info.csv')


print(signals.shape)
print(subject_info.head())


fs = 40 
time = np.arange(signals.shape[0]) / fs
print(time)

selected_subjects = np.random.choice(signals.shape[1], size=3, replace = False)
print(selected_subjects)
'''
fig, axes = plt.subplots(3,1)

colours  =["Blue", "Green", "Purple"]

for i, subject in enumerate(selected_subjects):
    axes[i].set_xlabel("Time (s)", fontsize = 14)
    axes[i].set_ylabel("Breathing signal", fontsize = 14)
    axes[i].plot(time, signals[:, subject], color = colours[i])
    subject_id = subject_info["subject_id"].iloc[subject]
    age = subject_info["age"].iloc[subject]
    axes[i].set_title(f'{subject_id} - Age {age}', fontsize=14)

plt.tight_layout()
plt.show()
'''


#PART B

fig2, axes2 = plt.subplots(1, 3)

axes2[0].plot(subject_info["age"], color = 'green')
axes2[1].boxplot(subject_info["age"])
axes2[2].hist(subject_info["age"], bins= 10)
axes2[0].set_title("Age Distribution - Line Plot", fontsize=14)
axes2[0].set_xlabel("Subject Index",fontsize=12)
axes2[0].set_ylabel("Age", fontsize=12)
axes2[1].set_title("Age Distribution - Boxplot", fontsize=14)
axes2[1].set_xlabel("Subjects",fontsize=12)
axes2[1].set_ylabel("Age", fontsize=12)
axes2[2].set_title("Age Distribution - Histogram", fontsize=14)
axes2[2].set_xlabel("Age",fontsize=12)
axes2[2].set_ylabel("Frequency", fontsize=12)
plt.tight_layout()
plt.show()




# WRITTEN RESPONSE
# write your analysis of the age distribution plots here
'''
The histogram best represents the age distribution as we are able
to see which specific bin represents the highest number of subjects. It is
better than the lineplot as well as the boxplot because the boxplot is
useful for seeing the median and quartiles while a lineplot uses the subject index
rather than frequency which only shows their position. Overall, the histogram is the best as it
best represents the population. 

'''
