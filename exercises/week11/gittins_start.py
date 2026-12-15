# %%
"""
Oefening 2: Gittins Index
==========================
"""
import math
import numpy as np
import matplotlib.pyplot as plt


def calculate_gittins_index(n, X, t, gamma=0.9):
    if n == 0:
        return float('inf')
    else:
        exploration_term = math.sqrt((gamma * math.log(t)) / (2 * n))
        return X / n + exploration_term


class GittinsAgent:
    def __init__(self, num_arms):
        self.num_arms = num_arms
        self.counts = [0] * num_arms
        self.rewards = [0] * num_arms
        self.t = 1

    def select_arm(self):
        # TODO: kies de arm met de hoogste Gittins index
        # in plaats van de hoogste gemiddelde reward
        scores = [calculate_gittins_index(self.counts[i], self.rewards[i], self.t) for i in range(self.num_arms)]
        arm = scores.index(max(scores))
        return arm

    def update(self, arm, reward):
        self.counts[arm] += 1
        self.rewards[arm] += reward
        self.t += 1

def plot_results(average_rewards, true_rewards, selected_arm):
    plt.plot(average_rewards, label='Gemiddelde Reward')
    plt.plot(true_rewards[selected_arm] * np.ones_like(average_rewards),
             linestyle='--', label='True Reward (Gekozen)')
    plt.xlabel('Iteratie')
    plt.ylabel('Reward')
    plt.legend()
    plt.show()

def gittins(arms, num_iterations):
    agent = GittinsAgent(arms)
    num_arms = arms
    true_rewards = np.random.normal(0, 1, num_arms)
    # estimated_rewards = np.zeros(num_arms)
    arm_counts = np.zeros(num_arms)
    total_reward = 0
    average_rewards = []

    for _ in range(num_iterations):
        # TODO: kies between explore en exploit
        # if np.random.rand() < epsilon: explore (random arm)
        # else: exploit (arm met hoogste estimated_rewards)
        reward = 0
        arm = 0

        arm = agent.select_arm()

        # TODO: simuleer reward via np.random.normal(true_rewards[selected_arm], 1)
        # Update estimated_rewards[selected_arm] als gemiddelde
        arm_counts[arm] += 1
        reward = np.random.normal(true_rewards[arm], 1)
        agent.update(arm, reward)

        total_reward += reward
        average_rewards.append(total_reward / (_ + 1))
    return average_rewards, true_rewards

if __name__ == "__main__":
    avg_rew, true_rew = gittins(arms=5, num_iterations=10000)
    plot_results(avg_rew, true_rew, np.argmax(true_rew))
    # Test Gittins index berekening
    idx = calculate_gittins_index(10, 5, 100)
    print(f"Gittins index (n=10, X=5, t=100): {idx}")
# %%
