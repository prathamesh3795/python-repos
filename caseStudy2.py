import numpy as np 
import pandas as pd 
import seaborn as sns 
import matplotlib.pyplot as plt

# load dataset
crashes = sns.load_dataset("car_crashes")

# total=crashes['total'].to_numpy()

# print(crashes.head(5))

arr = np.array(crashes["total"])
print(arr)

s = pd.Series(crashes["alcohol"])
print(s)

# 3. Check for mis ing values & fill missing not_distracted with mean. (5 M) 
missing_not_distracted = crashes["not_distracted"].isna().sum() 
mean_not_distracted = crashes["not_distracted"].mean()

crashes["not_distracted"] = crashes["not_distracted"].fillna(mean_not_distracted)

print("3. Missing values in 'not_distracted':", missing_not_distracted) 
print("Filled missing values with mean:", mean_not_distracted, "\n")



# 4.Select rows w ne speeding rate is greater than median. (5 M) 

median_speeding = crashes["speeding"].median()

high_speeding = crashes[crashes["speeding"] > median_speeding]

print("4. Rows where speeding > median (first 5 rows):")
print(high_speeding.head(), "\n")

#5. Plot a scatter plot of alcohol vs speeding. (8 M) 

print("5. Scatter plot of Alcohol vs Speeding displayed.\n")

plt.figure(figsize=(8, 6))

plt.scatter(crashes["alcohol"], crashes["speeding"]) 
plt.xlabel("Alcohol-related Crashes (%)") 
plt.ylabel("Speeding Rate (%)") 
plt.title("Scatter Plot: Alcohol vs Speeding") 
plt.grid(True)

plt.show()