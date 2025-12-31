#Summary functions
import pandas as pd
import numpy as np

df = pd.read_csv("students.csv")

# 1. Identify missing values and quantify them per column
missing_values = df.isnull().sum()
print("Missing Values per Column:\n", missing_values)

# 2. Calculate correlation matrix
correlation_matrix = df.corr(numeric_only=True)
print("\nCorrelation Matrix:\n", correlation_matrix)

# 3. Group data by subject and compute average score per subject
# (Assuming columns: 'Subject' and 'Score')
avg_score_subject = df.groupby("Subject")["Score"].mean()
print("\nAverage Score per Subject:\n", avg_score_subject)

# 4. Find top 3 students with highest aggregate scores across all subjects
# (Assuming: columns 'Student' and subject score columns: ['Math', 'Science', 'English'])
subject_cols = ["Math", "Science", "English"]  # update with your dataset
df["Total_Score"] = df[subject_cols].sum(axis=1)
top3_students = df.nlargest(3, "Total_Score")[["Student", "Total_Score"]]
print("\nTop 3 Students:\n", top3_students)

# 5. Identify outliers using IQR
Q1 = df[subject_cols].quantile(0.25)
Q3 = df[subject_cols].quantile(0.75)
IQR = Q3 - Q1
outliers = ((df[subject_cols] < (Q1 - 1.5 * IQR)) | (df[subject_cols] > (Q3 + 1.5 * IQR)))
print("\nOutliers Detected:\n", outliers.sum())

# 6. Frequency distribution for categorical columns (e.g., 'Gender' or 'Department')
gender_dist = df["Gender"].value_counts()
department_dist = df["Department"].value_counts()
print("\nGender Distribution:\n", gender_dist)
print("\nDepartment Distribution:\n", department_dist)

# 7. Calculate pass percentage per subject (threshold = 50)
pass_threshold = 50
pass_percent = (df[subject_cols] >= pass_threshold).sum() / len(df) * 100
print("\nPass Percentage per Subject:\n", pass_percent)
