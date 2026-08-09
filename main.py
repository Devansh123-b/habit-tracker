import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
HABITS_FILE = BASE_DIR / "habits.json"


def load_habits():
    if not HABITS_FILE.exists() or HABITS_FILE.stat().st_size == 0:
        return []

    with HABITS_FILE.open("r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_habits(habits):
    with HABITS_FILE.open("w", encoding="utf-8") as file:
        json.dump(habits, file, indent=2)


def view_habits(habits):
    if not habits:
        print("No habits saved yet.")
        return

    for index, habit in enumerate(habits, start=1):
        print(f"{index}. {habit['name']} - done {habit['times_done']} times")


def add_habit(habits):
    name = input("Habit name: ").strip()
    if not name:
        print("Habit name cannot be empty.")
        return

    habits.append({"name": name, "times_done": 0})
    save_habits(habits)
    print(f"Added habit: {name}")


def mark_done(habits):
    view_habits(habits)
    if not habits:
        return

    try:
        choice = int(input("Which habit did you complete? "))
        habit = habits[choice - 1]
        habit["times_done"] += 1
        save_habits(habits)
        print(f"Nice work! {habit['name']} updated.")
    except (ValueError, IndexError):
        print("That's not a valid habit number.")


def delete_habit(habits):
    view_habits(habits)
    if not habits:
        return

    try:
        choice = int(input("Which habit do you want to delete? "))
        removed = habits.pop(choice - 1)
        save_habits(habits)
        print(f"Deleted {removed['name']}.")
    except (ValueError, IndexError):
        print("That's not a valid habit number.")


def main():
    habits = load_habits()

    while True:
        print("\n--- Habit Tracker ---")
        print("1. View habits")
        print("2. Add habit")
        print("3. Mark habit done")
        print("4. Delete habit")
        print("5. Quit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            view_habits(habits)
        elif choice == "2":
            add_habit(habits)
        elif choice == "3":
            mark_done(habits)
        elif choice == "4":
            delete_habit(habits)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
