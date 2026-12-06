edges = [
    ("Pclass","Fare"),
    ("Pclass","Survived"),
    ("Sex","Survived"),
    ("Age","Survived"),
    ("Family","Survived"),
]

G = nx.DiGraph(edges)
print("Граф ациклический:", nx.is_directed_acyclic_graph(G))
print("Топологический порядок:", list(nx.topological_sort(G)))

model = BayesianNetwork(edges)

pos = {"Sex":(0,2), "Age":(1,2), "Family":(2,2), "Pclass":(3,2),
       "Survived":(1,0.6), "Fare":(3,0.6)}
colors = ["lightcoral" if n=="Survived" else "lightskyblue" for n in G.nodes()]

plt.figure(figsize=(9,5))
nx.draw(G, pos, with_labels=True, node_size=3200, node_color=colors,
        edgecolors="black", arrowsize=25, font_size=11, width=1.8)
plt.title("Байесовская сеть: Titanic")
plt.show()