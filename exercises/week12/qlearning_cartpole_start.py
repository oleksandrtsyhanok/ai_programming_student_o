"""
Oefening 2: CartPole met Discretisatie & Q-learning
======================================================
"""
import os

import gymnasium as gym
import numpy as np
from gymnasium.utils.save_video import save_video


def discretize_state(state, state_bins):
    idx = []
    for i in range(len(state)):
        idx.append(np.digitize(state[i], state_bins[i]) - 1)
    return tuple(idx)


def train_cartpole(episodes=1000, record_episode=900, video_folder="videos"):
    # rgb_array: beelden als arrays i.p.v. een venster (werkt ook in de devcontainer).
    # Er wordt pas gerenderd als we env.render() oproepen, dus enkel in record_episode.
    env = gym.make('CartPole-v1', render_mode="rgb_array")

    num_bins = 10
    state_bins = [
        np.linspace(-4.8, 4.8, num_bins),      # x
        np.linspace(-4, 4, num_bins),           # x'
        np.linspace(-0.418, 0.418, num_bins),   # θ
        np.linspace(-4, 4, num_bins)            # θ'
    ]
    print(len(state_bins))

    # TODO: Q-table (vorm: (num_bins, num_bins, num_bins, num_bins, action_space.n))
    q_table = np.zeros([num_bins, num_bins, num_bins, num_bins, env.action_space.n])
    print(q_table)
    
    alpha = 0.1
    gamma = 0.99
    epsilon = 1.0
    epsilon_decay = 0.995
    epsilon_min = 0.01

    for episode in range(episodes):
        state = env.reset()
        if isinstance(state, tuple):
            state = state[0]
        state = discretize_state(state, state_bins)
        # print(state)
        done = False
        recording = (episode == record_episode)
        frames = []
        steps = 0

        if epsilon > epsilon_min:
            epsilon = epsilon * epsilon_decay

        while not done:
            if recording:
                frames.append(env.render())
            steps += 1
            # TODO: ε-greedy (met epsilon-decay)
            if np.random.rand() < epsilon:
                action = np.int64(np.random.choice([0, 1]))
            else:
                action = np.argmax(q_table[state])
            # TODO: Q-learning update

            new_state, reward, terminated, truncated, info = env.step(action)
            # print(new_state.shape)
            # n_q = (new_state, action)
            new_state = discretize_state(new_state, state_bins)

            if not terminated:
                q_table[state][action] = q_table[state][action] + alpha * (reward + gamma * max(q_table[new_state]) - q_table[state][action])
            else:
                q_table[state][action] = alpha * (reward - q_table[state][action])
            done = terminated or truncated
            state = new_state

        if recording:
            save_video(
                frames=frames,
                video_folder=video_folder,
                fps=env.metadata["render_fps"],
                name_prefix="cartpole",
                episode_index=episode,
                episode_trigger=lambda e: True,  # anders bewaart save_video enkel episodes 0, 1, 8, 27, ...
            )
            print(f"Video van episode {episode} opgeslagen in '{video_folder}/' "
                  f"({steps} stappen, epsilon = {epsilon:.3f})")

        if episode % 100 == 0:
            print(f"Episode {episode} done, epsilon = {epsilon:.3f}")

    env.close()
    return q_table, state_bins


if __name__ == "__main__":
    video_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos")
    q_table, state_bins = train_cartpole(record_episode=900, video_folder=video_folder)