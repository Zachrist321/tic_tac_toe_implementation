import math
import random

class Player:
    """Base class for a Tic-Tac-Toe player."""
    def __init__(self, letter):
        # letter is x or o
        self.letter = letter

    def get_move(self, game):
        """Returns the move (0-8) chosen by the player."""
        pass

class RandomComputerPlayer(Player):
    """A computer player that makes random valid moves."""
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        """Returns a random valid move."""
        square = random.choice(game.available_moves())
        return square

class HumanPlayer(Player):
    """A human player that inputs moves via the command line."""
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        """Prompts the user for a valid move."""
        valid_square = False
        val = None
        while not valid_square:
            square = input(self.letter + '\'s turn. Input move (0-8): ')
            try:
                val = int(square)
                if val not in game.available_moves():
                    raise ValueError
                valid_square = True
            except ValueError:
                print('Invalid square. Try again.')
        return val

class MinimaxPlayer(Player):
    """A computer player that uses the Minimax algorithm to play optimally."""
    def __init__(self, letter):
        super().__init__(letter)

    def get_move(self, game):
        """
        Calculates the best move using the Minimax algorithm.
        Returns a random move if it's the first move of the game for efficiency.
        """
        if len(game.available_moves()) == 9:
            square = random.choice(game.available_moves()) # Optimization for first move
        else:
            square = self.minimax(game, self.letter)['position']
        return square

    def minimax(self, state, player):
        """
        Recursive Minimax algorithm implementation.
        
        Args:
            state (TicTacToe): The current game state.
            player (str): The player whose turn it is in the simulation ('X' or 'O').
            
        Returns:
            dict: Examples: {'position': 4, 'score': 10}
        """
        max_player = self.letter  # yourself (maximizing player)
        other_player = 'O' if player == 'X' else 'X'

        # Check if the previous move was a winner
        if state.current_winner == other_player:
            # Return score based on depth (empty squares remaining) to prefer faster wins
            return {'position': None, 'score': 1 * (state.num_empty_squares() + 1) if other_player == max_player else -1 * (
                        state.num_empty_squares() + 1)}
        elif not state.empty_squares():
            return {'position': None, 'score': 0}

        if player == max_player:
            best = {'position': None, 'score': -math.inf}  # Maximize score
        else:
            best = {'position': None, 'score': math.inf}  # Minimize score

        for possible_move in state.available_moves():
            # 1. Make the move
            state.make_move(possible_move, player)
            
            # 2. Recurse using Minimax to simulate the game after making that move
            sim_score = self.minimax(state, other_player)

            # 3. Undo the move
            state.board[possible_move] = ' '
            state.current_winner = None
            sim_score['position'] = possible_move  # Store the move associated with the score

            # 4. Update the best score
            if player == max_player:  # Maximizing player
                if sim_score['score'] > best['score']:
                    best = sim_score
            else: # Minimizing player
                if sim_score['score'] < best['score']:
                    best = sim_score
        return best
