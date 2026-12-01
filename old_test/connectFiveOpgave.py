import random


class ConnectFive:
    """
    OPGAVE: VIJF OP EEN RIJ

    - Bord: 8 rijen x 8 kolommen (ROWS x COLS)
    - Doel: zet als eerste 5 van je stenen op een rij (horizontaal, verticaal of diagonaal)
    - Spelers: 'X' (mens) en 'O' (computer)
    - Zwaartekracht: een steen valt in een kolom tot op het laagste vrije plaatsje

    Wat jij moet invullen:
    1. check_win_at_position
    2. is_terminal
    3. _evaluate_row en evaluate (een deel staat er al)
    4. minimax en best_move

    BELANGRIJK: zorg ervoor dat je code in redelijk tijd draait, de computer mag maximaal een paar seconden nadenken. 
    We willen een goede oplossing, niet noodzakelijk een perfecte oplossing
    """

    ROWS = 8          # aantal rijen
    COLS = 8          # aantal kolommen

    def __init__(self):
        self.board = [[' ' for _ in range(self.COLS)] for _ in range(self.ROWS)] # het bord bevat 8 kolommen, die telkens 8 rijen hoog zijn.
        self.current_player = 'X' # wie er aan de beurt is
        self.winner = None # None indien er nog niemand is gewonnen, anders X of O

    def print_board(self):
        for row in self.board:
            print('|'.join(row))
            print('-' * (self.COLS * 2 - 1))

    def is_valid_move(self, col):
        # deze functie checkt dat er nog geen winnaar is aangeduid én dat er op de gekozen kolom nog plaats
        if self.winner:
            return False
        for row in self.board:
            if row[col] == ' ':
                return True
        return False

    def make_move(self, col):
        if self.winner:
            print("Het spel is voorbij. Herstart om opnieuw te spelen.")
            return

        for row in range(self.ROWS - 1, -1, -1):
            # van beneden naar boven zoeken naar het eerste lege plaatsje in de kolom
            if self.board[row][col] == ' ':
                self.board[row][col] = self.current_player
                print("Zet op kolom " + str(col) + " uitgevoerd.")
                if self.check_win_at_position(row, col):
                    self.winner = self.current_player

                self.current_player = 'O' if self.current_player == 'X' else 'X'
                return
        print("Deze kolom is vol, kies een andere kolom.")

    def undo_move(self, col):
        # deze functie maakt een zet ongedaan op een bepaalde kolom.
        for row in self.board:
            if row[col] != ' ':
                row[col] = ' '
                self.winner = None
                self.current_player = 'O' if self.current_player == 'X' else 'X'
                break

    def check_win_at_position(self, row, col):
        # TODO: check of er gewonnen is rond de positie (row, col)
        # Er is gewonnen als er 5 stenen van dezelfde speler op een rij liggen.
        #
        # De 4 richtingen die je moet checken zijn:
        # - horizontaal:
        # - verticaal:              
        # - diagonaal naar rechtsboven:
        # - diagonaal naar linksboven: 
        #
        # Aanpak: tel in elke richting het aantal stenen van de huidige speler
        # naast (row, col). Eerst in de ene richting, daarna in de tegengestelde
        # richting.
        '''
        for ... in ...:
            count = 1
            # TODO

            if count >= 5:
                return True

        return False
        '''
        player = self.board[row][col]
        count_r = 0
        count_c = 0
        for i in range(8):
            if self.board[i][col] == player:
                count_r += 1
            if self.board[row][i] == player:
                count_c += 1

        if count_r >= 5 or count_c >= 5:
            self.winner = player
            return True

        count_d1 = 0
        # for i in range(8):
        #     if self.board[i][i] == player:
        #         count_d1 += 1

        count_d2 = 0
        return False


    def is_terminal(self):
        # TODO: geef True terug als het spel voorbij is:
        # - iemand heeft 5 op een rij
        # - of het bord is vol (gelijkspel)
        if self.winner != None:
            return True
        elif self.is_board_full():
            return True
        else:
            return False

    def is_board_full(self):
        # check of het bord vol is
        return all(' ' not in row for row in self.board)

    def _evaluate_row(self, row_str):
        # Helper functie om een rij strings te evalueren.
        # Een positieve score is goed voor X, een negatieve score is goed voor O.
        # TODO: vul zelf de scores in, zoals in de voorbeelden hieronder.

        score = 0
        if 'XXXXX' in row_str:
            # X heeft 5 op een rij
            return -5

        elif 'OOOOO' in row_str:
            # O heeft 5 op een rij
            return 5

        # hieronder nog andere combinaties die je wil scoren, bijvoorbeeld 4 of 3 op een rij:
        # TODO
        elif 'XXXX' in row_str:
                    # O heeft 5 op een rij
                    return -4
        elif 'XXX' in row_str:
                    # O heeft 5 op een rij
                    return -3
        elif 'OOOO' in row_str:
                    # O heeft 5 op een rij
                    return 4
        elif 'OOO' in row_str:
                    # O heeft 5 op een rij
                    return 3

        return score

    def evaluate(self):
        if self.is_terminal():
            if self.winner == 'O':
                return 50
            elif self.winner == 'X':
                return -50
            else: return 0

        # Evaluatie gebaseerd op bepaalde patronen
        score = 0

        # Horizontaal
        for row in self.board:
            score += self._evaluate_row(''.join(row))
            # Tip: ''.join(list) plakt alle elementen van een lijst samen als 1 string, die kan je dan meegeven aan de interne helperfunctie _evaluate_row()

        # verticaal
        # TODO: zelfde aanpak als horizontaal, maar dan per kolom in plaats van per rij
        for c in range(len(self.board)):
            col = [self.board[r][c] for r in range(len(self.board))]
            score += self._evaluate_row(''.join(col))
            
        # diagonaal: deze functie werkt al, die moet je niet aanpassen.
        for row in range(self.ROWS):
            for col in range(self.COLS):
                diagonal1 = ''.join(self.board[row + i][col + i] for i in range(5) if 0 <= row + i < self.ROWS and 0 <= col + i < self.COLS)
                diagonal2 = ''.join(self.board[row - i][col + i] for i in range(5) if 0 <= row - i < self.ROWS and 0 <= col + i < self.COLS)
                score += self._evaluate_row(diagonal1)
                score += self._evaluate_row(diagonal2)

        return score

    def possible_moves(self):
        moves = list(range(self.COLS))
        valid = [move for move in moves if self.is_valid_move(move)]
        return valid

    def minimax(self, depth, is_maximizing, max_depth):
        # TODO: implementeer minimax. We willen geen pefecte oplossing die te lang rekent, maar een goede oplossing!
        if depth >= max_depth or self.is_terminal():
            return self.evaluate()

        if is_maximizing:
            best = float("-inf")
            for move in self.possible_moves():
                self.current_player = 'O'
                self.make_move(move)
                best = max(best, self.minimax(depth+1, False, max_depth))
                self.undo_move(move)
            return best
        best = float("inf")
        for move in self.possible_moves():
            self.current_player = 'X'
            self.make_move(move)
            best = min(best, self.minimax(depth+1, True, max_depth))
            self.undo_move(move)
        return best
            

    def best_move(self):
        # TODO: bepaal de beste kolom voor de computer ('O').
        b_move = None
        b_score = float("-inf")
        for move in self.possible_moves():
            self.current_player = 'O'
            self.make_move(move)
            val = self.minimax(0, False, 3)
            self.undo_move(move)
            if val > b_score:
                b_score = val
                b_move = (move)
        return b_move

    def random_move(self):
        if not self.is_board_full():
            moves = list(range(self.COLS))
            random.shuffle(moves)
            index = 0
            move = moves[index]
            while(not self.is_valid_move(move)):
                index += 1
                move = moves[index]
            return move
        else:
            return (-1)

    def play(self):
        while not self.winner and not self.is_board_full():
            self.print_board()
            if self.current_player == 'X':
                try:
                    col = int(input(f"Speler X, kies een kolom (0-{self.COLS-1}): "))
                    if self.is_valid_move(col):
                        self.make_move(col)
                except ValueError:
                    print(f"Ongeldige input. Kies een getal tussen 0 en {self.COLS-1}.")
            else:
                col = self.best_move()
                print(f"Computer kiest kolom {col}")
                self.make_move(col)

        self.print_board()
        if self.winner:
            print(f"Speler {self.winner} wint!")
        else:
            print("Gelijkstand!")


if __name__ == "__main__":
    game = ConnectFive()
    game.play()

