"""
Oefening: Mini Othello met Evaluatiefunctie & Minimax
=======================================================
"""

from copy import deepcopy
import random


class Othello:
    def __init__(self):
        self.board = [[" " for _ in range(8)] for _ in range(8)]
        self.initialize_board()
        self.player = "X"

    def print_board(self):
        horizontal_line = "+---+---+---+---+---+---+---+---+"
        print(horizontal_line)
        for row in self.board:
            print(
                "| {} | {} | {} | {} | {} | {} | {} | {} |".format(
                    row[0], row[1], row[2], row[3], row[4], row[5], row[6], row[7]
                )
            )
            print(horizontal_line)

    def initialize_board(self):
        self.board[3][3] = self.board[4][4] = "O"
        self.board[3][4] = self.board[4][3] = "X"

    def is_valid_move(self, row, col, player):
        if self.board[row][col] != " ":
            return False

        directions = [
            (0, 1),
            (0, -1),
            (1, 0),
            (-1, 0),
            (1, 1),
            (1, -1),
            (-1, 1),
            (-1, -1),
        ]
        for dr, dc in directions:
            r, c = row, col
            r += dr
            c += dc
            if not (0 <= r < 8) or not (0 <= c < 8):
                continue
            if self.board[r][c] == self.opponent():
                r += dr
                c += dc
                while (0 <= r < 8) and (0 <= c < 8):
                    if self.board[r][c] == " ":
                        break
                    if self.board[r][c] == player:
                        return True
                    r += dr
                    c += dc
        return False

    def opponent(self):
        return "O" if self.player == "X" else "X"

    def change_player(self):
        self.player = self.opponent()

    def make_move(self, row, col, player):
        if self.is_valid_move(row, col, player):
            directions = [
                (0, 1),
                (0, -1),
                (1, 0),
                (-1, 0),
                (1, 1),
                (1, -1),
                (-1, 1),
                (-1, -1),
            ]
            self.board[row][col] = player
            for dr, dc in directions:
                r, c = row, col
                r += dr
                c += dc
                while (0 <= r < 8) and (0 <= c < 8):
                    if self.board[r][c] == " ":
                        break
                    if self.board[r][c] == player:
                        while (r != row) or (c != col):
                            r -= dr
                            c -= dc
                            self.board[r][c] = player
                        break
                    r += dr
                    c += dc

    def count_pieces(self):
        x_count = sum(row.count("X") for row in self.board)
        o_count = sum(row.count("O") for row in self.board)
        return x_count, o_count

    def valid_moves(self, player):
        return [
            (r, c)
            for r in range(8)
            for c in range(8)
            if self.is_valid_move(r, c, player)
        ]

    def random_move(self):
        # TODO: kies een geldige zet
        moves = self.valid_moves(player=self.player)
        return random.choice(moves)

    def evaluate(self, player):
        # TODO: evaluatiefunctie (bijv. stukken + mobiliteit)
        xc, xo = self.count_pieces()

        pieces = xc - xo
        p_score = pieces if player == "X" else -pieces
        if self.is_terminal():
            if p_score > 0:
                return 1000
            elif p_score < 0:
                return -1000
            else:
                return 0

        m = len(self.valid_moves(player=player))
        return p_score + m

    def is_terminal(self):
        return len(self.valid_moves("X")) == 0 and len(self.valid_moves("O")) == 0

    def minimax(self, depth, is_maximizing, player):
        # TODO: implementeer minimax (simuleer zetten op een kopie)
        if depth == 0 or self.is_terminal():
            return self.evaluate(player)

        if is_maximizing:
            best = -float("inf")
            for move in self.valid_moves(player):
                new_board = Othello()
                new_board.board = deepcopy(self.board)
                new_board.make_move(move[0], move[1], player)
                best = max(best, new_board.minimax(depth - 1, False, player))
            return best
        else:
            best = float("inf")
            for move in self.valid_moves(player):
                new_board = Othello()
                new_board.board = deepcopy(self.board)
                new_board.make_move(move[0], move[1], self.opponent())
                best = min(best, new_board.minimax(depth - 1, True, player))
            return best

    def best_move(self, depth=3):
        # TODO: kies de beste zet via minimax
        best_move = None
        best_score = -float("inf")
        for move in self.valid_moves(self.player):
            test_board = Othello()
            test_board.board = deepcopy(self.board)
            test_board.make_move(move[0], move[1], "X")
            score = test_board.minimax(depth, False, "X")

            if score > best_score:
                best_score = score
                best_move = move

        return best_move


def play():
    game = Othello()

    while True:
        game.print_board()
        x_count, o_count = game.count_pieces()
        print(f"X: {x_count}, O: {o_count}")

        if not game.valid_moves(game.player):
            print("Geen geldige zetten meer.")
            game.change_player()
            if not game.valid_moves(game.player):
                print("Game over.")
                break

        if game.player == "X":
            # TODO: laat de computer spelen met best_move()
            move = game.best_move()
            game.make_move(move[0], move[1], "X")
        else:
            # TODO: menselijke input
            valid = False
            x, y = None, None
            while not valid:
                coordinates = input("Give move:")
                x, y = int(coordinates[0]), int(coordinates[-1])
                if game.is_valid_move(x, y, "O"):
                    valid = True
            game.make_move(x, y, "O")

        game.change_player()


if __name__ == "__main__":
    play()
