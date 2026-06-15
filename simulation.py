import random

def spread_infection(G, agents, beta):

    newly_infected = []

    for node in G.nodes():

        agent = agents[node]

        if agent.state != "BENIGN":
            continue

        infection_probability = 0

        for neighbor in G.neighbors(node):

            neighbor_agent = agents[neighbor]

            print(
                f"Node {node} checking neighbor {neighbor} "
                f"state={neighbor_agent.state}"
            )

            if neighbor_agent.state in [
                "ATTACKER",
                "INFECTED"
            ]:

                infection_probability += 1

        print(
            f"Node {node} final infection_probability="
            f"{infection_probability}"
        )

        if infection_probability > 0:

            newly_infected.append(node)

    print("NEWLY INFECTED:", newly_infected)

    for node in newly_infected:

        agents[node].state = "INFECTED"