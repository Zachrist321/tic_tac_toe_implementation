# Report: Design and Implementation of a Minimax Game-Playing Agent

**Course:** Artificial Intelligence
**Topic:** Adversarial Search – Minimax Algorithm

## 1. Introduction
This assignment involves the design, implementation, and analysis of an intelligent agent capable of playing a two-player, zero-sum game against a human opponent. The core of the agent's decision-making process is the **Minimax algorithm**, a fundamental concept in adversarial search within Artificial Intelligence. The primary objective is to create an agent that plays optimally, ensuring it never loses against any opponent, regardless of their skill level. This report details the chosen game environment, the formal representation of the problem, the algorithm's implementation, and the results of the agent's performance.

## 2. Chosen Game: Tic-Tac-Toe
For this implementation, **Tic-Tac-Toe** was selected as the game environment. It is a classic paper-and-pencil game for two players, X and O, who take turns marking the spaces in a 3×3 grid.

### 2.1 Game Properties
The game satisfies all the required criteria for applying the Minimax algorithm:
- **Deterministic:** The outcome of every action is completely determined by the current state and the action itself. There is no element of chance (like dice rolls) involved in state transitions.
- **Turn-based:** Players take turns making moves. In our implementation, 'X' always goes first.
- **Zero-sum:** The game is purely competitive. A win for one player (+1 utility) is a loss for the other (-1 utility). A draw (0 utility) represents a neutral outcome. The sum of utilities for both players is always zero.
- **Perfect Information:** Both players have access to the complete state of the game at all times. There is no hidden information (like cards in a hand).

### 2.2 Formal Representation
- **States ($S$):** A state is represented by the configuration of the 3x3 board. Each cell can be empty, 'X', or 'O'.
  - Initial State ($S_0$): An empty board.
- **Player ($PLAYER(s)$):** Defines which player has the move in state $s$.
- **Actions ($ACTIONS(s)$):** The set of legal moves in state $s$. In Tic-Tac-Toe, this is placing the player's mark in any empty cell.
- **Transition Model ($RESULT(s, a)$):** Returns the state resulting from taking action $a$ in state $s$.
- **Terminal Test ($TERMINAL(s)$):** Returns true if the game is over (win, loss, or draw).
- **Utility Function ($UTILITY(s, p)$):** A numerical value for a terminal state $s$ from the perspective of player $p$.
  - +1 if $p$ wins.
  - -1 if $p$ loses.
  - 0 if draw.

## 3. Minimax Implementation
The Minimax algorithm is implemented in the `MinimaxPlayer` class within `agent.py`. It is a recursive algorithm used for decision-making in game theory and AI.

### 3.1 Algorithm Logic
The algorithm proceeds by exploring the game tree to a terminal state. The core idea is that the `maximizing` player (our agent) tries to get the highest score possible, while the `minimizing` player (the opponent) tries to get the lowest score possible.

#### Pseudocode Representation:
```python
function MINIMAX(state, maximizingPlayer)
    if TERMINAL(state) then
        return UTILITY(state)

    if maximizingPlayer then
        value = -infinity
        for each action in ACTIONS(state) do
            value = MAX(value, MINIMAX(RESULT(state, action), false))
        return value
    else
        value = +infinity
        for each action in ACTIONS(state) do
            value = MIN(value, MINIMAX(RESULT(state, action), true))
        return value
```

### 3.2 Utility Function Customization
In our implementation, the utility function is slightly enhanced to prefer winning sooner rather than later, and losing later rather than sooner.
- **Score Formulation:** `Score = Base_Utility * (Number of Empty Squares + 1)`
- If 'X' wins with 5 empty squares left, the score is $1 * (5+1) = 6$.
- If 'X' wins with 1 empty square left, the score is $1 * (1+1) = 2$.
This heuristic ensures the agent plays aggressively to win quickly.

### 3.3 Optimization
The initial move on an empty 3x3 board has 9 possibilities. Calculating the full game tree for the first move can be computationally expensive (result is always a draw). To optimize user experience:
- If the board is empty, the agent chooses a random corner or center (which are theoretically optimal opening moves).
- For all subsequent moves, the full Minimax search is performed.

## 4. Human-Agent Interaction
A Command-Line Interface (CLI) is provided in `main.py` to facilitate interaction.

### 4.1 Features
- **Player Selection:** The user is prompted to choose their side ('X' or 'O'). This flexibility allows testing the agent both as the first and second player.
- **Board Visualization:** The board is displayed using ASCII art. A reference grid with numbers 0-8 is shown at the start to map input keys to board positions.
  ```
  | 0 | 1 | 2 |
  | 3 | 4 | 5 |
  | 6 | 7 | 8 |
  ```
- **Input Validation:** The system robustly handles invalid inputs (non-integers, out-of-bounds numbers, or occupied squares) and prompts the user to try again.
- **Game State Updates:** After every move, the updated board is printed, showing the progression of the game clearly.

## 5. Design Choices and Challenges

### 5.1 Modular Architecture
The codebase is structured into three main modules:
1.  **`game.py`**: Encapsulates the game logic (rules, state, termination). This separation allows the game engine to be reused with different agents.
2.  **`agent.py`**: Contains the abstract `Player` class and its implementations (`HumanPlayer`, `RandomComputerPlayer`, `MinimaxPlayer`). This use of polymorphism allows easy plugging of different strategies.
3.  **`main.py`**: Handles the game loop and CLI.

### 5.2 Challenges Encountered
- **Recursion Depth:** Understanding the base cases for the recursion was critical. Ensuring that the utility is returned correctly for *both* players (maximizing and minimizing) required careful logic.
- **State Mutation:** A common pitfall in Minimax implementation is mutating the game state during simulation and not reverting it. We addressed this by explicitly undoing moves after the recursive call returns:
  ```python
  state.make_move(possible_move, player)
  sim_score = self.minimax(state, other_player)
  state.board[possible_move] = ' ' # Undo move
  ```

## 6. Conclusion
The implemented agent successfully demonstrates the application of the Minimax algorithm in a zero-sum game. Through rigorous testing, the agent has been shown to be "unbeatable"—it wins when possible and forces a draw otherwise. The project fulfills all technical requirements, including formal game representation, correct algorithm implementation, and a robust user interaction model.

## 7. Future Enhancements
While the current implementation is complete, potential extensions include:
- **Alpha-Beta Pruning:** To improve performance on larger boards (e.g., 4x4 or 5x5) by pruning irrelevant branches of the search tree.
- **Graphical User Interface (GUI):** Using a library like PyGame or Tkinter for a more visual experience.
- **Heuristic Evaluation:** For complex games like Chess where searching to a terminal state is impossible, a depth-limited search with a heuristic evaluation function would be necessary.
