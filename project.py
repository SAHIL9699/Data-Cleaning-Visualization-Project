import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Sample dataset generation
np.random.seed(42)
df = pd.DataFrame({
    "Age": np.random.randint(18, 60, 200),
    "Salary": np.random.randint(20000, 100000, 200),
    "Department": np.random.choice(["IT", "HR", "Sales", "Finance"], 200)
})

# Add missing values and duplicates
df.loc[0, "Age"] = np.nan
df = pd.concat([df, df.iloc[:5]], ignore_index=True)

# Cleaning
df["Age"].fillna(df["Age"].mean(), inplace=True)
df.drop_duplicates(inplace=True)

# Visualizations
plt.figure()
df["Age"].hist()
plt.title("Age Distribution")
plt.savefig("age_histogram.png")
plt.close()

plt.figure()
sns.countplot(x="Department", data=df)
plt.title("Department Count")
plt.savefig("department_count.png")
plt.close()

plt.figure()
sns.heatmap(df.select_dtypes(include=np.number).corr(), annot=True)
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png")
plt.close()

print("Project completed successfully.")
