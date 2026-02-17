import time
from game import TicTacToe, play
from agent import HumanPlayer, MinimaxPlayer

def main():
    """
    Main entry point for the application.
    Prompts the user to select a side (X or O) and starts the game loop.
    """
    print("Welcome to Tic-Tac-Toe vs Minimax (Unbeatable AI)!")
    print("You can choose to be X (goes first) or O (goes second).")
    
    choice = ''
    while choice not in ['X', 'O']:
        choice = input("Do you want to be X or O? ").upper()

    if choice == 'X':
        x_player = HumanPlayer('X')
        o_player = MinimaxPlayer('O')
    else:
        x_player = MinimaxPlayer('X')
        o_player = HumanPlayer('O')

    t = TicTacToe()
    play(t, x_player, o_player, print_game=True)

    print("Game Over!")

if __name__ == '__main__':
    main()
