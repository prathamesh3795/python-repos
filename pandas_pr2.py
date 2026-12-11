import pandas as pd
data={ 
    "name":["sanika","sneha","sejal","ashwini"],
    "Python":[78,85,53,95],
      "DBMS":[68,85,63,45],
      "DSA": [78,35,50,55],
      "NTIM":[68,75,73,85]
      }
df=pd.DataFrame(data)
print(df)