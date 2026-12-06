infer = VariableElimination(model)

def p_state(var, state, evidence=None, engine=None):
    eng = engine if engine is not None else infer
    res = eng.query([var], evidence=evidence if evidence else {}, show_progress=False)
    return float(res.values[res.state_names[var].index(state)])

q1_before = p_state("Survived","Yes")
q1_after = p_state("Survived","Yes", {"Sex":"female"})
print("ВОПРОС 1: влияние пола")
print(f"  P(выжил) = {round(q1_before,4)}  →  P(выжил | женщина) = {round(q1_after,4)}  (Δ = {round(q1_after-q1_before,4)})")

q2 = p_state("Survived","Yes", {"Sex":"female","Pclass":"1st"})
print("\nВОПРОС 2: два благоприятных фактора")
print(f"  P(выжил | женщина, 1st) = {round(q2,4)}")

q3_before = p_state("Pclass","1st")
q3_after = p_state("Pclass","1st", {"Survived":"Yes"})
print("\nВОПРОС 3: обратный вывод (от следствия к причине)")
print(f"  P(1st) = {round(q3_before,4)}  →  P(1st | выжил) = {round(q3_after,4)}")

q4_before = q3_after
q4_after = p_state("Pclass","1st", {"Survived":"Yes","Sex":"male"})
print("\nВОПРОС 4: объяснение прочь (коллайдер)")
print(f"  P(1st | выжил) = {round(q4_before,4)}  →  P(1st | выжил, мужчина) = {round(q4_after,4)}")