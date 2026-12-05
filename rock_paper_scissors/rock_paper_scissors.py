# =============================================================================
# Project     : Rock, Paper, Scissors
# File        : rock_paper_scissors.py
# Description : Interactive CLI Rock, Paper, Scissors game (first to 3 wins).
# Author      : Mohamed Nabel
# GitHub      : https://github.com/mohamednabel91
# Copyright   : (c) 2026 Mohamed Nabel
# =============================================================================

"""Interactive CLI Rock, Paper, Scissors game (first to 3 wins)."""

import time
from random import choice

CHOICES = {
    1: "✊ Rock",
    2: "✋ Paper",
    3: "✌️ Scissors",
}

WIN_RULES = [
    ("✊ Rock", "✌️ Scissors"),
    ("✋ Paper", "✊ Rock"),
    ("✌️ Scissors", "✋ Paper"),
]


def play_match() -> None:
    player_score = 0
    computer_score = 0
    round_num = 1
    target_wins = 3

    print("\n" + "=" * 50)
    print("🎮 Welcome to Rock, Paper, Scissors! (First to 3)")
    print("=" * 50)

    while player_score < target_wins and computer_score < target_wins:
        print(f"\n--- Round {round_num} ---")
        for num, name in CHOICES.items():
            print(f"  {num} . {name}")
        print("  4 . 🚪 Exit the game")
        print("-" * 50)

        try:
            user_num = int(input("👉 Enter your choice (1-4): "))
        except ValueError:
            print("⚠️ Invalid input. Please enter a number from 1 to 4.")
            continue

        if user_num == 4:
            print("\nExiting the game. Goodbye!")
            return

        if user_num not in CHOICES:
            print("⚠️ Invalid choice. Please pick between 1 and 4.")
            continue

        player_choice = CHOICES[user_num]
        computer_choice = choice(list(CHOICES.values()))

        for word in ["Rock...", "Paper...", "Scissors...", "SHOOT! 🔥"]:
            print(word, end=" ", flush=True)
            time.sleep(0.35)
        print("\n")

        print(f"🧑 You chose:      {player_choice}")
        print(f"🤖 Computer chose: {computer_choice}\n")

        if (player_choice, computer_choice) in WIN_RULES:
            print("🎉 You win this round!")
            player_score += 1
        elif player_choice == computer_choice:
            print("🤝 It's a tie!")
        else:
            print("💻 Computer wins this round!")
            computer_score += 1

        print("*" * 50)
        print(f"📊 Score  |  You: {player_score}  -  Computer: {computer_score}")
        print("*" * 50)
        round_num += 1

    print("\n" + "=" * 50)
    print(f"🏁 Final Score  |  You: {player_score}  -  Computer: {computer_score}")
    if player_score > computer_score:
        print("🏆 Winner: You! Congratulations ✅")
    elif computer_score > player_score:
        print("🤖 Winner: Computer! Better luck next time ❌")
    else:
        print("⚖️ Result: It's a draw!")
    print("=" * 50)


def main() -> None:
    while True:
        play_match()
        again = input("\n🔄 Do you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("\nThanks for playing! Goodbye! 👋")
            break


if __name__ == "__main__":
    main()
