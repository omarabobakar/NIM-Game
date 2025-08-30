

import sys

# Function to print the current state of the piles
def print_piles(piles):
    print("Current Piles:")
    for i, pile in enumerate(piles):
        print(f"Pile {i + 1}: {pile}")
    print()

# Function to check if the game is over
def is_game_over(piles):
    return all(pile == 0 for pile in piles)

# Function to get the best move using Minimax with alpha-beta pruning
def get_best_move(piles, is_maximizing_player, alpha, beta):
    if is_game_over(piles):
        return None, (1 if not is_maximizing_player else -1) * sys.maxsize

    best_move = None
    best_score = -sys.maxsize if is_maximizing_player else sys.maxsize

    for i, pile in enumerate(piles):
        if pile > 0:
            for remove in range(1, pile + 1):
                # Create a new game state by removing objects from the current pile
                new_piles = piles[:]
                new_piles[i] -= remove

                # Recursively evaluate the new game state
                _, score = get_best_move(new_piles, not is_maximizing_player, alpha, beta)

                if is_maximizing_player:
                    # Maximizing player (user)
                    if score > best_score:
                        best_score = score
                        best_move = (i, remove)
                    alpha = max(alpha, best_score)
                else:
                    # Minimizing player (computer)
                    if score < best_score:
                        best_score = score
                        best_move = (i, remove)
                    beta = min(beta, best_score)

                # Perform alpha-beta pruning
                if alpha >= beta:
                    break

    return best_move, best_score

# Function to get the user's move
def get_user_move(piles):
    while True:
        pile_choice = input("Select a pile (1, 2, 3, 4): ")
        if not pile_choice.isdigit() or int(pile_choice) <= 0 or int(pile_choice) > len(piles):
            print("Invalid pile choice. Please try again.")
            continue

        pile_index = int(pile_choice) - 1
        if piles[pile_index] == 0:
            print("Selected pile is empty. Please try again.")
            continue

        remove_choice = input("Enter the number of objects to remove: ")
        if not remove_choice.isdigit() or int(remove_choice) <= 0 or int(remove_choice) > piles[pile_index]:
            print("Invalid number of objects to remove. Please try again.")
            continue

        remove_count = int(remove_choice)
        return pile_index, remove_count

# Function to make the computer's move
def make_computer_move(piles):
    print("Computer's turn...")

    move, _ = get_best_move(piles, False, -sys.maxsize, sys.maxsize)
    pile_index, remove_count = move

    piles[pile_index] -= remove_count

    print(f"Computer removes {remove_count} object(s) from Pile {pile_index + 1}.\n")

# Main game loop
def play_nim():
    piles = [1, 3, 5, 7]  # Initial state of the piles
    print("Welcome to the NIM game!")

    while True:
        print_piles(piles)

        # User's turn
        user_move = get_user_move(piles)
        pile_index, remove_count = user_move
        piles[pile_index] -= remove_count
        print()

        if is_game_over(piles):
            print("Computer wins!")
            break

        # Computer's turn
        make_computer_move(piles)

        if is_game_over(piles):
            print("You win!")
            break

# Run the game
play_nim()
