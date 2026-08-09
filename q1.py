import pandas as pd

df = pd.read_csv("student_performance_ml.csv")
print(df)

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print(df.info)
