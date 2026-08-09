from __future__ import annotations

import argparse
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

from habit_tracker import Habit, HabitTracker


def print_menu() -> None:
    print("\n=== Habit Tracker ===")
    print("1. View habits")
    print("2. Add habit")
    print("3. Mark habit done")
    print("4. Delete habit")
    print("5. Quit")


def get_habit_summary(habit: Habit) -> str:
    return f"{habit.name} — done {habit.times_done} times"


def print_habits(habits: list[Habit]) -> None:
    if not habits:
        print("No habits saved yet.")
        return

    print("\nYour habits:")
    for index, habit in enumerate(habits, start=1):
        print(f"{index}. {get_habit_summary(habit)}")


def run_cli() -> None:
    tracker = HabitTracker()
    habits = tracker.load_habits()

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            print_habits(habits)
        elif choice == "2":
            name = input("Habit name: ").strip()
            try:
                habit = tracker.add_habit(name, habits)
                print(f"Added habit: {habit.name}")
            except ValueError as error:
                print(error)
        elif choice == "3":
            print_habits(habits)
            if not habits:
                continue

            try:
                selected = int(input("Which habit did you complete? "))
                habit = tracker.mark_done(selected, habits)
                print(f"Nice work! {habit.name} updated.")
            except (ValueError, IndexError):
                print("Please enter a valid habit number.")
        elif choice == "4":
            print_habits(habits)
            if not habits:
                continue

            try:
                selected = int(input("Which habit do you want to delete? "))
                removed = tracker.delete_habit(selected, habits)
                print(f"Deleted {removed.name}.")
            except (ValueError, IndexError):
                print("Please enter a valid habit number.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 5.")


def run_gui() -> None:
    tracker = HabitTracker()
    habits = tracker.load_habits()

    root = tk.Tk()
    root.title("Habit Tracker")
    root.geometry("500x420")
    root.resizable(False, False)

    frame = ttk.Frame(root, padding=12)
    frame.pack(fill="both", expand=True)

    title = ttk.Label(frame, text="Habit Tracker", font=("Segoe UI", 16, "bold"))
    title.pack(anchor="w", pady=(0, 12))

    listbox = tk.Listbox(frame, height=10, font=("Segoe UI", 11), activestyle="none")
    listbox.pack(fill="both", expand=True, pady=(0, 12))

    entry_frame = ttk.Frame(frame)
    entry_frame.pack(fill="x", pady=(0, 8))

    habit_entry = ttk.Entry(entry_frame)
    habit_entry.pack(side="left", fill="x", expand=True)

    status_var = tk.StringVar(value="Add a habit to get started.")
    status_label = ttk.Label(frame, textvariable=status_var, wraplength=460)
    status_label.pack(anchor="w", pady=(0, 8))

    def refresh_list() -> None:
        listbox.delete(0, tk.END)
        if not habits:
            listbox.insert(tk.END, "No habits yet")
            return

        for habit in habits:
            listbox.insert(tk.END, get_habit_summary(habit))

    def add_habit() -> None:
        name = habit_entry.get().strip()
        if not name:
            messagebox.showerror("Missing name", "Habit name cannot be empty.")
            return

        try:
            tracker.add_habit(name, habits)
        except ValueError as error:
            messagebox.showerror("Invalid habit", str(error))
            return

        habit_entry.delete(0, tk.END)
        status_var.set(f"Added '{name}'.")
        refresh_list()

    def mark_done() -> None:
        if not habits:
            status_var.set("No habits to mark complete.")
            return

        selected = listbox.curselection()
        if not selected:
            status_var.set("Select a habit first.")
            return

        try:
            tracker.mark_done(selected[0] + 1, habits)
        except IndexError:
            status_var.set("That habit could not be found.")
            return

        status_var.set("Habit marked complete.")
        refresh_list()

    def delete_habit() -> None:
        if not habits:
            status_var.set("No habits to delete.")
            return

        selected = listbox.curselection()
        if not selected:
            status_var.set("Select a habit first.")
            return

        try:
            removed = tracker.delete_habit(selected[0] + 1, habits)
        except IndexError:
            status_var.set("That habit could not be found.")
            return

        status_var.set(f"Deleted '{removed.name}'.")
        refresh_list()

    button_frame = ttk.Frame(frame)
    button_frame.pack(fill="x")

    ttk.Button(button_frame, text="Add", command=add_habit).pack(side="left")
    ttk.Button(button_frame, text="Complete", command=mark_done).pack(side="left", padx=(8, 0))
    ttk.Button(button_frame, text="Delete", command=delete_habit).pack(side="left", padx=(8, 0))

    habit_entry.bind("<Return>", lambda _event: add_habit())
    refresh_list()
    root.mainloop()


def main() -> None:
    parser = argparse.ArgumentParser(description="Standalone habit tracker")
    parser.add_argument("--gui", action="store_true", help="Launch the Tkinter frontend")
    parser.add_argument("--cli", action="store_true", help="Launch the text-based interface")
    args = parser.parse_args()

    if args.gui:
        run_gui()
    elif args.cli:
        run_cli()
    else:
        run_cli()


if __name__ == "__main__":
    main()
