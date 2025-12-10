import random


def get_choices():
    player_choice = input("enter a choice: rock, paper scissors:")
    computer_choice = random.choice(["rock", "paper", "scissors"])
    choices = {"player": player_choice, "computer": computer_choice}
    return choices


choices = get_choices()
print(choices)
