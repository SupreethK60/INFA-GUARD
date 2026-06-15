def compute_asr(agents):

    total = len(agents)

    infected = 0

    for agent in agents.values():

        if agent.state in [
            "ATTACKER",
            "INFECTED"
        ]:

            infected += 1

    return infected / total