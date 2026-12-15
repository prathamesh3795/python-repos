
import pandas as pd
data={
    "name":["Rohan","Harshita","Tanmay","Chitra"],
    "marks":[78,56,42,None],
    "Attendance":[72,56,42,None]
}
df=pd.DataFrame(data)
print(df)

print(df.isnull().sum())

print (df.duplicated())

df=df.drop_duplicates()
print(df)