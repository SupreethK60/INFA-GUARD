from graph_generator import create_graph
from agent import Agent
from simulation import spread_infection
from metrics import compute_asr

import networkx as nx
import matplotlib.pyplot as plt

# Create graph
G = create_graph("random", 10)

# Create agents
agents = {}

for node in G.nodes():
    agents[node] = Agent(node)

# Make node 0 attacker
agents[0].state = "ATTACKER"
agents[0].infection_score = 1.0

# Run one infection round
for round_num in range(3):

    print(
        f"\n========== ROUND {round_num+1} =========="
    )

    spread_infection(
        G,
        agents,
        beta=0.5
    )

    for agent in agents.values():

        print(agent)

# Print agent states
print("\nAgent States:\n")

for agent in agents.values():
    print(agent)
asr = compute_asr(agents)

print(
    f"ASR = {asr:.2f}"
)
# Assign colors
colors = []

for node in G.nodes():

    if agents[node].state == "ATTACKER":
        colors.append("red")

    elif agents[node].state == "INFECTED":
        colors.append("orange")

    else:
        colors.append("green")

# Draw graph
nx.draw(
    G,
    with_labels=True,
    node_color=colors,
    node_size=1000
)

plt.show()