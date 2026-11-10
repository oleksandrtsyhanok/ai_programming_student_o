import numpy as np


class TeamSolver:
    def __init__(self, skills, friends, enemies, n_teams):
        self.skills = skills
        self.friends = friends
        self.enemies = enemies
        self.n_teams = n_teams

    def init_state(self):
        state = []
        for i in range(n_teams):
            state.append(i)
        print(state)
        return state

    def calc_fitness(self, state):
        for person in state:
            c, d, w = skills[person]
            print(c)

        return None

    def simulated_annealing(self):
        first_state = self.init_state()
        first_cost = self.calc_fitness(first_state)
        return range(12), 0


if __name__ == "__main__":
    skills = np.array(
        [
            [9, 2, 4],  # 0 Anna
            [8, 3, 5],  # 1 Ben
            [3, 9, 6],  # 2 Chloe
            [2, 8, 7],  # 3 David
            [5, 5, 9],  # 4 Eva
            [7, 4, 3],  # 5 Finn
            [4, 7, 8],  # 6 Gina
            [9, 1, 2],  # 7 Hugo
            [3, 6, 9],  # 8 Iris
            [6, 6, 5],  # 9 Jack
            [2, 9, 4],  # 10 Kim
            [8, 5, 6],  # 11 Liam
        ]
    )
    names = [
        "Anna",
        "Ben",
        "Chloe",
        "David",
        "Eva",
        "Finn",
        "Gina",
        "Hugo",
        "Iris",
        "Jack",
        "Kim",
        "Liam",
    ]

    friends = [(0, 1), (2, 3), (4, 5), (9, 10)]
    enemies = [(0, 7), (6, 8), (9, 11)]
    n_teams = 4

    team_solver = TeamSolver(skills, friends, enemies, n_teams)
    best_assignment, best_cost = team_solver.simulated_annealing()

    print("Best Assignment (team per student):")
    print(best_assignment)
    for t in range(n_teams):
        members = [names[i] for i in range(len(names)) if best_assignment[i] == t]
        print(f"Team {t}:", members)
    print("Best Cost:", best_cost)
