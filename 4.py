for col in bn.columns:
    print(f"{col}: {bn[col].value_counts().to_dict()}")

combo_counts = bn.groupby(["Sex","Pclass","Age","Family"]).size()

print("\nВстреченных комбинаций родителей:", len(combo_counts), "из 24 возможных")
print("Наблюдений на комбинацию: min =", combo_counts.min(),
      "| max =", combo_counts.max(),
      "| в среднем =", round(combo_counts.mean(),1))
print("\nРедкие комбинации (меньше 10 наблюдений):\n", combo_counts[combo_counts < 10])