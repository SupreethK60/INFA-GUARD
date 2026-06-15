from graph_generator import create_graph
from agent import Agent
from simulation import spread_infection

def simulate(
    beta,
    trust,
    rounds,
    topology,
    num_agents
):

    G = create_graph(
        topology,
        num_agents
    )

    agents = {}

    for node in G.nodes():

        agents[node] = Agent(node)

    agents[0].state = "ATTACKER"

    asr_history = []

    for _ in range(rounds):

        spread_infection(
            G,
            agents,
            beta,
            trust
        )

        infected = 0

        for agent in agents.values():

            if agent.state in [
                "ATTACKER",
                "INFECTED"
            ]:

                infected += 1

        asr = infected / len(agents)

        asr_history.append(asr)

    return {
        "graph": G,
        "agents": agents,
        "asr_history": asr_history
    }