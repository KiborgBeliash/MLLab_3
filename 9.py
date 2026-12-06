steps = [
    ("Ничего не известно", {}),
    ("Известно: женщина", {"Sex":"female"}),
    ("+ 1-й класс", {"Sex":"female","Pclass":"1st"}),
    ("+ дорогой билет (Fare=High)", {"Sex":"female","Pclass":"1st","Fare":"High"}),
    ("+ ребёнок (Age=Child)", {"Sex":"female","Pclass":"1st","Fare":"High","Age":"Child"}),
]

rows = []
for name, ev in steps:
    rows.append({"Что известно": name, "P(выжил)": round(p_state("Survived","Yes", ev), 4)})
ev_table = pd.DataFrame(rows)
print("ЭКСПЕРИМЕНТ С EVIDENCE:\n", ev_table.to_string(index=False))

delta_fare = ev_table.loc[3,"P(выжил)"] - ev_table.loc[2,"P(выжил)"]
print(f"\nИзменение при добавлении Fare=High (класс уже известен): {round(delta_fare,4)}")

plt.figure(figsize=(8,4))
plt.plot(range(5), ev_table["P(выжил)"], marker="o", linewidth=2, color="steelblue")
plt.xticks(range(5), ["—", "Sex", "+Pclass", "+Fare", "+Age"])
plt.ylabel("P(выжил)")
plt.title("Как знание меняет вероятность выживания")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()