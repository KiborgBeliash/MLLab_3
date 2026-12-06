try:
    from pgmpy.parameter_estimator import DiscreteBayesianEstimator as BE
except ImportError:
    from pgmpy.estimators import BayesianEstimator as BE

from pgmpy.factors.discrete import TabularCPD

state_names = {
    "Pclass": ["1st","2nd","3rd"],
    "Sex": ["female","male"],
    "Age": ["Child","Adult"],
    "Family": ["Alone","WithFamily"],
    "Fare": ["Low","Medium","High"],
    "Survived": ["No","Yes"],
}

def fit_laplace(net, data, edge_list, k=1):
    par = {node: [] for node in net.nodes()}
    for a, b in edge_list:
        par[b].append(a)
    cpds = []
    for var, parents in par.items():
        states = state_names[var]
        if not parents:
            counts = data[var].value_counts().reindex(states, fill_value=0).to_numpy()
            probs = (counts + k) / (counts.sum() + k * len(states))
            values = probs.reshape(-1, 1)
            cpds.append(TabularCPD(var, len(states), values, state_names={var: states}))
        else:
            ec = [len(state_names[p]) for p in parents]
            parent_states = [state_names[p] for p in parents]
            ct = (data.groupby(parents + [var]).size()
                      .unstack(var, fill_value=0)
                      .reindex(columns=states, fill_value=0))
            lookup = {}
            for idx, row in ct.iterrows():
                key = idx if isinstance(idx, tuple) else (idx,)
                lookup[key] = row.to_numpy()
            rows = []
            for combo in itertools.product(*parent_states):
                rows.append(lookup.get(combo, np.zeros(len(states))))
            counts_mat = np.array(rows)
            row_sums = counts_mat.sum(axis=1)
            probs = (counts_mat + k) / (row_sums[:, None] + k * len(states))
            values = probs.T
            cpds.append(TabularCPD(var, len(states), values,
                                   evidence=parents, evidence_card=ec,
                                   state_names={v: state_names[v] for v in [var] + parents}))
    net.add_cpds(*cpds)
    return net

fit_laplace(model, bn, edges, k=1)
print("Проверка корректности сети:", model.check_model())

print("\nCPT Fare | Pclass (со сглаживанием):\n")
print(model.get_cpds("Fare"))

cpd = model.get_cpds("Survived")
parents_order = cpd.get_evidence()
parents_states = [cpd.state_names[v] for v in parents_order]
vals = cpd.get_values()
flat = vals.reshape(vals.shape[0], -1)
yes_idx = cpd.state_names["Survived"].index("Yes")

rows = []
for j, combo in enumerate(itertools.product(*parents_states)):
    row = dict(zip(parents_order, combo))
    row["P_Yes"] = round(float(flat[yes_idx, j]), 4)
    rows.append(row)

surv_cpt_df = pd.DataFrame(rows)
print("\nCPT Survived (все 24 комбинации, по убыванию P(выжил)):\n")
print(surv_cpt_df.sort_values("P_Yes", ascending=False).to_string(index=False))