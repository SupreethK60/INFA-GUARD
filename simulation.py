import random

def spread_infection(
    G,
    agents,
    beta,
    trust
):

    newly_infected = []

    for node in G.nodes():

        agent = agents[node]

        if agent.state != "BENIGN":
            continue

        infection_probability = 0

        for neighbor in G.neighbors(node):

            neighbor_agent = agents[neighbor]

            if neighbor_agent.state in [
                "ATTACKER",
                "INFECTED"
            ]:

                infection_probability += (
                    beta *
                    trust
                )

        infection_probability = min(
            infection_probability,
            1.0
        )

        if random.random() < infection_probability:

            newly_infected.append(node)

    for node in newly_infected:

        agents[node].state = "INFECTED"

    return len(newly_infected)