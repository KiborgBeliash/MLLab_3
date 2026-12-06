edges_cut = [e for e in edges if e != ("Pclass","Survived")]
model_cut = BayesianNetwork(edges_cut)
fit_laplace(model_cut, bn, edges_cut, k=1)
infer_cut = VariableElimination(model_cut)

after_cut = p_state("Survived","Yes", {"Sex":"female","Pclass":"1st"}, engine=infer_cut)
female_only = p_state("Survived","Yes", {"Sex":"female"}, engine=infer_cut)

print("УДАЛЕНИЕ РЕБРА Pclass → Survived:")
print(f"  С ребром:    P(выжил | женщина, 1st) = {round(q2,4)}")
print(f"  Без ребра:   P(выжил | женщина, 1st) = {round(after_cut,4)}")
print(f"  Без ребра:   P(выжил | женщина)      = {round(female_only,4)}")