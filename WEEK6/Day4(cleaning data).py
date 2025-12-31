import pandas as pd
#Load the CSV data into a DataFrame.
df=pd.read_csv("students.csv")


#Explore the data (check missing values and data types).
df.isnull() #2 subject is null

#Handle missing values.
df['Favorite_Subject']=df['Favorite_Subject'].fillna("Unknown")
df

#Convert data types (e.g., Age to numeric).
df['Age']=pd.to_numeric(df['Age'],errors='coerce')
df
df['Age']=df['Age'].fillna(df['Age'].mean())
df

#Validate and clean email addresses.
df['Email_Valid'] = df['Email'].apply(lambda x: "@" in x and "." in x)


#Standardize text formatting.
df['Favorite_Subject']=df['Favorite_Subject'].str.title()
df

#Save the cleaned data to a new CSV file.
df=df.to_csv("cleaned data.csv")

#Optional: Analyze or filter the data (e.g., count subjects, average age, filter valid emails).
avg=(df['Age'].mean())
print(avg)