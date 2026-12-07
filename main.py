# Arman, Alina, Aram, Araks, Marin
from random import randint
import os

players = []
allowed = []
notAllowed = []
picked = []
notPicked = []


players = input("Enter all players using ', ' symbol: ").split(", ")

notPicked = players.copy()

print("Game started!")

def check(name):
    for i in range(len(notAllowed)):
        if name == notAllowed[i]:
            return "again"
    for i in range(len(players)):
        if name == players[i]:
            return "found"
    return "not found"

for i in range(len(players)):
    allowed = notPicked.copy()

    user = input(f"Enter your name{players}: ")

    while check(user) != "found":
        if check(user) == "again":
            user = input(f"{user} name is already used, maybe you are anyone else?: ")
        elif check(user) == "not found":
            user = input("This name doesn't exist, please try again: ")
        else:
            continue

    notAllowed.append(user)

    if user in allowed:
        allowed.remove(user)

    if len(notPicked) == 2:
        for i in players:
            if i not in notAllowed:
                last_player = i

        if last_player in allowed:
            result = last_player
        else:
            result = allowed[randint(0, len(allowed)-1)]
    else:
        result = allowed[randint(0, len(allowed)-1)]

    notPicked.remove(result)

    print(f"You are now santa for {result}!")
    print("Remember him, or write somewhere to not forget")
    input("Press Enter to clear the screen for the next player...")
    os.system('cls' if os.name == 'nt' else 'clear')