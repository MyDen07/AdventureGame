# Text Adventure — Starter
# We will explore locations and make choices to finish a quest.
# Step 3.2 : entry function + First Decision (forest or cave)

# --- Game State ---
game_state = {
    "inventory": []  # e.g., ["key", "map"]
}

# --- Functions ---

def start_adventure():
    print("Welcome to the Text Adventure!")
    print("You find yourself at a crossroads in a mysterious land.")
    print("To your left, there is a dark forest. To your right, there is a spooky cave.")
    
    name = input("What's your name, adventurer? ").strip()
    if not name:
        name = "Traveler"
    print(f"Greetings, {name}! Your adventure begins now.")

    choice = ""
    while choice not in ("forest", "cave"):
        print("\nWhere would you like to go?")
        choice = input("Do you want to go to the forest or the cave? (type forest/cave): ").strip().lower()
        if choice not in ("forest", "cave"):
            print("Please type exactly: forest or cave.")
        
    if choice == "forest":
        enter_forest()
    elif choice == "cave":
        enter_cave()


def enter_forest():
    print("\nYou step into the forest. The air is cool and the trees whisper secrets.")
    print("As you walk, you hear the sound of running water nearby.")
    print("To your left, there’s a sparkling river. To your right, a tall ancient tree.")

    decision = ""   
    while decision not in ("river", "tree"):
        decision = input("Do you want to go to the river or climb the tree? (type river/tree): ").strip().lower()
        if decision not in ("river", "tree"):
            print("Please type exactly: river or tree.")

        if decision == "river":
            print("\nYou approach the river, and discover a shiny key floating near the shore!")
            if "key" not in game_state["inventory"]:
                game_state["inventory"].append("key")
                print("You pick up the KEY and add it to your inventory.")
                print("As you lift the key, the water glimmers mysteriously — almost as if guiding you somewhere.")
                print("You notice a faint trail of glowing stones leading back toward the crossroads...")
                print("Maybe this key unlocks something important ahead.")
            else:
                print("You already have this key, and the river flows peacefully as before.")

        else:
            print("\nYou climb the tree and find a map carved into the bark. It might be useful later!")
            if "map" not in game_state["inventory"]:
                game_state["inventory"].append("map")
                print("You memorize the MAP’s markings and note a symbol shaped like a star.")
            else:
                print("You already noted the map earlier.")


def enter_cave():
    print("\nYou approach the cave. It’s cold, damp, and echoes with strange sounds.")
    print("As you step inside, darkness surrounds you.")

    action = ""
    while action not in ("torch", "dark"):
        action = input("Do you light your torch or move ahead in the dark? (type torch/dark): ").strip().lower()
        if action not in ("torch", "dark"):
            print("Please type exactly: torch or dark.")

    if action == "torch":
        print("\nYou light the torch. The cave glows with a warm light—revealing ancient drawings on the walls!")
    else:
        print("\nYou walk in darkness, stumble on something... it's a hidden treasure chest!")
        if "key" in game_state["inventory"]:
            print("You feel a key in your pocket. You try it on the chest’s lock...")
            print("Click! The chest opens and reveals a small gemstone that glows warmly.")
            print("Congratulations — you found the treasure! You win! 🏆")
        else:
            print("The chest is locked. If only you had a key...")



if __name__ == "__main__":
    play_again = "yes"
    while play_again == "yes":
        start_adventure()
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()
        if play_again == "yes":
            print("\nRestarting your adventure...\n")
            # Optional: clear inventory for a fresh start
            game_state["inventory"].clear()
        elif play_again == "no":
            print("\nThanks for playing the Text Adventure! Goodbye, brave traveler!\n")
        else:
            print("\nI didn't quite understand that. Exiting the game for now.")
            break

