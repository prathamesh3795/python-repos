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

