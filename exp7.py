# Experiment No:- 07
import math

class TicTacToe:
    def __init__(self):
        # Initialize an empty 3x3 board (represented as a list of 9 elements)
        self.board = [' '] * 9
        # 'X' is the human player, 'O' is the AI
        self.human_player = 'X'
        self.ai_player = 'O'
        # Define all possible winning combinations
        self.winning_combinations = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]               # Diagonals
        ]

    def print_board(self):
        """Prints the current state of the board."""
        print("")
        for i in range(3):
            row = self.board[i*3:(i+1)*3]
            print(" | ".join(row))
            if i < 2:
                print("---------")
        print("")

    def check_winner(self):
        """Checks if there is a winner, a draw, or if the game is ongoing."""
        for combo in self.winning_combinations:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ' ':
                return self.board[combo[0]]  # Returns 'X' or 'O'

        # Check for a draw (if no empty spaces are left)
        if ' ' not in self.board:
            return 'Draw'

        # If no winner and not a draw, the game is ongoing
        return None

    def minimax(self, depth, is_maximizing):
        """
        Minimax algorithm to determine the best score for a given board state.
        'is_maximizing' is True for the AI ('O') and False for the human ('X').
        """
        winner = self.check_winner()
        if winner is not None:
            if winner == self.ai_player:
                return 1  # AI wins
            elif winner == self.human_player:
                return -1  # Human wins
            else:
                return 0  # Draw

        if is_maximizing:
            best_score = -math.inf
            for i in range(9):
                if self.board[i] == ' ':
                    self.board[i] = self.ai_player
                    score = self.minimax(depth + 1, False)
                    self.board[i] = ' '  # Undo the move
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = math.inf
            for i in range(9):
                if self.board[i] == ' ':
                    self.board[i] = self.human_player
                    score = self.minimax(depth + 1, True)
                    self.board[i] = ' '  # Undo the move
                    best_score = min(score, best_score)
            return best_score

    def best_move(self):
        """Finds the best possible move for the AI."""
        best_score = -math.inf
        move = -1
        for i in range(9):
            if self.board[i] == ' ':
                self.board[i] = self.ai_player
                score = self.minimax(0, False)
                self.board[i] = ' '  # Undo the move
                if score > best_score:
                    best_score = score
                    move = i
        return move

    def play_game(self):
        """Starts and manages the main game loop."""
        current_player = self.human_player
        print("Welcome to Tic-Tac-Toe! You are 'X'.")
        print("Board positions are numbered 0 to 8:")
        print("0 | 1 | 2\n---------\n3 | 4 | 5\n---------\n6 | 7 | 8\n")

        while True:
            self.print_board()

            if current_player == self.human_player:
                # --- Human Player's Turn ---
                try:
                    move = int(input(f"Player {current_player}, enter position (0-8): "))
                    if not (0 <= move <= 8):
                        print("Error: Position must be between 0 and 8.")
                        continue
                    if self.board[move] != ' ':
                        print("This position is already taken! Try again.")
                        continue
                except ValueError:
                    print("Invalid input. Please enter a number.")
                    continue
            else:
                # --- AI Player's Turn ---
                print(f"Player {current_player} (AI) is thinking...")
                move = self.best_move()
                print(f"AI chooses position {move}")

            # Make the move
            self.board[move] = current_player

            # Check for winner
            winner = self.check_winner()
            if winner is not None:
                self.print_board()
                if winner == 'Draw':
                    print("It's a draw!")
                else:
                    print(f"Player '{winner}' wins!")
                break

            # Switch players
            current_player = self.ai_player if current_player == self.human_player else self.human_player


if __name__ == "__main__":
    game = TicTacToe()
    game.play_game()
