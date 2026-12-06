df = pd.read_csv(path + "/Titanic-Dataset.csv")

print("Shape:", df.shape)
print("\nПропуски до обработки:\n", df.isna().sum())

df_clean = df.copy()
df_clean = df_clean.drop(columns=["PassengerId","Name","Ticket","Cabin"])
df_clean["Embarked"] = df_clean["Embarked"].fillna(df_clean["Embarked"].mode()[0])
age_median = df_clean.groupby("Sex")["Age"].transform("median")
df_clean["Age"] = df_clean["Age"].fillna(age_median)

print("\nПропуски после обработки:\n", df_clean.isna().sum())
print("\nSurvived:\n", df_clean["Survived"].value_counts())