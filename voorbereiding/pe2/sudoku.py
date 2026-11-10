import numpy as np
import random
import math


class SudokuSolver:
    def __init__(
        self, grid, initial_temperature=1000, cooling_rate=0.995, num_iterations=10000
    ):
        self.init_grid = grid
        self.initial_temperature = initial_temperature
        self.cooling_rate = cooling_rate
        self.num_iterations = num_iterations
        self.side_lenght = len(grid)

    def get_block(self, idx):
        if idx in range(0, 3):
            return (0, 3)
        if idx in range(3, 6):
            return (3, 6)
        else:
            return (6, 9)

    def cost(self, instance):
        wrong = 0

        for row in range(self.side_lenght):
            for col in range(self.side_lenght):
                if self.init_grid[row, col] == 0:
                    value = instance[row, col]

                    b_y, b_x = self.get_block(row), self.get_block(col)
                    block = instance[b_y[0] : b_y[1], b_x[0] : b_x[1]]

                    x_reps = [x for x in instance[row, :] if x == value]
                    y_reps = [y for y in instance[:, col] if y == value]
                    block_reps = [v for v in block.flatten() if v == value]
                    wrong += len(x_reps) + len(y_reps) + len(block_reps) - 3
        return wrong

    def first_grid(self, instance):
        ids = self.changeble_idx()
        for id in ids:
            b_y, b_x = self.get_block(id[0]), self.get_block(id[1])
            block = instance[b_y[0] : b_y[1], b_x[0] : b_x[1]]
            pull = [v for v in range(1, 10) if v not in block.flatten()]
            # print(pull)
            if len(pull) > 0:
                instance[id] = random.sample(pull, 1)[0]
            else:
                continue

        print(instance)
        return instance

    def changeble_idx(self):
        ids = []
        for row in range(self.side_lenght):
            for col in range(self.side_lenght):
                if self.init_grid[row, col] == 0:
                    ids.append((row, col))
        return ids

    def simulated_annealing(self):
        # first grid
        current_grid = self.init_grid.copy()
        changeble_ids = self.changeble_idx()

        current_grid = self.first_grid(current_grid)

        current_cost = self.cost(current_grid)

        best_grid = current_grid.copy()
        best_cost = current_cost

        temperature = self.initial_temperature

        for _ in range(self.num_iterations):
            # solved check
            if best_cost == 0:
                return best_grid, best_cost

            # random change
            i, j = random.sample(changeble_ids, 2)
            new_grid = current_grid.copy()
            new_grid[i], new_grid[j] = new_grid[j], new_grid[i]
            new_cost = self.cost(new_grid)
            delta = new_cost - current_cost

            if delta < 0 or random.random() < math.exp(-delta / temperature):
                current_grid = new_grid
                current_cost = new_cost

                if current_cost < best_cost:
                    best_grid = current_grid
                    best_cost = current_cost

            temperature *= self.cooling_rate
            # print(best_cost)

        return best_grid, best_cost


if __name__ == "__main__":
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ]

    puzzle = np.array(puzzle)

    # print(puzzle[(0, 1)])

    sudoku_solver = SudokuSolver(puzzle)
    best_grid, best_cost = sudoku_solver.simulated_annealing()

    print("Best Grid:")
    print(best_grid)
    print("Best Cost:", best_cost)
