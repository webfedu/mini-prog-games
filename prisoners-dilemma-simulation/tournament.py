import random
from collections import defaultdict
from strategys import *

# ===== Settings =====
NUM_AGENTS = 500
ROUNDS_PER_MATCH = 10
EPOCHS = 2000
BONUS_ROUNDS = 0.1  # Extra rounds if cooperation reaches 100%.
START_POINTS = 0

# Payoff matrix (T > R > P > S)
T = 5  # Temptation to defect.
R = 3  # Reward for mutual cooperation.
P = -5  # Punishment for mutual defection.
S = -5  # Sucker's payoff.

# ===== Agent class =====
class Agent:
    def __init__(self, strategy_cls):
        self.strategy = strategy_cls()
        self.score = START_POINTS
        self.name = strategy_cls.__name__
        self.active = True

    def reset_strategy(self):
        self.strategy.reset()


# ===== Match between two agents =====
def play_match(agent1, agent2, rounds):
    if not (agent1.active and agent2.active):
        return

    agent1.reset_strategy()
    agent2.reset_strategy()

    total_rounds = rounds
    extra_played = False
    mutual_cooperations = 0
    r = 0

    while r < total_rounds:
        move1 = agent1.strategy.move()
        move2 = agent2.strategy.move()

        # Award points.
        if move1 == "C" and move2 == "C":
            agent1.score += R
            agent2.score += R
            mutual_cooperations += 1
        elif move1 == "D" and move2 == "D":
            agent1.score += P
            agent2.score += P
        elif move1 == "D" and move2 == "C":
            agent1.score += T
            agent2.score += S
        elif move1 == "C" and move2 == "D":
            agent1.score += S
            agent2.score += T

        # Update strategies.
        agent1.strategy.update(move1, move2)
        agent2.strategy.update(move2, move1)

        r += 1

        # Check for bonus rounds.
        if r == rounds and not extra_played:
            coop_ratio = mutual_cooperations / rounds
            if coop_ratio > 1:
                extra_rounds = int(rounds * BONUS_ROUNDS)
                total_rounds += extra_rounds
                extra_played = True

        # Check whether either agent is eliminated.
        if agent1.score < 0:
            agent1.active = False
            break
        if agent2.score < 0:
            agent2.active = False
            break


# ===== Simulation =====
def simulate():
    strategies = [
        AlwaysCooperate,
        AlwaysDefect,
        TitForTat,
        RandomStrategy,
        GenerousTitForTat,
        ForgiveTwice,
        Copycat,
        RevengeTwice,
        SuspiciousCopycat,
        ForgiveOnce,
        TwoStrikesGrim,
        OneStrikesGrim,
        TwoCoopTwoDefect,
        AlternateCooperate,
        ThreeCoopOneDefect,
    ]

    # Create agents.
    agents = [Agent(random.choice(strategies)) for _ in range(NUM_AGENTS)]

    for epoch in range(EPOCHS):
        print(f"=== Epoch {epoch + 1} ===")
        # Include only active agents.
        active_agents = [a for a in agents if a.active]
        random.shuffle(active_agents)

        # Play matches.
        for i in range(0, len(active_agents), 2):
            if i + 1 < len(active_agents):
                play_match(active_agents[i], active_agents[i+1], ROUNDS_PER_MATCH)

    # Calculate average scores.
    results = defaultdict(list)
    for agent in agents:
        results[agent.name].append(agent.score)

    scores = {strategy: sum(s) / len(s) for strategy, s in results.items()}
    scores = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    print("\n=== Results ===")
    for strategy, avg_score in scores:
        print(f"{strategy:25} | average score: {avg_score:.2f}")


if __name__ == "__main__":
    simulate()
