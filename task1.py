import pandas as pd

# Load dataset
df = pd.read_csv("titanic_enhanced.csv")

# Check dataset
print("Missing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

df["Cabin"] = df["Cabin"].fillna("Unknown")
df["Occupation"] = df["Occupation"].fillna("Unknown")
df["Deck"] = df["Deck"].fillna("Unknown")
df["EducationLevel"] = df["EducationLevel"].fillna("Unknown")

# Standardize text
for col in ["Name", "Gender", "Embarked"]:
    df[col] = df[col].astype(str).str.strip()

# Save cleaned dataset
df.to_csv("cleaned_titanic.csv", index=False)

print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nData Cleaning Complete")