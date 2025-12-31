#csv reader tool
import pandas as pd
#df=pd.read_csv(r"C:\Users\harsh\Desktop\Python\WEEK6")
#df.head(10)
import csv
file=r"C:\Users\harsh\Desktop\Python\WEEK6\cancer.csv"
f=open(file,'r')
print(f.read())
df=pd.read_csv(file)
print(df.head(10))
print(df.loc[2,'radius_mean'])
print(df.info())
