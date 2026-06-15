class Agent:

    def __init__(self, agent_id):

        self.id = agent_id

        self.state = "BENIGN"

        self.trust = 0.5

        self.infection_score = 0.0

        self.detected = False

    def __str__(self):

        return f"Agent({self.id}, {self.state})"