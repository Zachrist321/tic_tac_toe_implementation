from game import TicTacToe, play
from agent import MinimaxPlayer, RandomComputerPlayer

if __name__ == '__main__':
    x_wins = 0
    o_wins = 0
    ties = 0
    games = 10

    for i in range(games):
        print(f"Game {i+1}")
        x_player = MinimaxPlayer('X')
        o_player = RandomComputerPlayer('O')
        t = TicTacToe()
        result = play(t, x_player, o_player, print_game=False)

        if result == 'X':
            x_wins += 1
        elif result == 'O':
            o_wins += 1
        else:
            ties += 1

    print(f"After {games} games:")
    print(f"Minimax (X) wins: {x_wins}")
    print(f"Random (O) wins: {o_wins}")
    print(f"Ties: {ties}")

    if o_wins > 0:
        print("TEST FAILED: Minimax lost to Random player!")
        exit(1)
    else:
        print("TEST PASSED: Minimax did not lose any games.")
