bn = pd.DataFrame()
bn["Pclass"] = df_clean["Pclass"].map({1:"1st", 2:"2nd", 3:"3rd"})
bn["Sex"] = df_clean["Sex"]
bn["Age"] = np.where(df_clean["Age"] < 18, "Child", "Adult")
bn["Family"] = np.where(df_clean["SibSp"] + df_clean["Parch"] == 0, "Alone", "WithFamily")
bn["Fare"] = pd.qcut(df_clean["Fare"], q=3, labels=["Low","Medium","High"]).astype(str)
bn["Survived"] = df_clean["Survived"].map({0:"No", 1:"Yes"})

print("Таблица для сети:", bn.shape)
print("\nПервые строки:\n", bn.head())