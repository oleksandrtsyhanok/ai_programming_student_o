import numpy as np


class NIM:
    def __init__(self, computer="O", move_of="X"):
        self.state = np.array([1, 3, 5, 7])
        self.computer = computer
        self.move_of = move_of

    def show_state(self):
        print()
        print("Current board")
        for row in self.state:
            r = ""
            for i in range(row):
                r += " |"
            print(r)

    def possible_moves(self):
        moves = [
            (r, v)
            for r in range(4)
            for v in range(1, 8)
            if self.is_valid_move(move=(r, v))
        ]
        return moves

    def is_valid_move(self, move: tuple):
        r, v = move
        return self.state[r] - v >= 0

    def make_move(self, r, v):
        self.state[r] = self.state[r] - v
        self.move_of = "O" if self.move_of == "X" else "X"

    def copy(self):
        copy = NIM(computer=self.computer, move_of=self.move_of)
        copy.state = np.array([i for i in self.state])
        return copy

    def check_winner(self):
        if sum(self.state) == 1:
            return "X" if self.move_of == "O" else "O"
        if sum(self.state) == 0:
            return self.move_of
        return None

    def minimax(self, depth: int, is_maximizing: bool):
        winner = self.check_winner()
        if winner == "X":
            return 1
        if winner == "O":
            return -1

        if is_maximizing:
            best = float("-inf")
            for r, v in self.possible_moves():
                new = self.copy()
                new.make_move(r, v)
                best = max(best, new.minimax(depth - 1, False))
            return best
        if not is_maximizing:
            best = float("inf")
            for r, v in self.possible_moves():
                new = self.copy()
                new.make_move(r, v)
                best = min(best, new.minimax(depth - 1, True))
            return best

    def expectimax(self, depth, is_maximising):
        winner = self.check_winner()
        if winner == "X":
            return 1
        if winner == "O":
            return -1

        if is_maximising:
            best = float("-inf")
            for r, v in self.possible_moves():
                new = self.copy()
                new.make_move(r, v)
                best = max(best, new.minimax(depth - 1, False))
            return best
        else:
            vals = []
            for r, v in self.possible_moves():
                new = self.copy()
                new.make_move(r, v)
                vals.append(new.expectimax(depth - 1, True))
            check = sum(vals) / len(vals)
            return check

    def find_best_move(self):
        best_move = None
        best = float("inf")
        for r, v in self.possible_moves():
            new = self.copy()
            new.make_move(r, v)
            val = new.expectimax(3, True)
            if val < best:
                best = val
                best_move = (r, v)
        return best_move


def inpt(game: NIM):
    move_str = input("Give the move:")
    move = (int(move_str[0]), int(move_str[-1]))
    if game.is_valid_move(move):
        return move
    return inpt(game)


def play():
    computer = input("Choose player for computer:")
    game = NIM(computer=computer)

    while True:
        if game.check_winner() != None:
            break
        elif game.move_of != computer:
            game.show_state()

            r, v = inpt(game)
            game.make_move(r, v)
        else:
            game.show_state()

            move = game.find_best_move()
            game.make_move(move[0], move[1])

    print(game.check_winner())


if __name__ == "__main__":
    play()
