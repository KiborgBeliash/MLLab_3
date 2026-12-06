raw_fare = pd.crosstab(bn["Pclass"], bn["Fare"], normalize="index").round(3)
print("Сырые частоты Fare по классам:\n", raw_fare)

grp = bn.groupby(["Sex","Pclass","Age","Family"])["Survived"]
check = pd.DataFrame({
    "n": grp.size(),
    "raw_P_Yes": grp.apply(lambda s: (s=="Yes").mean())
}).reset_index()

merged = surv_cpt_df.merge(check, on=["Sex","Pclass","Age","Family"], how="left")
merged["n"] = merged["n"].fillna(0).astype(int)
merged["raw_P_Yes"] = merged["raw_P_Yes"].round(3)

print("\nСглаженная CPT vs сырые частоты (редкие комбинации сверху):\n")
print(merged.sort_values("n").head(10).to_string(index=False))