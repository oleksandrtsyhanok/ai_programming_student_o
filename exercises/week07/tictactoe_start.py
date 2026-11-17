"""
Oefening: TicTacToe met Minimax & Alpha-Beta
==============================================
"""

import copy


class TicTacToe:
    def __init__(self):
        self.board = [[" " for _ in range(3)] for _ in range(3)]

    def possible_moves(self, t_board):
        """Geef lijst van (rij, kolom)-tupels van lege velden."""
        return [(r, c) for r in range(3) for c in range(3) if t_board[r][c] == " "]

    def is_valid_move(self, t_board, x, y):
        return (x, y) in self.possible_moves(t_board)

    def make_move(self, t_board, x, y, player):
        t_board[x][y] = player
        return t_board

    def undo_move(self, x, y):
        self.board[x][y] = " "

    # player = "X" or "O"
    def check_winner(self, t_board, player):
        for y in range(3):
            xs = [t_board[x][y] for x in range(3)]
            if all(xs) == player:
                return True
        for x in range(3):
            xs = [t_board[x][y] for y in range(3)]
            if all(xs) == player:
                return True
        diag0 = [t_board[x][x] for x in range(3)]
        if all(diag0) == player:
            return True
        return False

    def is_draw(self):
        return (
            len(self.possible_moves(self.board)) == 0
            and not self.check_winner(self.board, "X")
            and not self.check_winner(self.board, "Y")
        )

    # returns int -1, 0, 1
    def minimax(self, n_board, depth, is_maximizing, alpha=0, beta=0, max_depth=None):
        if depth == 0:
            if self.check_winner(n_board, "X"):
                return 1
            if self.check_winner(n_board, "Y"):
                return -1
            else:
                return 0

        if is_maximizing:
            best = -float("inf")
            for zet in self.possible_moves(n_board):
                new_board = copy.deepcopy(n_board)
                new_board[zet[0]][zet[1]] = "X"
                best = max(best, self.minimax(new_board, depth - 1, False, alpha, beta))
                alpha = max(alpha, best)
                if beta <= alpha:
                    break  # pruning
            print(best)
            return best
        else:
            best = float("inf")
            for zet in self.possible_moves(n_board):
                new_board = copy.deepcopy(n_board)
                new_board[zet[0]][zet[1]] = "O"
                best = min(best, self.minimax(new_board, depth - 1, True, alpha, beta))
                beta = min(beta, best)
                if beta <= alpha:
                    break  # pruning
            return best

    def find_best_move(self, t_board, bot_X=False):
        next_moves = self.possible_moves(t_board)
        scores = []
        for move in next_moves:
            check_board = copy.deepcopy(t_board)
            check_board = self.make_move(
                check_board, move[0], move[1], "X" if bot_X else "O"
            )
            scores.append(self.minimax(check_board, 9, bot_X))

        best_idx = scores.index(max(scores) if bot_X else min(scores))
        return next_moves[best_idx]

    def print_board(self):
        horizontal_line = "+---+---+---+"
        print(horizontal_line)
        for row in self.board:
            print("| {} | {} | {} |".format(row[0], row[1], row[2]))
            print(horizontal_line)

    def check_win(self, t_board):
        if self.check_winner(t_board, "X"):
            return True
        if self.check_winner(t_board, "Y"):
            return True
        return False

    def play(self):
        player_playes = input("X or O?")
        bot_X = False
        if player_playes == "O":
            bot_X = True
        player_move = True if not bot_X else False
        while len(self.possible_moves(self.board)) > 0 and not self.check_win(
            self.board
        ):
            self.print_board()
            if player_move:
                p_valid_move = False
                while p_valid_move == False:
                    p_move = input("Give your move: ")
                    x = int(p_move[0])
                    y = int(p_move[-1])
                    if self.is_valid_move(self.board, x, y):
                        p_valid_move = True
                        self.make_move(self.board, x, y, player_playes)
            else:
                x, y = self.find_best_move(self.board, bot_X)
                self.make_move(self.board, x, y, "X" if bot_X else "O")

            player_move = not player_move

        win_X = self.check_winner(self.board, "X")
        win_Y = self.check_winner(self.board, "Y")
        draw = self.is_draw()
        print(win_X, win_Y, draw)


if __name__ == "__main__":
    game = TicTacToe()
    game.play()
    game.print_board()
