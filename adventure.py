#!/usr/bin/env python3
"""A short choose-your-own-adventure game played in the terminal."""


def ask(prompt, options):
    options_text = "/".join(options)
    while True:
        choice = input(f"{prompt} [{options_text}]: ").strip().lower()
        if choice in options:
            return choice


def main():
    print("You wake up in a quiet forest clearing. Two paths lead away from you.")
    path = ask("Do you take the left path or the right path?", ["left", "right"])

    if path == "left":
        print("\nThe left path leads to a river with an old wooden bridge.")
        cross = ask("Do you cross the bridge or follow the river?", ["cross", "follow"])
        if cross == "cross":
            print("\nThe bridge creaks but holds. You reach a small village and rest safely.")
            print("THE END: You found the village.")
        else:
            print("\nFollowing the river, you find a hidden boat and row downstream to safety.")
            print("THE END: You escaped by river.")
    else:
        print("\nThe right path leads to a dark cave with a faint light inside.")
        enter = ask("Do you enter the cave or walk around it?", ["enter", "around"])
        if enter == "enter":
            print("\nInside, you find an old lantern and a map leading out of the forest.")
            print("THE END: You found the way out.")
        else:
            print("\nWalking around, you stumble onto a trail that leads straight home.")
            print("THE END: You made it home.")


if __name__ == "__main__":
    main()
