class TicTacToe:
    """
    Represents the Tic-Tac-Toe game board and rules.
    """
    def __init__(self):
        """Initializes the game with an empty 3x3 board."""
        self.board = [' ' for _ in range(9)]
        self.current_winner = None

    def print_board(self):
        """Prints the current state of the board."""
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')

    @staticmethod
    def print_board_nums():
        """Prints the board with index numbers for user reference."""
        number_board = [[str(i) for i in range(j*3, (j+1)*3)] for j in range(3)]
        for row in number_board:
            print('| ' + ' | '.join(row) + ' |')

    def available_moves(self):
        """Returns a list of indices of empty squares."""
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def empty_squares(self):
        """Returns True if there are any empty squares left on the board."""
        return ' ' in self.board

    def num_empty_squares(self):
        """Returns the number of empty squares."""
        return self.board.count(' ')

    def make_move(self, square, letter):
        """
        Attempts to make a move on the board.
        Returns True if successful, False if the square is already occupied.
        """
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False

    def winner(self, square, letter):
        """
        Checks if the last move resulted in a win.
        Returns True if the given player (letter) has won.
        """
        # Check row
        row_ind = square // 3
        row = self.board[row_ind*3:(row_ind+1)*3]
        if all([spot == letter for spot in row]):
            return True
        # Check column
        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True
        # Check diagonals
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]):
                return True
        return False

def play(game, x_player, o_player, print_game=True):
    """
    Main game loop.
    Alternates turns between x_player and o_player until the game ends.
    Returns the winner ('X' or 'O') or None for a tie.
    """
    if print_game:
        game.print_board_nums()

    letter = 'X'
    while game.empty_squares():
        if letter == 'O':
            square = o_player.get_move(game)
        else:
            square = x_player.get_move(game)

        if game.make_move(square, letter):
            if print_game:
                print(letter + f' makes a move to square {square}')
                game.print_board()
                print('')

            if game.current_winner:
                if print_game:
                    print(letter + ' wins!')
                return letter
            
            letter = 'O' if letter == 'X' else 'X'
        
    if print_game:
        print('It\'s a tie!')
