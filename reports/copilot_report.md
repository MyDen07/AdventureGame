# Copilot Assistance Report — Text Adventure (Python)

## 1) Project Overview
I built a beginner-friendly, text-based **Adventure** in Python. The player starts at a crossroads and chooses the **forest** or the **cave**, reaching different outcomes. The game demonstrates **variables, lists (inventory), loops, conditionals, and functions**. I developed in **VS Code** with **GitHub Copilot** assisting code suggestions.

## 2) How I Used GitHub Copilot
- **Function stubs & suggestions:** I used Copilot to sketch functions like `start_adventure()`, `enter_forest()`, and `enter_cave()`.
- **Input validation patterns:** Copilot suggested using `while` loops to reprompt until valid input, which I adapted.
- **Narrative prompts:** I accepted/edited Copilot’s print text for a consistent tone.
- **Refactoring hints:** I standardized names to **snake_case** and kept prompts consistent.

## 3) Key Challenges & Fixes
1. **File in wrong folder (.venv):** I moved `adventure_game.py` to the project root.
2. **No output when running:** I fixed the placement/indent of `if __name__ == "__main__":`.
3. **IndentationError:** I aligned blocks with 4 spaces per level in `enter_forest()`.
4. **Naming consistency:** I standardized to `start_adventure()`.

## 4) Design & Enhancements
- **Inventory system:** Added a dictionary `game_state = {"inventory": []}` to store collected items like `"key"` and `"map"`.
- **Branch logic:**
  - Forest → river → collect key  
  - Forest → tree → discover map  
  - Cave → torch → reveal drawings  
  - Cave → dark → treasure chest (opens only if key is in inventory)
- **Replay loop:** After each playthrough, player can choose to restart or exit.
- **User experience:** Added extra story lines (glowing stones, hints, goodbye message).

## 5) Example Code Snippets

**Functions and Conditionals**
```python
def start_adventure():
    choice = ""
    while choice not in ("forest", "cave"):
        choice = input("Do you want to go to the forest or the cave? ").strip().lower()
        if choice not in ("forest", "cave"):
            print("Please type exactly: forest or cave.")

    if choice == "forest":
        enter_forest()
    else:
        enter_cave()

game_state = {"inventory": []}
if "key" not in game_state["inventory"]:
    game_state["inventory"].append("key")

if __name__ == "__main__":
    play_again = "yes"
    while play_again == "yes":
        start_adventure()
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again == "yes":
            game_state["inventory"].clear()


---


